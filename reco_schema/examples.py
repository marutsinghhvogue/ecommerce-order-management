"""Reference queries/writes on top of the schema package (schema/). Not production code - shows intended usage."""
from __future__ import annotations

import uuid
from datetime import UTC, datetime

from bson import ObjectId
from pymongo.client_session import ClientSession
from pymongo.database import Database

import schema as S


# Pending for this month appears only once the recon has run in this many
# distinct months (FR-6.2, AC-6.1/AC-6.2, decision D3).
MIN_RUN_MONTHS_FOR_PENDING_FILTER = 2

# Credit notes reduce tax in Summary totals; every other document type adds (EX-10.6).
CREDIT_NOTE_SIGN, DEFAULT_SIGN = -1, 1


def _now():
    return datetime.now(UTC)


def base_filter(recon: dict, pending_for_month: bool = False) -> dict:
    """Rows users can see for a reconciliation. Excluded is never counted (FR-1.14).

    Pending for this month (FR-6.4): everything in Mismatch/Missing, plus Matched rows
    matched this month, plus earlier matches whose ITC Action is still Pending.
    Matched rows with no month stay visible (FR-6.9 / AC-6.17).
    """
    f: dict = {"recon_id": recon["_id"], "gen": recon["active_gen"], "bucket": {"$ne": S.Bucket.EXCLUDED}}
    if pending_for_month and len(recon.get("run_months", [])) >= MIN_RUN_MONTHS_FOR_PENDING_FILTER:
        hidden_actions = [S.ItcAction.ACCEPT.value]
        if recon["recon_type"] == S.ReconType.IMS_PR:
            hidden_actions.append(S.ItcAction.NO_ACTION.value)  # FR-6.10 (to confirm)
        f["$or"] = [
            {"bucket": {"$in": [S.Bucket.MISMATCH.value, S.Bucket.MISSING.value]}},
            {"matched_in": recon["latest_run_month"]},
            {"matched_in": None},
            {"itc_action": {"$nin": hidden_actions}},
        ]
    return f


def summary(db: Database, recon: dict, pending_for_month: bool = False) -> list[dict]:
    """Summary rows (FR-10.9/10.10): each side counts only its own documents.
    Credit notes subtract from tax (EX-10.6). Grouped/linked members count individually."""
    sign = {"$cond": [{"$eq": ["$key.doc_type", S.DocType.CREDIT_NOTE.value]},
                      CREDIT_NOTE_SIGN, DEFAULT_SIGN]}
    pipeline = [
        {"$match": base_filter(recon, pending_for_month)},
        {"$group": {
            "_id": {"bucket": "$bucket", "sub_type": "$sub_type", "side": "$side"},
            "docs": {"$sum": 1},
            "tax": {"$sum": {"$multiply": [{"$toDecimal": "$amounts.total_tax"}, sign]}},
        }},
        {"$group": {
            "_id": {"bucket": "$_id.bucket", "sub_type": "$_id.sub_type"},
            "sides": {"$push": {"k": "$_id.side", "v": {"docs": "$docs", "tax": "$tax"}}},
        }},
        {"$project": {"_id": 0, "bucket": "$_id.bucket", "sub_type": "$_id.sub_type",
                      "sides": {"$arrayToObject": "$sides"}}},
        {"$sort": {"bucket": 1, "sub_type": 1}},
    ]
    return list(db[S.DOCUMENTS].aggregate(pipeline))


class Conflict(Exception):
    """Row changed since the user loaded it (AC-1.10)."""


def accept(db: Database, recon: dict, doc_id: ObjectId, expected_version: int, user_id: str,
           session: ClientSession) -> None:
    """Accept on a Mismatch/Missing row (FR-1.5) + its history entry, all-or-nothing (FR-4.6).
    Must be called inside session.with_transaction(). Applies to the row and its partner(s)."""
    docs = db[S.DOCUMENTS]
    row = docs.find_one({"_id": doc_id, "recon_id": recon["_id"], "gen": recon["active_gen"]}, session=session)
    if not row or row["version"] != expected_version:
        raise Conflict("This row was changed. Reload to see the latest.")
    if row["bucket"] not in (S.Bucket.MISMATCH, S.Bucket.MISSING):
        raise ValueError("Accept is offered on Mismatch or Missing rows here")

    members = [row]
    if row.get("link_id"):
        members = list(docs.find({"link_id": row["link_id"], "gen": recon["active_gen"]}, session=session))
    elif row.get("group_id"):
        members = list(docs.find({"group_id": row["group_id"], "gen": recon["active_gen"]}, session=session))

    action_id, at = str(uuid.uuid4()), _now()
    accepted_from = f'{row["bucket"]}.{row["sub_type"]}'
    for m in members:
        before = {k: m.get(k) for k in ("bucket", "sub_type", "match_type", "itc_action", "itc_status",
                                        "matched_in", "link_id", "group_id")}
        after = dict(before, bucket=S.Bucket.MATCHED.value, sub_type=S.SubType.ACCEPTED.value,
                     match_type=S.SubType.ACCEPTED.value, itc_action=S.ItcAction.ACCEPT.value,
                     matched_in=recon["latest_run_month"])
        hid = db[S.HISTORY].insert_one({
            "org_id": recon["org_id"], "recon_id": recon["_id"], "recon_type": recon["recon_type"],
            "scope": "document", "distinct_id": m["distinct_id"], "doc_id": m["_id"],
            "buyer_gstin": m["key"]["buyer_gstin"], "action": "accept", "action_id": action_id,
            "outcome": "done", "actor": {"kind": "user", "user_id": user_id}, "source": "screen",
            "before": before, "after": after,
            "related_distinct_ids": [x["distinct_id"] for x in members if x["_id"] != m["_id"]],
            "revertible": True, "run_seq": recon["run_seq"], "at": at,
        }, session=session).inserted_id
        res = docs.update_one(
            {"_id": m["_id"], "version": m["version"]},
            {"$set": {**{k: v for k, v in after.items() if k not in ("link_id", "group_id")},
                      "accepted_from": accepted_from, "action_date": at, "updated_at": at,
                      "last_action": {"history_id": hid, "action": "accept",
                                      "run_seq": recon["run_seq"], "revertible": True}},
             "$inc": {"version": 1}},
            session=session)
        if res.modified_count != 1:
            raise Conflict("This row was changed. Reload to see the latest.")

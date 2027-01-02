"""Smoke test: apply the schema to a throwaway mongod and exercise the key rules.

Run:  MONGO_URI=mongodb://localhost:27017 python -m pytest -q test_schema.py
      (or with pymongo-inmemory installed and no MONGO_URI, it starts its own mongod)
"""
import os
from datetime import UTC, datetime
from decimal import Decimal

import pytest
from bson import Decimal128, ObjectId
from pymongo.errors import DuplicateKeyError, WriteError

import examples as E
import schema as S

NOW = datetime.now(UTC)
D = lambda x: Decimal128(Decimal(str(x)))
AMT = {"taxable": D(1000), "igst": D(180), "cgst": D(0), "sgst": D(0), "cess": D(0), "total_tax": D(180)}


@pytest.fixture(scope="module")
def db():
    uri = os.environ.get("MONGO_URI")
    if uri:
        from pymongo import MongoClient
        client, stop = MongoClient(uri), None
    else:
        pim = pytest.importorskip("pymongo_inmemory")
        client = pim.MongoClient()
        stop = client.close
    d = client["reco_schema_test"]
    client.drop_database(d.name)
    S.init_db(d)
    S.init_db(d)  # idempotent
    yield d
    client.drop_database(d.name)
    if stop:
        stop()


def recon(**kw):
    base = {
        "org_id": "org1", "recon_type": "gstr2b_pr", "system_name": f"Auto_{ObjectId()}",
        "gstins": ["27AAAAA0000A1Z5"], "financial_year": "2026-27",
        "periods": {"gstr": [202604, 202605], "books": [202604, 202605]},
        "settings": {"probable_match_off": False, "dn_matching": {"enabled": False}},
        "status": "not_run_yet", "active_gen": 0, "run_seq": 0, "version": 1,
        "created_by": "u1", "created_at": NOW, "updated_at": NOW,
    }
    base.update(kw)
    return base


def doc(recon_id, side="gstr", no="INV-1", **kw):
    base = {
        "recon_id": recon_id, "org_id": "org1", "recon_type": "gstr2b_pr", "gen": 1,
        "side": side, "source": "GSTR-2B" if side == "gstr" else "Purchase Register",
        "distinct_id": f"{side}-{no}",
        "key": {"fy": "2026-27", "buyer_gstin": "27AAAAA0000A1Z5", "supplier_gstin": "29BBBBB0000B1Z5",
                "doc_type": "INV", "doc_no_norm": no.upper()},
        "doc_no": no, "return_period": 202604, "amounts": AMT,
        "bucket": "missing", "sub_type": "missing_in_books" if side == "gstr" else "missing_in_gstr",
        "itc_action": "pending", "tags": [], "version": 1, "created_at": NOW, "updated_at": NOW,
    }
    base.update(kw)
    return base


def test_all_collections_created(db):
    assert set(S.COLLECTIONS) <= set(db.list_collection_names())


def test_recon_valid_and_invalid(db):
    db[S.RECONCILIATIONS].insert_one(recon())
    with pytest.raises(WriteError):
        db[S.RECONCILIATIONS].insert_one(recon(recon_type="gstr9_pr"))
    with pytest.raises(WriteError):
        db[S.RECONCILIATIONS].insert_one(recon(gstins=["bad"]))


def test_document_no_duplicates(db):
    rid = ObjectId()
    db[S.DOCUMENTS].insert_one(doc(rid))
    with pytest.raises(DuplicateKeyError):  # FR-5.6
        db[S.DOCUMENTS].insert_one(doc(rid, distinct_id="other"))
    # same key in a new generation is fine (FR-11.13)
    db[S.DOCUMENTS].insert_one(doc(rid, gen=2))


def test_document_rejects_bad_bucket_and_float_money(db):
    rid = ObjectId()
    with pytest.raises(WriteError):
        db[S.DOCUMENTS].insert_one(doc(rid, bucket="accepted_records"))
    bad = dict(AMT, taxable=1000.0)
    with pytest.raises(WriteError):
        db[S.DOCUMENTS].insert_one(doc(rid, no="X", amounts=bad))


def test_one_active_run(db):
    rid = ObjectId()
    run = {"recon_id": rid, "org_id": "org1", "state": "queued", "is_active": True, "trigger": "run_now",
           "run_month": 202609, "gen": 1, "settings_snapshot": {}, "periods_snapshot": {}, "requested_at": NOW}
    db[S.RUNS].insert_one(dict(run))
    with pytest.raises(DuplicateKeyError):  # FR-11.10
        db[S.RUNS].insert_one(dict(run))
    db[S.RUNS].insert_one(dict(run, state="completed", is_active=False))


def test_doc_in_one_active_link(db):
    rid = ObjectId()
    side = lambda ids: {"doc_ids": [ObjectId() for _ in ids], "distinct_ids": ids}
    link = {"recon_id": rid, "org_id": "org1", "gstr": side(["g1"]), "books": side(["b1"]),
            "cardinality": "one_to_one", "pair_kind": "standard", "origin": "manual", "status": "active",
            "bucket": "matched", "sub_type": "forced_match", "version": 1, "created_at": NOW}
    db[S.LINKS].insert_one(dict(link, link_no="L-1"))
    with pytest.raises(DuplicateKeyError):  # AC-1.18 nothing linked twice
        db[S.LINKS].insert_one(dict(link, link_no="L-2", books=side(["b2"])))
    db[S.LINKS].insert_one(dict(link, link_no="L-3", status="dissolved"))


def test_doc_in_one_active_group(db):
    rid = ObjectId()
    g = {"recon_id": rid, "org_id": "org1", "side": "gstr", "member_doc_ids": [ObjectId(), ObjectId()],
         "member_distinct_ids": ["g1", "g2"], "grouping_tag": "Grouped in GSTN data", "status": "active",
         "origin": "manual", "net_amounts": AMT, "period": 202604, "version": 1,
         "created_by": "u1", "created_at": NOW}
    db[S.GROUPS].insert_one(dict(g))
    with pytest.raises(DuplicateKeyError):  # FR-3.4
        db[S.GROUPS].insert_one(dict(g, member_distinct_ids=["g2", "g3"]))


def test_history_entry(db):
    db[S.HISTORY].insert_one({
        "org_id": "org1", "recon_id": ObjectId(), "recon_type": "gstr2b_pr", "scope": "document",
        "distinct_id": "gstr-INV-1", "action": "accept", "action_id": "a1", "outcome": "done",
        "actor": {"kind": "user", "user_id": "u1"}, "source": "screen",
        "before": {"bucket": "mismatch", "sub_type": "tax_mismatch", "itc_action": "pending"},
        "after": {"bucket": "matched", "sub_type": "accepted", "match_type": "accepted", "itc_action": "accept"},
        "revertible": True, "run_seq": 3, "at": NOW,
    })
    with pytest.raises(WriteError):
        db[S.HISTORY].insert_one({"org_id": "org1", "recon_id": ObjectId(), "scope": "document"})


@pytest.fixture
def seeded(db):
    """A recon that has run in Aug and Sep 2026, with four documents:
    A matched in Aug and accepted (hidden by Pending), B matched in Aug but still
    pending (shown), C missing (shown), X excluded (never shown or counted)."""
    r = recon(run_months=[202608, 202609], latest_run_month=202609, active_gen=1)
    rid = db[S.RECONCILIATIONS].insert_one(r).inserted_id
    r["_id"] = rid
    db[S.DOCUMENTS].insert_many([
        doc(rid, no="A", bucket="matched", sub_type="exact_match", match_type="exact_match",
            itc_action="accept", matched_in=202608),
        doc(rid, no="B", bucket="matched", sub_type="exact_match", match_type="exact_match",
            itc_action="pending", matched_in=202608),
        doc(rid, side="books", no="C"),
        doc(rid, no="X", bucket="excluded", sub_type="excluded", excluded_reason="user_rejected"),
    ])
    return r


def _require_replica_set(db):
    if db.client.admin.command("hello").get("setName") is None:
        pytest.skip("standalone mongod: transactions need a replica set")


def _accept(db, r, row, user_id):
    with db.client.start_session() as s:
        s.with_transaction(lambda ss: E.accept(db, r, row["_id"], row["version"], user_id, ss))


def test_examples_pending_for_month_filter(db, seeded):
    seen = {d["doc_no"] for d in db[S.DOCUMENTS].find(E.base_filter(seeded, pending_for_month=True))}
    assert seen == {"B", "C"}  # AC-6.3; excluded never shown


def test_examples_summary_leaves_out_excluded(db, seeded):
    rows = E.summary(db, seeded)
    total_docs = sum(s["docs"] for row in rows for s in row["sides"].values())
    assert total_docs == 3  # excluded left out (FR-10.11)


def test_examples_accept_moves_row_and_writes_history(db, seeded):
    _require_replica_set(db)
    c = db[S.DOCUMENTS].find_one({"recon_id": seeded["_id"], "doc_no": "C"})
    _accept(db, seeded, c, "u1")
    c2 = db[S.DOCUMENTS].find_one({"_id": c["_id"]})
    assert (c2["bucket"], c2["match_type"], c2["matched_in"]) == ("matched", "accepted", 202609)
    assert db[S.HISTORY].count_documents({"doc_id": c["_id"], "action": "accept"}) == 1


def test_examples_accept_rejects_stale_version(db, seeded):
    _require_replica_set(db)
    c = db[S.DOCUMENTS].find_one({"recon_id": seeded["_id"], "doc_no": "C"})
    _accept(db, seeded, c, "u1")
    with pytest.raises(E.Conflict):  # stale version (AC-1.10)
        _accept(db, seeded, c, "u2")


def test_nullable_gstin_is_checked(db):
    rid = ObjectId()
    bad_key = dict(doc(rid)["key"], supplier_gstin="29bbbbb0000b1z5")
    with pytest.raises(WriteError):
        db[S.DOCUMENTS].insert_one(doc(rid, key=bad_key))
    db[S.DOCUMENTS].insert_one(doc(rid, no="NOGSTIN", key=dict(bad_key, supplier_gstin=None,
                                                                 doc_no_norm="NOGSTIN")))


@pytest.mark.parametrize("day,ok", [(0, True), (14, True), (28, True), (None, True),
                                    (1, False), (13, False), (29, False)])
def test_auto_refresh_day(db, day, ok):
    r = recon(settings={"auto_refresh": {"enabled": True, "day": day}})
    if ok:
        db[S.RECONCILIATIONS].insert_one(r)
    else:
        with pytest.raises(WriteError):
            db[S.RECONCILIATIONS].insert_one(r)


def test_run_seq_required(db):
    r = recon()
    del r["run_seq"]
    with pytest.raises(WriteError):
        db[S.RECONCILIATIONS].insert_one(r)


@pytest.mark.parametrize("period,ok", [(202612, True), (202601, True), (None, True),
                                       (202613, False), (202600, False), (201612, False),
                                       (210001, False)])
def test_period_bounds_and_month(db, period, ok):
    rid = ObjectId()
    d = doc(rid, no=f"P{period}", matched_in=period)
    if ok:
        db[S.DOCUMENTS].insert_one(d)
    else:
        with pytest.raises(WriteError):
            db[S.DOCUMENTS].insert_one(d)

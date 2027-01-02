"""`recon_links` - every pair or set that sits in Matched/Mismatch.

1:1 system pair, 1:1 forced, 1:many, many:many, debit-note pair and cross-FY
pair. Gives the report "Link ID" (FR-1.18).
"""

from __future__ import annotations

from pymongo import ASCENDING as ASC, IndexModel

from .enums import Bucket, SubType, RowTag, PairKind, LinkOrigin, SetStatus
from .fields import (
    _enum, OID, OID_N, STR, STR_N, INT, DATE, DATE_N, GSTIN, PERIOD_N, OBJ, arr, AMOUNTS,
)

LINKS = "recon_links"

LINK_SIDE = {
    "bsonType": "object",
    "required": ["doc_ids", "distinct_ids"],
    "properties": {
        "group_id": OID_N,                        # whole group on this side, restored on delink (FR-3.10)
        "doc_ids": arr(OID, minItems=1),
        "distinct_ids": arr(STR, minItems=1),
        "net_amounts": AMOUNTS,
        "gstins": arr(GSTIN),
    },
}

LINK_SCHEMA = {
    "bsonType": "object",
    "required": ["recon_id", "org_id", "link_no", "gstr", "books", "cardinality",
                 "pair_kind", "origin", "status", "bucket", "sub_type",
                 "version", "created_at"],
    "properties": {
        "recon_id": OID, "org_id": STR,
        "link_no": STR,                           # human Link ID in reports, e.g. "L-000123"
        "gstr": LINK_SIDE,
        "books": LINK_SIDE,
        "cardinality": {"enum": ["one_to_one", "one_to_many", "many_to_many"]},
        "pair_kind": _enum(PairKind),
        "origin": _enum(LinkOrigin),
        "status": _enum(SetStatus),
        "bucket": _enum(Bucket),                  # matched | mismatch (mirrors members)
        "sub_type": _enum(SubType),
        "tags": arr(_enum(RowTag)),
        "diff": OBJ,                              # per-head differences (GSTR row in report)
        "matched_in": PERIOD_N,
        "run_id": OID_N,                          # creating run, for system pairs
        "suggestion_id": OID_N, "bulk_job_id": OID_N,
        "ims_send_summary": {"enum": ["all_sent", "partly_sent", "in_progress", "not_sent", None]},  # FR-3.20
        "dissolved_reason": {"enum": ["delinked", "period_released", "probable_split",
                                      "rerun_recomputed", "reverted", None]},
        "version": INT,
        "created_by": STR_N, "created_at": DATE,
        "dissolved_at": DATE_N, "dissolved_by": STR_N,
    },
}

LINK_INDEXES = [
    IndexModel([("recon_id", ASC), ("link_no", ASC)], unique=True, name="uniq_link_no"),
    IndexModel([("recon_id", ASC), ("gstr.distinct_ids", ASC)], unique=True, name="gstr_doc_one_active_link",
               partialFilterExpression={"status": "active"}),                 # AC-1.18
    IndexModel([("recon_id", ASC), ("books.distinct_ids", ASC)], unique=True, name="books_doc_one_active_link",
               partialFilterExpression={"status": "active"}),
    IndexModel([("recon_id", ASC), ("status", ASC), ("bucket", ASC), ("sub_type", ASC)],
               name="links_by_bucket"),
]

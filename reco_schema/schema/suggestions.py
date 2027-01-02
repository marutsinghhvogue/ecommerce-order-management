"""`recon_group_suggestions` - suggested groups (FR-3.23, FR-3.25).
"""

from __future__ import annotations

from pymongo import ASCENDING as ASC, IndexModel

from .enums import Side, SuggestionStatus
from .fields import _enum, OID, OID_N, STR, STR_N, DATE, DATE_N, arr, AMOUNTS

SUGGESTIONS = "recon_group_suggestions"

SUGGESTION_SCHEMA = {
    "bsonType": "object",
    "required": ["recon_id", "org_id", "run_id", "side", "member_distinct_ids",
                 "target_distinct_ids", "fingerprint", "status", "created_at"],
    "properties": {
        "recon_id": OID, "org_id": STR, "run_id": OID,
        "side": _enum(Side),                      # side being grouped
        "member_distinct_ids": arr(STR, minItems=2),
        "target_distinct_ids": arr(STR, minItems=1),  # the Missing doc on the other side
        "net_amounts": AMOUNTS,
        "target_amounts": AMOUNTS,
        "fingerprint": STR,                       # hash(distinct_ids + source versions): resurface only if docs change
        "status": _enum(SuggestionStatus),
        "actioned_by": STR_N, "actioned_at": DATE_N,
        "link_id": OID_N,
        "created_at": DATE,
    },
}

SUGGESTION_INDEXES = [
    IndexModel([("recon_id", ASC), ("member_distinct_ids", ASC)], unique=True,
               name="doc_in_one_open_suggestion",                          # FR-3.25, EX-3.13
               partialFilterExpression={"status": "open"}),
    IndexModel([("recon_id", ASC), ("fingerprint", ASC)], name="dismissed_fingerprint"),
    IndexModel([("recon_id", ASC), ("status", ASC)], name="by_status"),
]

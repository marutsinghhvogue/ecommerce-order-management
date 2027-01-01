"""`recon_groups` - an invoice plus its notes on ONE side (Task 3).
"""

from __future__ import annotations

from pymongo import ASCENDING as ASC, IndexModel

from .enums import Side, ItcStatus, LinkOrigin, SetStatus, GroupingTag
from .fields import (
    _enum, OID, OID_N, STR, STR_N, INT, BOOL, DATE, DATE_N, GSTIN, GSTIN_N, PERIOD, OBJ, arr,
    AMOUNTS,
)

GROUPS = "recon_groups"

GROUP_SCHEMA = {
    "bsonType": "object",
    "required": ["recon_id", "org_id", "side", "member_doc_ids", "member_distinct_ids",
                 "status", "origin", "net_amounts", "period", "grouping_tag",
                 "version", "created_by", "created_at"],
    "properties": {
        "recon_id": OID, "org_id": STR,
        "side": _enum(Side),
        "member_doc_ids": arr(OID, minItems=2),           # >=1 invoice + >=1 note (FR-3.1, app check)
        "member_distinct_ids": arr(STR, minItems=2),      # survive re-runs / new gens (FR-3.4)
        "grouping_tag": _enum(GroupingTag),
        "status": _enum(SetStatus),
        "origin": _enum(LinkOrigin),
        "suggestion_id": OID_N,
        "bulk_job_id": OID_N, "bulk_group_ref": STR_N,    # Group ID column (FR-3.24)
        "shared": {                                       # FR-3.2 invariants
            "bsonType": "object",
            "properties": {
                "supplier_gstin": GSTIN_N, "buyer_gstin": GSTIN,
                "place_of_supply": STR_N, "reverse_charge": BOOL,
                "itc_status": _enum(ItcStatus, nullable=True),
            },
        },
        "net_amounts": AMOUNTS,                           # inv + DN - CN (FR-3.3)
        "net_items": arr(OBJ),
        "period": PERIOD,                                 # latest member's period (FR-3.5)
        "link_id": OID_N,                                 # set while linked
        "dissolved_reason": {"enum": ["ungrouped", "period_released", "source_removed", None]},
        "version": INT,
        "created_by": STR, "created_at": DATE,
        "dissolved_at": DATE_N, "dissolved_by": STR_N,
    },
}

GROUP_INDEXES = [
    IndexModel([("recon_id", ASC), ("member_distinct_ids", ASC)], unique=True,
               name="doc_in_one_active_group",                           # FR-3.4
               partialFilterExpression={"status": "active"}),
    IndexModel([("recon_id", ASC), ("side", ASC), ("status", ASC)], name="groups_by_recon"),
]

"""`recon_history` - append-only audit trail (Task 4), document and reconciliation scope.
"""

from __future__ import annotations

from pymongo import ASCENDING as ASC, DESCENDING as DESC, IndexModel

from .enums import ReconType, PortalSendStatus, HistoryScope, HistoryAction, HistorySource
from .fields import (
    _enum, OID, OID_N, STR, STR_N, INT_N, BOOL, DATE, DATE_N, GSTIN_N, OBJ, arr, ACTOR,
    ROW_STATE,
)

HISTORY = "recon_history"

HISTORY_SCHEMA = {
    "bsonType": "object",
    "required": ["org_id", "recon_id", "recon_type", "scope", "action", "action_id",
                 "outcome", "actor", "source", "at"],
    "properties": {
        "org_id": STR, "recon_id": OID, "recon_type": _enum(ReconType),
        "scope": _enum(HistoryScope),
        "distinct_id": STR_N,                     # document scope; survives gens/release (FR-4.13)
        "doc_id": OID_N,
        "buyer_gstin": GSTIN_N,                   # GSTIN access check on read (AC-4.12)
        "action": _enum(HistoryAction),
        "action_id": STR,                         # shared by every doc of one action (FR-4.3)
        "outcome": {"enum": ["done", "failed"]},  # FR-4.10
        "failure_reason": STR_N,
        "actor": ACTOR,
        "source": _enum(HistorySource),
        "source_ref": STR_N,                      # bulk job id / synced-from recon name (AC-4.15)
        "before": ROW_STATE,
        "after": ROW_STATE,
        "related_distinct_ids": arr(STR),         # other docs in the link/group (FR-4.4)
        "link_id": OID_N, "group_id": OID_N,
        "remark": STR_N, "reason": STR_N,
        "reverts_history_id": OID_N,              # FR-4.7
        "revertible": BOOL,
        "run_seq": INT_N,                         # Revert valid only while recon.run_seq == this
        "run_id": OID_N,
        "portal": {                               # IMS (FR-4.1, EX-4.6)
            "bsonType": ["object", "null"],
            "properties": {"status": _enum(PortalSendStatus), "reference": STR_N,
                           "message": STR_N, "updated_at": DATE_N},
        },
        "changes": arr({                          # reconciliation scope: one per setting (FR-4.11)
            "bsonType": "object",
            "required": ["field"],
            "properties": {"field": STR, "before": {}, "after": {}},
        }),
        "counts": OBJ,                            # e.g. released docs / broken pairs (FR-5.8)
        "at": DATE,
    },
}

HISTORY_INDEXES = [
    IndexModel([("recon_id", ASC), ("distinct_id", ASC), ("at", DESC)], name="doc_timeline",
               partialFilterExpression={"scope": "document"}),             # FR-4.4 drawer
    IndexModel([("recon_id", ASC), ("scope", ASC), ("at", DESC)], name="recon_timeline"),  # FR-4.11
    IndexModel([("recon_id", ASC), ("actor.user_id", ASC), ("action", ASC), ("at", DESC)],
               name="filter_user_action"),                                 # FR-4.12
    IndexModel([("action_id", ASC)], name="by_action_id"),
    IndexModel([("link_id", ASC)], name="by_link", sparse=True),
]

"""`recon_user_prefs` - per-user settings that must live server-side.

Table settings (FR-7.11), last viewed recon (FR-10.2), intro banner (EX-10.8).
Filters stay in the browser per FR-7.9.
"""

from __future__ import annotations

from pymongo import ASCENDING as ASC, IndexModel

from .enums import ReconType
from .fields import _enum, OID_N, STR, INT, INT_N, DATE, PERIOD_N, arr

USER_PREFS = "recon_user_prefs"

USER_PREFS_SCHEMA = {
    "bsonType": "object",
    "required": ["org_id", "user_id", "recon_type", "updated_at"],
    "properties": {
        "org_id": STR, "user_id": STR,
        "recon_type": _enum(ReconType),
        "last_viewed_recon_id": OID_N,            # View Results opens here (FR-10.2)
        "last_viewed_run_id": OID_N,
        "intro_banner_dismissed_version": INT_N,  # EX-10.8
        "table_settings": {
            "bsonType": ["object", "null"],       # keyed by screen
            "additionalProperties": {
                "bsonType": "object",
                "properties": {"order": arr(STR), "hidden": arr(STR), "frozen": INT},
            },
        },
        "pending_filter_off_for_month": PERIOD_N, # FR-7.10 reset on new run month
        "updated_at": DATE,
    },
}

USER_PREFS_INDEXES = [
    IndexModel([("org_id", ASC), ("user_id", ASC), ("recon_type", ASC)], unique=True, name="uniq_user_type"),
]

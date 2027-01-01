"""`recon_summary_cache` (optional) - per recon/gen/scope Summary snapshot.

Keeps Summary and its download in exact agreement (FR-10.11). Recomputed on every
write that changes a bucket; can be dropped and computed live instead.
"""

from __future__ import annotations

from pymongo import ASCENDING as ASC, IndexModel

from .fields import OID, STR, INT, DATE, OBJ, arr

RUN_MONTH_STATS = "recon_summary_cache"

SUMMARY_CACHE_SCHEMA = {
    "bsonType": "object",
    "required": ["recon_id", "gen", "computed_at", "rows"],
    "properties": {
        "recon_id": OID, "gen": INT,
        "scope_key": STR,                         # hash of filters (gstins, period, pending flag)
        "rows": arr(OBJ),                         # [{bucket, sub_type, gstr:{docs,tax}, books:{docs,tax}, diff}]
        "computed_at": DATE,
    },
}

SUMMARY_CACHE_INDEXES = [
    IndexModel([("recon_id", ASC), ("gen", ASC), ("scope_key", ASC)], unique=True, name="uniq_scope"),
    IndexModel([("computed_at", ASC)], expireAfterSeconds=24 * 3600, name="ttl"),
]

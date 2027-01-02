"""`recon_reports` - generated reports and their live status (FR-1.17 - FR-1.26, Task 9).
"""

from __future__ import annotations

from pymongo import ASCENDING as ASC, DESCENDING as DESC, IndexModel

from .enums import ReportStatus
from .fields import _enum, OID, STR, STR_N, INT, INT_N, DATE, DATE_N, PERIOD_N, OBJ, arr

REPORTS = "recon_reports"

REPORT_SCHEMA = {
    "bsonType": "object",
    "required": ["recon_id", "org_id", "report_type", "run_id", "status", "params",
                 "attempts", "requested_by", "requested_at", "version"],
    "properties": {
        "recon_id": OID, "org_id": STR,
        "report_type": {"enum": ["bucket", "summary", "ledger", "current_month", "history", "legacy_consolidated"]},
        "run_id": OID,                            # which run it came from (FR-1.20)
        "gen": INT_N,
        "status": _enum(ReportStatus),
        "params": {
            "bsonType": "object",
            "properties": {
                "bucket": {"enum": ["all", "matched", "mismatch", "missing", None]},
                "invoice_types": arr(STR),        # Select all (FR-1.23)
                "filters": OBJ,                   # same shape as list filters
                "pending_for_month": PERIOD_N,    # current-month file (FR-6.8)
                "selected_distinct_ids": arr(STR),
            },
        },
        "attempts": arr({                         # retry on same job (FR-1.26)
            "bsonType": "object",
            "required": ["n", "status", "started_at"],
            "properties": {"n": INT, "status": _enum(ReportStatus), "started_at": DATE,
                           "finished_at": DATE_N, "error": STR_N},
        }),
        "row_count": INT_N,
        "snapshot_at": DATE_N,                    # EX-1.13
        "file": {"bsonType": ["object", "null"],
                 "properties": {"storage_key": STR, "name": STR, "size": INT}},
        "requested_by": STR, "requested_at": DATE,
        "finished_at": DATE_N,
        "version": INT,
    },
}

REPORT_INDEXES = [
    IndexModel([("recon_id", ASC), ("requested_at", DESC)], name="generated_reports"),
    IndexModel([("org_id", ASC), ("requested_by", ASC), ("status", ASC)], name="bell"),
    IndexModel([("recon_id", ASC), ("status", ASC)], name="block_delete_while_generating"),  # FR-11.14
]

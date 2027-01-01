"""`recon_bulk_jobs` - tracked bulk work.

FR-1.12, FR-1.27, FR-2.15, FR-3.24, FR-5.x, FR-11.14, FR-14.4/14.7.
"""

from __future__ import annotations

from pymongo import ASCENDING as ASC, DESCENDING as DESC, IndexModel

from .enums import BulkJobType, JobStatus
from .fields import _enum, OID, STR, STR_N, INT, INT_N, DATE, DATE_N, OBJ, arr

BULK_JOBS = "recon_bulk_jobs"

BULK_JOB_SCHEMA = {
    "bsonType": "object",
    "required": ["recon_id", "org_id", "job_type", "status", "requested_by", "requested_at"],
    "properties": {
        "recon_id": OID, "org_id": STR,
        "job_type": _enum(BulkJobType),
        "action": STR_N,                          # accept / reject / ... for ACTION jobs
        "action_id": STR_N,                       # = history.action_id
        "status": _enum(JobStatus),
        "selection": {                            # select-all-across-pages (FR-1.27)
            "bsonType": ["object", "null"],
            "properties": {
                "mode": {"enum": ["ids", "filter"]},
                "distinct_ids": arr(STR),
                "filters": OBJ, "gen": INT_N,
                "expected_count": INT_N,
            },
        },
        "input_file": {"bsonType": ["object", "null"], "properties": {"storage_key": STR, "name": STR}},
        "upload_to_portal": {"bsonType": ["bool", "null"]},  # Upload toggle (FR-14.6)
        "totals": {"bsonType": "object",
                   "properties": {"total": INT, "succeeded": INT, "failed": INT, "skipped": INT}},
        "failures": arr({                         # capped; full list in error_file
            "bsonType": "object",
            "properties": {"ref": STR, "reason": STR, "group_ref": STR_N},
        }),
        "error_file": {"bsonType": ["object", "null"], "properties": {"storage_key": STR}},
        "payload": OBJ,                           # e.g. periods removed + preview counts
        "requested_by": STR, "requested_at": DATE,
        "started_at": DATE_N, "finished_at": DATE_N,
        "attempt": INT_N,
    },
}

BULK_JOB_INDEXES = [
    IndexModel([("recon_id", ASC), ("requested_at", DESC)], name="jobs_by_recon"),
    IndexModel([("recon_id", ASC), ("status", ASC)], name="jobs_running"),
]

"""`recon_runs` - one reconciliation run.

Settings snapshot (FR-6.9), step-by-step progress (FR-11.12), per-GSTIN results
(FR-11.19), and at most one active run per reconciliation (FR-11.10).
"""

from __future__ import annotations

from pymongo import ASCENDING as ASC, DESCENDING as DESC, IndexModel

from .enums import RunState, RunTrigger
from .fields import _enum, OID, STR, STR_N, INT, INT_N, BOOL, DATE, DATE_N, GSTIN, PERIOD, OBJ, arr

RUNS = "recon_runs"

RUN_SCHEMA = {
    "bsonType": "object",
    "required": ["recon_id", "org_id", "state", "is_active", "trigger", "run_month", "gen",
                 "settings_snapshot", "periods_snapshot", "requested_at"],
    "properties": {
        "recon_id": OID, "org_id": STR,
        "state": _enum(RunState),
        "trigger": _enum(RunTrigger),
        "requested_by": STR_N,                    # "Already running, started by [user]"
        "idempotency_key": STR_N,                 # one click = one run (FR-11.10)
        "is_active": BOOL,                        # true while queued/running; cleared on finish
        "run_month": PERIOD,                      # stamps matched_in (FR-6.5)
        "run_seq": INT_N,                         # set on completion
        "gen": INT,                               # generation being built
        "settings_snapshot": OBJ,                 # copy of set-up (FR-6.9)
        "periods_snapshot": OBJ,
        "steps": arr({
            "bsonType": "object",
            "required": ["key", "state"],
            "properties": {
                "key": STR,                       # erp_import, gstr_refresh, sync, exact, dn_pass, ...
                "label": STR_N,                   # plain words (FR-11.12)
                "state": {"enum": ["pending", "running", "done", "failed", "skipped"]},
                "started_at": DATE_N, "finished_at": DATE_N,
                "timeout_s": INT_N, "error": STR_N,
            },
        }),
        "gstin_results": arr({                    # FR-11.19 retry only failed GSTINs
            "bsonType": "object",
            "properties": {"gstin": GSTIN, "state": STR, "error": STR_N},
        }),
        "warnings": arr(STR),                     # "one side had no data"
        "failure_reason": STR_N,
        "probable_match_off": BOOL,               # "Probable Match: Off" tag (FR-12.5)
        "counts": OBJ,                            # quick stats; Summary is computed
        "requested_at": DATE, "started_at": DATE_N, "finished_at": DATE_N,
        "cancelled_by": STR_N,
    },
}

RUN_INDEXES = [
    IndexModel([("recon_id", ASC), ("requested_at", DESC)], name="runs_by_recon"),  # run switcher FR-10.22
    IndexModel([("recon_id", ASC), ("state", ASC)], name="active_run"),
    IndexModel([("recon_id", ASC)], unique=True, name="one_active_run_per_recon",   # FR-11.10
               partialFilterExpression={"is_active": True}),
    IndexModel([("recon_id", ASC), ("idempotency_key", ASC)], unique=True, name="run_idempotency",
               partialFilterExpression={"idempotency_key": {"$type": "string"}}),
]

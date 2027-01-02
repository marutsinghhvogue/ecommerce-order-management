"""`reconciliations` - one reconciliation's set-up and run state.

Covers Tasks 2, 5, 6, 8, 10, 11 and 12: periods and released months, tolerances,
the debit-note card, the Probable Match switch, schedule, run status, run months
for "Pending for this month", IMS lookup status per GSTIN and soft delete.
"""

from __future__ import annotations

from pymongo import ASCENDING as ASC, DESCENDING as DESC, IndexModel

from .enums import ReconType, Side, ReconStatus, Frequency
from .fields import (
    _enum, OID_N, STR, STR_N, INT, INT_N, BOOL, DATE, DATE_N, MONEY, GSTIN, GSTIN_N, PERIOD,
    PERIOD_N, FY, OBJ, arr,
)

RECONCILIATIONS = "reconciliations"

DN_MATCH_SETTINGS = {   # FR-2.2, FR-2.3, FR-2.11, FR-2.12 (2B, IMS only)
    "bsonType": "object",
    "required": ["enabled"],
    "properties": {
        "enabled": BOOL,                          # default False
        "match_supplier_name": BOOL,              # default False
        "match_number": BOOL,                     # invoice no = note no
        "match_date": BOOL,                       # default True
        "match_tax_amount": BOOL,                 # default True
        "tax_buffer": MONEY,                      # >= 0, default 0 (checked in app)
        "match_taxable_value": BOOL,              # default True
        "taxable_buffer": MONEY,
        # supplier/buyer GSTIN and reverse charge (2B) are always on - not stored
        "changed_at": DATE_N,
    },
}

RECONCILIATION_SCHEMA = {
    "bsonType": "object",
    "required": ["org_id", "recon_type", "system_name", "gstins", "financial_year",
                 "periods", "settings", "status", "active_gen", "run_seq", "version",
                 "created_by", "created_at", "updated_at"],
    "properties": {
        "org_id": STR,
        "recon_type": _enum(ReconType),           # immutable after create (FR-11.7)
        "system_name": STR,                       # "Auto_date_id" - stays the ID
        "display_name": STR_N,                    # FR-10.21
        "gstins": arr(GSTIN, minItems=1),         # buyer (purchase) / seller (sales)
        "financial_year": FY,                     # changing it is blocked (EX-5.4)
        "periods": {                              # current coverage (FR-5.1)
            "bsonType": "object",
            "required": ["gstr", "books"],
            "properties": {"gstr": arr(PERIOD), "books": arr(PERIOD)},
        },
        "released_periods": arr({                 # audit trail of shrinks (FR-5.7/5.8)
            "bsonType": "object",
            "required": ["side", "periods", "released_at"],
            "properties": {
                "side": _enum(Side), "periods": arr(PERIOD), "gstin": GSTIN_N,
                "released_at": DATE, "released_by": STR_N, "job_id": OID_N,
            },
        }),
        "settings": {
            "bsonType": "object",
            "properties": {
                "tax_tolerance": MONEY,           # FR-11.1 (>= 0, FR-11.3)
                "taxable_tolerance": MONEY,
                "auto_accept_rules": arr(OBJ),    # kept as today's shape
                "probable_match_off": BOOL,       # FR-12.1 - default False
                "dn_matching": DN_MATCH_SETTINGS, # FR-2.2
                "segregate_gstins": BOOL,
                "date_wise_matching": BOOL,       # FR-11.16
                "action_sync": OBJ,               # source recon ids etc.
                "supplier_filing": OBJ,           # FR-3.14 2A filing rule
                "report_type": STR_N,
                "file_location": OBJ,             # import/export (FR-11.1)
                "auto_refresh": {
                    "bsonType": "object",
                    "properties": {
                        "enabled": BOOL,
                        # 14..28 or 0 = "last day of month" (FR-11.3); null = not set
                        "day": {"bsonType": ["int", "long", "null"],
                                "anyOf": [{"enum": [0]}, {"minimum": 14, "maximum": 28}]},
                    },
                },
                "note_type_swap": BOOL,           # EX-2.6
            },
        },
        "schedule": {                             # FR-11.9
            "bsonType": ["object", "null"],
            "properties": {
                "frequency": _enum(Frequency),
                "start_at": DATE,
                "weekday": INT_N, "month_day": INT_N,
                "next_run_at": DATE_N,
                "last_skip": {"bsonType": ["object", "null"],
                              "properties": {"at": DATE, "reason": STR}},
            },
        },
        # ---- run state (FR-10.5, FR-11.10, FR-11.12) ----
        "status": _enum(ReconStatus),
        "status_detail": STR_N,                   # step in plain words / failure reason
        "current_run_id": OID_N,                  # queued or running run - the run lock
        "last_run_id": OID_N,
        "last_completed_run_id": OID_N,           # what results show (FR-10.7)
        "last_run_at": DATE_N,
        "last_completed_at": DATE_N,
        "run_seq": INT,                           # increments per completed run; Revert window (FR-1.10)
        "active_gen": INT,                        # result generation users see (FR-11.13)
        # ---- current month filter (FR-6.2, FR-6.3) ----
        "run_months": arr(PERIOD),                # distinct months the recon has run in
        "latest_run_month": PERIOD_N,
        # ---- IMS vs PR (Task 8, FR-11.22) ----
        "ims": {
            "bsonType": ["object", "null"],
            "properties": {
                "lookup_2b": {                    # FR-8.1, FR-8.5, FR-8.14 - per GSTIN
                    "bsonType": "array",
                    "items": {
                        "bsonType": "object",
                        "required": ["gstin", "status"],
                        "properties": {
                            "gstin": GSTIN,
                            "status": {"enum": ["pending", "done", "no_2b_recon", "failed"]},
                            "first_run_month": PERIOD_N,
                            "ran_at": DATE_N,
                            "tagged_counts": OBJ,  # {matched, accepted, rejected}
                            "error": STR_N,
                        },
                    },
                },
                "fetch": {                        # IMS fetch during set-up (FR-11.22)
                    "bsonType": ["object", "null"],
                    "properties": {
                        "status": {"enum": ["idle", "in_progress", "success", "failed", "otp_required"]},
                        "periods": arr(PERIOD), "error": STR_N, "updated_at": DATE_N,
                    },
                },
            },
        },
        # ---- lifecycle ----
        "deleted_at": DATE_N,                     # soft delete (FR-11.20)
        "deleted_by": STR_N,
        "delete_reason": STR_N,
        "version": INT,                           # "Changed by [user] at [time]" (FR-11.8)
        "created_by": STR,
        "created_at": DATE,
        "updated_by": STR_N,
        "updated_at": DATE,
    },
}

RECONCILIATION_INDEXES = [
    IndexModel([("org_id", ASC), ("recon_type", ASC), ("deleted_at", ASC), ("last_run_at", DESC)],
               name="list_by_type_lastrun"),                         # FR-10.3, FR-10.21
    IndexModel([("org_id", ASC), ("recon_type", ASC), ("gstins", ASC), ("financial_year", ASC)],
               name="clash_check"),                                  # FR-11.4, FR-5.7
    IndexModel([("org_id", ASC), ("recon_type", ASC), ("status", ASC)], name="list_by_status"),
    IndexModel([("schedule.next_run_at", ASC)], name="scheduler",
               partialFilterExpression={"deleted_at": None, "schedule.next_run_at": {"$type": "date"}}),
    IndexModel([("org_id", ASC), ("system_name", ASC)], unique=True, name="uniq_system_name"),
    IndexModel([("display_name", "text"), ("system_name", "text")], name="name_search"),
]

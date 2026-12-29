"""
PyMongo schema for Reconciliation Revamp (Phase 1).

Source: Reconciliation_Revamp_PRD.md v0.4 (epic AUT-8133).

What is here
------------
* Enums for every closed value set in the PRD (buckets, match types, ITC action ...).
* One `$jsonSchema` validator per collection (validationLevel=moderate so legacy
  rows written before launch are not rejected while migration runs).
* Every index, named, with the FR it serves.
* `init_db(db)` - idempotent: creates missing collections, (re)applies validators
  via collMod, and creates indexes.

Conventions
-----------
* Money: Decimal128 (never float). Totals = IGST + CGST + SGST + cess (FR-10.11).
* Return period / run month: int YYYYMM (e.g. 202609) - sortable, range-friendly.
* Financial year: "YYYY-YY" string, e.g. "2026-27".
* Datetimes: UTC `datetime`; IST is a display concern (NFR "Time").
* Every mutable document carries `version` (int) for optimistic concurrency:
  writers filter on {_id, version} and $inc it (AC-1.10, AC-1.18, FR-11.8).
* Multi-document writes (action + history, group/link/delink) run inside a
  transaction, so the deployment must be a replica set (FR-3.13, FR-4.6).
"""

from __future__ import annotations

from enum import Enum
from typing import Any

from pymongo import ASCENDING as ASC
from pymongo import DESCENDING as DESC
from pymongo import IndexModel
from pymongo.database import Database
from pymongo.errors import CollectionInvalid


# --------------------------------------------------------------------------- #
# Enums
# --------------------------------------------------------------------------- #
class StrEnum(str, Enum):
    @classmethod
    def values(cls) -> list[str]:
        return [m.value for m in cls]


class ReconType(StrEnum):
    GSTR2B_PR = "gstr2b_pr"
    GSTR2A_PR = "gstr2a_pr"
    IMS_PR = "ims_pr"
    GSTR6A_PR = "gstr6a_pr"
    GSTR8A_PR = "gstr8a_pr"
    GSTR1_SALES = "gstr1_sales"
    EINV_SALES = "einv_sales"
    GSTR1_EWB = "gstr1_ewb"


PURCHASE_RECONS = {ReconType.GSTR2B_PR, ReconType.GSTR2A_PR, ReconType.IMS_PR,
                   ReconType.GSTR6A_PR, ReconType.GSTR8A_PR}
SALES_RECONS = set(ReconType) - PURCHASE_RECONS


class Side(StrEnum):
    """`gstr` = portal / e-invoice side (2B, 2A, IMS, 6A, 8A, GSTR-1 ...).
    `books` = purchase or sales register (or E-Way Bill for GSTR-1 vs EWB)."""
    GSTR = "gstr"
    BOOKS = "books"


class SourceName(StrEnum):
    GSTR2B = "GSTR-2B"
    GSTR2A = "GSTR-2A"
    IMS = "IMS"
    GSTR6A = "GSTR-6A"
    GSTR8A = "GSTR-8A"
    GSTR1 = "GSTR-1"
    EINVOICE = "E-Invoice"
    EWAY_BILL = "E-Way Bill"
    PURCHASE_REGISTER = "Purchase Register"
    SALES_REGISTER = "Sales Register"


class DocType(StrEnum):
    INVOICE = "INV"
    CREDIT_NOTE = "CRN"
    DEBIT_NOTE = "DBN"
    BILL_OF_ENTRY = "BOE"
    ISD = "ISD"
    OTHER = "OTH"


class Bucket(StrEnum):            # FR-1.1 ("All" is a view, not a stored value)
    MATCHED = "matched"
    MISMATCH = "mismatch"
    MISSING = "missing"
    EXCLUDED = "excluded"


class SubType(StrEnum):           # FR-1.1, FR-10.9 - one per bucket row in Summary
    # matched
    EXACT = "exact_match"
    RULE = "rule_match"
    ACCEPTED = "accepted"
    FORCED = "forced_match"
    # mismatch
    TAX = "tax_mismatch"
    INVOICE_NO = "invoice_no_mismatch"
    DATE = "date_mismatch"
    PROBABLE = "probable_match"
    # missing (named by the side the document is missing FROM)
    MISSING_IN_GSTR = "missing_in_gstr"     # e.g. "Missing in 2B" - a books row
    MISSING_IN_BOOKS = "missing_in_books"   # e.g. "Missing in PR"  - a gstr row
    # excluded
    EXCLUDED = "excluded"


BUCKET_SUBTYPES: dict[Bucket, set[SubType]] = {
    Bucket.MATCHED: {SubType.EXACT, SubType.RULE, SubType.ACCEPTED, SubType.FORCED},
    Bucket.MISMATCH: {SubType.TAX, SubType.INVOICE_NO, SubType.DATE, SubType.PROBABLE},
    Bucket.MISSING: {SubType.MISSING_IN_GSTR, SubType.MISSING_IN_BOOKS},
    Bucket.EXCLUDED: {SubType.EXCLUDED},
}


class ExcludedReason(StrEnum):    # FR-1.6, FR-6.7, FR-8.8, "Non Reconcile"
    USER_REJECTED = "user_rejected"
    AMENDMENT_SUPERSEDED = "amendment_superseded"
    NON_RECONCILE = "non_reconcile"
    SETTLED_IN_2B = "settled_in_2b"
    REMOVED_AT_SOURCE = "removed_at_source"


class ItcAction(StrEnum):         # FR-1.3
    ACCEPT = "accept"
    REJECT = "reject"
    PENDING = "pending"
    NO_ACTION = "no_action"       # IMS vs PR only


class ItcStatus(StrEnum):         # FR-1.3 - derived, never typed
    ELIGIBLE = "eligible"
    INELIGIBLE = "ineligible"
    PARTIAL = "partial_eligible"


class RowTag(StrEnum):
    DEBIT_NOTE = "debit_note"                       # FR-2.7
    DIFFERENT_FY = "different_financial_year"      # FR-13.1
    SUPPLIER_GSTIN_MISMATCH = "supplier_gstin_mismatch"  # FR-3.15
    BUYER_GSTIN_MISMATCH = "buyer_gstin_mismatch"
    CHANGED_AFTER_ACTION = "changed_after_action"  # EX-1.6
    OVER_180_DAYS = "over_180_days"                # AC-1.14
    NOT_UPLOADED = "not_uploaded"                  # AC-14.12


class PairKind(StrEnum):          # analytics pair_kind, FR-2.7, FR-13.1
    STANDARD = "standard"
    DEBIT_NOTE = "debit_note"
    DIFFERENT_FY = "different_fy"


class LinkOrigin(StrEnum):
    RUN = "run"                   # system match (exact / rule / mismatch / probable)
    MANUAL = "manual"             # Find Match / Link
    BULK_FILE = "bulk_file"       # FR-2.15 bulk, FR-3.24
    SUGGESTION = "suggestion"     # FR-3.23
    ACTION_SYNC = "action_sync"
    LEGACY = "legacy"             # migrated at launch


class SetStatus(StrEnum):
    ACTIVE = "active"
    DISSOLVED = "dissolved"       # delinked / ungrouped / broken by period release


class GroupingTag(StrEnum):       # FR-3.1
    GSTN = "Grouped in GSTN data"
    PR = "Grouped in PR data"


class ReconStatus(StrEnum):       # FR-10.5, FR-11.12
    NOT_RUN = "not_run_yet"
    SCHEDULED = "scheduled"
    QUEUED = "queued"
    RUNNING = "running"
    COMPLETED = "completed"
    COMPLETED_WARNING = "completed_with_warning"
    FAILED = "failed"


class RunState(StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    COMPLETED = "completed"
    COMPLETED_WARNING = "completed_with_warning"
    FAILED = "failed"
    CANCELLED = "cancelled"


class RunTrigger(StrEnum):
    MANUAL = "run_now"
    SCHEDULE = "schedule"
    RETRY = "retry"
    PERIOD_RELEASE = "period_release"   # FR-5.5
    API = "api"


class Frequency(StrEnum):
    ONCE = "once"
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"


class Ims2bTag(StrEnum):          # FR-8.2
    MATCHED = "Matched in 2B"
    ACCEPTED = "Accepted in 2B"
    REJECTED = "Rejected in 2B"


class PortalSendStatus(StrEnum):  # FR-1.13, FR-3.19/3.20, EX-4.6
    NOT_SENT = "not_sent"
    NOT_UPLOADED = "not_uploaded"   # Upload toggle off (AC-14.12)
    SENT = "sent_awaiting_portal"
    CONFIRMED = "confirmed"
    REFUSED = "refused"


class HistoryScope(StrEnum):
    DOCUMENT = "document"         # FR-4.1
    RECONCILIATION = "reconciliation"  # FR-4.11


class HistoryAction(StrEnum):
    # document scope (FR-4.1)
    ACCEPT = "accept"
    REJECT = "reject"
    MARK_PENDING = "mark_pending"
    LINK = "link"
    DELINK = "delink"
    GROUP = "group"
    UNGROUP = "ungroup"
    REVERT = "revert"
    REMARK_EDIT = "remark_edit"
    GSTR3B_PERIOD_OVERRIDE = "gstr3b_period_override"
    IMS_PORTAL_ACTION = "ims_portal_action"
    IMS_CN_REDUCTION = "ims_cn_reduction"
    TAG_SETTLED_IN_2B = "tag_settled_in_2b"     # FR-8.12
    UNFLAG = "unflag"
    SUGGESTION_ACCEPTED = "suggestion_accepted"
    BEFORE_RELEASE = "before_this_release"      # FR-4.14
    # system (FR-4.16, Could)
    SYSTEM_MATCHED = "system_matched"
    SYSTEM_MOVED = "system_moved"
    SYSTEM_EXCLUDED = "system_excluded"
    RELEASED = "released"                       # FR-5.8
    # reconciliation scope (FR-4.11)
    SETUP_CREATED = "setup_created"
    SETUP_CHANGED = "setup_changed"
    PERIODS_REMOVED = "periods_removed"
    RUN_REQUESTED = "run_requested"
    RUN_FINISHED = "run_finished"
    RUN_FAILED = "run_failed"
    RUN_CANCELLED = "run_cancelled"
    DELETED = "deleted"
    RESTORED = "restored"
    REPORT = "report"
    ACTION_SYNC = "action_sync"
    BULK_JOB = "bulk_job"


REVERTIBLE_ACTIONS = {HistoryAction.ACCEPT, HistoryAction.REJECT,
                      HistoryAction.MARK_PENDING, HistoryAction.LINK}  # FR-1.10, D2


class HistorySource(StrEnum):     # FR-4.2
    SCREEN = "screen"
    BULK_FILE = "bulk_file"
    ACTION_SYNC = "action_sync"
    API = "api"
    SYSTEM = "system"
    MIGRATION = "migration"


class ReportStatus(StrEnum):      # FR-9.1
    QUEUED = "queued"
    GENERATING = "generating"
    READY = "ready"
    FAILED = "failed"
    NO_DATA = "no_data"


class BulkJobType(StrEnum):
    ACTION = "action"                     # Accept/Reject/... on a selection (FR-1.12, FR-1.27)
    FORCE_MATCH_FILE = "force_match_file" # FR-2.15, FR-3.24
    IMS_UPLOAD = "ims_upload"             # FR-14.7
    IMS_BULK_CSV = "ims_bulk_csv"         # FR-14.4
    SUPPLIER_EMAIL = "supplier_email"     # FR-10.15
    DELETE_RECON = "delete_recon"         # FR-11.14 tracked delete job
    PERIOD_RELEASE = "period_release"     # FR-5.2


class JobStatus(StrEnum):
    QUEUED = "queued"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    PARTIAL = "partially_completed"
    FAILED = "failed"
    TIMED_OUT = "timed_out"


class SuggestionStatus(StrEnum):  # FR-3.23, FR-3.25
    OPEN = "open"
    ACCEPTED = "accepted"
    DISMISSED = "dismissed"
    STALE = "stale"


# --------------------------------------------------------------------------- #
# Collection names
# --------------------------------------------------------------------------- #
RECONCILIATIONS = "reconciliations"
RUNS = "recon_runs"
DOCUMENTS = "recon_documents"
LINKS = "recon_links"
GROUPS = "recon_groups"
HISTORY = "recon_history"
SUGGESTIONS = "recon_group_suggestions"
REPORTS = "recon_reports"
BULK_JOBS = "recon_bulk_jobs"
USER_PREFS = "recon_user_prefs"
RUN_MONTH_STATS = "recon_summary_cache"


# --------------------------------------------------------------------------- #
# Schema building blocks
# --------------------------------------------------------------------------- #
def _enum(e: type[StrEnum], nullable: bool = False) -> dict:
    vals: list[Any] = e.values()
    if nullable:
        return {"enum": vals + [None]}
    return {"bsonType": "string", "enum": vals}


OID = {"bsonType": "objectId"}
OID_N = {"bsonType": ["objectId", "null"]}
STR = {"bsonType": "string"}
STR_N = {"bsonType": ["string", "null"]}
INT = {"bsonType": ["int", "long"]}
INT_N = {"bsonType": ["int", "long", "null"]}
BOOL = {"bsonType": "bool"}
DATE = {"bsonType": "date"}
DATE_N = {"bsonType": ["date", "null"]}
MONEY = {"bsonType": "decimal"}
MONEY_N = {"bsonType": ["decimal", "null"]}
GSTIN = {"bsonType": "string", "pattern": r"^[0-9A-Z]{15}$"}
GSTIN_N = {"bsonType": ["string", "null"]}   # PR rows can have no GSTIN (FR-3.16)
PERIOD = {"bsonType": ["int", "long"], "minimum": 201701, "maximum": 209912}  # YYYYMM
PERIOD_N = {"bsonType": ["int", "long", "null"]}
FY = {"bsonType": "string", "pattern": r"^\d{4}-\d{2}$"}
FY_N = {"bsonType": ["string", "null"]}
OBJ = {"bsonType": "object"}


def arr(items: dict, **kw) -> dict:
    return {"bsonType": "array", "items": items, **kw}


AMOUNTS = {
    "bsonType": "object",
    "required": ["taxable", "igst", "cgst", "sgst", "cess", "total_tax"],
    "properties": {
        "taxable": MONEY, "igst": MONEY, "cgst": MONEY, "sgst": MONEY,
        "cess": MONEY, "total_tax": MONEY, "invoice_value": MONEY_N,
    },
}

ACTOR = {
    "bsonType": "object",
    "required": ["kind"],
    "properties": {
        "kind": {"enum": ["user", "system", "api_client"]},
        "user_id": STR_N,          # ID only - never email/name (NFR Privacy)
        "api_client_id": STR_N,
    },
}

ROW_STATE = {   # the state snapshot used for history before/after + revert (FR-4.2, FR-4.7)
    "bsonType": "object",
    "properties": {
        "bucket": _enum(Bucket, nullable=True),
        "sub_type": _enum(SubType, nullable=True),
        "match_type": _enum(SubType, nullable=True),
        "itc_action": _enum(ItcAction, nullable=True),
        "itc_status": _enum(ItcStatus, nullable=True),
        "excluded_reason": _enum(ExcludedReason, nullable=True),
        "mismatch_reasons": arr(STR),
        "matched_in": PERIOD_N,
        "link_id": OID_N,
        "group_id": OID_N,
        "tags": arr(STR),
    },
}


# --------------------------------------------------------------------------- #
# 1. reconciliations  - set-up / configuration (Tasks 2, 5, 6, 8, 10, 11, 12)
# --------------------------------------------------------------------------- #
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
                 "periods", "settings", "status", "active_gen", "version",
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
                        # 14..28 or 0 = "last day of month" (FR-11.3)
                        "day": {"bsonType": ["int", "null"], "minimum": 0, "maximum": 28},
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


# --------------------------------------------------------------------------- #
# 2. recon_runs  (FR-6.9 settings snapshot, FR-11.12 steps, FR-11.19 per-GSTIN)
# --------------------------------------------------------------------------- #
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


# --------------------------------------------------------------------------- #
# 3. recon_documents - one row per source document per side per generation.
#    This is the row users see in Documents, counted in Summary/Ledger.
# --------------------------------------------------------------------------- #
IMS_DOC_STATE = {   # IMS vs PR extras on gstr-side (IMS) or books-side rows
    "bsonType": ["object", "null"],
    "properties": {
        "ims_record_id": OID_N,                   # FK into IMS module - single source of truth (FR-14.5)
        "document_status": STR_N,                 # e.g. "Removed" (FR-8.3)
        "portal_action": _enum(ItcAction, nullable=True),
        "send_status": _enum(PortalSendStatus, nullable=True),
        "send_error": STR_N,                      # portal's reason (FR-3.20)
        "portal_ref": STR_N,
        "pending_blocked": BOOL,                  # FR-1.13
        "is_import_of_goods": BOOL,               # Reject hidden
        "gstr3b_filed": BOOL,                     # actions lock
        "cn_reduction_allowed": BOOL,             # FR-14.1 (values live in IMS module)
        # Task 8 - books rows only
        "settled_in_2b": {
            "bsonType": ["object", "null"],
            "properties": {
                "tag": _enum(Ims2bTag),
                "ref": {"bsonType": "object", "properties": {
                    "recon_id": OID, "doc_no": STR, "return_period": PERIOD, "recon_name": STR_N}},
                "tagged_at": DATE,
                "unflagged_at": DATE_N,
                "unflagged_by": STR_N,
            },
        },
        "never_retag": BOOL,                      # set by Unflag (FR-8.9)
    },
}

DOCUMENT_SCHEMA = {
    "bsonType": "object",
    "required": ["recon_id", "org_id", "recon_type", "gen", "side", "source", "distinct_id",
                 "key", "return_period", "amounts", "bucket", "sub_type",
                 "version", "created_at", "updated_at"],
    "properties": {
        "recon_id": OID, "org_id": STR,
        "recon_type": _enum(ReconType),
        "gen": INT,                               # result generation (FR-11.13)
        "side": _enum(Side),
        "source": _enum(SourceName),              # report "Source" column (FR-1.18)
        "source_row_id": STR_N,                   # id in the raw GSTR/PR store
        "distinct_id": STR,                       # FR-7.18 - stable across gens & runs
        # ---- natural key; unique per recon/gen/side (no duplicates, FR-5.6) ----
        "key": {
            "bsonType": "object",
            "required": ["fy", "buyer_gstin", "doc_type", "doc_no_norm"],
            "properties": {
                "fy": FY,                         # FY of the return period
                "buyer_gstin": GSTIN,
                "supplier_gstin": GSTIN_N,
                "doc_type": _enum(DocType),
                "doc_no_norm": STR,               # upper, no leading zeros (FR-2.12)
                "port_code": STR_N,               # BOE (EX-8.6)
            },
        },
        "doc_no": STR,                            # as filed - "Invoice / Note / BOE No." (AC-1.31)
        "doc_date": DATE_N,
        "doc_date_fy": FY_N,                      # shown for cross-year pairs (FR-13.4)
        "invoice_type": STR_N,                    # B2B, B2BA, CDNR, IMPG ... (FR-7.12)
        "is_amendment": BOOL,
        "amends_distinct_id": STR_N,
        "return_period": PERIOD,                  # drives release (FR-5.2)
        "supplier_name": STR_N,
        "supplier_name_norm": STR_N,              # for search / DN name match
        "place_of_supply": STR_N,
        "reverse_charge": BOOL,
        "amounts": AMOUNTS,                       # credit notes stored positive; sign applied in aggregates (EX-10.6)
        "items": arr({
            "bsonType": "object",
            "properties": {"rate": MONEY_N, "amounts": AMOUNTS, "itc_eligible": {"bsonType": ["bool", "null"]}},
        }),
        "gstr2b_itc_available": {"bsonType": ["bool", "null"]},
        "supplier_filing_status": STR_N,
        # ---- result state (FR-1.1 - FR-1.3) ----
        "bucket": _enum(Bucket),
        "sub_type": _enum(SubType),
        "match_type": _enum(SubType, nullable=True),     # matched rows: exact/rule/accepted/forced
        "mismatch_reasons": arr(STR),                    # every reason listed (Q2)
        "excluded_reason": _enum(ExcludedReason, nullable=True),
        "itc_action": _enum(ItcAction, nullable=True),   # null on sales recons (FR-1.29)
        "itc_status": _enum(ItcStatus, nullable=True),   # derived (getItcElg)
        "tags": arr(_enum(RowTag)),
        "system_remark": STR_N,                          # FR-2.8 - never touches user remark
        "user_remark": STR_N,
        "link_id": OID_N,                                # -> recon_links (pair/forced/accepted set)
        "group_id": OID_N,                               # -> recon_groups
        "partner_distinct_ids": arr(STR),                # denormalised for report Link ID / search
        "matched_in": PERIOD_N,                          # FR-6.5 (both halves)
        "matched_by_run_id": OID_N,
        # ---- columns read from history, denormalised for filter/sort (FR-4.15, FR-1.22) ----
        "accepted_from": STR_N,                          # "mismatch.tax_mismatch" | "not_recorded"
        "rejected_from": STR_N,
        "delinked_from": STR_N,
        "action_date": DATE_N,
        "last_action": {                                 # quick Revert eligibility (FR-1.10)
            "bsonType": ["object", "null"],
            "properties": {"history_id": OID, "action": STR, "run_seq": INT, "revertible": BOOL},
        },
        "gstr3b_period_override": PERIOD_N,
        "ims": IMS_DOC_STATE,
        "legacy_status": STR_N,                          # old status code, written until GA (rollback)
        "search_text": STR_N,                            # concatenated tokens for universal search (FR-7.17)
        "version": INT,
        "created_at": DATE, "updated_at": DATE,
    },
}

_RG = [("recon_id", ASC), ("gen", ASC)]
DOCUMENT_INDEXES = [
    IndexModel(_RG + [("side", ASC), ("key.fy", ASC), ("key.buyer_gstin", ASC),
                      ("key.supplier_gstin", ASC), ("key.doc_type", ASC),
                      ("key.doc_no_norm", ASC), ("key.port_code", ASC)],
               unique=True, name="uniq_natural_key"),                    # FR-5.6 no duplicates
    IndexModel(_RG + [("distinct_id", ASC)], unique=True, name="uniq_distinct_id"),  # FR-7.18
    IndexModel(_RG + [("bucket", ASC), ("sub_type", ASC), ("invoice_type", ASC), ("doc_date", DESC)],
               name="bucket_list"),                                      # FR-1.16 server paging
    IndexModel(_RG + [("bucket", ASC), ("matched_in", ASC), ("itc_action", ASC)],
               name="pending_this_month"),                               # FR-6.4
    IndexModel(_RG + [("key.buyer_gstin", ASC), ("key.supplier_gstin", ASC), ("bucket", ASC)],
               name="ledger_by_supplier"),                               # FR-10.14
    IndexModel(_RG + [("key.supplier_gstin", ASC), ("bucket", ASC), ("side", ASC)],
               name="find_match"),                                       # FR-1.9, FR-3.6
    IndexModel([("recon_id", ASC), ("side", ASC), ("return_period", ASC)],
               name="period_release"),                                   # FR-5.2
    IndexModel(_RG + [("accepted_from", ASC)], name="accepted_from",
               partialFilterExpression={"accepted_from": {"$type": "string"}}),  # FR-1.22
    IndexModel([("link_id", ASC)], name="by_link",
               partialFilterExpression={"link_id": {"$type": "objectId"}}),
    IndexModel([("group_id", ASC)], name="by_group",
               partialFilterExpression={"group_id": {"$type": "objectId"}}),
    IndexModel([("org_id", ASC), ("recon_type", ASC), ("key.fy", ASC), ("key.buyer_gstin", ASC),
                ("key.supplier_gstin", ASC), ("key.doc_no_norm", ASC), ("key.doc_type", ASC)],
               name="cross_recon_lookup"),                               # IMS->2B lookup (FR-8.1)
    IndexModel(_RG + [("ims.settled_in_2b.tag", ASC)], name="ims_tagged", sparse=True),
    IndexModel([("search_text", "text")], name="universal_search"),      # FR-7.17
]


# --------------------------------------------------------------------------- #
# 4. recon_groups - invoice + notes on ONE side (Task 3)
# --------------------------------------------------------------------------- #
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


# --------------------------------------------------------------------------- #
# 5. recon_links - every pair or set that sits in Matched/Mismatch.
#    1:1 system pair, 1:1 forced, 1:many, many:many, debit-note pair, cross-FY pair.
#    Gives the report "Link ID" (FR-1.18).
# --------------------------------------------------------------------------- #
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


# --------------------------------------------------------------------------- #
# 6. recon_history - append-only (Task 4). Document and reconciliation scope.
# --------------------------------------------------------------------------- #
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


# --------------------------------------------------------------------------- #
# 7. recon_group_suggestions (FR-3.23, FR-3.25)
# --------------------------------------------------------------------------- #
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


# --------------------------------------------------------------------------- #
# 8. recon_reports (FR-1.17 - FR-1.26, Task 9)
# --------------------------------------------------------------------------- #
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


# --------------------------------------------------------------------------- #
# 9. recon_bulk_jobs (FR-1.12, FR-1.27, FR-2.15, FR-3.24, FR-5.x, FR-11.14, FR-14.4/14.7)
# --------------------------------------------------------------------------- #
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


# --------------------------------------------------------------------------- #
# 10. recon_user_prefs (FR-7.11 table settings, FR-10.2 last viewed, FR-10.24 banner)
#     Filters stay in the browser per FR-7.9; this holds what must be server-side.
# --------------------------------------------------------------------------- #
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


# --------------------------------------------------------------------------- #
# 11. recon_summary_cache (optional) - per recon/gen/month Summary snapshot so
#     Summary and its download agree exactly (FR-10.11). Recomputed on every
#     write that changes a bucket; can be dropped and computed live instead.
# --------------------------------------------------------------------------- #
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


# --------------------------------------------------------------------------- #
# Registry + init
# --------------------------------------------------------------------------- #
COLLECTIONS: dict[str, tuple[dict, list[IndexModel]]] = {
    RECONCILIATIONS: (RECONCILIATION_SCHEMA, RECONCILIATION_INDEXES),
    RUNS: (RUN_SCHEMA, RUN_INDEXES),
    DOCUMENTS: (DOCUMENT_SCHEMA, DOCUMENT_INDEXES),
    GROUPS: (GROUP_SCHEMA, GROUP_INDEXES),
    LINKS: (LINK_SCHEMA, LINK_INDEXES),
    HISTORY: (HISTORY_SCHEMA, HISTORY_INDEXES),
    SUGGESTIONS: (SUGGESTION_SCHEMA, SUGGESTION_INDEXES),
    REPORTS: (REPORT_SCHEMA, REPORT_INDEXES),
    BULK_JOBS: (BULK_JOB_SCHEMA, BULK_JOB_INDEXES),
    USER_PREFS: (USER_PREFS_SCHEMA, USER_PREFS_INDEXES),
    RUN_MONTH_STATS: (SUMMARY_CACHE_SCHEMA, SUMMARY_CACHE_INDEXES),
}


def init_db(db: Database, validation_action: str = "error") -> None:
    """Create collections with validators and indexes. Safe to run repeatedly.

    validation_level is "moderate": existing non-conforming documents (pre-launch
    rows) can still be updated until the migration has rewritten them.
    """
    existing = set(db.list_collection_names())
    for name, (schema, indexes) in COLLECTIONS.items():
        opts = {"validator": {"$jsonSchema": schema},
                "validationLevel": "moderate",
                "validationAction": validation_action}
        if name not in existing:
            try:
                db.create_collection(name, **opts)
            except CollectionInvalid:
                db.command("collMod", name, **opts)
        else:
            db.command("collMod", name, **opts)
        if indexes:
            db[name].create_indexes(indexes)


if __name__ == "__main__":  # pragma: no cover
    import os
    import sys

    from pymongo import MongoClient

    uri = os.environ.get("MONGO_URI")
    dbname = os.environ.get("MONGO_DB", "reco")
    if not uri:
        sys.exit("Set MONGO_URI (and optionally MONGO_DB). Run against a non-production database first.")
    init_db(MongoClient(uri)[dbname])
    print(f"Initialised {len(COLLECTIONS)} collections in {dbname}")

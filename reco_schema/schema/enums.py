"""Enums for every closed value set in the PRD (buckets, match types, ITC action ...)."""

from __future__ import annotations

from enum import Enum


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

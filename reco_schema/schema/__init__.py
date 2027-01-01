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

Layout
------
One module per collection, each holding its collection name, `*_SCHEMA` validator
and `*_INDEXES`:

  reconciliations, runs, documents, groups, links, history, suggestions,
  reports, bulk_jobs, user_prefs, summary_cache

plus `enums` (value sets), `fields` (shared building blocks) and `registry`
(`COLLECTIONS` and `init_db`). Everything is re-exported here, so
`import schema as S; S.DOCUMENT_SCHEMA` keeps working.
"""

from __future__ import annotations

from .enums import (
    StrEnum, ReconType, PURCHASE_RECONS, SALES_RECONS, Side, SourceName, DocType, Bucket,
    SubType, BUCKET_SUBTYPES, ExcludedReason, ItcAction, ItcStatus, RowTag, PairKind,
    LinkOrigin, SetStatus, GroupingTag, ReconStatus, RunState, RunTrigger, Frequency, Ims2bTag,
    PortalSendStatus, HistoryScope, HistoryAction, REVERTIBLE_ACTIONS, HistorySource,
    ReportStatus, BulkJobType, JobStatus, SuggestionStatus,
)
from .fields import (
    OID, OID_N, STR, STR_N, INT, INT_N, BOOL, DATE, DATE_N, MONEY, MONEY_N, GSTIN, GSTIN_N,
    PERIOD, PERIOD_N, FY, FY_N, OBJ, arr, AMOUNTS, ACTOR, ROW_STATE,
)
from .reconciliations import (
    RECONCILIATIONS, DN_MATCH_SETTINGS, RECONCILIATION_SCHEMA, RECONCILIATION_INDEXES,
)
from .runs import RUNS, RUN_SCHEMA, RUN_INDEXES
from .documents import DOCUMENTS, IMS_DOC_STATE, DOCUMENT_SCHEMA, DOCUMENT_INDEXES
from .groups import GROUPS, GROUP_SCHEMA, GROUP_INDEXES
from .links import LINKS, LINK_SIDE, LINK_SCHEMA, LINK_INDEXES
from .history import HISTORY, HISTORY_SCHEMA, HISTORY_INDEXES
from .suggestions import SUGGESTIONS, SUGGESTION_SCHEMA, SUGGESTION_INDEXES
from .reports import REPORTS, REPORT_SCHEMA, REPORT_INDEXES
from .bulk_jobs import BULK_JOBS, BULK_JOB_SCHEMA, BULK_JOB_INDEXES
from .user_prefs import USER_PREFS, USER_PREFS_SCHEMA, USER_PREFS_INDEXES
from .summary_cache import RUN_MONTH_STATS, SUMMARY_CACHE_SCHEMA, SUMMARY_CACHE_INDEXES
from .registry import COLLECTIONS, init_db

__all__ = [
    "StrEnum",
    "ReconType",
    "PURCHASE_RECONS",
    "SALES_RECONS",
    "Side",
    "SourceName",
    "DocType",
    "Bucket",
    "SubType",
    "BUCKET_SUBTYPES",
    "ExcludedReason",
    "ItcAction",
    "ItcStatus",
    "RowTag",
    "PairKind",
    "LinkOrigin",
    "SetStatus",
    "GroupingTag",
    "ReconStatus",
    "RunState",
    "RunTrigger",
    "Frequency",
    "Ims2bTag",
    "PortalSendStatus",
    "HistoryScope",
    "HistoryAction",
    "REVERTIBLE_ACTIONS",
    "HistorySource",
    "ReportStatus",
    "BulkJobType",
    "JobStatus",
    "SuggestionStatus",
    "OID",
    "OID_N",
    "STR",
    "STR_N",
    "INT",
    "INT_N",
    "BOOL",
    "DATE",
    "DATE_N",
    "MONEY",
    "MONEY_N",
    "GSTIN",
    "GSTIN_N",
    "PERIOD",
    "PERIOD_N",
    "FY",
    "FY_N",
    "OBJ",
    "arr",
    "AMOUNTS",
    "ACTOR",
    "ROW_STATE",
    "RECONCILIATIONS",
    "DN_MATCH_SETTINGS",
    "RECONCILIATION_SCHEMA",
    "RECONCILIATION_INDEXES",
    "RUNS",
    "RUN_SCHEMA",
    "RUN_INDEXES",
    "DOCUMENTS",
    "IMS_DOC_STATE",
    "DOCUMENT_SCHEMA",
    "DOCUMENT_INDEXES",
    "GROUPS",
    "GROUP_SCHEMA",
    "GROUP_INDEXES",
    "LINKS",
    "LINK_SIDE",
    "LINK_SCHEMA",
    "LINK_INDEXES",
    "HISTORY",
    "HISTORY_SCHEMA",
    "HISTORY_INDEXES",
    "SUGGESTIONS",
    "SUGGESTION_SCHEMA",
    "SUGGESTION_INDEXES",
    "REPORTS",
    "REPORT_SCHEMA",
    "REPORT_INDEXES",
    "BULK_JOBS",
    "BULK_JOB_SCHEMA",
    "BULK_JOB_INDEXES",
    "USER_PREFS",
    "USER_PREFS_SCHEMA",
    "USER_PREFS_INDEXES",
    "RUN_MONTH_STATS",
    "SUMMARY_CACHE_SCHEMA",
    "SUMMARY_CACHE_INDEXES",
    "COLLECTIONS",
    "init_db",
]

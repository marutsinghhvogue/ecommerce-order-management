"""Every collection with its validator and indexes, and `init_db` to apply them."""

from __future__ import annotations

from pymongo import IndexModel
from pymongo.database import Database
from pymongo.errors import CollectionInvalid

from .reconciliations import RECONCILIATIONS, RECONCILIATION_SCHEMA, RECONCILIATION_INDEXES
from .runs import RUNS, RUN_SCHEMA, RUN_INDEXES
from .documents import DOCUMENTS, DOCUMENT_SCHEMA, DOCUMENT_INDEXES
from .groups import GROUPS, GROUP_SCHEMA, GROUP_INDEXES
from .links import LINKS, LINK_SCHEMA, LINK_INDEXES
from .history import HISTORY, HISTORY_SCHEMA, HISTORY_INDEXES
from .suggestions import SUGGESTIONS, SUGGESTION_SCHEMA, SUGGESTION_INDEXES
from .reports import REPORTS, REPORT_SCHEMA, REPORT_INDEXES
from .bulk_jobs import BULK_JOBS, BULK_JOB_SCHEMA, BULK_JOB_INDEXES
from .user_prefs import USER_PREFS, USER_PREFS_SCHEMA, USER_PREFS_INDEXES
from .summary_cache import RUN_MONTH_STATS, SUMMARY_CACHE_SCHEMA, SUMMARY_CACHE_INDEXES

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

"""`recon_documents` - one source document on one side, per result generation.

This is the row users see in Documents and that Summary/Ledger count.
"""

from __future__ import annotations

from pymongo import ASCENDING as ASC, DESCENDING as DESC, IndexModel

from .enums import (
    ReconType, Side, SourceName, DocType, Bucket, SubType, ExcludedReason, ItcAction, ItcStatus,
    RowTag, Ims2bTag, PortalSendStatus,
)
from .fields import (
    _enum, OID, OID_N, STR, STR_N, INT, BOOL, DATE, DATE_N, MONEY_N, GSTIN, GSTIN_N, PERIOD,
    PERIOD_N, FY, FY_N, arr, AMOUNTS,
)

DOCUMENTS = "recon_documents"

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

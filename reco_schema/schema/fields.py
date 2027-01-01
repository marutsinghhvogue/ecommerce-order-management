"""Shared `$jsonSchema` building blocks used by more than one collection.

Money is Decimal128, periods are int YYYYMM, financial years are "YYYY-YY".
"""

from __future__ import annotations

from typing import Any

from .enums import StrEnum, Bucket, SubType, ExcludedReason, ItcAction, ItcStatus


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

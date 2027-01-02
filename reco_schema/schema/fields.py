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
GSTIN_PATTERN = r"^[0-9A-Z]{15}$"
GSTIN = {"bsonType": "string", "pattern": GSTIN_PATTERN}
# PR rows can have no GSTIN (FR-3.16). `pattern` applies to strings only, so null stays allowed.
GSTIN_N = {"bsonType": ["string", "null"], "pattern": GSTIN_PATTERN}
# Return periods are int YYYYMM from 2017-01 to 2099-12 (same bounds as before). `anyOf` over one
# range per year also rejects month parts 00 and 13-99 (e.g. 202613). Numeric keywords
# ignore null, so the same rule works for the nullable variant.
PERIOD_FIRST_YEAR, PERIOD_LAST_YEAR = 2017, 2099
_PERIOD_RANGE = {
    "minimum": PERIOD_FIRST_YEAR * 100 + 1,
    "maximum": PERIOD_LAST_YEAR * 100 + 12,
    "anyOf": [{"minimum": y * 100 + 1, "maximum": y * 100 + 12}
              for y in range(PERIOD_FIRST_YEAR, PERIOD_LAST_YEAR + 1)],
}
PERIOD = {"bsonType": ["int", "long"], **_PERIOD_RANGE}
PERIOD_N = {"bsonType": ["int", "long", "null"], **_PERIOD_RANGE}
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

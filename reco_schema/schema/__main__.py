"""`python -m schema` - apply the schema to MONGO_URI / MONGO_DB."""

import os
import sys

from pymongo import MongoClient

from .registry import COLLECTIONS, init_db

uri = os.environ.get("MONGO_URI")
dbname = os.environ.get("MONGO_DB", "reco")
if not uri:
    sys.exit("Set MONGO_URI (and optionally MONGO_DB). Run against a non-production database first.")
init_db(MongoClient(uri)[dbname])
print(f"Initialised {len(COLLECTIONS)} collections in {dbname}")

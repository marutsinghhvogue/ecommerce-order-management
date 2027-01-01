., 

## Running the tests

The schema tests live in `reco_schema/test_schema.py` and need Python 3.11+, `pymongo` and `pytest`:

```bash
pip install pymongo pytest
cd reco_schema
MONGO_URI="mongodb://localhost:27017/?replicaSet=rs0" python -m pytest -q test_schema.py
```

- Point `MONGO_URI` at a **throwaway** MongoDB: the tests create and then drop a `reco_schema_test` database.
- Use a replica set (a single-node one is fine). On a standalone `mongod` the two Accept tests are skipped, because they need transactions.
- Without `MONGO_URI`, the tests start their own `mongod` if `pymongo-inmemory` is installed (`pip install pymongo-inmemory`), and skip otherwise.

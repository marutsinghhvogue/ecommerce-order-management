# Order Management Mini API (FastAPI)

A small, single-file FastAPI app (`main.py`) with an in-memory store — no database.

## Endpoints

| Method | Path                | Description                  |
|--------|---------------------|------------------------------|
| GET    | `/`                 | Health check (`{"status": "ok", ...}`) |
| GET    | `/orders`           | List orders                  |
| GET    | `/orders/{id}`      | Get one order (404 if missing) |
| POST   | `/orders`           | Create order `{"item": "...", "quantity": 1}` |

## Run

```bash
cd fastapi_app
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs for the interactive API docs.

## Test

```bash
cd fastapi_app
pytest
```

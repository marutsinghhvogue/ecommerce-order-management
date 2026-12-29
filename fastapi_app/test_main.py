from fastapi.testclient import TestClient

import main

client = TestClient(main.app)


def setup_function():
    main._orders.clear()


def test_health():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_docs_and_openapi_load():
    assert client.get("/docs").status_code == 200
    assert client.get("/openapi.json").status_code == 200


def test_orders_create_list_get():
    assert client.get("/orders").json() == []
    r = client.post("/orders", json={"item": "T-shirt", "quantity": 2})
    assert r.status_code == 201
    order = r.json()
    assert order == {"id": 1, "item": "T-shirt", "quantity": 2}
    assert client.get("/orders").json() == [order]
    assert client.get("/orders/1").json() == order


def test_get_missing_order_404():
    assert client.get("/orders/999").status_code == 404


def test_invalid_order_422():
    assert client.post("/orders", json={"item": "", "quantity": 0}).status_code == 422

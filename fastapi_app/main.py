"""Order Management Mini API - a small single-file FastAPI app.

Run:  uvicorn main:app --reload   (then open http://127.0.0.1:8000/docs)
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Order Management Mini API", version="0.1.0")


class OrderIn(BaseModel):
    item: str = Field(..., min_length=1, examples=["T-shirt"])
    quantity: int = Field(1, ge=1, examples=[2])


class Order(OrderIn):
    id: int


# In-memory storage: resets every time the app restarts.
_orders: dict[int, Order] = {}


@app.get("/")
def health() -> dict[str, str]:
    """Health check."""
    return {"status": "ok", "message": "Order Management Mini API is running"}


@app.get("/orders", response_model=list[Order])
def list_orders() -> list[Order]:
    return list(_orders.values())


@app.get("/orders/{order_id}", response_model=Order)
def get_order(order_id: int) -> Order:
    order = _orders.get(order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@app.post("/orders", response_model=Order, status_code=201)
def create_order(payload: OrderIn) -> Order:
    order = Order(id=max(_orders, default=0) + 1, **payload.model_dump())
    _orders[order.id] = order
    return order

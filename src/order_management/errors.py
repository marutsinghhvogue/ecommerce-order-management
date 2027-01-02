"""Exceptions raised by the order state machine."""

from __future__ import annotations

from .states import OrderState


class OrderStateError(Exception):
    """Base class for all order state machine errors."""


class InvalidTransitionError(OrderStateError):
    """Raised when a transition is not in the allowed set. State is left unchanged."""

    def __init__(self, order_id: str, from_state: OrderState, to_state: OrderState) -> None:
        self.order_id = order_id
        self.from_state = from_state
        self.to_state = to_state
        super().__init__(
            f"Order {order_id!r}: cannot transition from {from_state.value!r} to {to_state.value!r}"
        )


class OrderNotFoundError(OrderStateError, KeyError):
    """Raised when an order ID is not known to the state machine."""

    def __init__(self, order_id: str) -> None:
        self.order_id = order_id
        super().__init__(f"Order {order_id!r} not found")

    def __str__(self) -> str:  # KeyError would otherwise repr() the message
        return self.args[0]


class DuplicateOrderError(OrderStateError):
    """Raised when creating an order whose ID already exists."""

    def __init__(self, order_id: str) -> None:
        self.order_id = order_id
        super().__init__(f"Order {order_id!r} already exists")

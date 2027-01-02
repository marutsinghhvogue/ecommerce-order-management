"""Storage for the current state of each order."""

from __future__ import annotations

from threading import RLock
from typing import Protocol, runtime_checkable

from .errors import OrderNotFoundError
from .states import OrderState


@runtime_checkable
class OrderStateRepository(Protocol):
    """Stores exactly one current state per order ID."""

    def get(self, order_id: str) -> OrderState:
        """Return the current state; raise OrderNotFoundError if unknown."""
        ...

    def set(self, order_id: str, state: OrderState) -> None:
        """Store ``state`` as the current state of ``order_id``."""
        ...

    def exists(self, order_id: str) -> bool:
        """Return whether ``order_id`` is known."""
        ...


class InMemoryOrderStateRepository:
    """Thread-safe, dict-backed implementation of OrderStateRepository."""

    def __init__(self) -> None:
        self._states: dict[str, OrderState] = {}
        self._lock = RLock()

    def get(self, order_id: str) -> OrderState:
        with self._lock:
            try:
                return self._states[order_id]
            except KeyError:
                raise OrderNotFoundError(order_id) from None

    def set(self, order_id: str, state: OrderState) -> None:
        with self._lock:
            self._states[order_id] = state

    def exists(self, order_id: str) -> bool:
        with self._lock:
            return order_id in self._states

    def __len__(self) -> int:
        with self._lock:
            return len(self._states)

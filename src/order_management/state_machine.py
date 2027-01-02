"""The order lifecycle state machine."""

from __future__ import annotations

from threading import RLock

from .errors import DuplicateOrderError, InvalidTransitionError
from .repository import InMemoryOrderStateRepository, OrderStateRepository
from .states import ALLOWED_TRANSITIONS, INITIAL_STATE, OrderState


class OrderStateMachine:
    """Drives orders through their lifecycle, enforcing ALLOWED_TRANSITIONS.

    Invalid transitions raise InvalidTransitionError and leave the order's
    state untouched.
    """

    def __init__(self, repository: OrderStateRepository | None = None) -> None:
        """Create a state machine backed by ``repository``.

        Args:
            repository: Where order states are stored. Defaults to a fresh
                ``InMemoryOrderStateRepository`` when omitted, so each machine
                created without one has its own isolated, non-persistent store.
        """
        self._repo: OrderStateRepository = (
            repository if repository is not None else InMemoryOrderStateRepository()
        )
        # Makes check-then-set atomic across threads sharing this machine.
        self._lock = RLock()

    @staticmethod
    def can_transition(from_state: OrderState, to_state: OrderState) -> bool:
        """Return whether ``from_state -> to_state`` is an allowed transition."""
        return to_state in ALLOWED_TRANSITIONS.get(from_state, frozenset())

    @staticmethod
    def allowed_targets(from_state: OrderState) -> frozenset[OrderState]:
        """Return the set of states reachable from ``from_state`` in one step."""
        return ALLOWED_TRANSITIONS.get(from_state, frozenset())

    def create_order(self, order_id: str) -> OrderState:
        """Register a new order in the initial (CREATED) state."""
        with self._lock:
            if self._repo.exists(order_id):
                raise DuplicateOrderError(order_id)
            self._repo.set(order_id, INITIAL_STATE)
            return INITIAL_STATE

    def get_state(self, order_id: str) -> OrderState:
        """Return the current state of ``order_id`` (OrderNotFoundError if unknown)."""
        return self._repo.get(order_id)

    def transition(self, order_id: str, to_state: OrderState) -> OrderState:
        """Move ``order_id`` to ``to_state`` if allowed and return the new state."""
        to_state = OrderState(to_state)
        with self._lock:
            current = self._repo.get(order_id)
            if not self.can_transition(current, to_state):
                raise InvalidTransitionError(order_id, current, to_state)
            self._repo.set(order_id, to_state)
            return to_state

    def pay(self, order_id: str) -> OrderState:
        return self.transition(order_id, OrderState.PAID)

    def ship(self, order_id: str) -> OrderState:
        return self.transition(order_id, OrderState.SHIPPED)

    def deliver(self, order_id: str) -> OrderState:
        return self.transition(order_id, OrderState.DELIVERED)

    def cancel(self, order_id: str) -> OrderState:
        return self.transition(order_id, OrderState.CANCELLED)

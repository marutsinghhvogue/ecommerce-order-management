"""Order management: an in-memory state machine for order lifecycles."""

from .errors import (
    DuplicateOrderError,
    InvalidTransitionError,
    OrderNotFoundError,
    OrderStateError,
)
from .repository import InMemoryOrderStateRepository, OrderStateRepository
from .state_machine import OrderStateMachine
from .states import ALLOWED_TRANSITIONS, INITIAL_STATE, TERMINAL_STATES, OrderState

__all__ = [
    "ALLOWED_TRANSITIONS",
    "INITIAL_STATE",
    "TERMINAL_STATES",
    "DuplicateOrderError",
    "InMemoryOrderStateRepository",
    "InvalidTransitionError",
    "OrderNotFoundError",
    "OrderState",
    "OrderStateError",
    "OrderStateMachine",
    "OrderStateRepository",
]

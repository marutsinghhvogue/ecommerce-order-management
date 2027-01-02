"""Order states and the allowed transitions between them."""

from __future__ import annotations

from enum import Enum
from types import MappingProxyType
from typing import Mapping


class OrderState(str, Enum):
    """Lifecycle states of an order."""

    CREATED = "created"
    PAID = "paid"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

    def __str__(self) -> str:
        return self.value


#: Allowed transitions: source state -> set of reachable target states.
#: DELIVERED and CANCELLED are terminal (no outgoing transitions).
ALLOWED_TRANSITIONS: Mapping[OrderState, frozenset[OrderState]] = MappingProxyType(
    {
        OrderState.CREATED: frozenset({OrderState.PAID, OrderState.CANCELLED}),
        OrderState.PAID: frozenset({OrderState.SHIPPED, OrderState.CANCELLED}),
        OrderState.SHIPPED: frozenset({OrderState.DELIVERED}),
        OrderState.DELIVERED: frozenset(),
        OrderState.CANCELLED: frozenset(),
    }
)

#: The state every new order starts in.
INITIAL_STATE = OrderState.CREATED

#: States with no outgoing transitions.
TERMINAL_STATES: frozenset[OrderState] = frozenset(
    state for state, targets in ALLOWED_TRANSITIONS.items() if not targets
)

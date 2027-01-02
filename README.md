# ecommerce-order-management

A small, dependency-free Python library that models the lifecycle of an
e-commerce order as a state machine. State is kept in memory (one current
state per order ID); storage is pluggable through the `OrderStateRepository`
protocol.

## Order lifecycle

```
            pay             ship             deliver
 CREATED ────────▶ PAID ─────────▶ SHIPPED ──────────▶ DELIVERED
    │                │
    │ cancel         │ cancel
    ▼                ▼
 CANCELLED ◀─────────┘
```

| From        | Allowed targets          |
|-------------|--------------------------|
| `created`   | `paid`, `cancelled`      |
| `paid`      | `shipped`, `cancelled`   |
| `shipped`   | `delivered`              |
| `delivered` | — (terminal)             |
| `cancelled` | — (terminal)             |

Any other transition (including self-transitions and anything out of a
terminal state) raises `InvalidTransitionError`, and the order stays in its
current state.

## Usage

```python
from order_management import OrderStateMachine, OrderState, InvalidTransitionError

sm = OrderStateMachine()
sm.create_order("order-42")          # -> OrderState.CREATED
sm.pay("order-42")                   # -> OrderState.PAID
sm.transition("order-42", OrderState.SHIPPED)

try:
    sm.cancel("order-42")            # shipped -> cancelled is not allowed
except InvalidTransitionError as err:
    print(err)                       # Order 'order-42': cannot transition from 'shipped' to 'cancelled'

sm.get_state("order-42")             # -> OrderState.SHIPPED (unchanged)
```

Other errors: `OrderNotFoundError` for unknown order IDs and
`DuplicateOrderError` when creating an order ID that already exists.

## Development

Requires Python 3.10+.

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
pytest
```

import itertools

import pytest

from order_management import (
    ALLOWED_TRANSITIONS,
    TERMINAL_STATES,
    DuplicateOrderError,
    InMemoryOrderStateRepository,
    InvalidTransitionError,
    OrderNotFoundError,
    OrderState,
    OrderStateMachine,
    OrderStateRepository,
)

S = OrderState

EXPECTED_ALLOWED = {
    (S.CREATED, S.PAID),
    (S.CREATED, S.CANCELLED),
    (S.PAID, S.SHIPPED),
    (S.PAID, S.CANCELLED),
    (S.SHIPPED, S.DELIVERED),
}
ALL_PAIRS = set(itertools.product(S, S))
DISALLOWED = sorted(ALL_PAIRS - EXPECTED_ALLOWED, key=lambda p: (p[0].value, p[1].value))

# Shortest path of transitions from CREATED to each state.
PATH_TO = {
    S.CREATED: [],
    S.PAID: [S.PAID],
    S.SHIPPED: [S.PAID, S.SHIPPED],
    S.DELIVERED: [S.PAID, S.SHIPPED, S.DELIVERED],
    S.CANCELLED: [S.CANCELLED],
}


def machine_with_order_in(state, order_id="o-1"):
    sm = OrderStateMachine()
    sm.create_order(order_id)
    for step in PATH_TO[state]:
        sm.transition(order_id, step)
    assert sm.get_state(order_id) is state
    return sm


def test_transition_table_matches_spec():
    actual = {(src, dst) for src, dsts in ALLOWED_TRANSITIONS.items() for dst in dsts}
    assert actual == EXPECTED_ALLOWED
    assert set(ALLOWED_TRANSITIONS) == set(S)
    assert TERMINAL_STATES == {S.DELIVERED, S.CANCELLED}


def test_create_order_starts_in_created():
    sm = OrderStateMachine()
    assert sm.create_order("o-1") is S.CREATED
    assert sm.get_state("o-1") is S.CREATED


@pytest.mark.parametrize("src,dst", sorted(EXPECTED_ALLOWED, key=lambda p: (p[0].value, p[1].value)))
def test_allowed_transitions_succeed(src, dst):
    sm = machine_with_order_in(src)
    assert OrderStateMachine.can_transition(src, dst)
    assert sm.transition("o-1", dst) is dst
    assert sm.get_state("o-1") is dst


@pytest.mark.parametrize("src,dst", DISALLOWED)
def test_disallowed_transitions_raise_and_leave_state_unchanged(src, dst):
    sm = machine_with_order_in(src)
    assert not OrderStateMachine.can_transition(src, dst)
    with pytest.raises(InvalidTransitionError) as exc:
        sm.transition("o-1", dst)
    assert exc.value.order_id == "o-1"
    assert exc.value.from_state is src
    assert exc.value.to_state is dst
    assert sm.get_state("o-1") is src


@pytest.mark.parametrize("state", sorted(TERMINAL_STATES, key=lambda s: s.value))
def test_terminal_states_have_no_exits(state):
    sm = machine_with_order_in(state)
    assert OrderStateMachine.allowed_targets(state) == frozenset()
    for target in S:
        with pytest.raises(InvalidTransitionError):
            sm.transition("o-1", target)
        assert sm.get_state("o-1") is state


def test_convenience_methods_happy_path():
    sm = OrderStateMachine()
    sm.create_order("o-1")
    assert sm.pay("o-1") is S.PAID
    assert sm.ship("o-1") is S.SHIPPED
    assert sm.deliver("o-1") is S.DELIVERED
    with pytest.raises(InvalidTransitionError):
        sm.cancel("o-1")
    assert sm.get_state("o-1") is S.DELIVERED


def test_cancel_after_ship_is_rejected():
    sm = machine_with_order_in(S.SHIPPED)
    with pytest.raises(InvalidTransitionError):
        sm.cancel("o-1")
    assert sm.get_state("o-1") is S.SHIPPED


def test_transition_accepts_string_values():
    sm = OrderStateMachine()
    sm.create_order("o-1")
    assert sm.transition("o-1", "paid") is S.PAID


def test_unknown_order_raises_not_found():
    sm = OrderStateMachine()
    with pytest.raises(OrderNotFoundError):
        sm.get_state("missing")
    with pytest.raises(OrderNotFoundError):
        sm.pay("missing")
    assert not InMemoryOrderStateRepository().exists("missing")


def test_duplicate_order_rejected_and_state_preserved():
    sm = OrderStateMachine()
    sm.create_order("o-1")
    sm.pay("o-1")
    with pytest.raises(DuplicateOrderError):
        sm.create_order("o-1")
    assert sm.get_state("o-1") is S.PAID


def test_multiple_orders_tracked_independently():
    sm = OrderStateMachine()
    for oid in ("a", "b", "c"):
        sm.create_order(oid)

    sm.pay("a")
    assert [sm.get_state(o) for o in "abc"] == [S.PAID, S.CREATED, S.CREATED]
    sm.cancel("b")
    assert [sm.get_state(o) for o in "abc"] == [S.PAID, S.CANCELLED, S.CREATED]
    sm.ship("a")
    assert [sm.get_state(o) for o in "abc"] == [S.SHIPPED, S.CANCELLED, S.CREATED]
    with pytest.raises(InvalidTransitionError):
        sm.ship("c")
    assert [sm.get_state(o) for o in "abc"] == [S.SHIPPED, S.CANCELLED, S.CREATED]
    sm.deliver("a")
    assert [sm.get_state(o) for o in "abc"] == [S.DELIVERED, S.CANCELLED, S.CREATED]


def test_custom_repository_is_used():
    repo = InMemoryOrderStateRepository()
    assert isinstance(repo, OrderStateRepository)
    sm = OrderStateMachine(repo)
    sm.create_order("o-1")
    sm.pay("o-1")
    assert repo.get("o-1") is S.PAID
    assert len(repo) == 1

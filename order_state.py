"""Standalone service-order transition reference; no payment provider integration."""
from enum import Enum

class State(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    PREPARING = "preparing"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

ALLOWED = {
    State.PENDING: {State.CONFIRMED, State.CANCELLED},
    State.CONFIRMED: {State.PREPARING, State.CANCELLED},
    State.PREPARING: {State.DELIVERED, State.CANCELLED},
    State.DELIVERED: set(),
    State.CANCELLED: set(),
}

def advance(current: State, target: State, *, verified_payment: bool = False) -> State:
    if not isinstance(current, State) or not isinstance(target, State):
        raise ValueError("Unknown order state")
    if current == target:
        return current
    if target not in ALLOWED[current]:
        raise ValueError("Invalid transition")
    if target == State.CONFIRMED and verified_payment is not True:
        raise ValueError("Server-verified payment required")
    return target

"""Core logic for stepping HTTP Max-Forwards header values."""

from __future__ import annotations

from typing import Any


def step_max_forwards(value: int) -> dict[str, Any]:
    """Evaluate one proxy hop for an HTTP Max-Forwards value."""
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        msg = "Max-Forwards value must be a non-negative integer."
        raise ValueError(msg)

    if value == 0:
        return {
            "previous": 0,
            "next": None,
            "should_forward": False,
            "action": "respond",
        }
    return {
        "previous": value,
        "next": value - 1,
        "should_forward": True,
        "action": "forward",
    }

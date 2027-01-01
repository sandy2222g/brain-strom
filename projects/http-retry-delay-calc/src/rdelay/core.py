"""Pure-stdlib HTTP exponential backoff retry delay calculator."""

from __future__ import annotations


def calc_backoff_delay(attempt: int, base_ms: int = 500, cap_ms: int = 30000) -> dict:
    """Compute exponential backoff delay for a 1-based retry attempt."""
    if attempt < 1:
        raise ValueError("attempt must be >= 1")
    if base_ms < 1:
        raise ValueError("base_ms must be >= 1")
    if cap_ms < base_ms:
        raise ValueError("cap_ms must be >= base_ms")

    raw_delay = base_ms * (2 ** (attempt - 1))
    capped = raw_delay > cap_ms
    delay_ms = cap_ms if capped else raw_delay

    return {
        "attempt": attempt,
        "delay_ms": delay_ms,
        "delay_s": round(delay_ms / 1000.0, 3),
        "capped": capped,
    }

"""Pure stdlib HTTP retry backoff schedule calculator."""

from __future__ import annotations

_VALID_STRATEGIES = {"fixed", "linear", "exponential"}


def compute_schedule(
    attempts: int = 5,
    base_ms: int = 500,
    strategy: str = "exponential",
    max_ms: int = 30000,
) -> dict:
    """Compute retry delay schedule in milliseconds for the chosen strategy."""
    norm_strategy = strategy.strip().lower()
    if norm_strategy not in _VALID_STRATEGIES:
        raise ValueError(f"strategy must be one of {sorted(_VALID_STRATEGIES)}")
    if isinstance(attempts, bool) or not isinstance(attempts, int) or attempts < 1 or attempts > 20:
        raise ValueError("attempts must be an integer between 1 and 20")
    if isinstance(base_ms, bool) or not isinstance(base_ms, int) or base_ms < 1:
        raise ValueError("base_ms must be an integer >= 1")
    if isinstance(max_ms, bool) or not isinstance(max_ms, int) or max_ms < base_ms:
        raise ValueError("max_ms must be an integer >= base_ms")

    delays: list[int] = []
    for i in range(attempts):
        if norm_strategy == "fixed":
            raw = base_ms
        elif norm_strategy == "linear":
            raw = base_ms * (i + 1)
        else:
            raw = base_ms * (2**i)
        delays.append(min(raw, max_ms))

    total_wait_ms = sum(delays)
    return {
        "strategy": norm_strategy,
        "attempts": attempts,
        "total_wait_ms": total_wait_ms,
        "total_wait_s": round(total_wait_ms / 1000.0, 3),
        "delays_ms": delays,
    }

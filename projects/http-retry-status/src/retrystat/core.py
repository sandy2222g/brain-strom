"""Core logic for deciding whether an HTTP status + method should be retried."""

from __future__ import annotations

from typing import Any

IDEMPOTENT_METHODS = {"GET", "HEAD", "PUT", "DELETE", "OPTIONS", "TRACE"}
RETRYABLE_STATUSES = {408, 425, 429, 500, 502, 503, 504}
ALWAYS_RETRYABLE = {429, 503}


def should_retry_status(status: int, method: str = "GET") -> dict[str, Any]:
    """Check whether a failed HTTP request should be retried."""
    if isinstance(status, bool) or not isinstance(status, int):
        msg = "status must be an integer."
        raise TypeError(msg)
    if status < 100 or status > 599:
        msg = f"status must be between 100 and 599, got {status}."
        raise ValueError(msg)

    m = method.strip().upper() or "GET"
    idempotent = m in IDEMPOTENT_METHODS
    if status in ALWAYS_RETRYABLE:
        retry = True
        reason = f"HTTP {status} indicates transient throttling or unavailability."
    elif status in RETRYABLE_STATUSES and idempotent:
        retry = True
        reason = f"HTTP {status} is retryable for idempotent method {m}."
    elif status in RETRYABLE_STATUSES:
        retry = False
        reason = f"HTTP {status} is transient, but {m} is not idempotent."
    else:
        retry = False
        reason = f"HTTP {status} is not a retryable status code."

    return {
        "retry": retry,
        "status": status,
        "method": m,
        "reason": reason,
    }

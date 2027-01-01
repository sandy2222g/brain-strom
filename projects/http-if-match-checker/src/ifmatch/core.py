"""Core logic for evaluating HTTP If-Match conditional requests."""

from __future__ import annotations

from typing import Any


def _is_weak(etag: str) -> bool:
    return etag.startswith("W/")


def check_if_match(current_etag: str, if_match: str) -> dict[str, Any]:
    """Evaluate If-Match using RFC 9110 strong comparison."""
    curr = current_etag.strip() if isinstance(current_etag, str) else ""
    cond = if_match.strip() if isinstance(if_match, str) else ""
    if not curr:
        msg = "current_etag must be a non-empty string."
        raise ValueError(msg)
    if not cond:
        msg = "if_match must be a non-empty string."
        raise ValueError(msg)

    if cond.lower().startswith("if-match:"):
        cond = cond.split(":", 1)[1].strip()
    candidates = [c.strip() for c in cond.split(",") if c.strip()]
    if not candidates:
        msg = "if_match must contain at least one ETag or '*'."
        raise ValueError(msg)

    if "*" in candidates:
        matched = True
    elif _is_weak(curr):
        matched = False
    else:
        matched = any((not _is_weak(cand)) and cand == curr for cand in candidates)

    return {
        "matched": matched,
        "status_code": 200 if matched else 412,
        "candidates": candidates,
    }

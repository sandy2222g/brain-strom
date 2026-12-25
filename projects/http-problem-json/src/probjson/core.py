"""Core logic for building RFC 9457 Problem Details JSON objects."""

from __future__ import annotations

from http import HTTPStatus
from typing import Any


def build_problem(
    status: int,
    title: str = "",
    detail: str = "",
    type_uri: str = "about:blank",
    instance: str = "",
) -> dict[str, Any]:
    """Build an RFC 9457 Problem Details dictionary for an HTTP error status."""
    if isinstance(status, bool) or not isinstance(status, int):
        msg = "status must be an integer."
        raise TypeError(msg)
    if status < 400 or status > 599:
        msg = f"status must be an HTTP error code in 400..599, got {status}."
        raise ValueError(msg)

    clean_title = title.strip()
    if not clean_title:
        try:
            clean_title = HTTPStatus(status).phrase
        except ValueError:
            clean_title = "HTTP Error"

    problem: dict[str, Any] = {
        "type": type_uri.strip() or "about:blank",
        "title": clean_title,
        "status": status,
    }
    if detail.strip():
        problem["detail"] = detail.strip()
    if instance.strip():
        problem["instance"] = instance.strip()
    return problem

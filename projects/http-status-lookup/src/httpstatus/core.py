"""Pure stdlib HTTP status code lookup and search."""

from __future__ import annotations

from http import HTTPStatus

_CATEGORIES = {
    1: "1xx Informational",
    2: "2xx Success",
    3: "3xx Redirection",
    4: "4xx Client Error",
    5: "5xx Server Error",
}


def _serialize(status: HTTPStatus) -> dict:
    return {
        "code": int(status.value),
        "phrase": status.phrase,
        "description": status.description,
        "category": _CATEGORIES.get(status.value // 100, "Other"),
    }


def lookup_code(code: int) -> dict:
    """Return details for an HTTP status code or raise ``ValueError``."""
    try:
        status = HTTPStatus(code)
    except ValueError as exc:
        raise ValueError(f"unknown HTTP status code: {code}") from exc
    return _serialize(status)


def search_statuses(query: str = "") -> list[dict]:
    """Search HTTP status codes by code, phrase, or description."""
    q = query.strip().lower()
    items = [_serialize(s) for s in sorted(HTTPStatus, key=lambda s: s.value)]
    if not q:
        return items
    return [
        item
        for item in items
        if q in str(item["code"]) or q in item["phrase"].lower() or q in item["description"].lower()
    ]

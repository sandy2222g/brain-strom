"""Pure-stdlib HTTP CORS simple request checker."""

from __future__ import annotations

SIMPLE_METHODS = frozenset({"GET", "HEAD", "POST"})
SIMPLE_CONTENT_TYPES = frozenset(
    {"application/x-www-form-urlencoded", "multipart/form-data", "text/plain"}
)
SIMPLE_HEADERS = frozenset({"accept", "accept-language", "content-language", "content-type"})


def is_simple_request(
    method: str,
    content_type: str = "",
    headers: list[str] | None = None,
) -> dict:
    """Determine whether a request qualifies as a CORS simple request."""
    clean_method = method.strip().upper()
    if not clean_method:
        raise ValueError("method must not be empty")

    reasons: list[str] = []
    if clean_method not in SIMPLE_METHODS:
        reasons.append(f"non-simple method: {clean_method}")

    base_ct = content_type.split(";", 1)[0].strip().lower()
    if base_ct and base_ct not in SIMPLE_CONTENT_TYPES:
        reasons.append(f"non-simple content-type: {base_ct}")

    for raw in headers or []:
        name = raw.strip().lower()
        if name and name not in SIMPLE_HEADERS:
            reasons.append(f"non-simple header: {name}")

    is_simple = not reasons
    return {
        "is_simple": is_simple,
        "needs_preflight": not is_simple,
        "reasons": reasons,
    }

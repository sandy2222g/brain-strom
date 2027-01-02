"""Pure-stdlib RFC 9110 HTTP header name token validator."""

from __future__ import annotations

import string

_TCHAR = frozenset(string.ascii_letters + string.digits + "!#$%&'*+-.^_`|~")


def is_valid_header_name(name: str) -> dict:
    """Validate an HTTP header name against RFC 9110 tchar token syntax."""
    if not name:
        return {"valid": False, "name": name, "invalid_chars": []}

    invalid: list[str] = []
    seen: set[str] = set()
    for ch in name:
        if ch not in _TCHAR and ch not in seen:
            seen.add(ch)
            invalid.append(ch)

    return {"valid": not invalid, "name": name, "invalid_chars": invalid}

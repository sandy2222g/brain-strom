"""Pure-stdlib RFC 9110 HTTP header parameter quoter."""

from __future__ import annotations

import re

_TCHAR_RE = re.compile(r"^[!#$%&'*+\-.^_`|~0-9A-Za-z]+$")


def quote_header_param(value: str) -> dict:
    """Wrap value in double quotes (escaping \\ and \") if not an RFC 9110 token."""
    if _TCHAR_RE.match(value):
        return {"output": value, "quoted": False}
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    return {"output": f'"{escaped}"', "quoted": True}

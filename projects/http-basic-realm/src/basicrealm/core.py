"""Pure-stdlib HTTP Basic WWW-Authenticate realm challenge builder."""

from __future__ import annotations


def build_basic_challenge(realm: str, utf8: bool = True) -> dict:
    """Build a WWW-Authenticate Basic challenge header value."""
    clean_realm = realm.strip()
    if not clean_realm:
        raise ValueError("realm must not be empty")

    escaped = clean_realm.replace("\\", "\\\\").replace('"', '\\"')
    header = f'Basic realm="{escaped}"'
    if utf8:
        header += ', charset="UTF-8"'

    return {"header": header, "realm": clean_realm, "utf8": utf8}

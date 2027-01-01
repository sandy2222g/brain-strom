"""Pure-stdlib HTTP Proxy-Authenticate realm challenge builder."""

from __future__ import annotations

ALLOWED_SCHEMES = frozenset({"Basic", "Digest"})


def build_proxy_challenge(realm: str, scheme: str = "Basic") -> dict:
    """Build a Proxy-Authenticate challenge header value."""
    clean_realm = realm.strip()
    if not clean_realm:
        raise ValueError("realm must not be empty")

    clean_scheme = scheme.strip()
    if clean_scheme not in ALLOWED_SCHEMES:
        raise ValueError(f"unsupported proxy scheme: {clean_scheme}")

    escaped = clean_realm.replace("\\", "\\\\").replace('"', '\\"')
    header = f'{clean_scheme} realm="{escaped}"'
    return {"header": header, "realm": clean_realm, "scheme": clean_scheme}

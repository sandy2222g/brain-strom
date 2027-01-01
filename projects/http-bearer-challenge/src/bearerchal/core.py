"""Pure-stdlib HTTP Bearer WWW-Authenticate challenge builder."""

from __future__ import annotations

ALLOWED_ERRORS = frozenset({"invalid_request", "invalid_token", "insufficient_scope"})


def _escape(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')


def build_bearer_challenge(
    realm: str = "",
    error: str = "",
    error_description: str = "",
    scope: str = "",
) -> dict:
    """Build a WWW-Authenticate Bearer challenge header value."""
    clean_error = error.strip()
    if clean_error and clean_error not in ALLOWED_ERRORS:
        raise ValueError(f"unknown bearer error: {clean_error}")

    params: dict[str, str] = {}
    for key, raw in (
        ("realm", realm),
        ("error", clean_error),
        ("error_description", error_description),
        ("scope", scope),
    ):
        val = raw.strip()
        if val:
            params[key] = val

    if not params:
        header = "Bearer"
    else:
        joined = ", ".join(f'{k}="{_escape(v)}"' for k, v in params.items())
        header = f"Bearer {joined}"

    return {"header": header, "params": params}

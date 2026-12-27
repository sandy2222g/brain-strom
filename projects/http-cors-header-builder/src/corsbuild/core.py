"""Pure stdlib HTTP CORS response header builder."""

from __future__ import annotations

_DEFAULT_METHODS = ("GET", "POST", "PUT", "DELETE", "OPTIONS")


def build_cors_headers(
    origin: str = "*",
    methods: list[str] | None = None,
    headers: list[str] | None = None,
    allow_credentials: bool = False,
    max_age: int = 600,
) -> dict:
    """Build valid HTTP CORS response headers and flag common misconfigurations."""
    clean_origin = origin.strip()
    if not clean_origin:
        raise ValueError("origin must not be empty")
    if isinstance(max_age, bool) or not isinstance(max_age, int) or max_age < 0:
        raise ValueError("max_age must be an integer >= 0")
    if allow_credentials and clean_origin == "*":
        raise ValueError("allow_credentials cannot be True when origin is '*'")

    method_list = [m.strip().upper() for m in (methods or list(_DEFAULT_METHODS)) if m and m.strip()]
    header_list = [h.strip() for h in (headers or []) if h and h.strip()]

    out: dict[str, str] = {"Access-Control-Allow-Origin": clean_origin}
    if clean_origin != "*":
        out["Vary"] = "Origin"
    if method_list:
        out["Access-Control-Allow-Methods"] = ", ".join(method_list)
    if header_list:
        out["Access-Control-Allow-Headers"] = ", ".join(header_list)
    if allow_credentials:
        out["Access-Control-Allow-Credentials"] = "true"
    out["Access-Control-Max-Age"] = str(max_age)

    warnings: list[str] = []
    if clean_origin == "*":
        warnings.append("Wildcard origin '*' allows any site to make uncredentialed requests.")
    if max_age > 86400:
        warnings.append("Most browsers cap Access-Control-Max-Age below 86400 seconds.")

    raw = "\n".join(f"{k}: {v}" for k, v in out.items())
    return {"headers": out, "raw": raw, "warnings": warnings}

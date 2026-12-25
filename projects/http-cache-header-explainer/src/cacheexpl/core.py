"""Pure stdlib HTTP Cache-Control header explainer."""

from __future__ import annotations

_FLAG_EXPLANATIONS = {
    "public": "May be stored by any cache (browser or shared CDN/proxy).",
    "private": "May only be stored by the user's browser cache, not shared proxies.",
    "no-cache": "Cache may store the response, but must revalidate with the origin before reuse.",
    "no-store": "Must not be stored in any cache.",
    "must-revalidate": "Once stale, caches must revalidate before serving the response.",
    "immutable": "Response body will not change while fresh; avoid conditional revalidation.",
}

_NUMERIC_EXPLANATIONS = {
    "max-age": "Fresh for {n} seconds from response time.",
    "s-maxage": "Shared caches (CDN/proxy) treat this as fresh for {n} seconds.",
    "stale-while-revalidate": "May serve stale for {n} seconds while revalidating in the background.",
    "stale-if-error": "May serve stale for {n} seconds if the origin returns an error.",
}


def explain_cache_control(header: str) -> dict:
    """Parse an HTTP ``Cache-Control`` header and explain each directive."""
    raw = header.strip()
    if raw.lower().startswith("cache-control:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        raise ValueError("header must not be empty")

    directives: dict[str, int | bool | str] = {}
    explanations: list[str] = []
    max_age: int | None = None

    for part in raw.split(","):
        token = part.strip()
        if not token:
            continue
        if "=" in token:
            name, val_str = token.split("=", 1)
            key = name.strip().lower()
            val_clean = val_str.strip().strip('"')
            if val_clean.isdigit():
                val_num = int(val_clean)
                directives[key] = val_num
                if key == "max-age":
                    max_age = val_num
                if key in _NUMERIC_EXPLANATIONS:
                    explanations.append(_NUMERIC_EXPLANATIONS[key].format(n=val_num))
                else:
                    explanations.append(f"{key}={val_num}")
            else:
                directives[key] = val_clean
                explanations.append(f"{key}={val_clean}")
        else:
            key = token.lower()
            directives[key] = True
            explanations.append(_FLAG_EXPLANATIONS.get(key, f"Directive: {key}"))

    is_cacheable = "no-store" not in directives
    return {
        "directives": directives,
        "explanations": explanations,
        "is_cacheable": is_cacheable,
        "max_age": max_age,
    }

"""Pure stdlib URL query string inspector and normalizer."""

from __future__ import annotations

from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


def inspect_url(
    raw: str,
    sort_keys: bool = True,
    drop_empty: bool = False,
) -> dict:
    """Inspect a full URL or bare query string and return normalized output."""
    text = raw.strip()
    if not text:
        raise ValueError("raw input must not be empty")

    is_full_url = "://" in text
    if is_full_url:
        parts = urlsplit(text)
        query = parts.query
    else:
        parts = None
        query = text.removeprefix("?")

    pairs = parse_qsl(query, keep_blank_values=True)
    if drop_empty:
        pairs = [(k, v) for k, v in pairs if v != ""]

    seen: set[str] = set()
    duplicates: list[str] = []
    for key, _ in pairs:
        if key in seen and key not in duplicates:
            duplicates.append(key)
        seen.add(key)

    if sort_keys:
        pairs = sorted(pairs, key=lambda kv: (kv[0], kv[1]))

    query_string = urlencode(pairs)
    if parts is not None:
        normalized_url = urlunsplit((parts.scheme, parts.netloc, parts.path, query_string, parts.fragment))
    else:
        normalized_url = f"?{query_string}" if query_string else ""

    return {
        "normalized_url": normalized_url,
        "query_string": query_string,
        "params": [{"key": k, "value": v} for k, v in pairs],
        "duplicates": duplicates,
        "count": len(pairs),
    }

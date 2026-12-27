"""Pure stdlib URL component parser."""

from __future__ import annotations

from urllib.parse import parse_qsl, urlsplit


def parse_url(raw_url: str) -> dict:
    """Parse ``raw_url`` into normalized URL components and query params."""
    text = raw_url.strip()
    if not text:
        raise ValueError("url must not be empty")

    parts = urlsplit(text)
    if not parts.scheme or not parts.hostname:
        raise ValueError("url must include scheme and hostname")

    origin = f"{parts.scheme}://{parts.hostname}"
    if parts.port is not None:
        origin += f":{parts.port}"

    params = [{"key": k, "value": v} for k, v in parse_qsl(parts.query, keep_blank_values=True)]
    return {
        "scheme": parts.scheme,
        "username": parts.username,
        "password": parts.password,
        "hostname": parts.hostname,
        "port": parts.port,
        "origin": origin,
        "path": parts.path,
        "query": parts.query,
        "fragment": parts.fragment,
        "params": params,
    }

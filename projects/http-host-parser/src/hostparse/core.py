"""Core logic for parsing HTTP Host headers."""

from __future__ import annotations

from typing import Any


def parse_host(header: str) -> dict[str, Any]:
    """Parse an HTTP Host header into hostname, optional port, and is_ipv6."""
    if not isinstance(header, str) or not header.strip():
        msg = "Host header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("host:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Host header must contain a hostname."
        raise ValueError(msg)

    is_ipv6 = False
    port: int | None = None
    if raw.startswith("["):
        end = raw.find("]")
        if end == -1:
            msg = f"Unclosed IPv6 bracket in Host header: {raw!r}."
            raise ValueError(msg)
        hostname = raw[1:end]
        if not hostname:
            msg = "Empty IPv6 host in Host header."
            raise ValueError(msg)
        is_ipv6 = True
        rest = raw[end + 1 :]
        if rest:
            if not rest.startswith(":"):
                msg = f"Invalid suffix after IPv6 host: {rest!r}."
                raise ValueError(msg)
            port_str = rest[1:]
            if not port_str.isdigit():
                msg = f"Invalid port: {port_str!r}."
                raise ValueError(msg)
            port = int(port_str)
    elif ":" in raw:
        hostname, port_str = raw.rsplit(":", 1)
        if not hostname:
            msg = "Host header must contain a hostname."
            raise ValueError(msg)
        if not port_str.isdigit():
            msg = f"Invalid port: {port_str!r}."
            raise ValueError(msg)
        port = int(port_str)
    else:
        hostname = raw

    if port is not None and (port < 1 or port > 65535):
        msg = f"Port must be between 1 and 65535, got {port}."
        raise ValueError(msg)

    return {
        "hostname": hostname.lower(),
        "port": port,
        "is_ipv6": is_ipv6,
    }

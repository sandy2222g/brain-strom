"""Pure stdlib IPv4/IPv6 address classifier."""

from __future__ import annotations

import ipaddress


def classify_ip(raw_ip: str) -> dict:
    """Classify an IPv4 or IPv6 address and return scope flags."""
    try:
        addr = ipaddress.ip_address(raw_ip.strip())
    except ValueError as exc:
        raise ValueError(f"invalid IP address: {raw_ip!r}") from exc

    return {
        "ip": str(addr),
        "exploded": addr.exploded,
        "version": addr.version,
        "reverse_pointer": addr.reverse_pointer,
        "flags": {
            "private": addr.is_private,
            "global": addr.is_global,
            "loopback": addr.is_loopback,
            "link_local": addr.is_link_local,
            "multicast": addr.is_multicast,
            "reserved": addr.is_reserved,
            "unspecified": addr.is_unspecified,
        },
    }

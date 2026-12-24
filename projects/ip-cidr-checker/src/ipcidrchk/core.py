"""Pure stdlib IPv4/IPv6 CIDR membership checker."""

from __future__ import annotations

import ipaddress


def check_ip_in_cidrs(ip_str: str, cidrs: list[str]) -> dict:
    """Check whether ``ip_str`` is contained in any network from ``cidrs``."""
    try:
        addr = ipaddress.ip_address(ip_str.strip())
    except ValueError as exc:
        raise ValueError(f"invalid IP address: {ip_str!r}") from exc

    cleaned = [entry.strip() for entry in cidrs if entry and entry.strip()]
    if not cleaned:
        raise ValueError("cidrs must contain at least one non-empty entry")

    matches: list[str] = []
    invalid_cidrs: list[str] = []
    for entry in cleaned:
        try:
            net = ipaddress.ip_network(entry, strict=False)
        except ValueError:
            invalid_cidrs.append(entry)
            continue
        if net.version == addr.version and addr in net:
            matches.append(str(net))

    return {
        "ip": str(addr),
        "version": addr.version,
        "matched": bool(matches),
        "matches": matches,
        "invalid_cidrs": invalid_cidrs,
    }

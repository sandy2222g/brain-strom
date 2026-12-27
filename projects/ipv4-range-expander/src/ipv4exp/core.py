"""Pure stdlib IPv4 range to minimal CIDR summarizer."""

from __future__ import annotations

import ipaddress


def summarize_range(start_ip: str, end_ip: str) -> dict:
    """Summarize ``start_ip``..``end_ip`` into minimal IPv4 CIDR blocks."""
    try:
        start = ipaddress.IPv4Address(start_ip.strip())
    except ipaddress.AddressValueError as exc:
        raise ValueError(f"invalid start IPv4 address: {start_ip!r}") from exc

    try:
        end = ipaddress.IPv4Address(end_ip.strip())
    except ipaddress.AddressValueError as exc:
        raise ValueError(f"invalid end IPv4 address: {end_ip!r}") from exc

    if start > end:
        raise ValueError("start_ip must be <= end_ip")

    cidrs = [str(net) for net in ipaddress.summarize_address_range(start, end)]
    return {
        "start": str(start),
        "end": str(end),
        "total_addresses": int(end) - int(start) + 1,
        "cidrs": cidrs,
        "cidr_count": len(cidrs),
    }

from __future__ import annotations

import ipaddress


class CidrError(ValueError):
    """Invalid CIDR input."""


def describe_cidr(cidr: str) -> dict[str, object]:
    try:
        net = ipaddress.IPv4Network(cidr.strip(), strict=False)
    except ValueError as err:
        raise CidrError(f"invalid IPv4 CIDR: {err}") from err
    hosts = net.num_addresses
    if hosts <= 2:
        first_host = str(net.network_address)
        last_host = str(net.broadcast_address)
        usable = hosts
    else:
        first_host = str(net.network_address + 1)
        last_host = str(net.broadcast_address - 1)
        usable = hosts - 2
    return {
        "network": str(net.network_address),
        "broadcast": str(net.broadcast_address),
        "netmask": str(net.netmask),
        "first_host": first_host,
        "last_host": last_host,
        "usable_hosts": usable,
        "total_addresses": hosts,
    }

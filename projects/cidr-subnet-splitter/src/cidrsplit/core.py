"""Pure stdlib IPv4/IPv6 CIDR subnet splitter."""

from __future__ import annotations

import ipaddress


def split_subnet(cidr: str, new_prefix: int) -> dict:
    """Split ``cidr`` into smaller subnets of prefix length ``new_prefix``."""
    try:
        net = ipaddress.ip_network(cidr.strip(), strict=False)
    except ValueError as exc:
        raise ValueError(f"invalid CIDR: {cidr!r}") from exc

    if isinstance(new_prefix, bool) or not isinstance(new_prefix, int):
        raise TypeError("new_prefix must be an integer")
    if new_prefix <= net.prefixlen or new_prefix > net.max_prefixlen:
        raise ValueError(f"new_prefix must be between {net.prefixlen + 1} and {net.max_prefixlen}")

    subnet_count = 1 << (new_prefix - net.prefixlen)
    if subnet_count > 256:
        raise ValueError(f"split produces {subnet_count} subnets (max 256)")

    subnets = [
        {
            "cidr": str(sub),
            "network": str(sub.network_address),
            "broadcast": str(sub.broadcast_address),
            "num_addresses": int(sub.num_addresses),
        }
        for sub in net.subnets(new_prefix=new_prefix)
    ]
    hosts_per_subnet = subnets[0]["num_addresses"]
    return {
        "parent": str(net),
        "new_prefix": new_prefix,
        "subnet_count": subnet_count,
        "hosts_per_subnet": hosts_per_subnet,
        "subnets": subnets,
    }

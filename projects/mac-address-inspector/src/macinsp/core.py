"""Pure stdlib MAC address normalizer and inspector."""

from __future__ import annotations

import re

_HEX_12_RE = re.compile(r"^[0-9A-Fa-f]{12}$")


def inspect_mac(raw: str) -> dict:
    """Normalize a MAC address and inspect its IEEE 802 flags."""
    text = raw.strip()
    if not text:
        raise ValueError("MAC address must not be empty")

    bare = re.sub(r"[:\-.]", "", text)
    if not _HEX_12_RE.match(bare):
        raise ValueError(f"invalid MAC address: {raw!r}")

    upper = bare.upper()
    octets = [upper[i : i + 2] for i in range(0, 12, 2)]
    first_byte = int(octets[0], 16)

    return {
        "colon": ":".join(octets),
        "hyphen": "-".join(octets),
        "cisco": ".".join(upper[i : i + 4] for i in range(0, 12, 4)),
        "bare": upper,
        "oui": ":".join(octets[:3]),
        "is_multicast": bool(first_byte & 0x01),
        "is_locally_administered": bool(first_byte & 0x02),
        "is_broadcast": upper == "FFFFFFFFFFFF",
    }

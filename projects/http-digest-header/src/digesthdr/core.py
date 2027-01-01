"""Core logic for computing HTTP Digest headers."""

from __future__ import annotations

import base64
import hashlib
from typing import Any

ALGO_MAP = {
    "sha-256": ("SHA-256", "sha256"),
    "sha-512": ("SHA-512", "sha512"),
}


def compute_digest_header(content: str, algorithm: str = "sha-256") -> dict[str, Any]:
    """Compute an HTTP Digest header using SHA-256 or SHA-512."""
    key = algorithm.strip().lower()
    if key not in ALGO_MAP:
        msg = f"Unsupported algorithm: {algorithm!r}. Choose from: sha-256, sha-512."
        raise ValueError(msg)

    label, hashlib_name = ALGO_MAP[key]
    data = content.encode()
    digest = hashlib.new(hashlib_name, data).digest()
    digest_b64 = base64.b64encode(digest).decode("ascii")
    return {
        "header": f"{label}={digest_b64}",
        "algorithm": key,
        "digest_b64": digest_b64,
        "bytes": len(data),
    }

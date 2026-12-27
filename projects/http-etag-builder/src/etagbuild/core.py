"""Core logic for generating HTTP ETag headers."""

from __future__ import annotations

import hashlib
from typing import Any

VALID_ALGORITHMS = {"md5", "sha1", "sha256"}


def build_etag(content: str, weak: bool = False, algorithm: str = "sha256") -> dict[str, Any]:
    """Build a strong or weak HTTP ETag header from content."""
    algo = algorithm.strip().lower()
    if algo not in VALID_ALGORITHMS:
        msg = f"Invalid algorithm '{algorithm}'. Choose from: md5, sha1, sha256."
        raise ValueError(msg)

    digest = hashlib.new(algo, content.encode()).hexdigest()
    etag = f'W/"{digest}"' if weak else f'"{digest}"'
    return {
        "etag": etag,
        "digest": digest,
        "weak": weak,
        "algorithm": algo,
    }

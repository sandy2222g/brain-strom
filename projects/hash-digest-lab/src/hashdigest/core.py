"""Pure stdlib hash digest computation and constant-time verification."""

from __future__ import annotations

import hashlib
import hmac

ALGORITHMS = ("md5", "sha1", "sha256", "sha512", "blake2b")


def compute_digests(text: str, algorithm: str | None = None) -> dict:
    """Compute one or all supported hash digests for UTF-8 ``text``."""
    raw = text.encode("utf-8")
    if algorithm is not None:
        algo = algorithm.strip().lower()
        if algo not in ALGORITHMS:
            raise ValueError(f"unsupported algorithm: {algorithm!r}")
        targets = (algo,)
    else:
        targets = ALGORITHMS

    digests = {algo: hashlib.new(algo, raw).hexdigest() for algo in targets}
    return {"input_bytes": len(raw), "digests": digests}


def verify_digest(text: str, expected_hex: str, algorithm: str = "sha256") -> dict:
    """Verify ``text`` against ``expected_hex`` using ``hmac.compare_digest``."""
    algo = algorithm.strip().lower()
    if algo not in ALGORITHMS:
        raise ValueError(f"unsupported algorithm: {algorithm!r}")
    actual = hashlib.new(algo, text.encode("utf-8")).hexdigest()
    expected = expected_hex.strip().lower()
    return {
        "matched": hmac.compare_digest(actual, expected),
        "algorithm": algo,
        "actual": actual,
    }

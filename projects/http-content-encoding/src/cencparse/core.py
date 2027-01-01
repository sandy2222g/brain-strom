"""Core logic for parsing HTTP Content-Encoding headers."""

from __future__ import annotations

from typing import Any

KNOWN_ENCODINGS = {"gzip", "br", "deflate", "zstd", "compress", "identity"}
COMPRESSED_ENCODINGS = KNOWN_ENCODINGS - {"identity"}


def parse_content_encoding(header: str) -> dict[str, Any]:
    """Parse an HTTP Content-Encoding header into codings, compression flag, and unknowns."""
    if not isinstance(header, str) or not header.strip():
        msg = "Content-Encoding header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("content-encoding:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Content-Encoding header must contain at least one encoding."
        raise ValueError(msg)

    encodings: list[str] = []
    unknown: list[str] = []
    for part in raw.split(","):
        token = part.strip().lower()
        if not token:
            continue
        encodings.append(token)
        if token not in KNOWN_ENCODINGS and token not in unknown:
            unknown.append(token)

    if not encodings:
        msg = "Content-Encoding header must contain at least one encoding."
        raise ValueError(msg)

    compressed = any(enc in COMPRESSED_ENCODINGS for enc in encodings)
    return {
        "encodings": encodings,
        "compressed": compressed,
        "unknown": unknown,
    }

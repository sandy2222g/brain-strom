"""Core logic for computing HTTP Content-Length header values."""

from __future__ import annotations

from typing import Any


def compute_content_length(text: str, encoding: str = "utf-8") -> dict[str, Any]:
    """Compute the byte length of text in the specified encoding."""
    clean_enc = encoding.strip() or "utf-8"
    try:
        encoded = text.encode(clean_enc)
    except (LookupError, UnicodeEncodeError) as exc:
        msg = f"Cannot encode text with encoding {clean_enc!r}: {exc}"
        raise ValueError(msg) from exc

    length = len(encoded)
    return {
        "content_length": length,
        "char_count": len(text),
        "encoding": clean_enc,
        "header": f"Content-Length: {length}",
    }

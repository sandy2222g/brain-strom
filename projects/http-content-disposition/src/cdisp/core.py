"""Core logic for building RFC 6266 Content-Disposition headers."""

from __future__ import annotations

import re
import unicodedata
from typing import Any
from urllib.parse import quote

VALID_KINDS = {"attachment", "inline"}


def _safe_ascii_filename(filename: str) -> str:
    folded = unicodedata.normalize("NFKD", filename).encode("ascii", "ignore").decode("ascii")
    cleaned = re.sub(r'["\\;\r\n]+', "_", folded).strip()
    return cleaned or "download"


def build_disposition(filename: str, kind: str = "attachment") -> dict[str, Any]:
    """Build an RFC 6266 Content-Disposition header value."""
    if kind not in VALID_KINDS:
        msg = f"Invalid kind '{kind}'. Choose from: attachment, inline."
        raise ValueError(msg)
    if not isinstance(filename, str) or not filename.strip():
        msg = "filename must be a non-empty string."
        raise ValueError(msg)

    raw_name = filename.strip()
    ascii_name = _safe_ascii_filename(raw_name)
    has_utf8 = any(ord(ch) > 127 for ch in raw_name)

    header = f'{kind}; filename="{ascii_name}"'
    if has_utf8:
        encoded = quote(raw_name, safe="")
        header = f"{header}; filename*=UTF-8''{encoded}"

    return {
        "header": header,
        "kind": kind,
        "ascii_filename": ascii_name,
        "has_utf8": has_utf8,
    }

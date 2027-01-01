"""Core logic for computing HTTP Content-MD5 headers."""

from __future__ import annotations

import base64
import hashlib
from typing import Any


def compute_content_md5(content: str) -> dict[str, Any]:
    """Compute base64 Content-MD5 and hex MD5 digest for UTF-8 content."""
    data = content.encode()
    digest = hashlib.md5(data).digest()
    content_md5 = base64.b64encode(digest).decode("ascii")
    return {
        "content_md5": content_md5,
        "hex_md5": digest.hex(),
        "header": f"Content-MD5: {content_md5}",
        "bytes": len(data),
    }

from __future__ import annotations

import re
from typing import Any

_IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)]*)\)")


def extract_md_images(text: str) -> dict[str, Any]:
    """Extract inline Markdown images ![alt](url) from text."""
    images = [
        {"alt": alt.strip(), "url": url.strip()}
        for alt, url in _IMAGE_RE.findall(text)
    ]
    return {"images": images, "count": len(images)}

from __future__ import annotations

import re
from typing import Any

_LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)]*)\)")


def extract_md_links(text: str) -> dict[str, Any]:
    """Extract inline Markdown links [label](url), excluding images ![alt](url)."""
    links = [
        {"label": label.strip(), "url": url.strip()}
        for label, url in _LINK_RE.findall(text)
    ]
    return {"links": links, "count": len(links)}

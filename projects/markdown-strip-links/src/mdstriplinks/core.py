from __future__ import annotations

import re

_IMAGE_RE = re.compile(r"!\[([^\]]*)\]\([^)]*\)")
_LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\([^)]*\)")


def strip_links(markdown_text: str, keep_images: bool = False) -> dict[str, str | int]:
    """Strip inline Markdown links and optionally images, retaining their display/alt text."""
    if not markdown_text:
        return {"output": "", "links_removed": 0, "images_removed": 0}

    output = markdown_text
    images_removed = 0
    if not keep_images:
        output, images_removed = _IMAGE_RE.subn(r"\1", output)

    output, links_removed = _LINK_RE.subn(r"\1", output)

    return {
        "output": output,
        "links_removed": links_removed,
        "images_removed": images_removed,
    }

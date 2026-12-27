"""Pure stdlib GitHub-Flavored Markdown callout builder."""

from __future__ import annotations

VALID_KINDS = ("note", "tip", "important", "warning", "caution")


def build_callout(kind: str, body: str, title: str = "") -> dict:
    """Format a GitHub alert blockquote for ``kind`` and ``body``."""
    norm_kind = kind.strip().lower()
    if norm_kind not in VALID_KINDS:
        raise ValueError(f"kind must be one of {list(VALID_KINDS)}")
    if not body.strip():
        raise ValueError("body must not be empty")

    lines = [f"> [!{norm_kind.upper()}]"]
    clean_title = title.strip()
    if clean_title:
        lines.append(f"> **{clean_title}**")
    for raw_line in body.splitlines():
        lines.append(f"> {raw_line}" if raw_line.strip() else ">")

    markdown = "\n".join(lines)
    return {
        "markdown": markdown,
        "kind": norm_kind,
        "lines": len(lines),
    }

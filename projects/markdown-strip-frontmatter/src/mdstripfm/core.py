from __future__ import annotations


def strip_frontmatter(text: str) -> dict[str, str | bool | int]:
    """Strip a leading YAML frontmatter block delimited by --- lines if present."""
    if not (text.startswith("---\n") or text.startswith("---\r\n")):
        return {"body": text, "stripped": False, "removed_lines": 0}

    lines = text.splitlines(keepends=True)
    for idx in range(1, len(lines)):
        if lines[idx].rstrip("\r\n") == "---":
            body = "".join(lines[idx + 1 :])
            return {
                "body": body,
                "stripped": True,
                "removed_lines": idx + 1,
            }

    return {"body": text, "stripped": False, "removed_lines": 0}

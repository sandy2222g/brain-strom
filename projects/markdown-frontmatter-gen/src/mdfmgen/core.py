"""Pure stdlib YAML frontmatter generator for Markdown."""

from __future__ import annotations


def _yaml_str(value: str) -> str:
    if any(ch in value for ch in (":", "#", '"', "'")) or value != value.strip():
        escaped = value.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return value


def generate_frontmatter(
    title: str,
    date: str = "",
    author: str = "",
    tags: list[str] | None = None,
    draft: bool = False,
    description: str = "",
) -> dict:
    """Generate a clean YAML frontmatter block for a Markdown document."""
    clean_title = title.strip()
    if not clean_title:
        raise ValueError("title must not be empty")

    lines = ["---", f"title: {_yaml_str(clean_title)}"]
    if date.strip():
        lines.append(f"date: {date.strip()}")
    if author.strip():
        lines.append(f"author: {_yaml_str(author.strip())}")
    clean_tags = [t.strip() for t in (tags or []) if t and t.strip()]
    if clean_tags:
        formatted_tags = ", ".join(_yaml_str(t) for t in clean_tags)
        lines.append(f"tags: [{formatted_tags}]")
    lines.append(f"draft: {'true' if draft else 'false'}")
    if description.strip():
        lines.append(f"description: {_yaml_str(description.strip())}")
    lines.append("---")

    frontmatter = "\n".join(lines)
    return {
        "frontmatter": frontmatter,
        "line_count": len(lines),
        "tag_count": len(clean_tags),
    }

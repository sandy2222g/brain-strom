from __future__ import annotations

import re


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9\s-]", "", text.lower().strip())
    return re.sub(r"[\s-]+", "-", s).strip("-") or "section"


def generate_toc(markdown: str) -> dict[str, object]:
    seen: dict[str, int] = {}
    lines: list[str] = []
    headings: list[dict[str, object]] = []
    in_code = False
    for raw in markdown.splitlines():
        if raw.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = re.match(r"^(#{1,6})\s+(.+?)\s*$", raw)
        if not m:
            continue
        level = len(m.group(1))
        title = m.group(2).strip()
        base = slugify(title)
        count = seen.get(base, 0)
        seen[base] = count + 1
        slug = base if count == 0 else f"{base}-{count}"
        indent = "  " * (level - 1)
        lines.append(f"{indent}- [{title}](#{slug})")
        headings.append({"level": level, "title": title, "slug": slug})
    return {"toc": "\n".join(lines), "headings": headings, "count": len(headings)}

"""Pure stdlib GFM Markdown table to JSON parser."""

from __future__ import annotations

import json
import re

_SEP_CELL_RE = re.compile(r"^:?-{3,}:?$")


def _split_row(line: str) -> list[str]:
    stripped = line.strip().removeprefix("|").removesuffix("|")
    return [cell.strip() for cell in stripped.split("|")]


def parse_markdown_table(markdown_text: str) -> dict:
    """Parse a GitHub-Flavored Markdown pipe table into JSON rows."""
    lines = [line for line in markdown_text.splitlines() if line.strip()]
    if len(lines) < 2:
        raise ValueError("markdown table must include a header row and separator row")

    headers = _split_row(lines[0])
    sep_cells = _split_row(lines[1])
    if not headers or len(sep_cells) != len(headers) or not all(_SEP_CELL_RE.match(c) for c in sep_cells):
        raise ValueError("invalid Markdown table separator row")

    rows: list[dict[str, str]] = []
    for line in lines[2:]:
        if "|" not in line:
            continue
        cells = _split_row(line)
        padded = cells + [""] * (len(headers) - len(cells))
        rows.append(dict(zip(headers, padded[: len(headers)], strict=True)))

    return {
        "headers": headers,
        "rows": rows,
        "row_count": len(rows),
        "json": json.dumps(rows, indent=2),
    }

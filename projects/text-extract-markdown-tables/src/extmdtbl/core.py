from __future__ import annotations

import re
from typing import Any

_SEP_CELL_RE = re.compile(r"^:?-{3,}:?$")


def _split_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def _is_separator_row(line: str, expected_cols: int) -> bool:
    if "|" not in line:
        return False
    cells = _split_row(line)
    return len(cells) == expected_cols and all(_SEP_CELL_RE.match(cell) for cell in cells)


def extract_md_tables(text: str) -> dict[str, Any]:
    """Extract GFM pipe tables from Markdown text."""
    lines = text.splitlines()
    tables: list[dict[str, Any]] = []
    i = 0

    while i + 1 < len(lines):
        header_line = lines[i].strip()
        sep_line = lines[i + 1].strip()
        if "|" in header_line:
            cols = len(_split_row(header_line))
            if cols >= 1 and _is_separator_row(sep_line, cols):
                table_lines = [header_line, sep_line]
                j = i + 2
                data_rows = 0
                while j < len(lines) and "|" in lines[j] and lines[j].strip():
                    table_lines.append(lines[j].strip())
                    data_rows += 1
                    j += 1
                tables.append(
                    {
                        "rows": data_rows,
                        "cols": cols,
                        "markdown": "\n".join(table_lines),
                    }
                )
                i = j
                continue
        i += 1

    return {"tables": tables, "count": len(tables)}

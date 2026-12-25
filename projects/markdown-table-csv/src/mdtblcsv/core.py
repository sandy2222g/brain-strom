from __future__ import annotations

import csv
import io
import re

_SEP_CELL_RE = re.compile(r"^:?-{3,}:?$")


def _split_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def md_table_to_csv(markdown_text: str) -> dict[str, str | int]:
    """Convert a GFM pipe table into CSV."""
    if not isinstance(markdown_text, str):
        raise ValueError("Input must be a string.")

    lines = [line.strip() for line in markdown_text.splitlines() if line.strip()]
    if len(lines) < 2:
        raise ValueError("Markdown table must have at least a header and separator row.")

    if "|" not in lines[0] or "|" not in lines[1]:
        raise ValueError("Invalid Markdown table: missing pipe delimiters.")

    header = _split_row(lines[0])
    separator = _split_row(lines[1])

    if len(separator) != len(header) or not all(_SEP_CELL_RE.match(cell) for cell in separator):
        raise ValueError("Invalid Markdown table separator row.")

    cols = len(header)
    data_rows: list[list[str]] = []
    for line in lines[2:]:
        if "|" not in line:
            break
        cells = _split_row(line)
        if len(cells) < cols:
            cells.extend([""] * (cols - len(cells)))
        elif len(cells) > cols:
            cells = cells[:cols]
        data_rows.append(cells)

    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(data_rows)

    return {
        "csv": buf.getvalue(),
        "rows": len(data_rows),
        "cols": cols,
    }

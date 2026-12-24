"""Pure stdlib helpers to parse delimited text and render GFM tables."""

from __future__ import annotations

import csv
import io

_VALID_ALIGNMENTS = {
    "left": "---",
    "center": ":---:",
    "right": "---:",
}


def _detect_delimiter(lines: list[str]) -> str:
    sample = lines[0]
    for candidate in ("|", "\t", ","):
        if candidate in sample:
            return candidate
    return ","


def parse_rows(raw_text: str, delimiter: str | None = None) -> list[list[str]]:
    """Parse CSV, TSV, or pipe-separated text into rows of trimmed cells."""
    lines = [line for line in raw_text.splitlines() if line.strip()]
    if not lines:
        raise ValueError("input must contain at least one non-empty row")

    delim = delimiter if delimiter is not None else _detect_delimiter(lines)
    rows: list[list[str]] = []
    for line in lines:
        if delim == "|":
            stripped = line.strip()
            stripped = stripped.removeprefix("|")
            stripped = stripped.removesuffix("|")
            cells = [cell.strip() for cell in stripped.split("|")]
        else:
            parsed = next(csv.reader(io.StringIO(line), delimiter=delim))
            cells = [cell.strip() for cell in parsed]
        rows.append(cells)
    return rows


def _escape_cell(value: str) -> str:
    return value.replace("|", "\\|")


def format_table(raw_text: str, align: str = "left") -> str:
    """Format delimited text as a padded GitHub-Flavored Markdown table."""
    if align not in _VALID_ALIGNMENTS:
        raise ValueError(f"align must be one of {sorted(_VALID_ALIGNMENTS)}")

    rows = parse_rows(raw_text)
    col_count = max(len(row) for row in rows)
    normalized = [
        [_escape_cell(cell) for cell in row] + [""] * (col_count - len(row))
        for row in rows
    ]

    widths = [
        max(3, *(len(row[col]) for row in normalized))
        for col in range(col_count)
    ]

    def _render_row(cells: list[str]) -> str:
        padded = [cell.ljust(widths[i]) for i, cell in enumerate(cells)]
        return "| " + " | ".join(padded) + " |"

    sep_token = _VALID_ALIGNMENTS[align]
    separators: list[str] = []
    for width in widths:
        if align == "center":
            separators.append(":" + "-" * max(1, width - 2) + ":")
        elif align == "right":
            separators.append("-" * max(2, width - 1) + ":")
        else:
            separators.append(sep_token.ljust(width, "-"))

    out = [_render_row(normalized[0]), "| " + " | ".join(separators) + " |"]
    for row in normalized[1:]:
        out.append(_render_row(row))
    return "\n".join(out)

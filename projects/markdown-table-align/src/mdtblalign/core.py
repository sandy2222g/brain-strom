from __future__ import annotations

import re

_SEP_CELL_RE = re.compile(r"^(:?)-{3,}(:?)$")


def _split_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def _format_separator(width: int, align: str) -> str:
    dash_count = max(width, 3)
    if align == "center":
        return f":{('-' * max(dash_count - 2, 3))}:"
    if align == "left":
        return f":{('-' * max(dash_count - 1, 3))}"
    if align == "right":
        return f"{('-' * max(dash_count - 1, 3))}:"
    return "-" * dash_count


def align_markdown_table(markdown_text: str) -> dict[str, str | int]:
    """Align a GFM pipe table while preserving left/center/right alignment markers."""
    if not isinstance(markdown_text, str):
        raise ValueError("Input must be a string.")

    lines = [line.strip() for line in markdown_text.splitlines() if line.strip()]
    if len(lines) < 2:
        raise ValueError("Markdown table must have at least a header and separator row.")

    if "|" not in lines[0] or "|" not in lines[1]:
        raise ValueError("Invalid Markdown table: missing pipe delimiters.")

    header = _split_row(lines[0])
    sep_cells = _split_row(lines[1])
    if len(sep_cells) != len(header):
        raise ValueError("Invalid Markdown table separator row.")

    alignments: list[str] = []
    for cell in sep_cells:
        match = _SEP_CELL_RE.match(cell)
        if not match:
            raise ValueError(f"Invalid separator cell: {cell!r}")
        left, right = match.groups()
        if left and right:
            alignments.append("center")
        elif left:
            alignments.append("left")
        elif right:
            alignments.append("right")
        else:
            alignments.append("none")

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

    all_rows = [header, *data_rows]
    widths = [max(max(len(r[i]) for r in all_rows), 3) for i in range(cols)]

    def format_data_row(row: list[str]) -> str:
        padded = [row[i].ljust(widths[i]) for i in range(cols)]
        return "| " + " | ".join(padded) + " |"

    sep_line = "| " + " | ".join(_format_separator(widths[i], alignments[i]) for i in range(cols))
    sep_line += " |"

    out_lines = [format_data_row(header), sep_line, *(format_data_row(r) for r in data_rows)]
    return {
        "markdown": "\n".join(out_lines),
        "rows": len(data_rows),
        "cols": cols,
    }

from __future__ import annotations

import csv
import io

_ALIASES = {
    "comma": ",",
    "tab": "\t",
    "semicolon": ";",
    "pipe": "|",
}


def _resolve_delimiter(delim: str) -> str:
    if not isinstance(delim, str) or not delim:
        raise ValueError("Delimiter cannot be empty.")
    lowered = delim.lower()
    if lowered in _ALIASES:
        return _ALIASES[lowered]
    if len(delim) == 1:
        return delim
    raise ValueError(f"Invalid delimiter: {delim!r}. Use a single character or named alias.")


def convert_delimiter(
    text: str,
    from_delim: str = ",",
    to_delim: str = "\t",
) -> dict[str, str | int]:
    """Convert delimited text from one delimiter to another, preserving quoted fields."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Input text cannot be empty.")

    src = _resolve_delimiter(from_delim)
    dst = _resolve_delimiter(to_delim)

    rows = [row for row in csv.reader(io.StringIO(text), delimiter=src) if row]
    if not rows:
        raise ValueError("Input contains no rows.")

    cols = max(len(row) for row in rows)
    buf = io.StringIO()
    writer = csv.writer(buf, delimiter=dst, lineterminator="\n")
    writer.writerows(rows)

    return {
        "output": buf.getvalue(),
        "rows": len(rows),
        "cols": cols,
    }

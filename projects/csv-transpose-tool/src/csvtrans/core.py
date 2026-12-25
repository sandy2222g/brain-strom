from __future__ import annotations

import csv
import io


def transpose_csv(csv_text: str) -> dict[str, str | int]:
    """Transpose CSV rows and columns, padding ragged rows with empty strings."""
    if not isinstance(csv_text, str) or not csv_text.strip():
        raise ValueError("CSV input cannot be empty.")

    rows = [row for row in csv.reader(io.StringIO(csv_text)) if row]
    if not rows:
        raise ValueError("CSV input contains no rows.")

    original_rows = len(rows)
    original_cols = max(len(row) for row in rows)
    padded = [row + [""] * (original_cols - len(row)) for row in rows]
    transposed = [list(col) for col in zip(*padded, strict=True)]

    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerows(transposed)

    return {
        "csv": buf.getvalue(),
        "original_rows": original_rows,
        "original_cols": original_cols,
        "rows": original_cols,
        "cols": original_rows,
    }

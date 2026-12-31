from __future__ import annotations

import csv
import io
from typing import Any


def count_csv(csv_text: str, has_header: bool = True) -> dict[str, Any]:
    """Count total rows, data rows, columns, and headers in CSV text."""
    if not isinstance(csv_text, str) or not csv_text.strip():
        raise ValueError("CSV input cannot be empty.")

    rows = [row for row in csv.reader(io.StringIO(csv_text)) if row]
    if not rows:
        raise ValueError("CSV input contains no rows.")

    cols = max(len(r) for r in rows)
    headers = list(rows[0]) if has_header else []
    data_rows = len(rows) - 1 if has_header else len(rows)

    return {
        "rows": len(rows),
        "data_rows": data_rows,
        "cols": cols,
        "headers": headers,
    }

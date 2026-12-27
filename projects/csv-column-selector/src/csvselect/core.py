"""Pure stdlib CSV column selector and reorderer."""

from __future__ import annotations

import csv
import io


def select_columns(csv_text: str, columns: list[str]) -> dict:
    """Select and reorder ``columns`` from ``csv_text``."""
    stripped = csv_text.strip()
    if not stripped:
        raise ValueError("csv_text must not be empty")

    requested = [c.strip() for c in columns if c and c.strip()]
    if not requested:
        raise ValueError("columns must contain at least one column name")

    reader = csv.DictReader(io.StringIO(stripped))
    if not reader.fieldnames:
        raise ValueError("csv_text must include a header row")

    available = [f for f in reader.fieldnames if f is not None]
    missing = [col for col in requested if col not in available]
    if missing:
        raise ValueError(f"unknown column(s): {', '.join(missing)}")

    rows = list(reader)
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=requested, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({col: row.get(col, "") for col in requested})

    return {
        "csv": buf.getvalue().rstrip("\n"),
        "rows": len(rows),
        "selected_columns": requested,
        "available_columns": available,
    }

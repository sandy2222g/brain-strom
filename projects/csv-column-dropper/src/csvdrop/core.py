from __future__ import annotations

import csv
import io
from typing import Any


def drop_columns(csv_text: str, columns: list[str]) -> dict[str, Any]:
    """Drop specified columns from CSV text."""
    if not isinstance(csv_text, str) or not csv_text.strip():
        raise ValueError("CSV input cannot be empty.")

    reader = csv.DictReader(io.StringIO(csv_text))
    if not reader.fieldnames:
        raise ValueError("CSV input is missing a header row.")

    all_cols = [c for c in reader.fieldnames if c is not None]
    to_drop = [c.strip() for c in columns if c.strip()]
    unknown = [c for c in to_drop if c not in all_cols]
    if unknown:
        raise ValueError(f"Unknown column(s): {', '.join(unknown)}")

    drop_set = set(to_drop)
    remaining = [c for c in all_cols if c not in drop_set]
    if not remaining:
        raise ValueError("Cannot drop all columns from CSV.")

    rows = list(reader)
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=remaining, extrasaction="ignore", lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow(row)

    return {
        "csv": buf.getvalue(),
        "dropped": [c for c in all_cols if c in drop_set],
        "remaining": remaining,
        "rows": len(rows),
    }

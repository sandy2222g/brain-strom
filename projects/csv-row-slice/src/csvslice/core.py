from __future__ import annotations

import csv
import io


def slice_csv(csv_text: str, offset: int = 0, limit: int = 10) -> dict[str, str | int]:
    """Slice CSV data rows using offset and limit, always preserving the header row."""
    if not isinstance(csv_text, str) or not csv_text.strip():
        raise ValueError("CSV input cannot be empty.")
    if offset < 0:
        raise ValueError("offset must be >= 0.")
    if limit < 1:
        raise ValueError("limit must be >= 1.")

    rows = [row for row in csv.reader(io.StringIO(csv_text)) if row]
    if not rows:
        raise ValueError("CSV input contains no rows.")

    header = rows[0]
    data_rows = rows[1:]
    sliced = data_rows[offset : offset + limit]

    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(sliced)

    return {
        "csv": buf.getvalue(),
        "total_data_rows": len(data_rows),
        "returned_rows": len(sliced),
        "offset": offset,
        "limit": limit,
    }

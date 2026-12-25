from __future__ import annotations

import csv
import io
from typing import Any


def rename_headers(csv_text: str, mapping: dict[str, str]) -> dict[str, Any]:
    """Rename CSV header columns according to mapping, rejecting duplicate resulting headers."""
    if not isinstance(csv_text, str) or not csv_text.strip():
        raise ValueError("CSV input cannot be empty.")

    rows = [row for row in csv.reader(io.StringIO(csv_text)) if row]
    if not rows:
        raise ValueError("CSV input contains no rows.")

    old_headers = rows[0]
    new_headers: list[str] = []
    renamed_count = 0

    for col in old_headers:
        if col in mapping:
            target = mapping[col]
            if target != col:
                renamed_count += 1
            new_headers.append(target)
        else:
            new_headers.append(col)

    if len(set(new_headers)) != len(new_headers):
        raise ValueError(f"Duplicate resulting header names: {new_headers!r}")

    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(new_headers)
    writer.writerows(rows[1:])

    return {
        "csv": buf.getvalue(),
        "old_headers": old_headers,
        "new_headers": new_headers,
        "renamed_count": renamed_count,
    }

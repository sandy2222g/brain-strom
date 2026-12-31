from __future__ import annotations

import csv
import io
from typing import Any


def merge_columns(
    csv_text: str,
    columns: list[str],
    new_column: str,
    separator: str = " ",
    drop_originals: bool = False,
) -> dict[str, Any]:
    """Merge selected CSV columns into a new column with the given separator."""
    if not isinstance(csv_text, str) or not csv_text.strip():
        raise ValueError("CSV input cannot be empty.")
    target = new_column.strip()
    if not target:
        raise ValueError("new_column cannot be empty.")

    selected = [c.strip() for c in columns if c.strip()]
    if not selected:
        raise ValueError("At least one column must be selected.")

    reader = csv.DictReader(io.StringIO(csv_text))
    if not reader.fieldnames:
        raise ValueError("CSV input is missing a header row.")

    all_cols = [c for c in reader.fieldnames if c is not None]
    unknown = [c for c in selected if c not in all_cols]
    if unknown:
        raise ValueError(f"Unknown column(s): {', '.join(unknown)}")

    selected_set = set(selected)
    out_cols = [c for c in all_cols if not (drop_originals and c in selected_set)]
    if target not in out_cols:
        out_cols.append(target)

    rows = list(reader)
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=out_cols, extrasaction="ignore", lineterminator="\n")
    writer.writeheader()
    for row in rows:
        merged_value = separator.join(row.get(c, "") or "" for c in selected)
        out_row = {c: row.get(c, "") for c in out_cols}
        out_row[target] = merged_value
        writer.writerow(out_row)

    return {
        "csv": buf.getvalue(),
        "rows": len(rows),
        "columns": out_cols,
    }

"""Core logic for filtering CSV rows by column predicates."""

from __future__ import annotations

import csv
import io
from typing import Any

VALID_OPS = {"equals", "contains", "startswith", "gt", "lt"}


def filter_csv(csv_text: str, column: str, op: str, value: str) -> dict[str, Any]:
    """Filter CSV rows matching a column predicate."""
    if op not in VALID_OPS:
        msg = f"Invalid op '{op}'. Choose from: {', '.join(sorted(VALID_OPS))}."
        raise ValueError(msg)
    if not csv_text.strip():
        msg = "CSV text must not be empty."
        raise ValueError(msg)

    reader = csv.DictReader(io.StringIO(csv_text))
    if not reader.fieldnames:
        msg = "CSV text must include a header row."
        raise ValueError(msg)
    if column not in reader.fieldnames:
        msg = f"Column {column!r} not found in CSV headers: {reader.fieldnames}"
        raise ValueError(msg)

    columns = list(reader.fieldnames)
    rows = list(reader)
    matched: list[dict[str, str]] = []

    target_num: float | None = None
    if op in {"gt", "lt"}:
        try:
            target_num = float(value)
        except ValueError as exc:
            msg = f"Numeric value required for op '{op}', got {value!r}."
            raise ValueError(msg) from exc

    for row in rows:
        cell = (row.get(column) or "").strip()
        if op == "equals":
            ok = cell == value
        elif op == "contains":
            ok = value.lower() in cell.lower()
        elif op == "startswith":
            ok = cell.lower().startswith(value.lower())
        else:
            try:
                cell_num = float(cell)
            except ValueError:
                ok = False
            else:
                ok = cell_num > target_num if op == "gt" else cell_num < target_num
        if ok:
            matched.append(row)

    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    writer.writerows(matched)

    return {
        "csv": buf.getvalue().rstrip("\n"),
        "matched_rows": len(matched),
        "total_rows": len(rows),
        "columns": columns,
    }

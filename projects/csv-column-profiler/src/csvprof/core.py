"""Pure stdlib CSV column profiler."""

from __future__ import annotations

import csv
import io
import statistics


def _infer_column_stats(name: str, values: list[str]) -> dict:
    non_null_vals = [v for v in values if v != ""]
    nulls = len(values) - len(non_null_vals)
    unique = len(set(non_null_vals))

    if not non_null_vals:
        return {
            "name": name,
            "non_null": 0,
            "nulls": nulls,
            "unique": 0,
            "inferred_type": "empty",
        }

    int_vals: list[int] = []
    is_int = True
    for v in non_null_vals:
        try:
            int_vals.append(int(v))
        except ValueError:
            is_int = False
            break
    if is_int:
        return {
            "name": name,
            "non_null": len(non_null_vals),
            "nulls": nulls,
            "unique": unique,
            "inferred_type": "integer",
            "min": min(int_vals),
            "max": max(int_vals),
            "mean": round(statistics.fmean(int_vals), 4),
        }

    float_vals: list[float] = []
    is_float = True
    for v in non_null_vals:
        try:
            float_vals.append(float(v))
        except ValueError:
            is_float = False
            break
    if is_float:
        return {
            "name": name,
            "non_null": len(non_null_vals),
            "nulls": nulls,
            "unique": unique,
            "inferred_type": "float",
            "min": min(float_vals),
            "max": max(float_vals),
            "mean": round(statistics.fmean(float_vals), 4),
        }

    return {
        "name": name,
        "non_null": len(non_null_vals),
        "nulls": nulls,
        "unique": unique,
        "inferred_type": "string",
    }


def profile_csv(csv_text: str) -> dict:
    """Profile each column of ``csv_text`` using ``csv.DictReader``."""
    stripped = csv_text.strip()
    if not stripped:
        raise ValueError("csv_text must not be empty")

    reader = csv.DictReader(io.StringIO(stripped))
    if not reader.fieldnames or all(not (f or "").strip() for f in reader.fieldnames):
        raise ValueError("csv_text must include a header row")

    rows = list(reader)
    columns = []
    for name in reader.fieldnames:
        col_values = [(row.get(name) or "").strip() for row in rows]
        columns.append(_infer_column_stats(name, col_values))

    return {"rows": len(rows), "columns": columns}

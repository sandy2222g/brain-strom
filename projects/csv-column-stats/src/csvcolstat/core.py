"""Core logic for computing summary statistics on a CSV column."""

from __future__ import annotations

import csv
import io
import math
import statistics
from collections import Counter
from typing import Any


def column_stats(csv_text: str, column: str) -> dict[str, Any]:
    """Compute numeric or categorical summary stats for a single CSV column."""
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

    values: list[str] = []
    nulls = 0
    for row in reader:
        raw = row.get(column)
        if raw is None or raw.strip() == "":
            nulls += 1
        else:
            values.append(raw.strip())

    result: dict[str, Any] = {
        "column": column,
        "non_null": len(values),
        "nulls": nulls,
        "unique": len(set(values)),
    }

    if not values:
        result["numeric"] = False
        result["top_values"] = []
        return result

    nums: list[float] = []
    all_numeric = True
    for val in values:
        try:
            num = float(val)
        except ValueError:
            all_numeric = False
            break
        if not math.isfinite(num):
            all_numeric = False
            break
        nums.append(num)

    if all_numeric:
        result.update(
            {
                "numeric": True,
                "sum": round(sum(nums), 4),
                "mean": round(statistics.mean(nums), 4),
                "median": round(statistics.median(nums), 4),
                "min": round(min(nums), 4),
                "max": round(max(nums), 4),
            }
        )
    else:
        counts = Counter(values).most_common(10)
        result["numeric"] = False
        result["top_values"] = [{"value": val, "count": cnt} for val, cnt in counts]

    return result

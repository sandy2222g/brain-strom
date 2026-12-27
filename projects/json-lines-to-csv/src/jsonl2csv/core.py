from __future__ import annotations

import csv
import io
import json
from typing import Any


def convert_jsonl_to_csv(raw_text: str) -> dict[str, str | int | list[str]]:
    """Convert JSONL (one JSON object per line) into CSV with unioned first-seen columns."""
    if not isinstance(raw_text, str):
        raise ValueError("Input must be a string.")

    records: list[dict[str, Any]] = []
    columns: list[str] = []
    seen_columns: set[str] = set()

    for line_no, line in enumerate(raw_text.splitlines(), start=1):
        stripped = line.strip()
        if not stripped:
            continue
        try:
            obj = json.loads(stripped)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON on line {line_no}: {exc.msg}") from exc
        if not isinstance(obj, dict):
            raise ValueError(f"Line {line_no} must be a JSON object.")
        for key in obj:
            if key not in seen_columns:
                seen_columns.add(key)
                columns.append(key)
        records.append(obj)

    if not records:
        raise ValueError("Input contains no JSON objects.")

    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    for record in records:
        writer.writerow(record)

    return {
        "csv": buf.getvalue(),
        "rows": len(records),
        "columns": columns,
    }

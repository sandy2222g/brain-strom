"""Pure stdlib CSV to JSON array converter."""

from __future__ import annotations

import csv
import io
import json
from typing import Any


def _cast(value: str | None) -> Any:
    if value is None:
        return None
    text = value.strip()
    if text == "":
        return None
    lower = text.lower()
    if lower == "true":
        return True
    if lower == "false":
        return False
    try:
        return int(text)
    except ValueError:
        pass
    try:
        return float(text)
    except ValueError:
        return text


def convert_csv(
    csv_text: str,
    infer_types: bool = True,
    indent: int = 2,
) -> dict:
    """Convert CSV text to a JSON array of row objects."""
    if isinstance(indent, bool) or not isinstance(indent, int) or indent < 0 or indent > 8:
        raise ValueError("indent must be an integer between 0 and 8")

    stripped = csv_text.strip()
    if not stripped:
        raise ValueError("csv_text must not be empty")

    reader = csv.DictReader(io.StringIO(stripped))
    if not reader.fieldnames:
        raise ValueError("csv_text must include a header row")

    columns = [col for col in reader.fieldnames if col is not None]
    records: list[dict[str, Any]] = []
    for row in reader:
        if infer_types:
            records.append({col: _cast(row.get(col)) for col in columns})
        else:
            records.append({col: (row.get(col) or "") for col in columns})

    rendered = json.dumps(records, indent=indent if indent > 0 else None)
    return {
        "json": rendered,
        "rows": len(records),
        "columns": columns,
        "records": records,
    }

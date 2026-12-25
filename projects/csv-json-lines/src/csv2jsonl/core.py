from __future__ import annotations

import csv
import io
import json


def csv_to_jsonl(csv_text: str) -> dict[str, str | int | list[str]]:
    """Convert CSV text into JSON Lines (one JSON object per line)."""
    if not isinstance(csv_text, str) or not csv_text.strip():
        raise ValueError("CSV input cannot be empty.")

    reader = csv.DictReader(io.StringIO(csv_text))
    if not reader.fieldnames:
        raise ValueError("CSV input is missing a header row.")

    columns = [col for col in reader.fieldnames if col is not None]
    lines: list[str] = []
    for row in reader:
        lines.append(json.dumps(row, ensure_ascii=False))

    return {
        "jsonl": "\n".join(lines) + ("\n" if lines else ""),
        "rows": len(lines),
        "columns": columns,
    }

"""Pure stdlib JSON Lines (JSONL/NDJSON) parser."""

from __future__ import annotations

import json
from typing import Any


def parse_jsonl(raw_text: str) -> dict:
    """Parse newline-delimited JSON records and collect per-line errors."""
    records: list[Any] = []
    errors: list[dict[str, Any]] = []
    key_set: set[str] = set()

    for line_no, raw_line in enumerate(raw_text.splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append({"line": line_no, "error": str(exc)})
            continue
        records.append(item)
        if isinstance(item, dict):
            key_set.update(str(k) for k in item)

    return {
        "valid_count": len(records),
        "error_count": len(errors),
        "keys": sorted(key_set),
        "records": records,
        "errors": errors,
        "json_array": json.dumps(records, indent=2),
    }

"""Pure stdlib CSV row deduplicator."""

from __future__ import annotations

import csv
import io


def deduplicate_csv(
    csv_text: str,
    key_columns: list[str] | None = None,
    ignore_case: bool = False,
) -> dict:
    """Keep the first occurrence of each row (or key-column tuple) in CSV text."""
    stripped = csv_text.strip()
    if not stripped:
        raise ValueError("csv_text must not be empty")

    reader = csv.DictReader(io.StringIO(stripped))
    if not reader.fieldnames:
        raise ValueError("csv_text must include a header row")

    available = [f for f in reader.fieldnames if f is not None]
    keys = [c.strip() for c in (key_columns or []) if c and c.strip()]
    if keys:
        missing = [c for c in keys if c not in available]
        if missing:
            raise ValueError(f"unknown key column(s): {', '.join(missing)}")
    else:
        keys = available

    rows = list(reader)
    seen: set[tuple[str, ...]] = set()
    kept: list[dict[str, str]] = []
    for row in rows:
        raw_vals = tuple((row.get(k) or "") for k in keys)
        norm_vals = tuple(v.lower() for v in raw_vals) if ignore_case else raw_vals
        if norm_vals in seen:
            continue
        seen.add(norm_vals)
        kept.append({col: row.get(col, "") for col in available})

    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=available, lineterminator="\n")
    writer.writeheader()
    writer.writerows(kept)

    return {
        "csv": buf.getvalue().rstrip("\n"),
        "original_rows": len(rows),
        "unique_rows": len(kept),
        "removed_rows": len(rows) - len(kept),
    }

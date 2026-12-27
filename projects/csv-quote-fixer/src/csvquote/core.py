from __future__ import annotations

import csv
import io

_MODES = {
    "minimal": csv.QUOTE_MINIMAL,
    "all": csv.QUOTE_ALL,
    "nonnumeric": csv.QUOTE_NONNUMERIC,
}


def requote_csv(csv_text: str, mode: str = "minimal") -> dict[str, str | int]:
    """Re-quote a CSV document using minimal, all, or nonnumeric quoting."""
    if mode not in _MODES:
        raise ValueError(
            f"Unsupported mode: {mode!r}. Expected one of: {', '.join(sorted(_MODES))}."
        )
    if not isinstance(csv_text, str) or not csv_text.strip():
        raise ValueError("CSV input cannot be empty.")

    rows = [row for row in csv.reader(io.StringIO(csv_text)) if row]
    if not rows:
        raise ValueError("CSV input contains no rows.")

    converted_rows: list[list[str | float]] = []
    if mode == "nonnumeric":
        for row in rows:
            parsed: list[str | float] = []
            for cell in row:
                try:
                    num = float(cell)
                except ValueError:
                    parsed.append(cell)
                else:
                    parsed.append(int(num) if cell.strip().isdigit() else num)
            converted_rows.append(parsed)
    else:
        converted_rows = [list(row) for row in rows]

    buf = io.StringIO()
    writer = csv.writer(buf, quoting=_MODES[mode], lineterminator="\n")
    writer.writerows(converted_rows)

    return {
        "csv": buf.getvalue(),
        "rows": len(rows),
        "mode": mode,
    }

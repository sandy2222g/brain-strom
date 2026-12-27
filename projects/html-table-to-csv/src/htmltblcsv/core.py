"""Pure stdlib HTML table extractor and CSV converter."""

from __future__ import annotations

import csv
import io
from html.parser import HTMLParser


class _TableParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.tables: list[list[list[str]]] = []
        self._in_table = False
        self._in_row = False
        self._in_cell = False
        self._current_table: list[list[str]] = []
        self._current_row: list[str] = []
        self._current_cell: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t == "table":
            self._in_table = True
            self._current_table = []
        elif t == "tr" and self._in_table:
            self._in_row = True
            self._current_row = []
        elif t in {"td", "th"} and self._in_row:
            self._in_cell = True
            self._current_cell = []

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in {"td", "th"} and self._in_cell:
            self._in_cell = False
            self._current_row.append(" ".join("".join(self._current_cell).split()))
        elif t == "tr" and self._in_row:
            self._in_row = False
            if self._current_row:
                self._current_table.append(self._current_row)
        elif t == "table" and self._in_table:
            self._in_table = False
            self.tables.append(self._current_table)

    def handle_data(self, data: str) -> None:
        if self._in_cell:
            self._current_cell.append(data)


def extract_tables(html_text: str) -> dict:
    """Extract all HTML ``<table>`` elements and render each as CSV."""
    if not html_text.strip():
        raise ValueError("html_text must not be empty")

    parser = _TableParser()
    parser.feed(html_text)

    tables: list[dict] = []
    for raw_rows in parser.tables:
        buf = io.StringIO()
        writer = csv.writer(buf, lineterminator="\n")
        for row in raw_rows:
            writer.writerow(row)
        cols = max((len(r) for r in raw_rows), default=0)
        tables.append(
            {
                "rows": len(raw_rows),
                "cols": cols,
                "data": raw_rows,
                "csv": buf.getvalue().rstrip("\n"),
            }
        )

    return {"table_count": len(tables), "tables": tables}

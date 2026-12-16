"""In-memory SQLite workbench, schema inspector, and query-plan analyzer."""

from __future__ import annotations

import sqlite3
import time
from typing import Any

SEED_SQL = """
CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    tier TEXT NOT NULL
);
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL
);
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(id),
    product_id INTEGER NOT NULL REFERENCES products(id),
    qty INTEGER NOT NULL,
    created_at TEXT NOT NULL
);
INSERT INTO customers VALUES (1, 'Ada Lovelace', 'pro'), (2, 'Alan Turing', 'pro'), (3, 'Grace Hopper', 'free');
INSERT INTO products VALUES (1, 'Mechanical Keyboard', 'hardware', 129.0), (2, 'USB-C Dock', 'hardware', 79.0), (3, 'Cloud Credits', 'service', 25.0);
INSERT INTO orders VALUES (1, 1, 1, 2, '2026-11-01'), (2, 1, 3, 4, '2026-11-03'), (3, 2, 2, 1, '2026-11-05'), (4, 3, 3, 1, '2026-11-06');
"""


class SqlError(ValueError):
    """Raised for invalid or unsafe SQL queries."""


def _connect() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.executescript(SEED_SQL)
    return conn


def _check_readonly(sql: str) -> str:
    cleaned = sql.strip().rstrip(";")
    if not cleaned:
        raise SqlError("query must not be empty")
    first = cleaned.split()[0].upper()
    if first not in {"SELECT", "WITH", "EXPLAIN", "PRAGMA"}:
        raise SqlError("only read-only SELECT, WITH, EXPLAIN, or PRAGMA queries are allowed")
    return cleaned


def run_query(sql: str, limit: int = 200) -> dict[str, Any]:
    cleaned = _check_readonly(sql)
    conn = _connect()
    try:
        t0 = time.perf_counter()
        cur = conn.execute(cleaned)
        cols = [d[0] for d in cur.description] if cur.description else []
        rows = [list(r) for r in cur.fetchmany(limit)]
        elapsed_ms = round((time.perf_counter() - t0) * 1000, 3)
        return {"columns": cols, "rows": rows, "row_count": len(rows), "elapsed_ms": elapsed_ms}
    except sqlite3.Error as err:
        raise SqlError(str(err)) from err
    finally:
        conn.close()


def explain_query(sql: str) -> list[dict[str, Any]]:
    cleaned = _check_readonly(sql)
    if cleaned.upper().startswith("EXPLAIN"):
        raise SqlError("pass a SELECT/WITH query to explain")
    conn = _connect()
    try:
        cur = conn.execute(f"EXPLAIN QUERY PLAN {cleaned}")
        return [{"id": r[0], "parent": r[1], "notused": r[2], "detail": r[3]} for r in cur.fetchall()]
    except sqlite3.Error as err:
        raise SqlError(str(err)) from err
    finally:
        conn.close()


def inspect_schema() -> list[dict[str, Any]]:
    conn = _connect()
    try:
        tables = [
            r[0]
            for r in conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
            ).fetchall()
        ]
        out: list[dict[str, Any]] = []
        for t in tables:
            cols = [
                {"name": r[1], "type": r[2], "notnull": bool(r[3]), "pk": bool(r[5])}
                for r in conn.execute(f"PRAGMA table_info({t})").fetchall()
            ]
            cnt = conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
            out.append({"table": t, "row_count": cnt, "columns": cols})
        return out
    finally:
        conn.close()

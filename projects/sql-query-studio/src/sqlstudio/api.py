"""FastAPI app for SQL Query Studio."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from sqlstudio.core import SqlError, explain_query, inspect_schema, run_query

ROOT = Path(__file__).resolve().parents[2]

SAMPLE_QUERIES = [
    {
        "label": "Revenue by customer",
        "sql": (
            "SELECT c.name, c.tier, SUM(o.qty * p.price) AS total_spent\n"
            "FROM orders o\n"
            "JOIN customers c ON c.id = o.customer_id\n"
            "JOIN products p ON p.id = o.product_id\n"
            "GROUP BY c.id\n"
            "ORDER BY total_spent DESC"
        ),
    },
    {
        "label": "Hardware orders",
        "sql": (
            "SELECT o.id, p.name, o.qty, o.created_at\n"
            "FROM orders o\n"
            "JOIN products p ON p.id = o.product_id\n"
            "WHERE p.category = 'hardware'"
        ),
    },
]


class QueryIn(BaseModel):
    sql: str = Field(min_length=1, max_length=4000)


app = FastAPI(title="SQL Query Studio", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/schema")
def schema() -> dict[str, Any]:
    return {"tables": inspect_schema(), "samples": SAMPLE_QUERIES}


@app.post("/query")
def query(body: QueryIn) -> dict[str, Any]:
    try:
        return run_query(body.sql)
    except SqlError as err:
        raise HTTPException(422, str(err)) from err


@app.post("/explain")
def explain(body: QueryIn) -> dict[str, Any]:
    try:
        return {"plan": explain_query(body.sql)}
    except SqlError as err:
        raise HTTPException(422, str(err)) from err


@app.get("/")
def index() -> FileResponse:
    p = ROOT / "static" / "index.html"
    if not p.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(p)

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from sqlfmtlite.core import format_sql

app = FastAPI(title="SQL Formatter Lite")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class FormatRequest(BaseModel):
    sql: str
    uppercase_keywords: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/format")
def format_endpoint(payload: FormatRequest) -> dict:
    try:
        return format_sql(payload.sql, uppercase_keywords=payload.uppercase_keywords)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

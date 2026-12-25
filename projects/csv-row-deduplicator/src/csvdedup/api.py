from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from csvdedup.core import deduplicate_csv

app = FastAPI(title="CSV Row Deduplicator")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class DedupRequest(BaseModel):
    csv_text: str
    key_columns: list[str] | None = None
    ignore_case: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/dedup")
def dedup_endpoint(payload: DedupRequest) -> dict:
    try:
        return deduplicate_csv(
            payload.csv_text,
            key_columns=payload.key_columns,
            ignore_case=payload.ignore_case,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

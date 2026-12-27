from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from csvselect.core import select_columns

app = FastAPI(title="CSV Column Selector")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class SelectRequest(BaseModel):
    csv_text: str
    columns: list[str]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/select")
def select_endpoint(payload: SelectRequest) -> dict:
    try:
        return select_columns(payload.csv_text, payload.columns)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

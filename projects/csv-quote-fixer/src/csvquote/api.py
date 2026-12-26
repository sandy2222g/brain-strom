from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from csvquote.core import requote_csv

app = FastAPI(title="CSV Quote Fixer")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class RequoteRequest(BaseModel):
    csv_text: str
    mode: str = "minimal"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/requote")
def requote(payload: RequoteRequest) -> dict[str, str | int]:
    try:
        return requote_csv(payload.csv_text, mode=payload.mode)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

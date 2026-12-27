from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from colalign.core import align_columns

app = FastAPI(title="Text Column Aligner")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class AlignRequest(BaseModel):
    text: str
    delimiter: str = "="


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/align")
def align_endpoint(payload: AlignRequest) -> dict:
    try:
        return align_columns(payload.text, delimiter=payload.delimiter)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

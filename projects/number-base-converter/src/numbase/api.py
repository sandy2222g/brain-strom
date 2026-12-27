from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from numbase.core import convert_base

app = FastAPI(title="Number Base Converter")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class ConvertRequest(BaseModel):
    value: str
    from_base: int = 10
    to_base: int = 16


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/convert")
def convert_endpoint(payload: ConvertRequest) -> dict:
    try:
        return convert_base(payload.value, from_base=payload.from_base, to_base=payload.to_base)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from bytesize.core import convert_bytes

app = FastAPI(title="Byte Size Converter")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class ConvertRequest(BaseModel):
    value: float
    unit: str = "B"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/convert")
def convert_endpoint(payload: ConvertRequest) -> dict:
    try:
        return convert_bytes(payload.value, unit=payload.unit)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

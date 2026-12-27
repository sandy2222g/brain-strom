from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from httpdate.core import from_http_date, to_http_date

app = FastAPI(title="HTTP-Date Converter")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class ConvertRequest(BaseModel):
    value: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/to-http")
def convert_to_http(payload: ConvertRequest) -> dict[str, str | int]:
    try:
        return to_http_date(payload.value)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/from-http")
def convert_from_http(payload: ConvertRequest) -> dict[str, str | int]:
    try:
        return from_http_date(payload.value)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

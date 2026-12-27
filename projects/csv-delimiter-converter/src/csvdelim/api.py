from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from csvdelim.core import convert_delimiter

app = FastAPI(title="CSV Delimiter Converter")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class ConvertRequest(BaseModel):
    text: str
    from_delim: str = ","
    to_delim: str = "\t"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/convert")
def convert(payload: ConvertRequest) -> dict[str, str | int]:
    try:
        return convert_delimiter(
            payload.text,
            from_delim=payload.from_delim,
            to_delim=payload.to_delim,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

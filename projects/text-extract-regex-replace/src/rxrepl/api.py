"""FastAPI application for regex replacement."""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import regex_replace

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Regex Replacer")


class ReplaceRequest(BaseModel):
    text: str
    pattern: str
    replacement: str = ""
    ignore_case: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/replace")
def replace(payload: ReplaceRequest) -> dict[str, str | int]:
    try:
        return regex_replace(
            payload.text,
            payload.pattern,
            replacement=payload.replacement,
            ignore_case=payload.ignore_case,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

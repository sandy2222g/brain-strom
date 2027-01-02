"""FastAPI application for regex match extraction."""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import extract_matches

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Regex Match Extractor")


class ExtractRequest(BaseModel):
    text: str
    pattern: str
    ignore_case: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/extract")
def extract(payload: ExtractRequest) -> dict[str, list[str] | int]:
    try:
        return extract_matches(
            payload.text,
            payload.pattern,
            ignore_case=payload.ignore_case,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

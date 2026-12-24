from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from mimelookup.core import by_filename, by_mime

app = FastAPI(title="MIME Type Lookup")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class FilenameRequest(BaseModel):
    filename: str


class MimeRequest(BaseModel):
    mime_type: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/by-filename")
def by_filename_endpoint(payload: FilenameRequest) -> dict:
    try:
        return by_filename(payload.filename)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/by-mime")
def by_mime_endpoint(payload: MimeRequest) -> dict:
    try:
        return by_mime(payload.mime_type)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

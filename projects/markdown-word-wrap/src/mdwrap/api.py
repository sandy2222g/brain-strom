from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from mdwrap.core import wrap_markdown

app = FastAPI(title="Markdown Word Wrap")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class WrapRequest(BaseModel):
    markdown_text: str
    width: int = 80


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/wrap")
def wrap(payload: WrapRequest) -> dict[str, str | int]:
    try:
        return wrap_markdown(payload.markdown_text, width=payload.width)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

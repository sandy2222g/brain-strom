"""FastAPI app for String Slug Batch."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import batch_slugify

app = FastAPI(title="String Slug Batch")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class SlugifyRequest(BaseModel):
    text: str
    separator: str = "-"
    dedupe: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/slugify")
def slugify_endpoint(req: SlugifyRequest) -> dict[str, Any]:
    try:
        return batch_slugify(
            lines=req.text.splitlines(),
            separator=req.separator,
            dedupe=req.dedupe,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

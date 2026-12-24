from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from mdtoc.core import generate_toc

ROOT = Path(__file__).resolve().parents[2]
app = FastAPI(title="Markdown TOC Generator", version="1.0.0")


class MdIn(BaseModel):
    markdown: str = Field(max_length=50000)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/toc")
def toc(body: MdIn) -> dict[str, Any]:
    return generate_toc(body.markdown)


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)

"""FastAPI app for the campus FAQ search."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from faqsearch.core import Index, SearchError, evaluate, load

ROOT = Path(__file__).resolve().parents[2]
INDEX = Index(load()["faqs"])


class In(BaseModel):
    query: str = Field(min_length=1, max_length=300)
    k: int = Field(default=3, ge=1, le=20)


app = FastAPI(title="Campus FAQ Search", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@lru_cache(maxsize=1)
def _metrics_cache() -> dict[str, Any]:
    return evaluate()


@app.get("/metrics")
def metrics() -> dict[str, Any]:
    return _metrics_cache()


@app.post("/search")
def run(body: In) -> dict[str, Any]:
    try:
        return {"results": INDEX.search(body.query, body.k)}
    except SearchError as err:
        raise HTTPException(422, str(err)) from err


@app.get("/")
def index() -> FileResponse:
    index_path = ROOT / "static" / "index.html"
    if not index_path.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(index_path)


app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")

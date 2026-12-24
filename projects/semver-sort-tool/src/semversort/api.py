from __future__ import annotations

import re
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from semversort.core import sort_versions

app = FastAPI(title="SemVer Sort Tool")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class SortRequest(BaseModel):
    text: str
    descending: bool = False
    unique: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/sort")
def sort_endpoint(payload: SortRequest) -> dict:
    items = re.split(r"[\n,]+", payload.text)
    return sort_versions(items, descending=payload.descending, unique=payload.unique)

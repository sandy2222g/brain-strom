from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from uniqlines.core import unique_lines

app = FastAPI(title="Text Extract Unique Lines")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class UniqueRequest(BaseModel):
    text: str
    ignore_case: bool = False
    drop_blank: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/unique")
def unique(payload: UniqueRequest) -> dict[str, Any]:
    return unique_lines(
        payload.text,
        ignore_case=payload.ignore_case,
        drop_blank=payload.drop_blank,
    )

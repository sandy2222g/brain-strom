from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from csvmerge.core import merge_columns

app = FastAPI(title="CSV Column Merge")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class MergeRequest(BaseModel):
    csv_text: str
    columns: list[str]
    new_column: str
    separator: str = " "
    drop_originals: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/merge")
def merge(payload: MergeRequest) -> dict[str, Any]:
    try:
        return merge_columns(
            payload.csv_text,
            payload.columns,
            payload.new_column,
            separator=payload.separator,
            drop_originals=payload.drop_originals,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

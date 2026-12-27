from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from mdtblalign.core import align_markdown_table

app = FastAPI(title="Markdown Table Align")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class AlignRequest(BaseModel):
    markdown_text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/align")
def align(payload: AlignRequest) -> dict[str, str | int]:
    try:
        return align_markdown_table(payload.markdown_text)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

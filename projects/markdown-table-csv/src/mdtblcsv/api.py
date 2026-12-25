from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from mdtblcsv.core import md_table_to_csv

app = FastAPI(title="Markdown Table to CSV")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class ConvertRequest(BaseModel):
    markdown_text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/convert")
def convert(payload: ConvertRequest) -> dict[str, str | int]:
    try:
        return md_table_to_csv(payload.markdown_text)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

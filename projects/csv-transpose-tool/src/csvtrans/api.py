from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from csvtrans.core import transpose_csv

app = FastAPI(title="CSV Transpose Tool")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class TransposeRequest(BaseModel):
    csv_text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/transpose")
def transpose(payload: TransposeRequest) -> dict[str, str | int]:
    try:
        return transpose_csv(payload.csv_text)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

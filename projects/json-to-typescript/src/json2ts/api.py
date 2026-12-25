from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from json2ts.core import generate_ts

app = FastAPI(title="JSON to TypeScript")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class ConvertRequest(BaseModel):
    raw_json: str
    root_name: str = "Root"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/convert")
def convert_endpoint(payload: ConvertRequest) -> dict:
    try:
        return generate_ts(payload.raw_json, root_name=payload.root_name)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

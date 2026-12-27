from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from tomljson.core import convert_toml_to_json

app = FastAPI(title="TOML to JSON Converter")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class ConvertRequest(BaseModel):
    toml_text: str
    indent: int = 2


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/convert")
def convert_endpoint(payload: ConvertRequest) -> dict:
    try:
        return convert_toml_to_json(payload.toml_text, indent=payload.indent)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

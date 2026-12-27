from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from yamllite.core import yaml_to_json

app = FastAPI(title="YAML Lite to JSON")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class ConvertRequest(BaseModel):
    yaml_text: str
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
        return yaml_to_json(payload.yaml_text, indent=payload.indent)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

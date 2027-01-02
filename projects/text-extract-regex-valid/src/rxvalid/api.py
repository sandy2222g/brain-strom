"""FastAPI application for regex validation."""

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import validate_regex

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Regex Validator")


class ValidateRequest(BaseModel):
    pattern: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/validate")
def validate(payload: ValidateRequest) -> dict[str, Any]:
    return validate_regex(payload.pattern)

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from jschemalite.core import validate_instance

app = FastAPI(title="JSON Schema Lite")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class ValidateRequest(BaseModel):
    data: Any
    schema_: dict[str, Any] | None = None
    # Accept "schema" key from JSON clients without colliding with BaseModel.schema.
    model_config = {"populate_by_name": True}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/validate")
def validate_endpoint(payload: dict[str, Any]) -> dict[str, Any]:
    data = payload.get("data")
    schema = payload.get("schema", {})
    errors = validate_instance(data, schema)
    return {"valid": not errors, "errors": errors}

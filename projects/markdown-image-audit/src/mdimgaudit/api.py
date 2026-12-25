from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from mdimgaudit.core import audit_images

app = FastAPI(title="Markdown Image Audit")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class AuditRequest(BaseModel):
    markdown_text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/audit")
def audit(payload: AuditRequest) -> dict[str, Any]:
    return audit_images(payload.markdown_text)

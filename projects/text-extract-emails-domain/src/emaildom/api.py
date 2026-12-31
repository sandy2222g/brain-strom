from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from emaildom.core import group_emails_by_domain

app = FastAPI(title="Text Extract Emails by Domain")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class GroupRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/group")
def group(payload: GroupRequest) -> dict[str, Any]:
    return group_emails_by_domain(payload.text)

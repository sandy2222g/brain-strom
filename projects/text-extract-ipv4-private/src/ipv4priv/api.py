from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from ipv4priv.core import partition_ipv4

app = FastAPI(title="Text Extract IPv4 Private/Public")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class PartitionRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/partition")
def partition(payload: PartitionRequest) -> dict[str, Any]:
    return partition_ipv4(payload.text)

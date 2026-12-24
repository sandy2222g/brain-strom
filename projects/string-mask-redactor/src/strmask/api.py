from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from strmask.core import redact_text

app = FastAPI(title="String Mask Redactor")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class RedactRequest(BaseModel):
    text: str
    mask_emails: bool = True
    mask_ips: bool = True
    mask_tokens: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/redact")
def redact_endpoint(payload: RedactRequest) -> dict:
    return redact_text(
        payload.text,
        mask_emails=payload.mask_emails,
        mask_ips=payload.mask_ips,
        mask_tokens=payload.mask_tokens,
    )

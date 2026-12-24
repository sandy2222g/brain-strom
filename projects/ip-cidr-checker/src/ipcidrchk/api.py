from __future__ import annotations

import re
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from ipcidrchk.core import check_ip_in_cidrs

app = FastAPI(title="IP CIDR Checker")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class CheckRequest(BaseModel):
    ip: str
    cidrs_text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/check")
def check_endpoint(payload: CheckRequest) -> dict:
    cidrs = re.split(r"[\n,]+", payload.cidrs_text)
    try:
        return check_ip_in_cidrs(payload.ip, cidrs)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from ipclassify.core import classify_ip

app = FastAPI(title="IP Version Classifier")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class ClassifyRequest(BaseModel):
    ip: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/classify")
def classify_endpoint(payload: ClassifyRequest) -> dict:
    try:
        return classify_ip(payload.ip)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

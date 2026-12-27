from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from slugurl.core import build_url

app = FastAPI(title="Slug & URL Builder")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class BuildRequest(BaseModel):
    base_url: str
    title: str
    utm_source: str = ""
    utm_medium: str = ""
    utm_campaign: str = ""
    max_length: int | None = None


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/build")
def build_endpoint(payload: BuildRequest) -> dict[str, str]:
    try:
        return build_url(
            base_url=payload.base_url,
            title=payload.title,
            utm_source=payload.utm_source,
            utm_medium=payload.utm_medium,
            utm_campaign=payload.utm_campaign,
            max_length=payload.max_length,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

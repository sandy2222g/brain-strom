from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from gibuild.core import TEMPLATES, build_gitignore

app = FastAPI(title="Gitignore Builder")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class BuildRequest(BaseModel):
    templates: list[str]
    extra_text: str = ""


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/templates")
def templates_endpoint() -> dict[str, list[str]]:
    return {"templates": list(TEMPLATES.keys())}


@app.post("/build")
def build_endpoint(payload: BuildRequest) -> dict:
    extra_lines = payload.extra_text.splitlines()
    try:
        return build_gitignore(payload.templates, extra_lines=extra_lines)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

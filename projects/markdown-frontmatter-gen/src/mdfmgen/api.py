from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from mdfmgen.core import generate_frontmatter

app = FastAPI(title="Markdown Frontmatter Generator")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class GenerateRequest(BaseModel):
    title: str
    date: str = ""
    author: str = ""
    tags: list[str] | None = None
    draft: bool = False
    description: str = ""


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/generate")
def generate_endpoint(payload: GenerateRequest) -> dict:
    try:
        return generate_frontmatter(
            title=payload.title,
            date=payload.date,
            author=payload.author,
            tags=payload.tags,
            draft=payload.draft,
            description=payload.description,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

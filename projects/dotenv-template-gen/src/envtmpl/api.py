from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from envtmpl.core import generate_template

app = FastAPI(title="Dotenv Template Generator")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class GenerateRequest(BaseModel):
    env_text: str
    placeholder: str = ""


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/generate")
def generate_endpoint(payload: GenerateRequest) -> dict:
    return generate_template(payload.env_text, placeholder=payload.placeholder)

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from palichk.core import check_anagram, check_palindrome

app = FastAPI(title="String Palindrome & Anagram Checker")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class PalindromeRequest(BaseModel):
    text: str


class AnagramRequest(BaseModel):
    left: str
    right: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/palindrome")
def palindrome_endpoint(payload: PalindromeRequest) -> dict:
    try:
        return check_palindrome(payload.text)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/anagram")
def anagram_endpoint(payload: AnagramRequest) -> dict:
    try:
        return check_anagram(payload.left, payload.right)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

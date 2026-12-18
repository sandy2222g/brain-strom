from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse

from .core import PATTERNS, AutomataError, classify, life_run, rule_table, run_rule

app = FastAPI(title="Cellular Automata Lab")
STATIC = Path(__file__).resolve().parents[2] / "static"


@lru_cache(maxsize=1)
def table() -> list[dict[str, float]]:
    return rule_table()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/rule")
def rule(rule: int = 30, steps: int = 80, width: int = 161) -> dict[str, object]:
    try:
        rows = run_rule(rule, steps, width)
    except AutomataError as e:
        raise HTTPException(422, str(e)) from e
    stat = table()[rule]
    return {"rows": ["".join(map(str, r)) for r in rows], "density": stat["density"], "complexity": stat["complexity"]}


@app.get("/rules/top")
def top(n: int = Query(8, ge=1, le=256)) -> dict[str, object]:
    ranked = sorted(table(), key=lambda r: -r["complexity"])
    return {"top": ranked[:n], "bottom": sorted(table(), key=lambda r: r["complexity"])[:4]}


@app.get("/life")
def life(pattern: str = "glider", gens: int = Query(40, ge=0, le=200)) -> dict[str, object]:
    try:
        frames = life_run(pattern, gens)
        info = classify(pattern)
    except AutomataError as e:
        raise HTTPException(422, str(e)) from e
    return {"frames": frames, "info": info}


@lru_cache(maxsize=1)
def _patterns_cache() -> dict[str, object]:
    return {"patterns": [classify(p) for p in PATTERNS]}


@app.get("/patterns")
def patterns() -> dict[str, object]:
    return _patterns_cache()


@app.get("/")
def index() -> FileResponse:
    index_path = STATIC / "index.html"
    if not index_path.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(index_path)

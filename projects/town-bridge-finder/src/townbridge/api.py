from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from .core import TownError, best_new_roads, closure, components, load_town, tarjan

app = FastAPI(title="Town Bridge Finder")
TOWN = load_town()
BRIDGES, CUTS = tarjan(TOWN.adjacency())
SUGGESTIONS = best_new_roads(TOWN)
COMPONENTS = len(components(TOWN.adjacency()))
STATIC = Path(__file__).resolve().parents[2] / "static"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/town")
def town() -> dict[str, object]:
    return {
        "places": TOWN.places,
        "roads": TOWN.roads,
        "bridges": BRIDGES,
        "junctions": CUTS,
        "suggestions": SUGGESTIONS,
        "bridge_count": len(BRIDGES),
        "junction_count": len(CUTS),
        "component_count": COMPONENTS,
    }


@app.get("/close")
def close(a: str, b: str) -> dict[str, object]:
    a, b = a.strip(), b.strip()
    if not a or not b or a == b:
        raise HTTPException(400, "invalid road endpoints")
    try:
        parts = closure(TOWN, (a, b))
    except TownError as e:
        raise HTTPException(404, str(e)) from e
    return {"closed": [a, b], "pieces": parts, "split": len(parts) > 1}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")

"""Unified Catalog & App Launcher for all projects in `projects/`."""

from __future__ import annotations

import importlib.util
import sys
import tomllib
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.responses import HTMLResponse

ROOT = Path(__file__).resolve().parent
PROJECTS_DIR = ROOT / "projects"

app = FastAPI(title="Brain-Strom Project Catalog", version="2.0.0")

_LOADED_APPS: dict[str, FastAPI] = {}


def discover_projects() -> list[dict[str, Any]]:
    """Scan `projects/` and return metadata for every valid project."""
    items: list[dict[str, Any]] = []
    if not PROJECTS_DIR.is_dir():
        return items
    for p in sorted(PROJECTS_DIR.iterdir()):
        if not p.is_dir() or p.name.startswith("catalog-update-"):
            continue
        pyproject = p / "pyproject.toml"
        title = p.name.replace("-", " ").title()
        desc = ""
        if pyproject.is_file():
            try:
                meta = tomllib.loads(pyproject.read_text(encoding="utf-8")).get("project", {})
                desc = str(meta.get("description", ""))
            except (OSError, tomllib.TOMLDecodeError):
                desc = ""
        has_ui = (p / "static" / "index.html").is_file()
        api_files = list((p / "src").glob("*/api.py")) if (p / "src").is_dir() else []
        items.append(
            {
                "slug": p.name,
                "title": title,
                "description": desc,
                "has_ui": has_ui,
                "has_api": bool(api_files),
                "url": f"/apps/{p.name}/",
            }
        )
    return items


def _load_project_app(slug: str) -> FastAPI:
    """Dynamically load and cache a project's FastAPI `app`."""
    if slug in _LOADED_APPS:
        return _LOADED_APPS[slug]
    proj_dir = PROJECTS_DIR / slug
    if not proj_dir.is_dir():
        raise HTTPException(404, f"Project {slug!r} not found")
    src_dir = proj_dir / "src"
    api_files = list(src_dir.glob("*/api.py")) if src_dir.is_dir() else []
    if not api_files:
        raise HTTPException(404, f"Project {slug!r} has no API module")
    pkg_name = api_files[0].parent.name
    if str(src_dir) not in sys.path:
        sys.path.insert(0, str(src_dir))
    spec = importlib.util.spec_from_file_location(f"{pkg_name}.api", api_files[0])
    if spec is None or spec.loader is None:
        raise HTTPException(500, f"Cannot load {slug!r}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[f"{pkg_name}.api"] = mod
    spec.loader.exec_module(mod)
    sub_app: FastAPI = mod.app
    _LOADED_APPS[slug] = sub_app
    return sub_app


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/projects")
def list_projects() -> dict[str, Any]:
    projects = discover_projects()
    return {"count": len(projects), "projects": projects}


@app.api_route("/apps/{slug}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
@app.api_route("/apps/{slug}/{path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def proxy_app(slug: str, request: Request, path: str = "") -> Response:
    """Route `/apps/<slug>/...` to the project's FastAPI app, rewriting root-relative fetches in HTML."""
    sub_app = _load_project_app(slug)
    scope = dict(request.scope)
    sub_path = "/" + path if path else "/"
    scope["path"] = sub_path
    scope["raw_path"] = sub_path.encode("utf-8")

    body = await request.body()
    status_code = 200
    headers: list[tuple[bytes, bytes]] = []
    chunks: list[bytes] = []

    async def receive() -> dict[str, Any]:
        return {"type": "http.request", "body": body, "more_body": False}

    async def send(message: dict[str, Any]) -> None:
        nonlocal status_code, headers
        if message["type"] == "http.response.start":
            status_code = message["status"]
            headers = message.get("headers", [])
        elif message["type"] == "http.response.body":
            chunks.append(message.get("body", b""))

    await sub_app(scope, receive, send)
    raw_body = b"".join(chunks)
    resp_headers = {k.decode("latin-1"): v.decode("latin-1") for k, v in headers if k.lower() != b"content-length"}
    ctype = resp_headers.get("content-type", "")
    if "text/html" in ctype:
        prefix = f"/apps/{slug}/"
        text = raw_body.decode("utf-8", errors="replace")
        text = text.replace("fetch('/", f"fetch('{prefix}").replace('fetch("/', f'fetch("{prefix}')
        text = text.replace("fetch(`/", f"fetch(`{prefix}")
        raw_body = text.encode("utf-8")
    return Response(content=raw_body, status_code=status_code, headers=resp_headers)


CATALOG_HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Brain-Strom Project Catalog</title>
<style>
:root{--bg:#0d1117;--card:#161b22;--ink:#e6edf3;--mut:#8b949e;--acc:#58a6ff;--line:#30363d;--ok:#3fb950}
@media(prefers-color-scheme:light){:root{--bg:#f6f8fa;--card:#ffffff;--ink:#1f2328;--mut:#59636e;--acc:#0969da;--line:#d0d7de;--ok:#1a7f37}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
header{border-bottom:1px solid var(--line);padding:24px 20px;background:var(--card)}
.wrap{max-width:1160px;margin:0 auto}
h1{margin:0 0 6px;font-size:28px;letter-spacing:-.5px}
.sub{margin:0;color:var(--mut)}
.bar{display:flex;gap:12px;flex-wrap:wrap;margin:20px 0;align-items:center}
input[type=search]{flex:1;min-width:220px;padding:10px 14px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--ink);font:inherit}
.count{color:var(--mut);font-size:14px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:16px;padding-bottom:48px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px;display:flex;flex-direction:column;justify-content:space-between;gap:12px}
.card h2{margin:0 0 6px;font-size:17px}.card p{margin:0;color:var(--mut);font-size:13px}
.actions{display:flex;gap:8px;align-items:center}
.btn{display:inline-block;padding:7px 14px;border-radius:6px;background:var(--acc);color:#fff;text-decoration:none;font-weight:600;font-size:13px}
.tag{font-size:11px;padding:2px 8px;border-radius:999px;border:1px solid var(--line);color:var(--mut)}
</style>
</head>
<body>
<header><div class="wrap"><h1>Project Catalog</h1><p class="sub">Unified launcher for all interactive apps and simulations.</p></div></header>
<main class="wrap">
<div class="bar"><input id="q" type="search" placeholder="Search projects by name or description..." aria-label="Search projects"><span class="count" id="cnt"></span></div>
<div class="grid" id="grid"></div>
</main>
<script>
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let all=[];
function render(list){
  $("cnt").textContent=`${list.length} of ${all.length} projects`;
  $("grid").innerHTML=list.map(p=>`<div class="card"><div><h2>${esc(p.title)}</h2><p>${esc(p.description||"Interactive web application")}</p></div><div class="actions"><a class="btn" href="${esc(p.url)}" target="_blank" rel="noopener">Open App</a><span class="tag">${p.has_api?"FastAPI":"Static"}</span></div></div>`).join("");
}
$("q").oninput=()=>{const q=$("q").value.trim().toLowerCase();render(q?all.filter(p=>p.title.toLowerCase().includes(q)||p.slug.toLowerCase().includes(q)||p.description.toLowerCase().includes(q)):all)};
fetch("/api/projects").then(r=>r.json()).then(d=>{all=d.projects;render(all)});
</script>
</body>
</html>
"""


@app.get("/")
def catalog_index() -> HTMLResponse:
    return HTMLResponse(CATALOG_HTML)

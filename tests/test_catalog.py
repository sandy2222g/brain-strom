from fastapi.testclient import TestClient

from catalog_app import app

c = TestClient(app)


def test_catalog_health_and_index() -> None:
    assert c.get("/health").json() == {"status": "ok"}
    r = c.get("/")
    assert r.status_code == 200 and "Project Catalog" in r.text


def test_catalog_lists_projects() -> None:
    r = c.get("/api/projects").json()
    assert r["count"] >= 60
    slugs = {p["slug"] for p in r["projects"]}
    assert {"bloom-spellcheck", "birthday-countdown", "trail-pack-optimizer"} <= slugs


def test_catalog_proxies_sub_apps() -> None:
    r = c.get("/apps/bloom-spellcheck/")
    assert r.status_code == 200
    assert "fetch('/apps/bloom-spellcheck/sample')" in r.text
    s = c.get("/apps/bloom-spellcheck/sample")
    assert s.status_code == 200 and "text" in s.json()

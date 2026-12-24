import pytest
from fastapi.testclient import TestClient
from gibuild.api import app
from gibuild.core import build_gitignore

client = TestClient(app)


def test_build_deduplicates_and_adds_extras():
    res = build_gitignore(["Python", "node"], extra_lines=["dist/", "*.log"])
    assert res["templates"] == ["python", "node"]
    assert res["content"].count("dist/") == 1
    assert "*.log" in res["content"]
    assert "# === python ===" in res["content"]
    assert "# === custom ===" in res["content"]


def test_invalid_or_empty_raises():
    with pytest.raises(ValueError):
        build_gitignore(["unknown"])
    with pytest.raises(ValueError):
        build_gitignore([], extra_lines=[])


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    assert "python" in client.get("/templates").json()["templates"]

    ok = client.post("/build", json={"templates": ["rust"], "extra_text": "*.tmp"})
    assert ok.status_code == 200
    assert "target/" in ok.json()["content"]

    assert client.post("/build", json={"templates": ["nope"]}).status_code == 400

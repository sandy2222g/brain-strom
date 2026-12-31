from __future__ import annotations

from fastapi.testclient import TestClient

from extsemver.api import app
from extsemver.core import extract_semver

client = TestClient(app)


def test_extract_semver_options() -> None:
    text = "Release 1.2.3, next v2.0.0-alpha.1+build.5, repeat 1.2.3"
    assert extract_semver(text, unique=True) == {
        "versions": ["1.2.3", "v2.0.0-alpha.1+build.5"],
        "count": 2,
    }
    assert extract_semver(text, unique=False)["count"] == 3


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract SemVer" in idx.text

    ok = client.post("/extract", json={"text": "v0.1.0 and 1.0.0", "unique": True})
    assert ok.status_code == 200
    assert ok.json() == {"versions": ["v0.1.0", "1.0.0"], "count": 2}

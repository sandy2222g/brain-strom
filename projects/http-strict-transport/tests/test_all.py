import pytest
from fastapi.testclient import TestClient
from hststool.api import app
from hststool.core import build_hsts

client = TestClient(app)


def test_build_hsts_cases() -> None:
    default = build_hsts()
    assert default["header"] == "max-age=31536000; includeSubDomains"
    assert default["preload_ready"] is True
    assert default["warnings"] == []

    pre = build_hsts(max_age=63072000, include_subdomains=True, preload=True)
    assert pre["header"] == "max-age=63072000; includeSubDomains; preload"
    assert pre["preload_ready"] is True

    short = build_hsts(max_age=3600, include_subdomains=False, preload=True)
    assert short["preload_ready"] is False
    assert len(short["warnings"]) >= 2


def test_invalid_max_age() -> None:
    with pytest.raises(ValueError, match="non-negative"):
        build_hsts(max_age=-1)


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "HSTS Header Builder" in index_res.text

    ok_res = client.post("/build", json={"max_age": 31536000, "include_subdomains": True, "preload": True})
    assert ok_res.status_code == 200
    assert ok_res.json()["preload_ready"] is True

    bad_res = client.post("/build", json={"max_age": -10})
    assert bad_res.status_code == 400

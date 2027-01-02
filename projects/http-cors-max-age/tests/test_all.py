import pytest
from fastapi.testclient import TestClient

from corsmaxage.api import app
from corsmaxage.core import build_max_age

client = TestClient(app)


def test_build_max_age() -> None:
    assert build_max_age(600, 86400) == {
        "header": "Access-Control-Max-Age: 600",
        "requested": 600,
        "effective": 600,
        "capped": False,
    }
    assert build_max_age(90000, 86400) == {
        "header": "Access-Control-Max-Age: 86400",
        "requested": 90000,
        "effective": 86400,
        "capped": True,
    }


def test_build_max_age_validation() -> None:
    with pytest.raises(ValueError, match="seconds"):
        build_max_age(-1)
    with pytest.raises(ValueError, match="browser_cap"):
        build_max_age(10, browser_cap=-1)


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP CORS Max-Age Builder" in client.get("/").text
    ok = client.post("/build", json={"seconds": 7200, "browser_cap": 3600})
    assert ok.status_code == 200
    assert ok.json()["effective"] == 3600

    bad = client.post("/build", json={"seconds": -5})
    assert bad.status_code == 400

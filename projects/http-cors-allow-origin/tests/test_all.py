import pytest
from fastapi.testclient import TestClient

from corsorig.api import app
from corsorig.core import match_origin

client = TestClient(app)


def test_match_origin() -> None:
    assert match_origin("https://app.example.com", ["https://app.example.com"]) == {
        "allowed": True,
        "header": "Access-Control-Allow-Origin: https://app.example.com",
        "vary_origin": True,
    }
    assert match_origin("https://any.example.com", ["*"]) == {
        "allowed": True,
        "header": "Access-Control-Allow-Origin: *",
        "vary_origin": False,
    }
    assert match_origin("https://evil.example.com", ["https://app.example.com"]) == {
        "allowed": False,
        "header": None,
        "vary_origin": True,
    }


def test_match_origin_validation() -> None:
    with pytest.raises(ValueError, match="request_origin"):
        match_origin("   ", ["*"])


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP CORS Allow-Origin Matcher" in client.get("/").text
    ok = client.post(
        "/match",
        json={"request_origin": "https://a.test", "allowed_origins": ["https://a.test"]},
    )
    assert ok.status_code == 200
    assert ok.json()["allowed"] is True

    bad = client.post("/match", json={"request_origin": "", "allowed_origins": []})
    assert bad.status_code == 400

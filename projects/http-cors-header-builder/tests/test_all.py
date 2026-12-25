import pytest
from corsbuild.api import app
from corsbuild.core import build_cors_headers
from fastapi.testclient import TestClient

client = TestClient(app)


def test_build_cors_wildcard_and_specific_origin():
    wc = build_cors_headers("*")
    assert wc["headers"]["Access-Control-Allow-Origin"] == "*"
    assert "Vary" not in wc["headers"]
    assert wc["warnings"]

    sp = build_cors_headers(
        "https://app.example.com",
        methods=["GET", "POST"],
        headers=["Authorization"],
        allow_credentials=True,
        max_age=300,
    )
    assert sp["headers"]["Vary"] == "Origin"
    assert sp["headers"]["Access-Control-Allow-Credentials"] == "true"
    assert sp["headers"]["Access-Control-Max-Age"] == "300"


def test_invalid_combos_raise():
    with pytest.raises(ValueError):
        build_cors_headers("*", allow_credentials=True)
    with pytest.raises(ValueError):
        build_cors_headers("https://a.test", max_age=-1)
    with pytest.raises(ValueError):
        build_cors_headers("   ")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/build", json={"origin": "https://a.test"})
    assert ok.status_code == 200
    assert ok.json()["headers"]["Vary"] == "Origin"

    assert client.post("/build", json={"origin": "*", "allow_credentials": True}).status_code == 400

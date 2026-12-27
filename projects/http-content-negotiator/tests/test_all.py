import pytest
from fastapi.testclient import TestClient
from httpneg.api import app
from httpneg.core import negotiate_media

client = TestClient(app)


def test_negotiate_q_values_and_specificity():
    res = negotiate_media("text/html, application/json;q=0.9, */*;q=0.1", ["application/json", "text/plain"])
    assert res["selected"] == "application/json"
    assert res["parsed_accept"][0]["q"] == 1.0

    spec = negotiate_media("text/*;q=0.8, text/plain;q=0.8", ["text/html", "text/plain"])
    assert spec["selected"] == "text/plain"

    none = negotiate_media("application/xml", ["application/json"])
    assert none["selected"] is None


def test_invalid_inputs():
    with pytest.raises(ValueError):
        negotiate_media("*/*", [])
    with pytest.raises(ValueError):
        negotiate_media("text/html;q=1.5", ["text/html"])


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/negotiate", json={"accept_header": "application/json", "available": ["application/json"]})
    assert ok.status_code == 200
    assert ok.json()["selected"] == "application/json"

    assert client.post("/negotiate", json={"accept_header": "*/*", "available": []}).status_code == 400

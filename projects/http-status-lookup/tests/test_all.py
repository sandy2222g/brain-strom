import pytest
from fastapi.testclient import TestClient
from httpstatus.api import app
from httpstatus.core import lookup_code, search_statuses

client = TestClient(app)


def test_lookup_code_and_unknown():
    assert lookup_code(200)["category"] == "2xx Success"
    assert lookup_code(404)["phrase"] == "Not Found"
    assert lookup_code(503)["category"] == "5xx Server Error"
    with pytest.raises(ValueError):
        lookup_code(999)


def test_search_statuses():
    all_items = search_statuses("")
    assert len(all_items) > 40
    timeouts = search_statuses("timeout")
    assert any(item["code"] == 504 for item in timeouts)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.get("/status/200")
    assert ok.status_code == 200
    assert ok.json()["phrase"] == "OK"

    assert client.get("/status/999").status_code == 404
    res = client.get("/search?q=timeout")
    assert res.status_code == 200
    assert res.json()["count"] >= 1

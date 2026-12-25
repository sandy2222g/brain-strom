import pytest
from fastapi.testclient import TestClient
from statustl.api import app
from statustl.core import analyze_statuses

client = TestClient(app)


def test_analyze_statuses_metrics():
    res = analyze_statuses("200, 200, 301, 404, 500")
    assert res["total"] == 5
    assert res["classes"] == {"1xx": 0, "2xx": 2, "3xx": 1, "4xx": 1, "5xx": 1}
    assert res["error_rate"] == 40.0
    assert res["server_error_rate"] == 20.0
    assert res["top_codes"][0] == {"code": 200, "count": 2, "percent": 40.0}


def test_invalid_input_raises():
    with pytest.raises(ValueError):
        analyze_statuses("no codes here 999")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/analyze", json={"raw_text": "200 500"})
    assert ok.status_code == 200
    assert ok.json()["server_error_rate"] == 50.0

    assert client.post("/analyze", json={"raw_text": ""}).status_code == 400

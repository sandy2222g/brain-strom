import pytest
from fastapi.testclient import TestClient
from retrystat.api import app
from retrystat.core import should_retry_status

client = TestClient(app)


def test_should_retry_status_cases() -> None:
    assert should_retry_status(502, "GET")["retry"] is True
    assert should_retry_status(502, "POST")["retry"] is False
    assert should_retry_status(429, "POST")["retry"] is True
    assert should_retry_status(404, "GET")["retry"] is False


def test_invalid_status_raises() -> None:
    with pytest.raises(ValueError, match="between 100 and 599"):
        should_retry_status(99)
    with pytest.raises(ValueError, match="between 100 and 599"):
        should_retry_status(700)


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Retry Status Checker" in index_res.text

    ok_res = client.post("/check", json={"status": 503, "method": "POST"})
    assert ok_res.status_code == 200
    assert ok_res.json()["retry"] is True

    bad_res = client.post("/check", json={"status": 42})
    assert bad_res.status_code == 400

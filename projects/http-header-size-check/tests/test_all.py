import pytest
from fastapi.testclient import TestClient

from hdrsize.api import app
from hdrsize.core import check_header_size

client = TestClient(app)


def test_check_header_size() -> None:
    raw = "Host: example.com\nX-Big: " + ("a" * 30)
    res = check_header_size(raw, limit_bytes=100)
    assert res["ok"] is True
    assert res["largest_header"] == "X-Big"
    assert res["largest_bytes"] == 37
    assert res["total_bytes"] == len("Host: example.com") + 37

    over = check_header_size(raw, limit_bytes=20)
    assert over["ok"] is False


def test_check_header_size_validation() -> None:
    with pytest.raises(ValueError, match="limit_bytes"):
        check_header_size("Host: a", limit_bytes=0)


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Size Checker" in client.get("/").text
    ok = client.post("/check", json={"raw_headers": "Host: example.com", "limit_bytes": 100})
    assert ok.status_code == 200
    assert ok.json()["ok"] is True

    bad = client.post("/check", json={"raw_headers": "Host: a", "limit_bytes": 0})
    assert bad.status_code == 400

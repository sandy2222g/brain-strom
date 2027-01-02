import pytest
from fastapi.testclient import TestClient

from hdrdel.api import app
from hdrdel.core import delete_header

client = TestClient(app)


def test_delete_header() -> None:
    raw = "Host: example.com\nSet-Cookie: a=1\nset-cookie: b=2\nAccept: */*"
    assert delete_header(raw, "Set-Cookie") == {
        "output": "Host: example.com\nAccept: */*",
        "removed_count": 2,
        "remaining_count": 2,
    }


def test_delete_header_validation() -> None:
    with pytest.raises(ValueError, match="name"):
        delete_header("Host: a", "  ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Deleter" in client.get("/").text
    ok = client.post("/delete", json={"raw_headers": "Host: a\nX-B: 1", "name": "x-b"})
    assert ok.status_code == 200
    assert ok.json() == {"output": "Host: a", "removed_count": 1, "remaining_count": 1}

    bad = client.post("/delete", json={"raw_headers": "Host: a", "name": ""})
    assert bad.status_code == 400

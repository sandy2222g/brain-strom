import pytest
from fastapi.testclient import TestClient

from hdrget.api import app
from hdrget.core import lookup_header

client = TestClient(app)


def test_lookup_header() -> None:
    raw = "Host: example.com\nSet-Cookie: a=1\nset-cookie: b=2"
    assert lookup_header(raw, "Set-Cookie") == {
        "found": True,
        "name": "Set-Cookie",
        "values": ["a=1", "b=2"],
        "count": 2,
    }
    assert lookup_header(raw, "X-Missing") == {
        "found": False,
        "name": "X-Missing",
        "values": [],
        "count": 0,
    }


def test_lookup_header_validation() -> None:
    with pytest.raises(ValueError, match="name"):
        lookup_header("Host: a", "   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Lookup" in client.get("/").text
    ok = client.post("/lookup", json={"raw_headers": "Host: example.com", "name": "host"})
    assert ok.status_code == 200
    assert ok.json() == {"found": True, "name": "host", "values": ["example.com"], "count": 1}

    bad = client.post("/lookup", json={"raw_headers": "Host: a", "name": ""})
    assert bad.status_code == 400

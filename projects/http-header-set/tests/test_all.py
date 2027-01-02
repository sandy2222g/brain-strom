import pytest
from fastapi.testclient import TestClient

from hdrset.api import app
from hdrset.core import set_header

client = TestClient(app)


def test_set_header() -> None:
    raw = "Host: example.com\ncache-control: no-cache"
    rep = set_header(raw, "Cache-Control", "max-age=60")
    assert rep == {
        "output": "Host: example.com\nCache-Control: max-age=60",
        "replaced": True,
        "count": 2,
    }
    appended = set_header(raw, "X-New", "1")
    assert appended["replaced"] is False
    assert appended["count"] == 3
    assert appended["output"].endswith("X-New: 1")


def test_set_header_validation() -> None:
    with pytest.raises(ValueError, match="name"):
        set_header("Host: a", "  ", "v")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Setter" in client.get("/").text
    ok = client.post("/set", json={"raw_headers": "Host: a", "name": "Host", "value": "b"})
    assert ok.status_code == 200
    assert ok.json() == {"output": "Host: b", "replaced": True, "count": 1}

    bad = client.post("/set", json={"raw_headers": "Host: a", "name": "", "value": "b"})
    assert bad.status_code == 400

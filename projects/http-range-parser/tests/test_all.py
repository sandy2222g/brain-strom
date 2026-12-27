import pytest
from fastapi.testclient import TestClient
from httprange.api import app
from httprange.core import parse_range_header

client = TestClient(app)


def test_parse_single_open_suffix_and_multi():
    r1 = parse_range_header("bytes=0-499", 1000)
    assert r1["ranges"] == [{"start": 0, "end": 499, "length": 500}]
    assert r1["content_range"] == "bytes 0-499/1000"

    r2 = parse_range_header("bytes=500-", 1000)
    assert r2["ranges"] == [{"start": 500, "end": 999, "length": 500}]

    r3 = parse_range_header("bytes=-200", 1000)
    assert r3["ranges"] == [{"start": 800, "end": 999, "length": 200}]

    rm = parse_range_header("bytes=0-99, 200-299", 1000)
    assert len(rm["ranges"]) == 2
    assert rm["total_bytes"] == 200
    assert rm["content_range"] is None


def test_invalid_ranges_raise():
    with pytest.raises(ValueError):
        parse_range_header("items=0-5", 100)
    with pytest.raises(ValueError):
        parse_range_header("bytes=100-200", 50)
    with pytest.raises(ValueError):
        parse_range_header("bytes=10-5", 100)
    with pytest.raises(ValueError):
        parse_range_header("bytes=0-10", 0)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/parse", json={"header": "bytes=0-9", "total_size": 100})
    assert ok.status_code == 200
    assert ok.json()["content_range"] == "bytes 0-9/100"

    assert client.post("/parse", json={"header": "bad", "total_size": 100}).status_code == 400

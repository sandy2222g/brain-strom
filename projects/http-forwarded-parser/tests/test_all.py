import pytest
from fastapi.testclient import TestClient
from fwdparse.api import app
from fwdparse.core import parse_forwarded

client = TestClient(app)


def test_parse_forwarded_cases() -> None:
    res = parse_forwarded(
        'Forwarded: for="[2001:db8::1]";proto=https;host=example.com, for=198.51.100.17;by=203.0.113.43'
    )
    assert res["hop_count"] == 2
    assert res["client_ip"] == "[2001:db8::1]"
    assert res["proto"] == "https"
    assert res["host"] == "example.com"
    assert res["hops"][1] == {"for": "198.51.100.17", "by": "203.0.113.43"}


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_forwarded("   ")
    with pytest.raises(ValueError, match="valid key=value"):
        parse_forwarded("invalid")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Forwarded Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "for=192.0.2.60;proto=http"})
    assert ok_res.status_code == 200
    assert ok_res.json()["client_ip"] == "192.0.2.60"

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400

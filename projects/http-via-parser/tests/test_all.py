import pytest
from fastapi.testclient import TestClient
from viahdr.api import app
from viahdr.core import parse_via

client = TestClient(app)


def test_parse_via_cases() -> None:
    res = parse_via("Via: 1.1 fred, 1.1 p.example.net (Apache/1.1)")
    assert res == {
        "hop_count": 2,
        "hops": [
            {"protocol": "1.1", "received_by": "fred", "comment": None},
            {"protocol": "1.1", "received_by": "p.example.net", "comment": "Apache/1.1"},
        ],
    }


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_via("   ")
    with pytest.raises(ValueError, match="Invalid Via"):
        parse_via("onlyone")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Via Header Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "1.1 varnish (Varnish/6.0)"})
    assert ok_res.status_code == 200
    assert ok_res.json()["hop_count"] == 1

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400

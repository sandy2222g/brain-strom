import pytest
from fastapi.testclient import TestClient
from tehdr.api import app
from tehdr.core import parse_te

client = TestClient(app)


def test_parse_te_cases() -> None:
    res = parse_te("TE: trailers, deflate;q=0.5, gzip;q=0.8")
    assert res["trailers"] is True
    assert res["encodings"] == ["gzip", "deflate"]
    assert res["items"][0] == {"name": "trailers", "q": 1.0}


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_te("   ")
    with pytest.raises(ValueError, match="Quality"):
        parse_te("gzip;q=1.2")
    with pytest.raises(ValueError, match="Invalid quality"):
        parse_te("gzip;q=abc")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "TE Header Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "trailers"})
    assert ok_res.status_code == 200
    assert ok_res.json()["trailers"] is True

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400

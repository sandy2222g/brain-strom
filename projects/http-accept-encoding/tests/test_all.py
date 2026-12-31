import pytest
from acceptenc.api import app
from acceptenc.core import negotiate_encoding
from fastapi.testclient import TestClient

client = TestClient(app)


def test_negotiate_encoding_cases() -> None:
    res = negotiate_encoding("gzip;q=0.7, br;q=0.9, deflate;q=0", ["gzip", "br", "deflate"])
    assert res["selected"] == "br"
    assert res["parsed"][0] == {"encoding": "br", "q": 0.9}

    wild = negotiate_encoding("br;q=0, *;q=0.5", ["br", "gzip"])
    assert wild["selected"] == "gzip"

    none_match = negotiate_encoding("zstd;q=1.0", ["gzip", "br"])
    assert none_match["selected"] is None


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="available"):
        negotiate_encoding("gzip", [])
    with pytest.raises(ValueError, match="Quality"):
        negotiate_encoding("gzip;q=2.0", ["gzip"])
    with pytest.raises(ValueError, match="Invalid quality"):
        negotiate_encoding("gzip;q=nope", ["gzip"])


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Accept-Encoding" in index_res.text

    ok_res = client.post("/negotiate", json={"header": "gzip, br", "available": ["br", "gzip"]})
    assert ok_res.status_code == 200
    assert ok_res.json()["selected"] in {"gzip", "br"}

    bad_res = client.post("/negotiate", json={"header": "gzip", "available": []})
    assert bad_res.status_code == 400

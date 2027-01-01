import pytest
from fastapi.testclient import TestClient
from wantdig.api import app
from wantdig.core import negotiate_digest

client = TestClient(app)


def test_negotiate_digest_cases() -> None:
    res = negotiate_digest("Want-Digest: sha-512;q=0.7, sha-256;q=0.9, md5;q=0", ["sha-256", "sha-512"])
    assert res["selected"] == "sha-256"
    assert res["parsed"][0] == {"algorithm": "sha-256", "q": 0.9}

    none_match = negotiate_digest("md5;q=0", ["md5"])
    assert none_match["selected"] is None


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="supported"):
        negotiate_digest("sha-256", [])
    with pytest.raises(ValueError, match="Quality"):
        negotiate_digest("sha-256;q=1.5", ["sha-256"])
    with pytest.raises(ValueError, match="Invalid quality"):
        negotiate_digest("sha-256;q=bad", ["sha-256"])


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Want-Digest Negotiator" in index_res.text

    ok_res = client.post("/negotiate", json={"header": "sha-512", "supported": ["sha-256", "sha-512"]})
    assert ok_res.status_code == 200
    assert ok_res.json()["selected"] == "sha-512"

    bad_res = client.post("/negotiate", json={"header": "sha-256", "supported": []})
    assert bad_res.status_code == 400

import pytest
from digesthdr.api import app
from digesthdr.core import compute_digest_header
from fastapi.testclient import TestClient

client = TestClient(app)


def test_compute_digest_header_cases() -> None:
    s256 = compute_digest_header("hello world", algorithm="sha-256")
    assert s256["header"].startswith("SHA-256=")
    assert s256["algorithm"] == "sha-256"
    assert s256["bytes"] == 11

    s512 = compute_digest_header("hello world", algorithm="sha-512")
    assert s512["header"].startswith("SHA-512=")


def test_invalid_algorithm_raises() -> None:
    with pytest.raises(ValueError, match="Unsupported algorithm"):
        compute_digest_header("hello", algorithm="md5")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Digest Header Calculator" in index_res.text

    ok_res = client.post("/compute", json={"content": "hi", "algorithm": "sha-256"})
    assert ok_res.status_code == 200
    assert ok_res.json()["header"].startswith("SHA-256=")

    bad_res = client.post("/compute", json={"content": "hi", "algorithm": "bad"})
    assert bad_res.status_code == 400

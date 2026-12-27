import pytest
from fastapi.testclient import TestClient
from hashdigest.api import app
from hashdigest.core import compute_digests, verify_digest

client = TestClient(app)

EMPTY_SHA256 = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
HELLO_SHA256 = "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"


def test_compute_digests_vectors_and_all_algos():
    empty = compute_digests("", algorithm="sha256")
    assert empty["digests"]["sha256"] == EMPTY_SHA256

    all_res = compute_digests("hello")
    assert all_res["input_bytes"] == 5
    assert set(all_res["digests"]) == {"md5", "sha1", "sha256", "sha512", "blake2b"}
    assert all_res["digests"]["sha256"] == HELLO_SHA256


def test_verify_digest_and_invalid_algo():
    assert verify_digest("hello", HELLO_SHA256.upper(), "sha256")["matched"] is True
    assert verify_digest("hello", "00" * 32, "sha256")["matched"] is False
    with pytest.raises(ValueError):
        compute_digests("hello", algorithm="sha999")
    with pytest.raises(ValueError):
        verify_digest("hello", HELLO_SHA256, algorithm="sha999")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    d = client.post("/digest", json={"text": "hello", "algorithm": "sha256"})
    assert d.status_code == 200
    assert d.json()["digests"]["sha256"] == HELLO_SHA256

    v = client.post("/verify", json={"text": "hello", "expected_hex": HELLO_SHA256})
    assert v.status_code == 200
    assert v.json()["matched"] is True

    assert client.post("/digest", json={"text": "hi", "algorithm": "bad"}).status_code == 400
    assert client.post("/verify", json={"text": "hi", "expected_hex": "aa", "algorithm": "bad"}).status_code == 400

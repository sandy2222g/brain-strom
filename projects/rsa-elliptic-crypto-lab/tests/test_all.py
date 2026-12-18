"""Tests for RSA & Elliptic Curve Crypto Lab."""

from __future__ import annotations

from fastapi.testclient import TestClient

from rsa_elliptic_crypto_lab.api import app
from rsa_elliptic_crypto_lab.core import ec_add, run_ecc, run_rsa

client = TestClient(app)


def test_rsa_roundtrip_and_inverse() -> None:
    res = run_rsa(p=61, q=53, e=17, message=65)
    assert (17 * res["d"]) % res["phi"] == 1
    assert res["decrypted"] == 65


def test_ecc_inverse_and_ecdh_shared_secret() -> None:
    # G=(5,1) on y^2 = x^3 + 2x + 2 (mod 17); -G = (5, 16)
    assert ec_add((5, 1), (5, 16), a=2, p=17) is None
    res = run_ecc(a=2, b=2, p=17, G=[5, 1], priv_a=3, priv_b=7)
    assert res["shared_a"] == res["shared_b"]
    assert res["shared_a"] is not None


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    assert "toy_rsa" in client.get("/api/presets").json()["presets"]
    r_rsa = client.post("/api/rsa/run", json={"p": 61, "q": 53, "e": 17, "message": 42})
    assert r_rsa.status_code == 200
    assert r_rsa.json()["decrypted"] == 42
    r_ecc = client.post("/api/ecc/run", json={"a": 2, "b": 2, "p": 17, "G": [5, 1], "priv_a": 3, "priv_b": 7})
    assert r_ecc.status_code == 200
    assert r_ecc.json()["shared_a"] == r_ecc.json()["shared_b"]

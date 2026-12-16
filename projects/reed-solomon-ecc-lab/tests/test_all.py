"""Tests for Reed-Solomon ECC Lab."""

from __future__ import annotations

from fastapi.testclient import TestClient

from reed_solomon_ecc_lab.api import app
from reed_solomon_ecc_lab.core import (
    gf_div,
    gf_mul,
    rs_calc_syndromes,
    rs_decode,
    rs_encode,
)

client = TestClient(app)


def test_gf256_associativity_and_invertibility() -> None:
    assert gf_mul(gf_mul(7, 13), 29) == gf_mul(7, gf_mul(13, 29))
    assert gf_div(gf_mul(42, 99), 99) == 42


def test_clean_codeword_has_zero_syndromes() -> None:
    enc = rs_encode("HELLO-RS", nsym=8)
    synd = rs_calc_syndromes(enc["codeword"], nsym=8)
    assert all(s == 0 for s in synd)


def test_recovers_up_to_t_errors_and_detects_overflow() -> None:
    enc = rs_encode("BRAIN-STROM", nsym=8)
    cw = enc["codeword"]

    # 1 error <= t=4 -> 100% recovered
    corrupt_1 = [{"pos": 0, "val": cw[0] ^ 0x55}]
    dec_ok = rs_decode(cw, nsym=8, corruptions=corrupt_1)
    assert dec_ok["success"] is True
    assert dec_ok["recovered_message"] == "BRAIN-STROM"

    # 5 errors > t=4 -> unrecoverable
    corrupt_5 = [{"pos": i, "val": cw[i] ^ 0x55} for i in range(5)]
    dec_fail = rs_decode(cw, nsym=8, corruptions=corrupt_5)
    assert dec_fail["success"] is False


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    assert "short_ascii" in client.get("/api/presets").json()["presets"]
    cw = client.post("/api/encode", json={"message": "TEST", "nsym": 6}).json()["codeword"]
    dec = client.post("/api/decode", json={"codeword": cw, "nsym": 6, "corruptions": [{"pos": 0, "val": 123}]})
    assert dec.status_code == 200
    assert dec.json()["recovered_message"] == "TEST"

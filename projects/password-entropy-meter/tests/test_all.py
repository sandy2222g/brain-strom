from fastapi.testclient import TestClient
from pwentropy.api import app
from pwentropy.core import estimate_entropy

client = TestClient(app)


def test_empty_and_lowercase_password():
    empty = estimate_entropy("")
    assert empty["entropy_bits"] == 0.0
    assert empty["strength"] == "very_weak"

    low = estimate_entropy("abcde")
    assert low["pool_size"] == 26
    assert low["classes"]["lower"] is True
    assert low["classes"]["upper"] is False


def test_strong_mixed_password_and_monotonicity():
    short = estimate_entropy("Aa1!")
    long = estimate_entropy("Aa1!Bb2@Cc3#Dd4$")
    assert long["entropy_bits"] > short["entropy_bits"]
    assert long["strength"] == "very_strong"
    assert long["pool_size"] == 94


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    res = client.post("/estimate", json={"password": "CorrectHorseBatteryStaple!1"})
    assert res.status_code == 200
    assert res.json()["entropy_bits"] > 80

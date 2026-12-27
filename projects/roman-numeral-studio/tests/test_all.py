import pytest
from fastapi.testclient import TestClient
from romanstudio.api import app
from romanstudio.core import int_to_roman, roman_to_int

client = TestClient(app)


@pytest.mark.parametrize(
    ("num", "roman"),
    [(1994, "MCMXCIV"), (2026, "MMXXVI"), (3999, "MMMCMXCIX")],
)
def test_roundtrip(num, roman):
    assert int_to_roman(num) == roman
    assert roman_to_int(roman.lower()) == num


def test_invalid_inputs():
    for bad in ("IIII", "IC", "", "ABC"):
        with pytest.raises(ValueError):
            roman_to_int(bad)
    for bad_num in (0, 4000, -5):
        with pytest.raises(ValueError):
            int_to_roman(bad_num)
    with pytest.raises(TypeError):
        int_to_roman(True)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    r1 = client.post("/convert", json={"value": "1994", "mode": "to_roman"})
    assert r1.status_code == 200
    assert r1.json()["output"] == "MCMXCIV"

    r2 = client.post("/convert", json={"value": "MMXXVI", "mode": "to_int"})
    assert r2.status_code == 200
    assert r2.json()["output"] == 2026

    assert client.post("/convert", json={"value": "IIII", "mode": "to_int"}).status_code == 400

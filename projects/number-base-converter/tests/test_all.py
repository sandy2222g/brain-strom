import pytest
from fastapi.testclient import TestClient
from numbase.api import app
from numbase.core import convert_base

client = TestClient(app)


def test_convert_255_and_prefixes():
    res = convert_base("255", from_base=10, to_base=16)
    assert res["decimal"] == 255
    assert res["converted"] == "FF"
    assert res["binary"] == "11111111"
    assert res["octal"] == "377"
    assert res["hex"] == "FF"

    assert convert_base("0xff", from_base=16, to_base=10)["converted"] == "255"
    assert convert_base("-42", from_base=10, to_base=16)["converted"] == "-2A"


def test_base36_roundtrip():
    enc = convert_base("123456", from_base=10, to_base=36)["converted"]
    dec = convert_base(enc, from_base=36, to_base=10)["converted"]
    assert dec == "123456"


def test_invalid_inputs():
    with pytest.raises(ValueError):
        convert_base("10", from_base=1)
    with pytest.raises(ValueError):
        convert_base("10", to_base=37)
    with pytest.raises(ValueError):
        convert_base("2", from_base=2)
    with pytest.raises(ValueError):
        convert_base("   ", from_base=10)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/convert", json={"value": "1010", "from_base": 2, "to_base": 10})
    assert ok.status_code == 200
    assert ok.json()["converted"] == "10"

    assert client.post("/convert", json={"value": "99", "from_base": 2}).status_code == 400

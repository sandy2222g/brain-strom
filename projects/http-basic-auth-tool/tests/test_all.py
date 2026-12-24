import pytest
from basicauth.api import app
from basicauth.core import decode_basic, encode_basic
from fastapi.testclient import TestClient

client = TestClient(app)


def test_encode_decode_roundtrip():
    enc = encode_basic("alice", "pa:ss")
    assert enc["header"] == f"Authorization: Basic {enc['token']}"
    assert decode_basic(enc["header"])["password"] == "pa:ss"
    assert decode_basic(f"Basic {enc['token']}")["username"] == "alice"
    assert decode_basic(enc["token"])["username"] == "alice"


def test_invalid_inputs():
    with pytest.raises(ValueError):
        encode_basic("bad:user", "pass")
    with pytest.raises(ValueError):
        decode_basic("not-valid-base64!!!")
    with pytest.raises(ValueError):
        decode_basic("YWJj")  # "abc" without colon


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    enc = client.post("/encode", json={"username": "u", "password": "p"})
    assert enc.status_code == 200
    dec = client.post("/decode", json={"header": enc.json()["header"]})
    assert dec.status_code == 200
    assert dec.json()["username"] == "u"
    assert dec.json()["password"] == "p"

    assert client.post("/encode", json={"username": "a:b", "password": "p"}).status_code == 400
    assert client.post("/decode", json={"header": "!!!"}).status_code == 400

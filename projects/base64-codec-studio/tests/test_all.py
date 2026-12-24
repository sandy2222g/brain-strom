import pytest
from b64studio.api import app
from b64studio.core import transform_text
from fastapi.testclient import TestClient

client = TestClient(app)


@pytest.mark.parametrize("codec", ["base64", "base64url", "hex"])
def test_roundtrip_codecs(codec):
    enc = transform_text("hello world!", mode="encode", codec=codec)
    dec = transform_text(enc["output"], mode="decode", codec=codec)
    assert dec["output"] == "hello world!"
    assert dec["codec"] == codec


def test_unpadded_base64_decode():
    # "hello" -> "aGVsbG8="
    assert transform_text("aGVsbG8", mode="decode", codec="base64")["output"] == "hello"
    assert transform_text("aGVsbG8", mode="decode", codec="base64url")["output"] == "hello"


def test_invalid_args_and_payload():
    with pytest.raises(ValueError):
        transform_text("hi", mode="zip", codec="base64")
    with pytest.raises(ValueError):
        transform_text("hi", mode="encode", codec="rot13")
    with pytest.raises(ValueError):
        transform_text("not-hex!", mode="decode", codec="hex")


def test_api_health_index_and_transform():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/transform", json={"text": "hi", "mode": "encode", "codec": "hex"})
    assert ok.status_code == 200
    assert ok.json()["output"] == "6869"

    bad = client.post("/transform", json={"text": "zz", "mode": "decode", "codec": "hex"})
    assert bad.status_code == 400

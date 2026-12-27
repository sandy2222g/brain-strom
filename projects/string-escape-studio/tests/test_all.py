import pytest
from fastapi.testclient import TestClient
from strescape.api import app
from strescape.core import transform_string

client = TestClient(app)


@pytest.mark.parametrize("kind", ["json", "html", "url"])
def test_roundtrip(kind):
    sample = 'Hello <world> "a&b" 100%!'
    esc = transform_string(sample, mode="escape", kind=kind)["output"]
    dec = transform_string(esc, mode="unescape", kind=kind)["output"]
    assert dec == sample


def test_invalid_inputs():
    with pytest.raises(ValueError):
        transform_string("hi", mode="flip", kind="json")
    with pytest.raises(ValueError):
        transform_string("hi", mode="escape", kind="xml")
    with pytest.raises(ValueError):
        transform_string("not-quoted-json", mode="unescape", kind="json")
    with pytest.raises(ValueError):
        transform_string("123", mode="unescape", kind="json")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/transform", json={"text": "a&b", "mode": "escape", "kind": "html"})
    assert ok.status_code == 200
    assert ok.json()["output"] == "a&amp;b"

    assert client.post("/transform", json={"text": "bad", "mode": "unescape", "kind": "json"}).status_code == 400

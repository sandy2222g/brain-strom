import pytest
from asciitbl.api import app
from asciitbl.core import inspect_text, lookup_code
from fastapi.testclient import TestClient

client = TestClient(app)


def test_lookup_code_and_invalid():
    assert lookup_code(0)["name"] == "NUL"
    assert lookup_code(0)["category"] == "control"
    assert lookup_code(65)["name"] == "A"
    assert lookup_code(65)["hex"] == "0x41"
    assert lookup_code(97)["category"] == "lowercase"
    assert lookup_code(127)["name"] == "DEL"

    with pytest.raises(ValueError):
        lookup_code(-1)
    with pytest.raises(ValueError):
        lookup_code(128)


def test_inspect_text_with_unicode():
    items = inspect_text("Aé")
    assert len(items) == 2
    assert items[0]["category"] == "uppercase"
    assert items[1]["category"] == "non-ascii"
    assert items[1]["name"] == "UNICODE"


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    assert client.get("/code/65").json()["name"] == "A"
    assert client.get("/code/200").status_code == 400
    assert client.post("/inspect", json={"text": "Hi"}).json()["count"] == 2

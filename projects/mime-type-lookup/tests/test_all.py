import pytest
from fastapi.testclient import TestClient
from mimelookup.api import app
from mimelookup.core import by_filename, by_mime

client = TestClient(app)


def test_by_filename_and_extension():
    assert by_filename(".json")["mime_type"] == "application/json"
    assert by_filename("image.svg")["mime_type"] == "image/svg+xml"
    assert by_filename("photo.png")["mime_type"] == "image/png"
    assert by_filename("unknown.zzzzzz")["found"] is False


def test_by_mime_reverse_lookup():
    res = by_mime("application/json")
    assert res["found"] is True
    assert ".json" in res["extensions"]
    assert by_mime("application/x-does-not-exist")["found"] is False


def test_empty_inputs_raise():
    with pytest.raises(ValueError):
        by_filename("   ")
    with pytest.raises(ValueError):
        by_mime("   ")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    f = client.post("/by-filename", json={"filename": "data.csv"})
    assert f.status_code == 200
    assert f.json()["mime_type"] == "text/csv"

    m = client.post("/by-mime", json={"mime_type": "image/png"})
    assert m.status_code == 200
    assert ".png" in m.json()["extensions"]

    assert client.post("/by-filename", json={"filename": ""}).status_code == 400
    assert client.post("/by-mime", json={"mime_type": ""}).status_code == 400

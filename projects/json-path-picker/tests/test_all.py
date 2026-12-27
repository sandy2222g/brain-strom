import pytest
from fastapi.testclient import TestClient
from jpathpick.api import app
from jpathpick.core import pick_path

client = TestClient(app)

SAMPLE = {"user": {"name": "Ada", "items": ["book", "pen", "lamp"]}}


def test_pick_dot_and_bracket_paths():
    assert pick_path(SAMPLE, "user.name") == {
        "found": True,
        "value": "Ada",
        "type": "string",
        "path": "user.name",
    }
    assert pick_path(SAMPLE, "$.user.items[0]")["value"] == "book"
    assert pick_path(SAMPLE, "user.items[-1]")["value"] == "lamp"


def test_pick_missing_and_invalid_path():
    miss = pick_path(SAMPLE, "user.missing")
    assert miss["found"] is False
    assert miss["type"] == "none"

    with pytest.raises(ValueError):
        pick_path(SAMPLE, "")
    with pytest.raises(ValueError):
        pick_path(SAMPLE, "user.items[0")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/pick", json={"data": SAMPLE, "path": "$.user.items[1]"})
    assert ok.status_code == 200
    assert ok.json()["value"] == "pen"

    assert client.post("/pick", json={"data": SAMPLE, "path": "bad["}).status_code == 400

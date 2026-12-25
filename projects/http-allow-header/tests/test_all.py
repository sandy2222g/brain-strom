import pytest
from allowhdr.api import app
from allowhdr.core import build_allow_header
from fastapi.testclient import TestClient

client = TestClient(app)


def test_build_allow_header_cases() -> None:
    res = build_allow_header(["post", "GET", "get", "options"])
    assert res == {
        "header": "GET, POST, OPTIONS",
        "methods": ["GET", "POST", "OPTIONS"],
        "count": 3,
    }


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        build_allow_header([])
    with pytest.raises(ValueError, match="Unknown HTTP method"):
        build_allow_header(["GET", "BREW"])


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Allow Header Builder" in index_res.text

    ok_res = client.post("/build", json={"methods": ["delete", "get"]})
    assert ok_res.status_code == 200
    assert ok_res.json()["header"] == "GET, DELETE"

    bad_res = client.post("/build", json={"methods": []})
    assert bad_res.status_code == 400

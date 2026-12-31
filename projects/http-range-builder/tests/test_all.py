import pytest
from fastapi.testclient import TestClient
from rangebuild.api import app
from rangebuild.core import build_content_range

client = TestClient(app)


def test_build_content_range_cases() -> None:
    res = build_content_range(0, 499, total=1000)
    assert res == {
        "content_range": "bytes 0-499/1000",
        "range_request": "bytes=0-499",
        "length": 500,
    }

    unknown = build_content_range(10, 19, total=None)
    assert unknown["content_range"] == "bytes 10-19/*"
    assert unknown["length"] == 10


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-negative"):
        build_content_range(-1, 10)
    with pytest.raises(ValueError, match="greater than or equal"):
        build_content_range(10, 5)
    with pytest.raises(ValueError, match="strictly less"):
        build_content_range(0, 100, total=100)


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Range Builder" in index_res.text

    ok_res = client.post("/build", json={"start": 0, "end": 9, "total": 100})
    assert ok_res.status_code == 200
    assert ok_res.json()["content_range"] == "bytes 0-9/100"

    bad_res = client.post("/build", json={"start": 10, "end": 5})
    assert bad_res.status_code == 400

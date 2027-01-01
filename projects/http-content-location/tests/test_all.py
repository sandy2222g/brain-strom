import pytest
from clocparse.api import app
from clocparse.core import resolve_content_location
from fastapi.testclient import TestClient

client = TestClient(app)


def test_resolve_content_location_cases() -> None:
    rel = resolve_content_location("https://example.com/docs/latest", "/docs/v2/index.html")
    assert rel == {
        "resolved_url": "https://example.com/docs/v2/index.html",
        "same_origin": True,
        "is_relative": True,
    }

    abs_cross = resolve_content_location("https://a.test/x", "https://b.test/y")
    assert abs_cross == {
        "resolved_url": "https://b.test/y",
        "same_origin": False,
        "is_relative": False,
    }


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        resolve_content_location("https://a.test/x", "   ")
    with pytest.raises(ValueError, match="scheme and host"):
        resolve_content_location("/relative", "/y")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Content-Location Resolver" in index_res.text

    ok_res = client.post("/resolve", json={"request_url": "https://a.test/x", "content_location": "y"})
    assert ok_res.status_code == 200
    assert ok_res.json()["resolved_url"] == "https://a.test/y"

    bad_res = client.post("/resolve", json={"request_url": "bad", "content_location": "y"})
    assert bad_res.status_code == 400

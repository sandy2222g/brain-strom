import pytest
from fastapi.testclient import TestClient
from slugurl.api import app
from slugurl.core import build_url, slugify

client = TestClient(app)


def test_slugify_unicode_punctuation_and_limits():
    assert slugify("Café Launch: 2026 Guide!") == "cafe-launch-2026-guide"
    assert slugify("Hello___World", separator="_") == "hello_world"
    assert slugify("one two three four", max_length=8) == "one-two"


def test_slugify_invalid_args():
    with pytest.raises(ValueError):
        slugify("hello", separator="")
    with pytest.raises(ValueError):
        slugify("hello", max_length=0)


def test_build_url_utm_and_invalid_base():
    result = build_url(
        "https://example.com/blog/",
        "New Post!",
        utm_source="newsletter",
        utm_medium="email",
    )
    assert result["slug"] == "new-post"
    assert result["url"] == "https://example.com/blog/new-post?utm_source=newsletter&utm_medium=email"

    with pytest.raises(ValueError):
        build_url("not-a-url", "Hello")


def test_api_health_index_and_build():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post(
        "/build",
        json={"base_url": "https://example.com", "title": "Hi There", "utm_source": "gh"},
    )
    assert ok.status_code == 200
    assert ok.json()["url"] == "https://example.com/hi-there?utm_source=gh"

    bad = client.post("/build", json={"base_url": "bad", "title": "Hi"})
    assert bad.status_code == 400

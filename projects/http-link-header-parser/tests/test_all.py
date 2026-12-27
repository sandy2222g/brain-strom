import pytest
from fastapi.testclient import TestClient
from httplink.api import app
from httplink.core import parse_link_header

client = TestClient(app)


def test_parse_link_header_multiple_and_prefix() -> None:
    raw = (
        'Link: <https://api.example.com/items?page=2>; rel="next"; title="Next", '
        '<https://api.example.com/items?page=5>; rel="last"'
    )
    res = parse_link_header(raw)
    assert res["count"] == 2
    assert res["by_rel"] == {
        "next": "https://api.example.com/items?page=2",
        "last": "https://api.example.com/items?page=5",
    }
    assert res["links"][0]["params"]["title"] == "Next"


def test_invalid_link_header() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_link_header("   ")
    with pytest.raises(ValueError, match="Invalid Link header entry"):
        parse_link_header("not-a-link")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "HTTP Link Header Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": '<https://example.com/2>; rel="next"'})
    assert ok_res.status_code == 200
    assert ok_res.json()["by_rel"]["next"] == "https://example.com/2"

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400

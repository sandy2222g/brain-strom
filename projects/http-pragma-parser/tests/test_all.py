import pytest
from fastapi.testclient import TestClient
from pragmahdr.api import app
from pragmahdr.core import parse_pragma

client = TestClient(app)


def test_parse_pragma_cases() -> None:
    res = parse_pragma("Pragma: no-cache, foo, NO-CACHE")
    assert res == {
        "directives": ["no-cache", "foo"],
        "no_cache": True,
        "cache_control_equivalent": "no-cache",
    }

    other = parse_pragma("akamai-x-cache-on")
    assert other == {
        "directives": ["akamai-x-cache-on"],
        "no_cache": False,
        "cache_control_equivalent": "",
    }


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_pragma("   ")
    with pytest.raises(ValueError, match="at least one"):
        parse_pragma("Pragma:   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Pragma Header Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "no-cache"})
    assert ok_res.status_code == 200
    assert ok_res.json()["no_cache"] is True

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400

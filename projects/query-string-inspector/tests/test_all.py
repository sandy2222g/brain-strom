import pytest
from fastapi.testclient import TestClient
from qsinspect.api import app
from qsinspect.core import inspect_url

client = TestClient(app)


def test_inspect_full_url_sort_duplicates_and_drop_empty():
    res = inspect_url("https://example.com/search?z=1&a=2&a=3&empty=", sort_keys=True, drop_empty=True)
    assert res["normalized_url"] == "https://example.com/search?a=2&a=3&z=1"
    assert res["duplicates"] == ["a"]
    assert res["count"] == 3


def test_inspect_bare_query_string():
    res = inspect_url("?b=2&a=1", sort_keys=True)
    assert res["normalized_url"] == "?a=1&b=2"
    assert res["query_string"] == "a=1&b=2"


def test_inspect_empty_raises():
    with pytest.raises(ValueError):
        inspect_url("   ")


def test_api_health_index_and_inspect():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/inspect", json={"raw": "b=2&a=1"})
    assert ok.status_code == 200
    assert ok.json()["query_string"] == "a=1&b=2"

    bad = client.post("/inspect", json={"raw": ""})
    assert bad.status_code == 400

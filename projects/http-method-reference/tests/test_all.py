import pytest
from fastapi.testclient import TestClient
from httpmethods.api import app
from httpmethods.core import list_methods, lookup_method

client = TestClient(app)


def test_lookup_and_list_methods() -> None:
    methods = list_methods()
    assert len(methods) == 9
    assert [m["method"] for m in methods] == sorted(m["method"] for m in methods)

    get = lookup_method("get")
    assert get["safe"] is True
    assert get["idempotent"] is True
    assert get["cacheable"] is True

    post = lookup_method("POST")
    assert post["safe"] is False
    assert post["idempotent"] is False
    assert post["request_body"] is True

    assert lookup_method("PUT")["idempotent"] is True
    assert lookup_method("DELETE")["idempotent"] is True
    assert lookup_method("PATCH")["request_body"] is True

    with pytest.raises(ValueError, match="Unknown HTTP method"):
        lookup_method("BOGUS")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "HTTP Method Reference" in index_res.text

    all_res = client.get("/methods")
    assert all_res.status_code == 200
    assert len(all_res.json()["methods"]) == 9

    get_res = client.get("/methods/get")
    assert get_res.status_code == 200
    assert get_res.json()["method"] == "GET"

    bad_res = client.get("/methods/bogus")
    assert bad_res.status_code == 404

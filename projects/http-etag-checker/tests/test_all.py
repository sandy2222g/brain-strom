import pytest
from etagchk.api import app
from etagchk.core import check_etag
from fastapi.testclient import TestClient

client = TestClient(app)


def test_etag_weak_strong_and_wildcard():
    w = check_etag('W/"abc"', '"abc"', strong=False)
    assert w["matched"] is True
    assert w["status_code"] == 304

    s = check_etag('W/"abc"', '"abc"', strong=True)
    assert s["matched"] is False
    assert s["status_code"] == 200

    wc = check_etag('"abc"', "*", strong=True)
    assert wc["matched"] is True
    assert wc["status_code"] == 304


def test_invalid_etag_raises():
    with pytest.raises(ValueError):
        check_etag("unquoted", '"abc"')
    with pytest.raises(ValueError):
        check_etag('"abc"', "")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/check", json={"current_etag": '"v1"', "if_none_match": '"v0", "v1"'})
    assert ok.status_code == 200
    assert ok.json()["status_code"] == 304

    assert client.post("/check", json={"current_etag": "bad", "if_none_match": "*"}).status_code == 400

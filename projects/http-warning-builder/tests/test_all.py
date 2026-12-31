import pytest
from fastapi.testclient import TestClient
from warnhdr.api import app
from warnhdr.core import build_warning

client = TestClient(app)


def test_build_warning_cases() -> None:
    res = build_warning(110, "proxy.local", "Response is stale")
    assert res == {
        "header": '110 proxy.local "Response is stale"',
        "code": 110,
        "warn_text": "Response is stale",
    }

    dated = build_warning(299, "-", "Deprecated", date_http="Wed, 21 Oct 2015 07:28:00 GMT")
    assert dated["header"] == '299 - "Deprecated" "Wed, 21 Oct 2015 07:28:00 GMT"'


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="Unsupported"):
        build_warning(1999, "-", "bad")
    with pytest.raises(ValueError, match="agent"):
        build_warning(110, "   ", "text")
    with pytest.raises(ValueError, match="text"):
        build_warning(110, "-", "   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Warning Header Builder" in index_res.text

    ok_res = client.post("/build", json={"code": 199, "agent": "-", "text": "Heads up"})
    assert ok_res.status_code == 200
    assert ok_res.json()["header"] == '199 - "Heads up"'

    bad_res = client.post("/build", json={"code": 404, "agent": "-", "text": "Nope"})
    assert bad_res.status_code == 400

import pytest
from fastapi.testclient import TestClient
from redirchk.api import app
from redirchk.core import check_redirect

client = TestClient(app)


def test_check_redirect_cases() -> None:
    r308 = check_redirect(308)
    assert r308["permanent"] is True
    assert r308["preserves_method"] is True
    assert r308["cacheable"] is True

    r303 = check_redirect(303)
    assert r303["permanent"] is False
    assert r303["preserves_method"] is False


def test_invalid_status_raises() -> None:
    with pytest.raises(ValueError, match="Unsupported"):
        check_redirect(200)


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Redirect Status Checker" in index_res.text

    ok_res = client.post("/check", json={"status": 307})
    assert ok_res.status_code == 200
    assert ok_res.json()["preserves_method"] is True

    bad_res = client.post("/check", json={"status": 404})
    assert bad_res.status_code == 400

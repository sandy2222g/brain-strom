import pytest
from exphdr.api import app
from exphdr.core import check_expect
from fastapi.testclient import TestClient

client = TestClient(app)


def test_check_expect_cases() -> None:
    cont = check_expect("Expect: 100-Continue")
    assert cont["directive"] == "100-continue"
    assert cont["is_continue"] is True
    assert cont["status_on_fail"] == 417

    other = check_expect("200-ok")
    assert other["is_continue"] is False
    assert other["status_on_fail"] == 417


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        check_expect("   ")
    with pytest.raises(ValueError, match="directive"):
        check_expect("Expect:   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Expect Header Checker" in index_res.text

    ok_res = client.post("/check", json={"header": "100-continue"})
    assert ok_res.status_code == 200
    assert ok_res.json()["is_continue"] is True

    bad_res = client.post("/check", json={"header": ""})
    assert bad_res.status_code == 400

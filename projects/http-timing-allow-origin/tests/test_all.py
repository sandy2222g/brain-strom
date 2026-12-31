import pytest
from fastapi.testclient import TestClient
from taoheader.api import app
from taoheader.core import parse_tao

client = TestClient(app)


def test_parse_tao_cases() -> None:
    res = parse_tao("Timing-Allow-Origin: https://a.test, https://b.test, https://a.test")
    assert res == {
        "origins": ["https://a.test", "https://b.test"],
        "wildcard": False,
        "count": 2,
    }

    wild = parse_tao("*")
    assert wild == {"origins": ["*"], "wildcard": True, "count": 1}


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_tao("   ")
    with pytest.raises(ValueError, match="at least one"):
        parse_tao("Timing-Allow-Origin:   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Timing-Allow-Origin" in index_res.text

    ok_res = client.post("/parse", json={"header": "*"})
    assert ok_res.status_code == 200
    assert ok_res.json()["wildcard"] is True

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400

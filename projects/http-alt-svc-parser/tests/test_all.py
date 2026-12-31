import pytest
from altsvc.api import app
from altsvc.core import parse_alt_svc
from fastapi.testclient import TestClient

client = TestClient(app)


def test_parse_alt_svc_cases() -> None:
    res = parse_alt_svc('Alt-Svc: h3=":443"; ma=86400, h2="alt.example:8000"')
    assert res == {
        "clear": False,
        "count": 2,
        "services": [
            {"protocol": "h3", "authority": ":443", "max_age": 86400},
            {"protocol": "h2", "authority": "alt.example:8000", "max_age": None},
        ],
    }

    clr = parse_alt_svc("clear")
    assert clr == {"clear": True, "services": [], "count": 0}


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_alt_svc("   ")
    with pytest.raises(ValueError, match="Invalid Alt-Svc"):
        parse_alt_svc("not-valid")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Alt-Svc Header Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": 'h3=":443"; ma=3600'})
    assert ok_res.status_code == 200
    assert ok_res.json()["count"] == 1

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400

import pytest
from fastapi.testclient import TestClient
from varyhdr.api import app
from varyhdr.core import normalize_vary

client = TestClient(app)


def test_normalize_vary_cases() -> None:
    res = normalize_vary("Vary: accept-encoding, origin, ACCEPT-ENCODING, user-agent")
    assert res == {
        "header": "Accept-Encoding, Origin, User-Agent",
        "fields": ["Accept-Encoding", "Origin", "User-Agent"],
        "has_wildcard": False,
        "warnings": [],
    }

    wild = normalize_vary("*")
    assert wild["has_wildcard"] is True
    assert len(wild["warnings"]) == 1


def test_empty_input_raises() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        normalize_vary("   ")
    with pytest.raises(ValueError, match="at least one"):
        normalize_vary("Vary:   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Vary Header" in index_res.text

    ok_res = client.post("/normalize", json={"header": "origin, accept-encoding, origin"})
    assert ok_res.status_code == 200
    assert ok_res.json()["header"] == "Origin, Accept-Encoding"

    bad_res = client.post("/normalize", json={"header": ""})
    assert bad_res.status_code == 400

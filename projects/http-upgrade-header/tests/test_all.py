import pytest
from fastapi.testclient import TestClient
from upghdr.api import app
from upghdr.core import parse_upgrade

client = TestClient(app)


def test_parse_upgrade_cases() -> None:
    res = parse_upgrade("Upgrade: HTTP/2.0, websocket, h2c")
    assert res == {
        "protocols": [
            {"name": "HTTP", "version": "2.0"},
            {"name": "websocket", "version": None},
            {"name": "h2c", "version": None},
        ],
        "websocket": True,
        "h2c": True,
    }


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_upgrade("   ")
    with pytest.raises(ValueError, match="at least one"):
        parse_upgrade("Upgrade:   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Upgrade Header Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "websocket"})
    assert ok_res.status_code == 200
    assert ok_res.json()["websocket"] is True

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400

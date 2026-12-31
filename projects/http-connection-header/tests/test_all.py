import pytest
from connhdr.api import app
from connhdr.core import parse_connection
from fastapi.testclient import TestClient

client = TestClient(app)


def test_parse_connection_cases() -> None:
    res = parse_connection("Connection: keep-alive, Upgrade, KEEP-ALIVE")
    assert res == {
        "tokens": ["keep-alive", "upgrade"],
        "keep_alive": True,
        "close": False,
        "upgrade": True,
    }

    closed = parse_connection("close")
    assert closed["close"] is True
    assert closed["keep_alive"] is False


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_connection("   ")
    with pytest.raises(ValueError, match="at least one"):
        parse_connection("Connection:   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Connection Header Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "keep-alive"})
    assert ok_res.status_code == 200
    assert ok_res.json()["keep_alive"] is True

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400

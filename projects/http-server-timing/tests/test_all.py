import pytest
from fastapi.testclient import TestClient
from srvtiming.api import app
from srvtiming.core import parse_server_timing

client = TestClient(app)


def test_parse_server_timing_cases() -> None:
    res = parse_server_timing('Server-Timing: miss, db;dur=53.2;desc="DB", app;dur=46.8')
    assert res == {
        "count": 3,
        "total_dur_ms": 100.0,
        "metrics": [
            {"name": "miss", "dur": None, "desc": None},
            {"name": "db", "dur": 53.2, "desc": "DB"},
            {"name": "app", "dur": 46.8, "desc": None},
        ],
    }


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_server_timing("   ")
    with pytest.raises(ValueError, match="Invalid dur"):
        parse_server_timing("db;dur=abc")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Server-Timing Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "cache;dur=12.5"})
    assert ok_res.status_code == 200
    assert ok_res.json()["total_dur_ms"] == 12.5

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400

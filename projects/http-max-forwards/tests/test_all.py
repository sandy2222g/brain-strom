import pytest
from fastapi.testclient import TestClient
from maxfwd.api import app
from maxfwd.core import step_max_forwards

client = TestClient(app)


def test_step_max_forwards_cases() -> None:
    fwd = step_max_forwards(3)
    assert fwd == {"previous": 3, "next": 2, "should_forward": True, "action": "forward"}

    stop = step_max_forwards(0)
    assert stop == {"previous": 0, "next": None, "should_forward": False, "action": "respond"}


def test_negative_raises() -> None:
    with pytest.raises(ValueError, match="non-negative"):
        step_max_forwards(-1)


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Max-Forwards Stepper" in index_res.text

    ok_res = client.post("/step", json={"value": 2})
    assert ok_res.status_code == 200
    assert ok_res.json()["next"] == 1

    bad_res = client.post("/step", json={"value": -3})
    assert bad_res.status_code == 400

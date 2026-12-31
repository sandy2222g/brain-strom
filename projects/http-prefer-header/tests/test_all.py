import pytest
from fastapi.testclient import TestClient
from prefhdr.api import app
from prefhdr.core import parse_prefer

client = TestClient(app)


def test_parse_prefer_cases() -> None:
    res = parse_prefer("Prefer: respond-async, return=representation, wait=10")
    assert res == {
        "preferences": {
            "respond-async": True,
            "return": "representation",
            "wait": "10",
        },
        "respond_async": True,
        "count": 3,
    }


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_prefer("   ")
    with pytest.raises(ValueError, match="at least one"):
        parse_prefer("Prefer:   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Prefer Header Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "return=minimal"})
    assert ok_res.status_code == 200
    assert ok_res.json()["respond_async"] is False

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400

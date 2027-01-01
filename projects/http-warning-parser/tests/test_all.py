import pytest
from fastapi.testclient import TestClient
from warnparse.api import app
from warnparse.core import parse_warning

client = TestClient(app)


def test_parse_warning_cases() -> None:
    res = parse_warning(
        'Warning: 110 cache.example "Response is Stale" "Wed, 21 Oct 2015 07:28:00 GMT"'
    )
    assert res == {
        "code": 110,
        "agent": "cache.example",
        "text": "Response is Stale",
        "date": "Wed, 21 Oct 2015 07:28:00 GMT",
    }

    no_date = parse_warning('199 - "Heads up"')
    assert no_date == {"code": 199, "agent": "-", "text": "Heads up", "date": None}


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_warning("   ")
    with pytest.raises(ValueError, match="Invalid Warning"):
        parse_warning("bad warning")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Warning Header Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": '214 proxy "Transformed"'})
    assert ok_res.status_code == 200
    assert ok_res.json()["code"] == 214

    bad_res = client.post("/parse", json={"header": "nope"})
    assert bad_res.status_code == 400

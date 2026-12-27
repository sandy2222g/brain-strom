import pytest
from fastapi.testclient import TestClient
from logfilter.api import app
from logfilter.core import filter_logs

client = TestClient(app)

LOGS = """DEBUG init
INFO ready
WARN retrying
WARNING timeout
ERROR failed
FATAL crash
untagged line"""


def test_filter_levels_and_query():
    res = filter_logs(LOGS, min_level="WARNING")
    assert res["counts"]["WARNING"] == 2
    assert res["counts"]["CRITICAL"] == 1
    assert res["counts"]["UNKNOWN"] == 1
    assert res["matched_count"] == 4

    q = filter_logs(LOGS, min_level="INFO", query="retry")
    assert q["matched_count"] == 1
    assert q["lines"][0]["level"] == "WARNING"


def test_invalid_min_level_raises():
    with pytest.raises(ValueError):
        filter_logs(LOGS, min_level="TRACE")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/filter", json={"text": LOGS, "min_level": "ERROR"})
    assert ok.status_code == 200
    assert ok.json()["matched_count"] == 2

    assert client.post("/filter", json={"text": LOGS, "min_level": "BAD"}).status_code == 400

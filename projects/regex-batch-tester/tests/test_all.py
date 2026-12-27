import pytest
from fastapi.testclient import TestClient
from regexbatch.api import app
from regexbatch.core import test_batch as run_batch

client = TestClient(app)


def test_search_vs_fullmatch_and_ignore_case():
    res = run_batch(r"foo", ["foo", "barFOO", "baz"], ignore_case=True, full_match=False)
    assert res["matched_count"] == 2
    assert [r["matched"] for r in res["results"]] == [True, True, False]

    full = run_batch(r"foo", ["foo", "barfoo"], ignore_case=False, full_match=True)
    assert full["matched_count"] == 1
    assert [r["matched"] for r in full["results"]] == [True, False]


def test_capture_groups():
    res = run_batch(r"(\w+)=(\d+)", ["a=10", "bad"])
    assert res["results"][0]["match"] == "a=10"
    assert res["results"][0]["groups"] == ["a", "10"]
    assert res["results"][1]["match"] is None


def test_invalid_or_empty_pattern_raises():
    with pytest.raises(ValueError):
        run_batch("", ["abc"])
    with pytest.raises(ValueError):
        run_batch("[unclosed", ["abc"])


def test_api_health_index_and_test():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/test", json={"pattern": r"\d+", "text": "a1\nbb\n3"})
    assert ok.status_code == 200
    assert ok.json()["matched_count"] == 2

    bad = client.post("/test", json={"pattern": "(", "text": "abc"})
    assert bad.status_code == 400

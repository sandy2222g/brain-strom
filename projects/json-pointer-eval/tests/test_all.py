import pytest
from fastapi.testclient import TestClient
from jptreval.api import app
from jptreval.core import eval_pointer

client = TestClient(app)

SAMPLE = {"foo": ["bar", "baz"], "a/b": 42, "m~n": True, "": 0}


def test_eval_pointer_cases() -> None:
    assert eval_pointer(SAMPLE, "")["value"] == SAMPLE
    assert eval_pointer(SAMPLE, "/foo/1") == {
        "found": True,
        "value": "baz",
        "type": "string",
        "tokens": ["foo", "1"],
    }
    assert eval_pointer(SAMPLE, "/a~1b")["value"] == 42
    assert eval_pointer(SAMPLE, "/m~0n")["value"] is True
    assert eval_pointer(SAMPLE, "/missing")["found"] is False
    assert eval_pointer(SAMPLE, "/foo/9")["found"] is False


def test_invalid_pointer_raises() -> None:
    with pytest.raises(ValueError, match="start with '/'"):
        eval_pointer(SAMPLE, "foo/bar")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "JSON Pointer Eval" in index_res.text

    ok_res = client.post("/eval", json={"data": SAMPLE, "pointer": "/a~1b"})
    assert ok_res.status_code == 200
    assert ok_res.json()["value"] == 42

    bad_res = client.post("/eval", json={"data": SAMPLE, "pointer": "no-slash"})
    assert bad_res.status_code == 400

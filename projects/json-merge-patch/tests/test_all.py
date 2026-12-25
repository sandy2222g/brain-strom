from fastapi.testclient import TestClient
from jmergepatch.api import app
from jmergepatch.core import apply_merge_patch

client = TestClient(app)


def test_apply_merge_patch_rfc7396() -> None:
    target = {
        "a": "b",
        "c": {"d": "e", "f": "g"},
        "remove": True,
    }
    patch = {
        "a": "z",
        "c": {"f": None, "h": 1},
        "remove": None,
        "added": [1, 2],
    }
    res = apply_merge_patch(target, patch)
    assert res == {
        "a": "z",
        "c": {"d": "e", "h": 1},
        "added": [1, 2],
    }
    assert target["a"] == "b"
    assert target["remove"] is True
    assert apply_merge_patch(target, "replacement") == "replacement"
    assert apply_merge_patch("scalar", {"a": 1, "b": None}) == {"a": 1}


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "JSON Merge Patch" in index_res.text

    res = client.post("/apply", json={"target": {"a": 1, "b": 2}, "patch": {"b": None, "c": 3}})
    assert res.status_code == 200
    assert res.json() == {"result": {"a": 1, "c": 3}}

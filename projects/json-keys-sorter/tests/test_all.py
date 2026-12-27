import pytest
from fastapi.testclient import TestClient
from jkeysort.api import app
from jkeysort.core import sort_json_keys

client = TestClient(app)


def test_recursive_sort_and_drop_nulls() -> None:
    raw = '{"b": 1, "a": {"z": null, "c": 2}, "n": null, "arr": [{"y": 1, "x": null}]}'
    res = sort_json_keys(raw, reverse=False, drop_nulls=True, indent=2)
    assert res["top_level_keys"] == ["a", "arr", "b"]
    assert res["removed_nulls"] == 3
    assert '"a": {' in res["output"]
    assert "null" not in res["output"]

    rev = sort_json_keys('{"a": 1, "b": 2, "c": 3}', reverse=True, indent=0)
    assert rev["top_level_keys"] == ["c", "b", "a"]
    assert rev["removed_nulls"] == 0
    assert rev["output"] == '{"c": 3, "b": 2, "a": 1}'


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="Invalid JSON"):
        sort_json_keys("{bad")
    with pytest.raises(ValueError, match="indent"):
        sort_json_keys("{}", indent=9)
    with pytest.raises(ValueError, match="indent"):
        sort_json_keys("{}", indent=-1)


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "JSON Keys Sorter" in index_res.text

    ok_res = client.post(
        "/sort",
        json={"raw_json": '{"b": 1, "a": 2}', "reverse": False, "drop_nulls": False, "indent": 2},
    )
    assert ok_res.status_code == 200
    assert ok_res.json()["top_level_keys"] == ["a", "b"]

    bad_res = client.post("/sort", json={"raw_json": "{nope"})
    assert bad_res.status_code == 400

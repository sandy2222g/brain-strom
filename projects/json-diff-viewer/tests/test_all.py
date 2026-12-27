from fastapi.testclient import TestClient
from jsondiff.api import app
from jsondiff.core import diff_json

client = TestClient(app)


def test_diff_equal_and_nested():
    assert diff_json({"a": 1}, {"a": 1})["equal"] is True

    res = diff_json(
        {"a": 1, "b": 2, "arr": [1, 2], "flag": True},
        {"a": 1, "c": 3, "arr": [1, 9, 3], "flag": 1},
    )
    assert res["equal"] is False
    assert res["added"] == [{"path": "$.arr[2]", "value": 3}, {"path": "$.c", "value": 3}] or (
        {"path": "$.c", "value": 3} in res["added"] and {"path": "$.arr[2]", "value": 3} in res["added"]
    )
    assert res["removed"] == [{"path": "$.b", "value": 2}]
    assert {"path": "$.arr[1]", "left": 2, "right": 9} in res["changed"]
    assert {"path": "$.flag", "left": True, "right": 1} in res["changed"]


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    res = client.post("/diff", json={"left": {"x": 1}, "right": {"x": 2}})
    assert res.status_code == 200
    assert res.json()["equal"] is False
    assert res.json()["summary"]["changed"] == 1

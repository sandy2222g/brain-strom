from fastapi.testclient import TestClient
from qdiff.api import app
from qdiff.core import diff_queries

client = TestClient(app)


def test_diff_queries_cases() -> None:
    same = diff_queries("https://example.com?a=1&b=2", "https://example.com?b=2&a=1")
    assert same["equal"] is True
    assert same["unchanged"] == ["a", "b"]

    diff = diff_queries(
        "https://example.com?a=1&b=2&c=old",
        "https://example.com?a=1&c=new&d=x&d=y",
    )
    assert diff["equal"] is False
    assert diff["added"] == {"d": ["x", "y"]}
    assert diff["removed"] == {"b": ["2"]}
    assert diff["changed"] == [{"key": "c", "left": ["old"], "right": ["new"]}]
    assert diff["unchanged"] == ["a"]

    bare = diff_queries("?x=1", "x=2")
    assert bare["changed"] == [{"key": "x", "left": ["1"], "right": ["2"]}]


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "HTTP Query Diff" in index_res.text

    res = client.post("/diff", json={"left_url": "a=1", "right_url": "a=1&b=2"})
    assert res.status_code == 200
    assert res.json()["added"] == {"b": ["2"]}

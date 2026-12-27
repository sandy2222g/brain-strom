from envdiff.api import app
from envdiff.core import diff_env, parse_env
from fastapi.testclient import TestClient

client = TestClient(app)


def test_parse_env_comments_quotes_export_and_duplicates():
    text = """
    # comment
    export FOO="bar"
    BAZ='qux'
    FOO=override
    EMPTY=
    """
    mapping, duplicates = parse_env(text)
    assert mapping == {"FOO": "override", "BAZ": "qux", "EMPTY": ""}
    assert duplicates == ["FOO"]


def test_diff_env_summary():
    left = "A=1\nB=2\nC=3\n"
    right = "B=20\nC=3\nD=\n"
    result = diff_env(left, right)
    assert result["added"] == ["D"]
    assert result["removed"] == ["A"]
    assert result["changed"] == [{"key": "B", "left": "2", "right": "20"}]
    assert result["unchanged"] == ["C"]
    assert result["empty_values"] == ["D"]


def test_api_health_index_and_diff():
    assert client.get("/health").json() == {"status": "ok"}
    index = client.get("/")
    assert index.status_code == 200
    assert "Env Diff Checker" in index.text

    res = client.post("/diff", json={"left": "A=1\nB=2", "right": "A=1\nB=3\nC=4"})
    assert res.status_code == 200
    body = res.json()
    assert body["added"] == ["C"]
    assert body["changed"] == [{"key": "B", "left": "2", "right": "3"}]

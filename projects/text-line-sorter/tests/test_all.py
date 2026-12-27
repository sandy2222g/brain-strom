import pytest
from fastapi.testclient import TestClient
from linesort.api import app
from linesort.core import sort_lines

client = TestClient(app)


def test_sort_modes_and_options() -> None:
    alpha = sort_lines("banana\nApple\n\napple\ncherry", mode="alpha", unique=True, ignore_case=True)
    assert alpha["output"] == "Apple\nbanana\ncherry"
    assert alpha["input_lines"] == 5
    assert alpha["output_lines"] == 3
    assert alpha["removed_duplicates"] == 1

    length = sort_lines("aaa\nb\ncc", mode="length", reverse=True)
    assert length["output"] == "aaa\ncc\nb"

    numeric = sort_lines("10\n2.5\n-1\n3", mode="numeric")
    assert numeric["output"] == "-1\n2.5\n3\n10"


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="Invalid mode"):
        sort_lines("a\nb", mode="random")
    with pytest.raises(ValueError, match="Non-numeric"):
        sort_lines("1\nfoo\n3", mode="numeric")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Text Line Sorter" in index_res.text

    ok_res = client.post("/sort", json={"text": "10\n2\n30", "mode": "numeric"})
    assert ok_res.status_code == 200
    assert ok_res.json()["output"] == "2\n10\n30"

    bad_res = client.post("/sort", json={"text": "abc", "mode": "numeric"})
    assert bad_res.status_code == 400

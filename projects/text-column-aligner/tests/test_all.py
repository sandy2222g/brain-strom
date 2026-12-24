import pytest
from colalign.api import app
from colalign.core import align_columns
from fastapi.testclient import TestClient

client = TestClient(app)


def test_align_equals_and_colon():
    res = align_columns("# comment\na = 1\nlong = 2", delimiter="=")
    assert res["aligned_lines"] == 2
    assert res["total_lines"] == 3
    assert res["output"] == "# comment\na    = 1\nlong = 2"

    colon = align_columns("k: 1\nlong_key: 2", delimiter=":")
    assert colon["output"] == "k        : 1\nlong_key : 2"


def test_empty_delimiter_raises():
    with pytest.raises(ValueError):
        align_columns("a = 1", delimiter="")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/align", json={"text": "a=1\nbb=2", "delimiter": "="})
    assert ok.status_code == 200
    assert ok.json()["output"] == "a  = 1\nbb = 2"

    assert client.post("/align", json={"text": "a=1", "delimiter": ""}).status_code == 400

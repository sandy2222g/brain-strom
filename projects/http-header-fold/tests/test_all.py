import pytest
from fastapi.testclient import TestClient

from hdrfold.api import app
from hdrfold.core import fold_header

client = TestClient(app)


def test_fold_header() -> None:
    res = fold_header("X-List", "alpha beta gamma delta epsilon zeta eta", width=25)
    assert res["lines"] >= 2
    lines = res["output"].splitlines()
    assert lines[0].startswith("X-List: ")
    assert all(line.startswith(" ") for line in lines[1:])


def test_fold_header_validation() -> None:
    with pytest.raises(ValueError, match="name"):
        fold_header("  ", "value")
    with pytest.raises(ValueError, match="width"):
        fold_header("X-A", "value", width=10)


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Folder" in client.get("/").text
    ok = client.post("/fold", json={"name": "Host", "value": "example.com", "width": 78})
    assert ok.status_code == 200
    assert ok.json() == {"output": "Host: example.com", "lines": 1}

    bad = client.post("/fold", json={"name": "", "value": "v", "width": 78})
    assert bad.status_code == 400

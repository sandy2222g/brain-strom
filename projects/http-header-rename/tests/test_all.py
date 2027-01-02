import pytest
from fastapi.testclient import TestClient

from hdrrename.api import app
from hdrrename.core import rename_header

client = TestClient(app)


def test_rename_header() -> None:
    raw = "Host: example.com\nx-old: 1\nX-OLD: 2"
    assert rename_header(raw, "X-Old", "X-New") == {
        "output": "Host: example.com\nX-New: 1\nX-New: 2",
        "renamed_count": 2,
    }


def test_rename_header_validation() -> None:
    with pytest.raises(ValueError, match="old_name"):
        rename_header("Host: a", "  ", "B")
    with pytest.raises(ValueError, match="new_name"):
        rename_header("Host: a", "Host", "  ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Renamer" in client.get("/").text
    ok = client.post(
        "/rename",
        json={"raw_headers": "Host: a", "old_name": "host", "new_name": "H"},
    )
    assert ok.status_code == 200
    assert ok.json() == {"output": "H: a", "renamed_count": 1}

    bad = client.post("/rename", json={"raw_headers": "Host: a", "old_name": "", "new_name": "H"})
    assert bad.status_code == 400

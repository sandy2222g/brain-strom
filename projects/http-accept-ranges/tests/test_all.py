import pytest
from accranges.api import app
from accranges.core import check_accept_ranges
from fastapi.testclient import TestClient

client = TestClient(app)


def test_check_accept_ranges_cases() -> None:
    b = check_accept_ranges("Accept-Ranges: BYTES")
    assert b == {"unit": "bytes", "supports_ranges": True, "supports_resuming": True}

    n = check_accept_ranges("none")
    assert n == {"unit": "none", "supports_ranges": False, "supports_resuming": False}


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        check_accept_ranges("   ")
    with pytest.raises(ValueError, match="Unsupported"):
        check_accept_ranges("items")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Accept-Ranges Checker" in index_res.text

    ok_res = client.post("/check", json={"header": "bytes"})
    assert ok_res.status_code == 200
    assert ok_res.json()["supports_ranges"] is True

    bad_res = client.post("/check", json={"header": "invalid"})
    assert bad_res.status_code == 400

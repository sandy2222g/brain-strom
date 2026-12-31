import pytest
from fastapi.testclient import TestClient
from trailhdr.api import app
from trailhdr.core import validate_trailer

client = TestClient(app)


def test_validate_trailer_cases() -> None:
    ok = validate_trailer(["Expires", "X-Checksum", "expires"])
    assert ok == {
        "valid": True,
        "allowed": ["Expires", "X-Checksum"],
        "forbidden": [],
        "header": "Expires, X-Checksum",
    }

    bad = validate_trailer(["X-Checksum", "Content-Length", "Host"])
    assert bad["valid"] is False
    assert bad["allowed"] == ["X-Checksum"]
    assert bad["forbidden"] == ["Content-Length", "Host"]


def test_empty_headers_raises() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        validate_trailer([])


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Trailer Header Validator" in index_res.text

    ok_res = client.post("/validate", json={"headers": ["X-Sig"]})
    assert ok_res.status_code == 200
    assert ok_res.json()["valid"] is True

    bad_res = client.post("/validate", json={"headers": []})
    assert bad_res.status_code == 400

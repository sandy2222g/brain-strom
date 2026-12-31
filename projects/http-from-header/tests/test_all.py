import pytest
from fastapi.testclient import TestClient
from fromhdr.api import app
from fromhdr.core import validate_from_header

client = TestClient(app)


def test_validate_from_header_cases() -> None:
    res = validate_from_header("From: bot@Example.org")
    assert res == {
        "header": "From: bot@Example.org",
        "email": "bot@Example.org",
        "domain": "example.org",
    }


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        validate_from_header("   ")
    with pytest.raises(ValueError, match="Invalid email"):
        validate_from_header("not-an-email")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "From Header Validator" in index_res.text

    ok_res = client.post("/validate", json={"header": "ops@site.test"})
    assert ok_res.status_code == 200
    assert ok_res.json()["domain"] == "site.test"

    bad_res = client.post("/validate", json={"header": "bad"})
    assert bad_res.status_code == 400

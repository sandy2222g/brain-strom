import pytest
from authparse.api import app
from authparse.core import parse_auth_header
from fastapi.testclient import TestClient

client = TestClient(app)


def test_parse_auth_header_cases() -> None:
    jwt = parse_auth_header("Authorization: Bearer aaa.bbb.ccc")
    assert jwt["scheme"] == "Bearer"
    assert jwt["token_length"] == 11
    assert jwt["details"] == {"dot_segments": 3, "looks_like_jwt": True}

    opaque = parse_auth_header("Bearer tok_12345")
    assert opaque["details"] == {"dot_segments": 1, "looks_like_jwt": False}

    basic = parse_auth_header("Basic QWxhZGRpbjpvcGVuIHNlc2FtZQ==")
    assert basic["scheme"] == "Basic"
    assert basic["details"]["valid_base64"] is True
    assert basic["details"]["username"] == "Aladdin"
    assert basic["details"]["password_masked"] == "*" * len("open sesame")


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_auth_header("   ")
    with pytest.raises(ValueError, match="format"):
        parse_auth_header("Bearer")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Authorization Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "Bearer x.y.z"})
    assert ok_res.status_code == 200
    assert ok_res.json()["details"]["looks_like_jwt"] is True

    bad_res = client.post("/parse", json={"header": "OnlyOneToken"})
    assert bad_res.status_code == 400

import base64
import json

import pytest
from fastapi.testclient import TestClient

from jwtinspect.api import app
from jwtinspect.core import JwtError, decode_jwt

c = TestClient(app)


def _enc(obj: dict) -> str:
    return base64.urlsafe_b64encode(json.dumps(obj).encode()).decode().rstrip("=")


def test_decode_jwt():
    tok = f"{_enc({'alg': 'HS256'})}.{_enc({'sub': '123'})}.sig"
    r = decode_jwt(tok)
    assert r["header"]["alg"] == "HS256" and r["payload"]["sub"] == "123" and r["has_signature"] is True


def test_invalid():
    with pytest.raises(JwtError):
        decode_jwt("not.a.valid.jwt")


def test_api():
    tok = f"{_enc({'alg': 'none'})}.{_enc({'user': 'a'})}.s"
    assert c.get("/health").json() == {"status": "ok"}
    assert c.post("/api/decode", json={"token": tok}).status_code == 200
    assert c.get("/").status_code == 200

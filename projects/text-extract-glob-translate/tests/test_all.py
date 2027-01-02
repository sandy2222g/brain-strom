"""Tests for text-extract-glob-translate."""

import re

import pytest
from fastapi.testclient import TestClient

from globtrans import translate_glob
from globtrans.api import app


def test_translate_glob() -> None:
    res = translate_glob("*.py")
    assert res["glob"] == "*.py"
    assert re.match(res["regex"], "app.py") is not None
    assert re.match(res["regex"], "app.txt") is None
    with pytest.raises(ValueError, match="empty"):
        translate_glob("")


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/translate", json={"pattern": "test_*.py"})
    assert resp.status_code == 200
    assert resp.json()["glob"] == "test_*.py"
    assert client.post("/translate", json={"pattern": ""}).status_code == 400

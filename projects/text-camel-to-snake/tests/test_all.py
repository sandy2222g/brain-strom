from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from camelsnake.api import app
from camelsnake.core import convert_identifiers

client = TestClient(app)


def test_convert_targets_and_acronyms() -> None:
    src = "HTTPServerError my_var first-name"
    assert convert_identifiers(src, target="snake") == {
        "output": "http_server_error my_var first_name",
        "target": "snake",
        "count": 3,
    }
    assert convert_identifiers(src, target="kebab")["output"] == (
        "http-server-error my-var first-name"
    )
    assert convert_identifiers(src, target="camel")["output"] == (
        "httpServerError myVar firstName"
    )
    assert convert_identifiers(src, target="pascal")["output"] == (
        "HttpServerError MyVar FirstName"
    )


def test_invalid_target_raises_value_error() -> None:
    with pytest.raises(ValueError):
        convert_identifiers("fooBar", target="screaming")


def test_api_health_index_and_convert() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Identifier Case Converter" in idx.text

    ok = client.post("/convert", json={"text": "HTTPServerError", "target": "snake"})
    assert ok.status_code == 200
    assert ok.json()["output"] == "http_server_error"

    bad = client.post("/convert", json={"text": "foo", "target": "invalid"})
    assert bad.status_code == 400

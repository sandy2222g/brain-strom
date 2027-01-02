"""Tests for text-extract-shlex-split."""

import pytest
from fastapi.testclient import TestClient

from shxsplit import split_shell
from shxsplit.api import app


def test_split_shell() -> None:
    assert split_shell('echo "hello world" -n') == {
        "tokens": ["echo", "hello world", "-n"],
        "count": 3,
    }
    with pytest.raises(ValueError):
        split_shell('echo "unclosed')


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/split", json={"command": "ls -la 'my dir'"})
    assert resp.status_code == 200
    assert resp.json() == {"tokens": ["ls", "-la", "my dir"], "count": 3}
    assert client.post("/split", json={"command": 'echo "bad'}).status_code == 400

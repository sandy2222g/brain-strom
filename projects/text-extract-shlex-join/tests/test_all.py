"""Tests for text-extract-shlex-join."""

from fastapi.testclient import TestClient

from shxjoin import join_shell
from shxjoin.api import app


def test_join_shell() -> None:
    assert join_shell(["echo", "hello world"]) == {
        "command": "echo 'hello world'",
        "token_count": 2,
    }
    assert join_shell([]) == {"command": "", "token_count": 0}


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/join", json={"tokens": ["ls", "my dir"]})
    assert resp.status_code == 200
    assert resp.json() == {"command": "ls 'my dir'", "token_count": 2}

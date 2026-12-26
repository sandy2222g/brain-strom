from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from findrep.api import app
from findrep.core import find_replace

client = TestClient(app)


def test_find_replace_options() -> None:
    res = find_replace("Cat scatter CAT cat.", "cat", "dog", ignore_case=True, whole_word=True)
    assert res == {"output": "dog scatter dog dog.", "count": 3}

    plain = find_replace("foo foo bar", "foo", "baz")
    assert plain == {"output": "baz baz bar", "count": 2}


def test_empty_find_raises_value_error() -> None:
    with pytest.raises(ValueError):
        find_replace("hello", "")


def test_api_health_index_and_replace() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Find" in idx.text

    ok = client.post("/replace", json={"text": "hi hi", "find": "hi", "replace": "yo"})
    assert ok.status_code == 200
    assert ok.json() == {"output": "yo yo", "count": 2}

    bad = client.post("/replace", json={"text": "hi", "find": ""})
    assert bad.status_code == 400

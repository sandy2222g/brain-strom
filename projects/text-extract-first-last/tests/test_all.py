from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from firstlast.api import app
from firstlast.core import head_tail_lines

client = TestClient(app)


def test_head_tail_lines() -> None:
    res = head_tail_lines("l1\nl2\nl3\nl4\nl5", n=2)
    assert res == {
        "head": ["l1", "l2"],
        "tail": ["l4", "l5"],
        "total_lines": 5,
    }
    assert head_tail_lines("", n=3) == {"head": [], "tail": [], "total_lines": 0}


@pytest.mark.parametrize("bad_n", [0, -1, 101])
def test_invalid_n_raises_value_error(bad_n: int) -> None:
    with pytest.raises(ValueError):
        head_tail_lines("a\nb", n=bad_n)


def test_api_health_index_and_slice() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Head &amp; Tail Lines" in idx.text or "Head" in idx.text

    ok = client.post("/slice", json={"text": "a\nb\nc\nd", "n": 1})
    assert ok.status_code == 200
    assert ok.json() == {"head": ["a"], "tail": ["d"], "total_lines": 4}

    bad = client.post("/slice", json={"text": "a", "n": 0})
    assert bad.status_code == 400

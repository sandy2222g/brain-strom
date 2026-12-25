from __future__ import annotations

from fastapi.testclient import TestClient

from presuf.api import app
from presuf.core import wrap_lines

client = TestClient(app)


def test_prefix_suffix_skip_blank() -> None:
    res = wrap_lines("a\n\nb", prefix="- ", suffix="!", skip_blank=True)
    assert res == {
        "output": "- a!\n\n- b!",
        "modified_lines": 2,
        "total_lines": 3,
    }


def test_include_blank_and_trim() -> None:
    res = wrap_lines("  a  \n  ", prefix="[", suffix="]", skip_blank=False, trim=True)
    assert res == {
        "output": "[a]\n[]",
        "modified_lines": 2,
        "total_lines": 2,
    }


def test_empty_text() -> None:
    res = wrap_lines("", prefix="- ")
    assert res == {"output": "", "modified_lines": 0, "total_lines": 0}


def test_api_health_index_and_wrap() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Prefix" in idx.text

    res = client.post("/wrap", json={"text": "x\ny", "prefix": "> "})
    assert res.status_code == 200
    assert res.json() == {"output": "> x\n> y", "modified_lines": 2, "total_lines": 2}

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from mdwrap.api import app
from mdwrap.core import wrap_markdown

client = TestClient(app)


def test_wraps_prose_and_preserves_structures() -> None:
    md = (
        "# Very long heading that must stay on a single line\n"
        "\n"
        "one two three four five six seven eight nine ten\n"
        "\n"
        "| col1 | col2 | col3 | col4 |\n"
        "\n"
        "```python\n"
        "x = 'a very long line inside a code fence must not wrap'\n"
        "```\n"
    )
    res = wrap_markdown(md, width=20)
    lines = res["output"].splitlines()
    assert lines[0] == "# Very long heading that must stay on a single line"
    assert "| col1 | col2 | col3 | col4 |" in lines
    assert "x = 'a very long line inside a code fence must not wrap'" in lines
    assert any(line == "one two three four" for line in lines)


@pytest.mark.parametrize("bad_width", [5, 9, 201, 500])
def test_invalid_width_raises_value_error(bad_width: int) -> None:
    with pytest.raises(ValueError):
        wrap_markdown("hello world", width=bad_width)


def test_api_health_index_and_wrap() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Markdown Word Wrap" in idx.text

    ok = client.post("/wrap", json={"markdown_text": "one two three four", "width": 10})
    assert ok.status_code == 200
    assert "\n" in ok.json()["output"]

    bad = client.post("/wrap", json={"markdown_text": "hi", "width": 3})
    assert bad.status_code == 400

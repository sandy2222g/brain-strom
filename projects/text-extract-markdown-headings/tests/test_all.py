from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from extmdhead.api import app
from extmdhead.core import extract_headings

client = TestClient(app)


def test_extract_headings_bounds() -> None:
    md = "# H1\n## H2\n### H3\nplain\n"
    res = extract_headings(md, min_level=2, max_level=3)
    assert res == {
        "headings": [{"level": 2, "text": "H2"}, {"level": 3, "text": "H3"}],
        "count": 2,
    }


@pytest.mark.parametrize(("lo", "hi"), [(0, 3), (3, 2), (1, 7)])
def test_invalid_bounds_raise_value_error(lo: int, hi: int) -> None:
    with pytest.raises(ValueError):
        extract_headings("# H1", min_level=lo, max_level=hi)


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract Markdown Headings" in idx.text

    ok = client.post("/extract", json={"text": "## Sub", "min_level": 1, "max_level": 6})
    assert ok.status_code == 200
    assert ok.json() == {"headings": [{"level": 2, "text": "Sub"}], "count": 1}

    bad = client.post("/extract", json={"text": "# H1", "min_level": 4, "max_level": 2})
    assert bad.status_code == 400

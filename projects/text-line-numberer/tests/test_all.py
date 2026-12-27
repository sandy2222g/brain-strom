from __future__ import annotations

from fastapi.testclient import TestClient

from linenum.api import app
from linenum.core import number_lines

client = TestClient(app)


def test_default_numbering() -> None:
    res = number_lines("a\nb\nc")
    assert res == {
        "output": "1: a\n2: b\n3: c",
        "numbered_count": 3,
        "total_lines": 3,
    }


def test_custom_start_separator_and_pad() -> None:
    res = number_lines("a\nb", start=9, separator=" | ", pad=True)
    assert res["output"] == " 9 | a\n10 | b"

    unpadded = number_lines("a\nb", start=9, separator=" | ", pad=False)
    assert unpadded["output"] == "9 | a\n10 | b"


def test_skip_blank() -> None:
    res = number_lines("a\n\nb", skip_blank=True)
    assert res == {
        "output": "1: a\n\n2: b",
        "numbered_count": 2,
        "total_lines": 3,
    }


def test_api_health_index_and_number() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Line Numberer" in idx.text

    res = client.post("/number", json={"text": "x\ny", "start": 5, "separator": ". "})
    assert res.status_code == 200
    assert res.json() == {"output": "5. x\n6. y", "numbered_count": 2, "total_lines": 2}

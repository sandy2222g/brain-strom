import pytest
from fastapi.testclient import TestClient
from txtindent.api import app
from txtindent.core import adjust_indent

client = TestClient(app)


def test_all_modes() -> None:
    indented = adjust_indent("a\n\nb", mode="indent", size=2)
    assert indented == {"output": "  a\n\n  b", "mode": "indent", "line_count": 3}

    dedented = adjust_indent("    a\n      b", mode="dedent")
    assert dedented["output"] == "a\n  b"

    t2s = adjust_indent("\ta\n\t\tb", mode="tabs_to_spaces", size=2)
    assert t2s["output"] == "  a\n    b"

    s2t = adjust_indent("    a\n      b", mode="spaces_to_tabs", size=4)
    assert s2t["output"] == "\ta\n\t  b"


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="Invalid mode"):
        adjust_indent("a", mode="wrap")
    with pytest.raises(ValueError, match="size must be"):
        adjust_indent("a", size=0)


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Text Indent Tool" in index_res.text

    ok_res = client.post("/adjust", json={"text": "\ta", "mode": "tabs_to_spaces", "size": 4})
    assert ok_res.status_code == 200
    assert ok_res.json()["output"] == "    a"

    bad_res = client.post("/adjust", json={"text": "a", "mode": "bad"})
    assert bad_res.status_code == 400

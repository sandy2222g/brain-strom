import pytest
from eolnorm.api import app
from eolnorm.core import normalize_text
from fastapi.testclient import TestClient

client = TestClient(app)


def test_detect_lf_crlf_cr_and_mixed():
    assert normalize_text("a\nb")["detected"] == "lf"
    assert normalize_text("a\r\nb")["detected"] == "crlf"
    assert normalize_text("a\rb")["detected"] == "cr"
    mixed = normalize_text("a\r\nb\nc", target_eol="lf")
    assert mixed["detected"] == "mixed"
    assert mixed["crlf_count"] == 1
    assert mixed["lf_count"] == 1
    assert mixed["output"] == "a\nb\nc"


def test_trim_and_final_newline():
    res = normalize_text(
        "one   \ntwo\t",
        target_eol="crlf",
        trim_trailing=True,
        ensure_final_newline=True,
    )
    assert res["output"] == "one\r\ntwo\r\n"


def test_invalid_target_eol_raises():
    with pytest.raises(ValueError):
        normalize_text("a\nb", target_eol="nl")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/normalize", json={"text": "a\r\nb", "target_eol": "lf"})
    assert ok.status_code == 200
    assert ok.json()["output"] == "a\nb"

    assert client.post("/normalize", json={"text": "a", "target_eol": "bad"}).status_code == 400

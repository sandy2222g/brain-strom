import pytest
from contrastchk.api import app
from contrastchk.core import contrast_ratio, parse_hex
from fastapi.testclient import TestClient

client = TestClient(app)


def test_parse_hex_and_invalid():
    assert parse_hex("#000") == (0, 0, 0)
    assert parse_hex("fff") == (255, 255, 255)
    assert parse_hex("#1a2B3c") == (0x1A, 0x2B, 0x3C)
    with pytest.raises(ValueError):
        parse_hex("#12345")
    with pytest.raises(ValueError):
        parse_hex("#zzzzzz")


def test_contrast_ratio_extremes():
    bw = contrast_ratio("#000", "#fff")
    assert bw["ratio"] == 21.0
    assert bw["aa_normal"] is True
    assert bw["aaa_normal"] is True

    ww = contrast_ratio("#ffffff", "#FFFFFF")
    assert ww["ratio"] == 1.0
    assert ww["aa_large"] is False


def test_api_health_index_and_check():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/check", json={"fg": "#000000", "bg": "#ffffff"})
    assert ok.status_code == 200
    assert ok.json()["ratio"] == 21.0

    bad = client.post("/check", json={"fg": "nope", "bg": "#fff"})
    assert bad.status_code == 400

import pytest
from fastapi.testclient import TestClient
from mdbadge.api import app
from mdbadge.core import render_badge_svg

client = TestClient(app)


def test_render_badge_named_hex_and_escaping():
    b1 = render_badge_svg("build", "passing", color="green")
    assert b1["color_hex"] == "#16a34a"
    assert b1["height"] == 20
    assert "<svg" in b1["svg"]

    b2 = render_badge_svg("a<b", "c&d", color="#112233")
    assert b2["color_hex"] == "#112233"
    assert "a&lt;b" in b2["svg"]
    assert "c&amp;d" in b2["svg"]


def test_invalid_inputs():
    with pytest.raises(ValueError):
        render_badge_svg("", "ok")
    with pytest.raises(ValueError):
        render_badge_svg("ok", "   ")
    with pytest.raises(ValueError):
        render_badge_svg("ok", "ok", color="neon")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/badge", json={"label": "tests", "message": "100%", "color": "blue"})
    assert ok.status_code == 200
    assert "<svg" in ok.json()["svg"]

    svg = client.get("/badge.svg?label=ci&message=ok&color=green")
    assert svg.status_code == 200
    assert "image/svg+xml" in svg.headers["content-type"]

    assert client.get("/badge.svg?label=&message=ok").status_code == 400

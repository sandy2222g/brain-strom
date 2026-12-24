import pytest
from colortints.api import app
from colortints.core import generate_palette
from fastapi.testclient import TestClient

client = TestClient(app)


def test_generate_palette_valid_and_shorthand():
    p = generate_palette("#3b82f6", steps=5)
    assert p["base"] == "#3b82f6"
    assert p["rgb"] == [59, 130, 246]
    assert p["complementary"] == "#c47d09"
    assert len(p["tints"]) == 5
    assert len(p["shades"]) == 5
    assert p["tints"][-1] == "#ffffff"
    assert p["shades"][-1] == "#000000"

    short = generate_palette("f00", steps=2)
    assert short["base"] == "#ff0000"
    assert short["complementary"] == "#00ffff"


def test_invalid_inputs():
    with pytest.raises(ValueError):
        generate_palette("not-a-color")
    with pytest.raises(ValueError):
        generate_palette("#fff", steps=1)
    with pytest.raises(ValueError):
        generate_palette("#fff", steps=11)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/palette", json={"hex_color": "#00ff00", "steps": 3})
    assert ok.status_code == 200
    assert ok.json()["complementary"] == "#ff00ff"

    assert client.post("/palette", json={"hex_color": "bad", "steps": 3}).status_code == 400

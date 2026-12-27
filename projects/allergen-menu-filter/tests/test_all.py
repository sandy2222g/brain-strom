from fastapi.testclient import TestClient

from allergenmenu.api import app
from allergenmenu.core import filter_menu

c = TestClient(app)


def test_filter_menu():
    r = filter_menu(["dairy", "fish"])
    assert any(d["name"] == "Garden Salad" for d in r["safe"])
    assert any(d["name"] == "Mushroom Risotto" and d["reasons"] == ["dairy"] for d in r["unsafe"])


def test_api():
    assert c.get("/health").json() == {"status": "ok"}
    assert len(c.get("/api/menu").json()["menu"]) >= 4
    assert c.post("/api/safe", json={"allergens": ["peanuts"]}).status_code == 200
    assert c.get("/").status_code == 200

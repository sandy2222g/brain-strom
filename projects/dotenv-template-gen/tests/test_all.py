from envtmpl.api import app
from envtmpl.core import generate_template
from fastapi.testclient import TestClient

client = TestClient(app)


def test_generate_template_preserves_structure():
    raw = "# Comment\nexport API_KEY=secret\n\nDB_URL=postgres://u:p@h/db"
    res = generate_template(raw, placeholder="CHANGEME")
    assert res["key_count"] == 2
    assert res["comment_count"] == 1
    assert res["keys"] == ["API_KEY", "DB_URL"]
    assert res["template"] == "# Comment\nexport API_KEY=CHANGEME\n\nDB_URL=CHANGEME"


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    res = client.post("/generate", json={"env_text": "TOKEN=abc", "placeholder": ""})
    assert res.status_code == 200
    assert res.json()["template"] == "TOKEN="

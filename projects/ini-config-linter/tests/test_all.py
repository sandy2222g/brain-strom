import pytest
from fastapi.testclient import TestClient
from inilint.api import app
from inilint.core import lint_ini

client = TestClient(app)


def test_lint_valid_with_warnings():
    raw = "[app]\nname = demo\ntoken =\n\n[unused]\n"
    res = lint_ini(raw)
    assert res["valid"] is True
    assert res["sections"] == ["app", "unused"]
    assert res["data"]["app"]["name"] == "demo"
    assert any("unused" in w for w in res["warnings"])
    assert any("app.token" in w for w in res["warnings"])


def test_lint_duplicate_option_error():
    raw = "[app]\na = 1\na = 2\n"
    res = lint_ini(raw)
    assert res["valid"] is False
    assert res["error"]


def test_lint_empty_raises():
    with pytest.raises(ValueError):
        lint_ini("   \n ")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/lint", json={"raw_text": "[s]\nk = v\n"})
    assert ok.status_code == 200
    assert ok.json()["valid"] is True

    assert client.post("/lint", json={"raw_text": ""}).status_code == 400

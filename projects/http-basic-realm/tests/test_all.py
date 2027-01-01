import pytest
from fastapi.testclient import TestClient

from basicrealm.api import app
from basicrealm.core import build_basic_challenge

client = TestClient(app)


def test_build_basic_challenge() -> None:
    res = build_basic_challenge('Admin "Zone"', utf8=True)
    assert res == {
        "header": 'Basic realm="Admin \\"Zone\\"", charset="UTF-8"',
        "realm": 'Admin "Zone"',
        "utf8": True,
    }

    no_utf8 = build_basic_challenge("Docs", utf8=False)
    assert no_utf8["header"] == 'Basic realm="Docs"'
    assert no_utf8["utf8"] is False


def test_build_basic_challenge_validation() -> None:
    with pytest.raises(ValueError, match="realm"):
        build_basic_challenge("   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Basic Realm Builder" in client.get("/").text
    ok = client.post("/build", json={"realm": "Members", "utf8": True})
    assert ok.status_code == 200
    assert ok.json()["header"] == 'Basic realm="Members", charset="UTF-8"'

    bad = client.post("/build", json={"realm": ""})
    assert bad.status_code == 400

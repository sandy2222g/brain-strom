import pytest
from fastapi.testclient import TestClient
from mdcallout.api import app
from mdcallout.core import VALID_KINDS, build_callout

client = TestClient(app)


@pytest.mark.parametrize("kind", VALID_KINDS)
def test_build_callout_all_kinds(kind):
    res = build_callout(kind, "Line 1\n\nLine 2", title="Heads up")
    assert res["kind"] == kind
    assert res["markdown"].startswith(f"> [!{kind.upper()}]\n> **Heads up**\n> Line 1\n>\n> Line 2")


def test_invalid_inputs():
    with pytest.raises(ValueError):
        build_callout("info", "hello")
    with pytest.raises(ValueError):
        build_callout("note", "   ")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/build", json={"kind": "warning", "body": "Careful!"})
    assert ok.status_code == 200
    assert ok.json()["markdown"] == "> [!WARNING]\n> Careful!"

    assert client.post("/build", json={"kind": "note", "body": ""}).status_code == 400

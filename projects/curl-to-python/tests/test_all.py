import pytest
from curl2py.api import app
from curl2py.core import convert_curl
from fastapi.testclient import TestClient

client = TestClient(app)


def test_convert_get_and_post_json():
    g = convert_curl("curl https://example.com/health", library="httpx")
    assert g["method"] == "GET"
    assert "import httpx" in g["code"]
    assert "httpx.get(" in g["code"]

    p = convert_curl(
        'curl -X POST https://api.example.com/items -H "Content-Type: application/json" -u user:pass -d \'{"a": 1}\'',
        library="requests",
    )
    assert p["method"] == "POST"
    assert p["has_data"] is True
    assert "requests.post(" in p["code"]
    assert "auth=('user', 'pass')" in p["code"]
    assert "json={'a': 1}" in p["code"]


def test_invalid_inputs():
    with pytest.raises(ValueError):
        convert_curl("   ")
    with pytest.raises(ValueError):
        convert_curl("curl -H 'A: B'")
    with pytest.raises(ValueError):
        convert_curl("curl https://example.com", library="urllib")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/convert", json={"command": "curl https://example.com", "library": "httpx"})
    assert ok.status_code == 200
    assert "httpx.get(" in ok.json()["code"]

    assert client.post("/convert", json={"command": ""}).status_code == 400

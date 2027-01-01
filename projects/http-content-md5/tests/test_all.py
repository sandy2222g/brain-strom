from cmd5tool.api import app
from cmd5tool.core import compute_content_md5
from fastapi.testclient import TestClient

client = TestClient(app)


def test_compute_content_md5_cases() -> None:
    res = compute_content_md5("hello world")
    assert res == {
        "content_md5": "XrY7u+Ae7tCTyyK7j1rNww==",
        "hex_md5": "5eb63bbbe01eeed093cb22bb8f5acdc3",
        "header": "Content-MD5: XrY7u+Ae7tCTyyK7j1rNww==",
        "bytes": 11,
    }


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Content-MD5 Calculator" in index_res.text

    ok_res = client.post("/compute", json={"content": ""})
    assert ok_res.status_code == 200
    assert ok_res.json()["bytes"] == 0
    assert ok_res.json()["hex_md5"] == "d41d8cd98f00b204e9800998ecf8427e"

import pytest
from etagbuild.api import app
from etagbuild.core import build_etag
from fastapi.testclient import TestClient

client = TestClient(app)


def test_build_etag_cases() -> None:
    strong = build_etag("hello", weak=False, algorithm="sha256")
    assert strong["etag"].startswith('"')
    assert strong["etag"].endswith('"')
    assert strong["weak"] is False
    assert strong["algorithm"] == "sha256"

    weak = build_etag("hello", weak=True, algorithm="md5")
    assert weak["etag"].startswith('W/"')
    assert weak["weak"] is True
    assert weak["algorithm"] == "md5"


def test_invalid_algorithm_raises() -> None:
    with pytest.raises(ValueError, match="Invalid algorithm"):
        build_etag("hello", algorithm="crc32")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "ETag Builder" in index_res.text

    ok_res = client.post("/build", json={"content": "hello", "weak": True, "algorithm": "sha1"})
    assert ok_res.status_code == 200
    assert ok_res.json()["etag"].startswith('W/"')

    bad_res = client.post("/build", json={"content": "hello", "algorithm": "bad"})
    assert bad_res.status_code == 400

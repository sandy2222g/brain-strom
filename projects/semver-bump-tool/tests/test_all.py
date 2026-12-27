import pytest
from fastapi.testclient import TestClient
from semverbumper.api import app
from semverbumper.core import bump_version

client = TestClient(app)


def test_bump_major_minor_patch():
    assert bump_version("v1.2.3", "major")["next"] == "2.0.0"
    assert bump_version("1.2.3", "minor")["next"] == "1.3.0"
    assert bump_version("1.2.3", "patch", build="abc")["next"] == "1.2.4+abc"


def test_bump_prerelease_and_release():
    assert bump_version("1.0.0", "prerelease")["next"] == "1.0.0-alpha.1"
    assert bump_version("1.0.0-alpha.1", "prerelease")["next"] == "1.0.0-alpha.2"
    assert bump_version("1.0.0-rc.2+001", "release")["next"] == "1.0.0"


def test_invalid_inputs():
    with pytest.raises(ValueError):
        bump_version("not-semver", "patch")
    with pytest.raises(ValueError):
        bump_version("1.0.0", "epoch")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/bump", json={"version": "v2.1.0", "part": "minor"})
    assert ok.status_code == 200
    assert ok.json()["tag"] == "v2.2.0"

    assert client.post("/bump", json={"version": "bad", "part": "patch"}).status_code == 400

import pytest
from fastapi.testclient import TestClient

from semverchk.api import app
from semverchk.core import SemverError, satisfies

c = TestClient(app)


def test_satisfies():
    assert satisfies("1.5.0", ">=1.2.0 <2.0.0")["matches"] is True
    assert satisfies("2.0.0", ">=1.2.0 <2.0.0")["matches"] is False


def test_invalid():
    with pytest.raises(SemverError):
        satisfies("bad", ">=1.0.0")


def test_api():
    assert c.get("/health").json() == {"status": "ok"}
    assert c.post("/api/check", json={"version": "1.2.3", "spec": ">=1.0.0"}).json()["matches"] is True
    assert c.get("/").status_code == 200

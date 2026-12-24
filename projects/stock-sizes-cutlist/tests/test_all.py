import pytest
from fastapi.testclient import TestClient

from cutlist.api import app
from cutlist.core import CutError, pack_cuts

c = TestClient(app)


def test_pack_cuts():
    r = pack_cuts([100], [60, 35, 35], kerf=2)
    assert r["boards"] == 2 and r["total_waste"] >= 0


def test_cut_too_long():
    with pytest.raises(CutError):
        pack_cuts([100], [150])


def test_api():
    assert c.get("/health").json() == {"status": "ok"}
    assert c.post("/api/pack", json={"stock_lengths": [100], "cuts": [40, 40]}).json()["boards"] == 1
    assert c.get("/").status_code == 200

import pytest
from fastapi.testclient import TestClient

from llvm_ir_cfg_optimizer.api import PRESETS, app
from llvm_ir_cfg_optimizer.core import IRError, optimize_ir

c = TestClient(app)


def test_const_fold_copy_prop_and_dce() -> None:
    res = optimize_ir(PRESETS["constant-chain"])
    assert res["stats"]["folded_consts"] >= 2
    assert res["stats"]["removed_instrs"] >= 1
    assert "dead" not in res["optimized_ir"]
    with pytest.raises(IRError):
        optimize_ir("invalid instruction ???")


def test_cfg_and_dominators() -> None:
    res = optimize_ir(PRESETS["diamond-cfg"])
    assert ("entry", "then_blk") in [tuple(e) for e in res["cfg_edges"]]
    assert res["dominators"]["entry"] == "entry"
    assert res["dominators"]["merge"] == "entry"


def test_api_endpoints() -> None:
    assert c.get("/health").json() == {"status": "ok"}
    assert c.get("/").status_code == 200
    assert c.get("/presets").json()["presets"]
    r = c.post("/optimize", json={"ir_source": PRESETS["constant-chain"]})
    assert r.status_code == 200 and r.json()["stats"]["optimized_instrs"] < r.json()["stats"]["original_instrs"]
    assert c.post("/optimize", json={"ir_source": "bad ???"}).status_code == 422

"""Tests for Type Inference Studio."""

from __future__ import annotations

from fastapi.testclient import TestClient

from type_inference_studio.api import app
from type_inference_studio.core import infer_source

client = TestClient(app)


def test_polymorphic_identity() -> None:
    res = infer_source("fn x -> x")
    assert res["diagnostics"] == []
    assert res["inferred_type"] == "∀t0. t0 -> t0"


def test_let_polymorphism() -> None:
    res = infer_source("let id = fn x -> x in (id 1, id true)")
    assert res["diagnostics"] == []
    assert res["inferred_type"] == "(Int, Bool)"


def test_occurs_check_error() -> None:
    res = infer_source("fn x -> x x")
    assert len(res["diagnostics"]) == 1
    assert "Occurs check" in res["diagnostics"][0]["message"]


def test_if_condition_mismatch() -> None:
    res = infer_source("if 1 then 2 else 3")
    assert len(res["diagnostics"]) == 1
    assert "Type mismatch" in res["diagnostics"][0]["message"]


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    presets = client.get("/api/presets").json()["presets"]
    assert "compose" in presets
    r = client.post("/api/infer", json={"source": presets["compose"]["source"]})
    assert r.status_code == 200
    assert r.json()["diagnostics"] == []

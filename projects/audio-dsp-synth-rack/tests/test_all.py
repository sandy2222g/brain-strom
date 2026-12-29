"""Tests for Audio DSP Synth Rack."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from audio_dsp_synth_rack.api import app
from audio_dsp_synth_rack.core import (
    PatchCycleError,
    biquad_freq_response,
    generate_adsr,
    render_patch,
)

client = TestClient(app)


def test_cycle_detection_in_patch_graph() -> None:
    nodes = [{"id": "a", "type": "Mixer", "params": {}}, {"id": "b", "type": "Mixer", "params": {}}]
    edges = [{"from": "a", "to": "b"}, {"from": "b", "to": "a"}]
    with pytest.raises(PatchCycleError):
        render_patch(nodes, edges)


def test_adsr_reaches_peak_and_releases() -> None:
    env = generate_adsr(1000, 1000, a=0.1, d=0.2, s=0.5, r=0.2)
    assert max(env) == 1.0
    assert env[-1] == 0.0


def test_lowpass_biquad_attenuates_above_fc() -> None:
    resp = biquad_freq_response("lowpass", fc=300.0, q=0.707, fs=8000)
    low_mag = resp[0]["mag_db"]
    high_mag = resp[-1]["mag_db"]
    assert high_mag < low_mag - 10.0


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    presets = client.get("/api/presets").json()["presets"]
    assert "acid_bass" in presets
    p = presets["acid_bass"]
    r = client.post("/api/render", json={"nodes": p["nodes"], "edges": p["edges"]})
    assert r.status_code == 200
    assert r.json()["stats"]["samples"] > 0


def test_non_finite_duration_rejected() -> None:
    r = client.post("/api/render", json={"nodes": [], "edges": [], "duration": "nan"})
    assert r.status_code == 422


def test_index_resilience_and_a11y() -> None:
    html = client.get("/").text
    assert "AbortController" in html
    assert 'aria-live="polite"' in html
    assert "res.ok" in html
    assert "prefers-color-scheme: dark" in html

"""Tests for FFT Audio Synth."""

from __future__ import annotations

import math

from fastapi.testclient import TestClient

from fft_audio_synth.api import app
from fft_audio_synth.core import analyze_signal, compute_stft, fft, ifft

client = TestClient(app)


def test_fft_ifft_roundtrip() -> None:
    x = [math.sin(2.0 * math.pi * 4.0 * i / 32.0) for i in range(32)]
    X = fft(x)
    rec = ifft(X)
    for orig, r in zip(x, rec):
        assert abs(orig - r.real) < 1e-9


def test_pure_sine_peak_frequency() -> None:
    res = analyze_signal(
        components=[{"wave": "sine", "freq": 64, "amp": 1.0}],
        sample_rate=512,
        duration=0.5,
        window="rectangular",
    )
    assert res["stats"]["peak_freq"] == 64.0


def test_lowpass_filter_attenuates_high_freq() -> None:
    res = analyze_signal(
        components=[
            {"wave": "sine", "freq": 32, "amp": 1.0},
            {"wave": "sine", "freq": 180, "amp": 1.0},
        ],
        sample_rate=512,
        duration=0.5,
        window="rectangular",
        filt={"type": "lowpass", "cutoff": 60},
    )
    freqs = res["spectrum"]["freqs"]
    mags = res["spectrum"]["magnitudes"]
    idx_180 = freqs.index(180.0)
    assert mags[idx_180] == 0.0
    assert res["stats"]["peak_freq"] == 32.0


def test_stft_dimensions() -> None:
    sig = [0.0] * 256
    stft = compute_stft(sig, win_size=64, hop_size=32)
    assert len(stft) == (256 - 64) // 32 + 1
    assert len(stft[0]) == 32


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    presets = client.get("/api/presets").json()["presets"]
    assert "harmonic_chord" in presets
    p = presets["harmonic_chord"]
    r = client.post("/api/analyze", json=p)
    assert r.status_code == 200
    assert r.json()["stats"]["n_samples"] == 256


def test_non_finite_duration_rejected() -> None:
    r = client.post("/api/analyze", json={"components": [], "duration": "nan"})
    assert r.status_code == 422


def test_index_resilience_and_a11y() -> None:
    html = client.get("/").text
    assert "AbortController" in html
    assert 'aria-live="polite"' in html
    assert "res.ok" in html
    assert "prefers-color-scheme: dark" in html

"""Radix-2 Cooley-Tukey FFT/IFFT, signal synthesis, frequency filtering, and STFT spectrogram."""

from __future__ import annotations

import cmath
import math
import random
from typing import Any


def fft(x: list[complex | float]) -> list[complex]:
    """Compute Radix-2 Cooley-Tukey FFT of length N (power of 2)."""
    n = len(x)
    if n == 0:
        return []
    if n & (n - 1) != 0:
        raise ValueError(f"FFT length must be a power of 2, got {n}")
    if n == 1:
        return [complex(x[0])]

    even = fft(x[0::2])
    odd = fft(x[1::2])
    out = [0j] * n
    for k in range(n // 2):
        twiddle = cmath.exp(-2j * math.pi * k / n) * odd[k]
        out[k] = even[k] + twiddle
        out[k + n // 2] = even[k] - twiddle
    return out


def ifft(X: list[complex]) -> list[complex]:
    """Compute inverse FFT using conjugate symmetry."""
    n = len(X)
    if n == 0:
        return []
    conj_x = [c.conjugate() for c in X]
    y = fft(conj_x)
    return [c.conjugate() / n for c in y]


def make_window(n: int, kind: str = "hann") -> list[float]:
    if n <= 1:
        return [1.0] * n
    if kind == "hann":
        return [0.5 * (1.0 - math.cos(2.0 * math.pi * i / (n - 1))) for i in range(n)]
    if kind == "hamming":
        return [0.54 - 0.46 * math.cos(2.0 * math.pi * i / (n - 1)) for i in range(n)]
    return [1.0] * n


def synthesize_signal(
    components: list[dict[str, Any]],
    sample_rate: int = 512,
    duration: float = 0.5,
) -> list[float]:
    """Synthesize additive signal padded/truncated to a power-of-2 length."""
    raw_n = max(16, int(sample_rate * duration))
    n = 1 << (raw_n - 1).bit_length()
    signal = [0.0] * n
    rng = random.Random(42)

    for comp in components:
        wave = comp.get("wave", "sine")
        freq = float(comp.get("freq", 440.0))
        amp = float(comp.get("amp", 1.0))
        for i in range(n):
            t = i / sample_rate
            if wave == "sine":
                val = math.sin(2.0 * math.pi * freq * t)
            elif wave == "square":
                val = 1.0 if math.sin(2.0 * math.pi * freq * t) >= 0 else -1.0
            elif wave == "sawtooth":
                phase = (freq * t) % 1.0
                val = 2.0 * phase - 1.0
            elif wave == "noise":
                val = rng.uniform(-1.0, 1.0)
            else:
                val = 0.0
            signal[i] += amp * val
    return signal


def apply_freq_filter(
    spectrum: list[complex],
    sample_rate: int,
    filt: dict[str, Any],
) -> list[complex]:
    """Apply ideal frequency-domain filter (lowpass, highpass, bandpass, notch)."""
    n = len(spectrum)
    ftype = filt.get("type", "none")
    if ftype == "none":
        return list(spectrum)

    cutoff = float(filt.get("cutoff", 100.0))
    cutoff_high = float(filt.get("cutoff_high", 200.0))
    out = list(spectrum)
    for k in range(n):
        freq = k * sample_rate / n if k <= n // 2 else (n - k) * sample_rate / n
        keep = True
        if ftype == "lowpass":
            keep = freq <= cutoff
        elif ftype == "highpass":
            keep = freq >= cutoff
        elif ftype == "bandpass":
            keep = cutoff <= freq <= cutoff_high
        elif ftype == "notch":
            keep = not (cutoff <= freq <= cutoff_high)
        if not keep:
            out[k] = 0j
    return out


def compute_stft(
    signal: list[float],
    win_size: int = 64,
    hop_size: int = 32,
    window_kind: str = "hann",
) -> list[list[float]]:
    """Compute Short-Time Fourier Transform magnitude matrix."""
    win = make_window(win_size, window_kind)
    frames: list[list[float]] = []
    for start in range(0, len(signal) - win_size + 1, hop_size):
        chunk = [signal[start + i] * win[i] for i in range(win_size)]
        spec = fft(chunk)
        mags = [round(abs(c) / win_size, 4) for c in spec[: win_size // 2]]
        frames.append(mags)
    return frames


def analyze_signal(
    components: list[dict[str, Any]],
    sample_rate: int = 512,
    duration: float = 0.5,
    window: str = "hann",
    filt: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Synthesize, window, FFT, filter, IFFT, and compute STFT."""
    filt = filt or {"type": "none"}
    time_signal = synthesize_signal(components, sample_rate=sample_rate, duration=duration)
    n = len(time_signal)
    win = make_window(n, window)
    windowed = [time_signal[i] * win[i] for i in range(n)]

    spec = fft(windowed)
    filtered_spec = apply_freq_filter(spec, sample_rate, filt)
    filtered_time = [round(c.real, 5) for c in ifft(filtered_spec)]

    half = n // 2
    freqs = [round(k * sample_rate / n, 2) for k in range(half)]
    mags = [round(abs(filtered_spec[k]) * 2.0 / n, 5) for k in range(half)]
    phases = [round(cmath.phase(filtered_spec[k]), 4) for k in range(half)]

    peak_idx = max(range(half), key=lambda k: mags[k]) if half else 0
    spectrogram = compute_stft(time_signal, win_size=64, hop_size=32, window_kind=window)

    return {
        "time_signal": [round(v, 5) for v in time_signal],
        "filtered_signal": filtered_time,
        "spectrum": {
            "freqs": freqs,
            "magnitudes": mags,
            "phases": phases,
        },
        "spectrogram": spectrogram,
        "stats": {
            "n_samples": n,
            "sample_rate": sample_rate,
            "peak_freq": freqs[peak_idx] if freqs else 0.0,
            "peak_mag": mags[peak_idx] if mags else 0.0,
            "stft_frames": len(spectrogram),
            "stft_bins": len(spectrogram[0]) if spectrogram else 0,
        },
    }


PRESETS: dict[str, dict[str, Any]] = {
    "harmonic_chord": {
        "title": "Harmonic Chord (40Hz + 80Hz + 120Hz)",
        "sample_rate": 512,
        "duration": 0.5,
        "window": "hann",
        "filter": {"type": "none", "cutoff": 100, "cutoff_high": 150},
        "components": [
            {"wave": "sine", "freq": 40, "amp": 1.0},
            {"wave": "sine", "freq": 80, "amp": 0.6},
            {"wave": "sine", "freq": 120, "amp": 0.4},
        ],
    },
    "noisy_sine": {
        "title": "Noisy Sine + Low-Pass",
        "sample_rate": 512,
        "duration": 0.5,
        "window": "hann",
        "filter": {"type": "lowpass", "cutoff": 60, "cutoff_high": 150},
        "components": [
            {"wave": "sine", "freq": 32, "amp": 1.0},
            {"wave": "sine", "freq": 180, "amp": 0.7},
            {"wave": "noise", "freq": 0, "amp": 0.25},
        ],
    },
    "square_wave": {
        "title": "Square Wave Harmonics",
        "sample_rate": 512,
        "duration": 0.5,
        "window": "rectangular",
        "filter": {"type": "none", "cutoff": 100, "cutoff_high": 150},
        "components": [
            {"wave": "square", "freq": 24, "amp": 1.0},
        ],
    },
}

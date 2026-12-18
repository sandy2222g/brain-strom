"""Modular DAG audio DSP synthesizer with RBJ Biquad filter and Bode response."""

from __future__ import annotations

import cmath
import math
from typing import Any


class PatchCycleError(Exception):
    """Raised when the DSP patch graph contains a cycle."""


def topo_sort(nodes: list[dict[str, Any]], edges: list[dict[str, str]]) -> list[str]:
    """Topologically sort DSP nodes, raising PatchCycleError on cycles."""
    ids = [n["id"] for n in nodes]
    adj: dict[str, list[str]] = {nid: [] for nid in ids}
    indeg: dict[str, int] = {nid: 0 for nid in ids}
    for e in edges:
        src, dst = e["from"], e["to"]
        if src in adj and dst in indeg:
            adj[src].append(dst)
            indeg[dst] += 1

    queue = [nid for nid in ids if indeg[nid] == 0]
    order: list[str] = []
    while queue:
        cur = queue.pop(0)
        order.append(cur)
        for nxt in adj[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                queue.append(nxt)

    if len(order) != len(ids):
        raise PatchCycleError("Cycle detected in DSP patch graph")
    return order


def _rbj_coeffs(ftype: str, fc: float, q: float, fs: int) -> tuple[float, float, float, float, float, float]:
    w0 = 2.0 * math.pi * min(fc, fs * 0.45) / fs
    cos_w0 = math.cos(w0)
    sin_w0 = math.sin(w0)
    alpha = sin_w0 / (2.0 * max(0.1, q))

    if ftype == "lowpass":
        b0 = (1.0 - cos_w0) / 2.0
        b1 = 1.0 - cos_w0
        b2 = (1.0 - cos_w0) / 2.0
    elif ftype == "highpass":
        b0 = (1.0 + cos_w0) / 2.0
        b1 = -(1.0 + cos_w0)
        b2 = (1.0 + cos_w0) / 2.0
    else:  # bandpass
        b0 = alpha
        b1 = 0.0
        b2 = -alpha

    a0 = 1.0 + alpha
    a1 = -2.0 * cos_w0
    a2 = 1.0 - alpha
    return b0 / a0, b1 / a0, b2 / a0, 1.0, a1 / a0, a2 / a0


def biquad_freq_response(ftype: str, fc: float, q: float, fs: int) -> list[dict[str, float]]:
    """Compute Bode magnitude (dB) and phase (rad) across 20Hz..20kHz."""
    b0, b1, b2, _a0, a1, a2 = _rbj_coeffs(ftype, fc, q, fs)
    resp: list[dict[str, float]] = []
    for i in range(40):
        freq = 20.0 * ((min(20000.0, fs / 2.0) / 20.0) ** (i / 39.0))
        w = 2.0 * math.pi * freq / fs
        z_inv1 = cmath.exp(-1j * w)
        z_inv2 = cmath.exp(-2j * w)
        num = b0 + b1 * z_inv1 + b2 * z_inv2
        den = 1.0 + a1 * z_inv1 + a2 * z_inv2
        h = num / den
        mag_db = 20.0 * math.log10(max(1e-6, abs(h)))
        resp.append({"freq": round(freq, 1), "mag_db": round(mag_db, 2), "phase": round(cmath.phase(h), 4)})
    return resp


def generate_adsr(n_samples: int, fs: int, a: float = 0.05, d: float = 0.1, s: float = 0.6, r: float = 0.1) -> list[float]:
    """Generate ADSR envelope reaching 1.0 peak and releasing to 0.0."""
    na = max(1, int(a * fs))
    nd = max(1, int(d * fs))
    nr = max(1, int(r * fs))
    ns = max(0, n_samples - na - nd - nr)
    env: list[float] = []
    for i in range(na):
        env.append((i + 1) / na)
    for i in range(nd):
        env.append(1.0 - (1.0 - s) * ((i + 1) / nd))
    env.extend([s] * ns)
    for i in range(nr):
        env.append(s * (1.0 - (i + 1) / nr))
    return env[:n_samples] + [0.0] * max(0, n_samples - len(env))


def render_patch(
    nodes: list[dict[str, Any]],
    edges: list[dict[str, str]],
    sample_rate: int = 8000,
    duration: float = 0.25,
) -> dict[str, Any]:
    """Evaluate DSP DAG and return waveform, envelope, and Biquad Bode response."""
    order = topo_sort(nodes, edges)
    node_map = {n["id"]: n for n in nodes}
    inputs_of: dict[str, list[str]] = {n["id"]: [] for n in nodes}
    for e in edges:
        inputs_of[e["to"]].append(e["from"])

    n_samples = max(64, int(sample_rate * duration))
    buffers: dict[str, list[float]] = {}
    envelope = [1.0] * n_samples
    freq_response: list[dict[str, float]] = []

    for nid in order:
        node = node_map[nid]
        ntype = node["type"]
        p = node.get("params", {})

        if ntype == "Oscillator":
            wave = p.get("wave", "sine")
            freq = float(p.get("freq", 220.0))
            amp = float(p.get("amp", 0.8))
            buf = []
            for i in range(n_samples):
                t = i / sample_rate
                if wave == "saw":
                    val = 2.0 * ((freq * t) % 1.0) - 1.0
                elif wave == "square":
                    val = 1.0 if math.sin(2 * math.pi * freq * t) >= 0 else -1.0
                else:
                    val = math.sin(2 * math.pi * freq * t)
                buf.append(amp * val)
            buffers[nid] = buf

        elif ntype == "ADSR":
            env = generate_adsr(
                n_samples,
                sample_rate,
                a=float(p.get("attack", 0.03)),
                d=float(p.get("decay", 0.06)),
                s=float(p.get("sustain", 0.6)),
                r=float(p.get("release", 0.05)),
            )
            envelope = env
            srcs = inputs_of[nid]
            if srcs and srcs[0] in buffers:
                in_buf = buffers[srcs[0]]
                buffers[nid] = [in_buf[i] * env[i] for i in range(n_samples)]
            else:
                buffers[nid] = env

        elif ntype == "BiquadFilter":
            ftype = p.get("filter_type", "lowpass")
            fc = float(p.get("fc", 600.0))
            q = float(p.get("q", 1.0))
            freq_response = biquad_freq_response(ftype, fc, q, sample_rate)
            b0, b1, b2, _a0, a1, a2 = _rbj_coeffs(ftype, fc, q, sample_rate)
            srcs = inputs_of[nid]
            in_buf = buffers[srcs[0]] if srcs and srcs[0] in buffers else [0.0] * n_samples
            out = [0.0] * n_samples
            x1 = x2 = y1 = y2 = 0.0
            for i, x0 in enumerate(in_buf):
                y0 = b0 * x0 + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
                out[i] = y0
                x2, x1 = x1, x0
                y2, y1 = y1, y0
            buffers[nid] = out

        elif ntype == "Delay":
            delay_s = float(p.get("delay_s", 0.04))
            fb = float(p.get("feedback", 0.35))
            d_samp = max(1, int(delay_s * sample_rate))
            srcs = inputs_of[nid]
            in_buf = buffers[srcs[0]] if srcs and srcs[0] in buffers else [0.0] * n_samples
            out = list(in_buf)
            for i in range(d_samp, n_samples):
                out[i] += fb * out[i - d_samp]
            buffers[nid] = out

        elif ntype == "Mixer":
            out = [0.0] * n_samples
            for src in inputs_of[nid]:
                if src in buffers:
                    for i in range(n_samples):
                        out[i] += buffers[src][i]
            buffers[nid] = out

    final_buf = buffers[order[-1]] if order else [0.0] * n_samples
    peak = max((abs(v) for v in final_buf), default=0.0)
    return {
        "waveform": [round(v, 4) for v in final_buf[:512]],
        "envelope": [round(v, 4) for v in envelope[:512]],
        "freq_response": freq_response,
        "stats": {"samples": n_samples, "peak_amp": round(peak, 4), "nodes": len(nodes)},
    }


PRESETS: dict[str, dict[str, Any]] = {
    "acid_bass": {
        "title": "Acid Bass (Saw + LowPass + ADSR)",
        "nodes": [
            {"id": "osc1", "type": "Oscillator", "params": {"wave": "saw", "freq": 110.0, "amp": 0.9}},
            {"id": "flt1", "type": "BiquadFilter", "params": {"filter_type": "lowpass", "fc": 500.0, "q": 2.5}},
            {"id": "env1", "type": "ADSR", "params": {"attack": 0.02, "decay": 0.08, "sustain": 0.5, "release": 0.05}},
            {"id": "mix", "type": "Mixer", "params": {}},
        ],
        "edges": [
            {"from": "osc1", "to": "flt1"},
            {"from": "flt1", "to": "env1"},
            {"from": "env1", "to": "mix"},
        ],
    },
    "echo_pad": {
        "title": "Echo Pad (Sine + Delay)",
        "nodes": [
            {"id": "osc1", "type": "Oscillator", "params": {"wave": "sine", "freq": 220.0, "amp": 0.7}},
            {"id": "env1", "type": "ADSR", "params": {"attack": 0.05, "decay": 0.05, "sustain": 0.6, "release": 0.08}},
            {"id": "dly1", "type": "Delay", "params": {"delay_s": 0.04, "feedback": 0.4}},
            {"id": "mix", "type": "Mixer", "params": {}},
        ],
        "edges": [
            {"from": "osc1", "to": "env1"},
            {"from": "env1", "to": "dly1"},
            {"from": "dly1", "to": "mix"},
        ],
    },
}

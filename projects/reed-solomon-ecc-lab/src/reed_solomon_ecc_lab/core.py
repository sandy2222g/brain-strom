"""GF(2^8) Reed-Solomon encoder and Berlekamp-Massey + Forney decoder."""

from __future__ import annotations

from typing import Any

GF_EXP = [0] * 512
GF_LOG = [0] * 256


def _init_tables() -> None:
    x = 1
    for i in range(255):
        GF_EXP[i] = x
        GF_LOG[x] = i
        x <<= 1
        if x & 0x100:
            x ^= 0x11D
    for i in range(255, 512):
        GF_EXP[i] = GF_EXP[i - 255]


_init_tables()


def gf_mul(x: int, y: int) -> int:
    if x == 0 or y == 0:
        return 0
    return GF_EXP[GF_LOG[x] + GF_LOG[y]]


def gf_div(x: int, y: int) -> int:
    if y == 0:
        raise ZeroDivisionError("GF(2^8) division by zero")
    if x == 0:
        return 0
    return GF_EXP[(GF_LOG[x] + 255 - GF_LOG[y]) % 255]


def gf_pow(x: int, power: int) -> int:
    if x == 0:
        return 0 if power > 0 else 1
    return GF_EXP[(GF_LOG[x] * power) % 255]


def gf_poly_mul(p: list[int], q: list[int]) -> list[int]:
    r = [0] * (len(p) + len(q) - 1)
    for j in range(len(q)):
        for i in range(len(p)):
            r[i + j] ^= gf_mul(p[i], q[j])
    return r


def gf_poly_eval(poly: list[int], x: int) -> int:
    y = poly[0]
    for coeff in poly[1:]:
        y = gf_mul(y, x) ^ coeff
    return y


def rs_generator_poly(nsym: int) -> list[int]:
    g = [1]
    for i in range(nsym):
        g = gf_poly_mul(g, [1, gf_pow(2, i)])
    return g


def rs_encode(message: str, nsym: int = 8) -> dict[str, Any]:
    """Encode ASCII message into systematic [data | parity] codeword."""
    data = [ord(ch) & 0xFF for ch in message]
    gen = rs_generator_poly(nsym)
    padded = data + [0] * nsym
    for i in range(len(data)):
        coef = padded[i]
        if coef != 0:
            for j in range(1, len(gen)):
                padded[i + j] ^= gf_mul(gen[j], coef)
    parity = padded[len(data) :]
    codeword = data + parity
    return {"data_bytes": data, "parity_bytes": parity, "codeword": codeword}


def rs_calc_syndromes(msg: list[int], nsym: int) -> list[int]:
    return [gf_poly_eval(msg, gf_pow(2, i)) for i in range(nsym)]


def rs_find_error_locator(synd: list[int], nsym: int) -> list[int]:
    """Berlekamp-Massey algorithm returning error-locator polynomial."""
    err_loc = [1]
    old_loc = [1]
    for i in range(nsym):
        delta = synd[i]
        for j in range(1, len(err_loc)):
            delta ^= gf_mul(err_loc[-(j + 1)], synd[i - j])
        old_loc = old_loc + [0]
        if delta != 0:
            if len(old_loc) > len(err_loc):
                new_loc = [gf_mul(c, delta) for c in old_loc]
                old_loc = [gf_mul(c, gf_div(1, delta)) for c in err_loc]
                err_loc = new_loc
            for idx in range(len(old_loc)):
                err_loc[-(idx + 1)] ^= gf_mul(old_loc[-(idx + 1)], delta)
    while len(err_loc) > 1 and err_loc[0] == 0:
        err_loc.pop(0)
    return err_loc


def rs_find_errors(err_loc: list[int], n: int) -> list[int]:
    """Chien search for error positions."""
    errs = len(err_loc) - 1
    err_pos: list[int] = []
    for i in range(n):
        if gf_poly_eval(err_loc, gf_pow(2, 255 - i)) == 0:
            err_pos.append(n - 1 - i)
    if len(err_pos) != errs:
        raise ValueError("Too many errors to locate")
    return err_pos


def rs_decode(
    codeword: list[int],
    nsym: int = 8,
    corruptions: list[dict[str, int]] | None = None,
) -> dict[str, Any]:
    """Apply optional corruptions, compute syndromes, and decode via BM + Forney."""
    msg = [b & 0xFF for b in codeword]
    for cor in corruptions or []:
        pos = int(cor["pos"])
        val = int(cor["val"]) & 0xFF
        if 0 <= pos < len(msg):
            msg[pos] = val

    synd = rs_calc_syndromes(msg, nsym)
    if max(synd) == 0:
        data_len = len(msg) - nsym
        recovered = "".join(chr(b) for b in msg[:data_len])
        return {
            "recovered_message": recovered,
            "syndromes": synd,
            "error_positions": [],
            "corrected_codeword": msg,
            "success": True,
        }

    try:
        err_loc = rs_find_error_locator(synd, nsym)
        if len(err_loc) - 1 > nsym // 2:
            raise ValueError("Errors exceed correction capacity t = nsym // 2")
        err_pos = rs_find_errors(err_loc, len(msg))

        # Forney algorithm
        # Error evaluator Omega(x) = (S(x) * Lambda(x)) mod x^nsym
        s_poly = synd[::-1]
        omega_full = gf_poly_mul(s_poly, err_loc)
        omega = omega_full[-nsym:]

        # Derivative of Lambda(x) in GF(2^8)
        lam_rev = err_loc[::-1]
        lam_prime_rev = [lam_rev[i] if i % 2 == 1 else 0 for i in range(1, len(lam_rev))]
        lam_prime = lam_prime_rev[::-1] if lam_prime_rev else [0]

        corrected = list(msg)
        for pos in err_pos:
            x_inv = gf_pow(2, len(msg) - 1 - pos)
            num = gf_poly_eval(omega, x_inv)
            den = gf_poly_eval(lam_prime, x_inv)
            if den == 0:
                raise ValueError("Forney denominator is zero")
            err_mag = gf_div(gf_mul(x_inv, num), den)
            corrected[pos] ^= err_mag

        if max(rs_calc_syndromes(corrected, nsym)) != 0:
            raise ValueError("Post-correction syndrome check failed")

        data_len = len(corrected) - nsym
        recovered = "".join(chr(b) for b in corrected[:data_len])
        return {
            "recovered_message": recovered,
            "syndromes": synd,
            "error_positions": sorted(err_pos),
            "corrected_codeword": corrected,
            "success": True,
        }
    except ValueError:
        return {
            "recovered_message": None,
            "syndromes": synd,
            "error_positions": [],
            "corrected_codeword": msg,
            "success": False,
        }


PRESETS: dict[str, dict[str, Any]] = {
    "short_ascii": {"title": "Short ASCII (nsym=8, t=4)", "message": "HELLO-RS", "nsym": 8, "corruptions": [{"pos": 1, "val": 0}, {"pos": 4, "val": 255}]},
    "burst_error": {"title": "Burst Error (3 bytes)", "message": "BRAIN-STROM", "nsym": 8, "corruptions": [{"pos": 2, "val": 11}, {"pos": 3, "val": 22}, {"pos": 4, "val": 33}]},
    "unrecoverable": {"title": "Unrecoverable Overflow (5 errors > t=4)", "message": "OVERFLOW", "nsym": 8, "corruptions": [{"pos": i, "val": 99} for i in range(5)]},
}

"""RSA (egcd, square-and-multiply) and Elliptic Curve Cryptography (ECDH over F_p)."""

from __future__ import annotations

from typing import Any


def egcd(a: int, b: int) -> tuple[int, int, int]:
    """Extended Euclidean Algorithm returning (g, x, y) with a*x + b*y = g."""
    if a == 0:
        return b, 0, 1
    g, y, x = egcd(b % a, a)
    return g, x - (b // a) * y, y


def mod_inv(a: int, m: int) -> int:
    g, x, _ = egcd(a % m, m)
    if g != 1:
        raise ValueError(f"No modular inverse for {a} mod {m}")
    return x % m


def square_and_multiply(base: int, exp: int, mod: int) -> tuple[int, list[dict[str, Any]]]:
    """Modular exponentiation with step-by-step trace."""
    trace: list[dict[str, Any]] = []
    res = 1
    b = base % mod
    e = exp
    step = 0
    while e > 0:
        bit = e & 1
        if bit:
            res = (res * b) % mod
        trace.append({"step": step, "bit": bit, "base": b, "result": res})
        b = (b * b) % mod
        e >>= 1
        step += 1
    return res, trace


def run_rsa(p: int, q: int, e: int, message: int) -> dict[str, Any]:
    """Run RSA keygen, encryption, and decryption with trace."""
    n = p * q
    phi = (p - 1) * (q - 1)
    d = mod_inv(e, phi)
    if message >= n:
        raise ValueError(f"Message {message} must be < n={n}")
    ciphertext, enc_trace = square_and_multiply(message, e, n)
    decrypted, dec_trace = square_and_multiply(ciphertext, d, n)
    return {
        "n": n,
        "phi": phi,
        "d": d,
        "ciphertext": ciphertext,
        "decrypted": decrypted,
        "trace": {"encrypt": enc_trace, "decrypt": dec_trace},
    }


def ec_add(
    P: tuple[int, int] | None,
    Q: tuple[int, int] | None,
    a: int,
    p: int,
) -> tuple[int, int] | None:
    """Point addition on y^2 = x^3 + ax + b (mod p), where None is point at infinity O."""
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P == Q:
        if y1 % p == 0:
            return None
        lam = ((3 * x1 * x1 + a) * mod_inv(2 * y1, p)) % p
    else:
        lam = ((y2 - y1) * mod_inv(x2 - x1, p)) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(
    k: int,
    G: tuple[int, int],
    a: int,
    p: int,
) -> tuple[tuple[int, int] | None, list[dict[str, Any]]]:
    """Double-and-add scalar multiplication k * G."""
    trace: list[dict[str, Any]] = []
    res: tuple[int, int] | None = None
    addend: tuple[int, int] | None = G
    n = k
    bit_idx = 0
    while n > 0:
        bit = n & 1
        if bit:
            res = ec_add(res, addend, a, p)
        trace.append({"bit_idx": bit_idx, "bit": bit, "addend": addend, "accum": res})
        addend = ec_add(addend, addend, a, p)
        n >>= 1
        bit_idx += 1
    return res, trace


def list_curve_points(a: int, b: int, p: int) -> list[list[int]]:
    pts: list[list[int]] = []
    for x in range(p):
        rhs = (x * x * x + a * x + b) % p
        for y in range(p):
            if (y * y) % p == rhs:
                pts.append([x, y])
    return pts


def run_ecc(
    a: int,
    b: int,
    p: int,
    G: list[int],
    priv_a: int,
    priv_b: int,
) -> dict[str, Any]:
    """Run ECDH key exchange over F_p."""
    g_pt = (int(G[0]), int(G[1]))
    pub_a, trace_a = ec_mul(priv_a, g_pt, a, p)
    pub_b, _ = ec_mul(priv_b, g_pt, a, p)
    shared_a = ec_mul(priv_a, pub_b, a, p)[0] if pub_b is not None else None
    shared_b = ec_mul(priv_b, pub_a, a, p)[0] if pub_a is not None else None

    return {
        "curve_points": list_curve_points(a, b, p) if p <= 120 else [],
        "pub_a": list(pub_a) if pub_a else None,
        "pub_b": list(pub_b) if pub_b else None,
        "shared_a": list(shared_a) if shared_a else None,
        "shared_b": list(shared_b) if shared_b else None,
        "add_trace": trace_a,
    }


PRESETS: dict[str, dict[str, Any]] = {
    "toy_rsa": {"title": "Toy RSA (p=61, q=53, e=17)", "p": 61, "q": 53, "e": 17, "message": 65},
    "curve_p17": {"title": "ECC F_17 (y^2 = x^3 + 2x + 2)", "a": 2, "b": 2, "p": 17, "G": [5, 1], "priv_a": 3, "priv_b": 7},
    "curve_p97": {"title": "ECC F_97 (y^2 = x^3 + 2x + 3)", "a": 2, "b": 3, "p": 97, "G": [3, 6], "priv_a": 11, "priv_b": 19},
}

"""Probabilistic data structures: HyperLogLog, Count-Min Sketch, and Cuckoo Filter."""

from __future__ import annotations

import hashlib
import math
import random
from collections import Counter
from typing import Any


def _hash64(item: str, seed: int = 0) -> int:
    h = hashlib.blake2b(f"{seed}:{item}".encode(), digest_size=8).digest()
    return int.from_bytes(h, "big")


class HyperLogLog:
    """HyperLogLog cardinality estimator."""

    def __init__(self, p: int = 6) -> None:
        self.p = max(4, min(12, p))
        self.m = 1 << self.p
        self.registers = [0] * self.m

    def add(self, item: str) -> None:
        x = _hash64(item)
        idx = x >> (64 - self.p)
        w = x & ((1 << (64 - self.p)) - 1)
        rho = 1
        if w == 0:
            rho = 64 - self.p + 1
        else:
            rho = (64 - self.p) - w.bit_length() + 1
        self.registers[idx] = max(self.registers[idx], rho)

    def estimate(self) -> float:
        alpha = 0.7213 / (1.0 + 1.079 / self.m)
        z = sum(2.0 ** (-r) for r in self.registers)
        est = alpha * (self.m ** 2) / z
        if est <= 2.5 * self.m:
            zeros = self.registers.count(0)
            if zeros > 0:
                est = self.m * math.log(self.m / zeros)
        return round(est, 2)


class CountMinSketch:
    """Count-Min Sketch frequency estimator."""

    def __init__(self, depth: int = 4, width: int = 32) -> None:
        self.depth = max(1, depth)
        self.width = max(4, width)
        self.table = [[0] * self.width for _ in range(self.depth)]

    def add(self, item: str, count: int = 1) -> None:
        for d in range(self.depth):
            col = _hash64(item, seed=d + 1) % self.width
            self.table[d][col] += count

    def query(self, item: str) -> int:
        return min(
            self.table[d][_hash64(item, seed=d + 1) % self.width]
            for d in range(self.depth)
        )


class CuckooFilter:
    """Cuckoo Filter with partial-key cuckoo kicking and delete."""

    def __init__(self, num_buckets: int = 16, bucket_size: int = 4, max_kicks: int = 50) -> None:
        self.num_buckets = max(4, num_buckets)
        self.bucket_size = max(2, bucket_size)
        self.max_kicks = max_kicks
        self.buckets: list[list[int]] = [[] for _ in range(self.num_buckets)]
        self.kicks_log: list[str] = []

    def _fingerprint(self, item: str) -> int:
        fp = _hash64(item, seed=99) % 65535
        return fp + 1  # non-zero

    def _index1(self, item: str) -> int:
        return _hash64(item, seed=1) % self.num_buckets

    def _index2(self, i1: int, fp: int) -> int:
        return (i1 ^ (_hash64(str(fp), seed=2) % self.num_buckets)) % self.num_buckets

    def insert(self, item: str, rng: random.Random | None = None) -> bool:
        rng = rng or random.Random(42)
        fp = self._fingerprint(item)
        i1 = self._index1(item)
        i2 = self._index2(i1, fp)

        if len(self.buckets[i1]) < self.bucket_size:
            self.buckets[i1].append(fp)
            return True
        if len(self.buckets[i2]) < self.bucket_size:
            self.buckets[i2].append(fp)
            return True

        i = rng.choice([i1, i2])
        for kick in range(self.max_kicks):
            slot = rng.randrange(len(self.buckets[i]))
            evicted = self.buckets[i][slot]
            self.buckets[i][slot] = fp
            fp = evicted
            i = self._index2(i, fp)
            self.kicks_log.append(f"kick#{kick + 1}: fp={fp} -> bucket {i}")
            if len(self.buckets[i]) < self.bucket_size:
                self.buckets[i].append(fp)
                return True
        return False

    def contains(self, item: str) -> bool:
        fp = self._fingerprint(item)
        i1 = self._index1(item)
        i2 = self._index2(i1, fp)
        return fp in self.buckets[i1] or fp in self.buckets[i2]

    def delete(self, item: str) -> bool:
        fp = self._fingerprint(item)
        i1 = self._index1(item)
        if fp in self.buckets[i1]:
            self.buckets[i1].remove(fp)
            return True
        i2 = self._index2(i1, fp)
        if fp in self.buckets[i2]:
            self.buckets[i2].remove(fp)
            return True
        return False


def simulate_structure(
    structure: str,
    params: dict[str, Any],
    stream: list[str],
) -> dict[str, Any]:
    """Run HLL, CMS, or Cuckoo Filter on a stream and compare against exact."""
    if structure == "hll":
        p = int(params.get("p", 6))
        hll = HyperLogLog(p=p)
        for item in stream:
            hll.add(item)
        exact = len(set(stream))
        est = hll.estimate()
        err = abs(est - exact) / max(1, exact) * 100.0
        return {
            "estimated": est,
            "exact": exact,
            "error_pct": round(err, 2),
            "internals": {"registers": hll.registers},
            "events": [f"HLL m={hll.m} registers, est={est}, exact={exact}"],
        }

    if structure == "cms":
        d = int(params.get("depth", 4))
        w = int(params.get("width", 32))
        cms = CountMinSketch(depth=d, width=w)
        for item in stream:
            cms.add(item)
        exact_counts = Counter(stream)
        top_items = [k for k, _ in exact_counts.most_common(10)]
        comparisons = [
            {"item": k, "exact": exact_counts[k], "estimated": cms.query(k)}
            for k in top_items
        ]
        return {
            "estimated": comparisons[0]["estimated"] if comparisons else 0,
            "exact": comparisons[0]["exact"] if comparisons else 0,
            "error_pct": 0.0,
            "internals": {"table": cms.table, "comparisons": comparisons},
            "events": [f"CMS {d}x{w} processed {len(stream)} items"],
        }

    if structure == "cuckoo":
        nb = int(params.get("num_buckets", 16))
        bs = int(params.get("bucket_size", 4))
        cf = CuckooFilter(num_buckets=nb, bucket_size=bs)
        inserted = 0
        for item in stream:
            if cf.insert(item):
                inserted += 1
        present = sum(1 for item in set(stream) if cf.contains(item))
        return {
            "estimated": present,
            "exact": len(set(stream)),
            "error_pct": 0.0,
            "internals": {"buckets": cf.buckets, "inserted": inserted},
            "events": cf.kicks_log[:30] or [f"Inserted {inserted} items with 0 kicks"],
        }

    raise ValueError(f"Unknown structure {structure!r}")


PRESETS: dict[str, dict[str, Any]] = {
    "unique_hll": {
        "title": "Unique Visitors (HyperLogLog)",
        "structure": "hll",
        "params": {"p": 6},
        "stream": [f"user_{i % 120}" for i in range(400)],
    },
    "zipf_cms": {
        "title": "Zipfian Stream (Count-Min Sketch)",
        "structure": "cms",
        "params": {"depth": 4, "width": 32},
        "stream": [f"item_{int(random.Random(i).paretovariate(1.5)) % 40}" for i in range(300)],
    },
    "cuckoo_kick": {
        "title": "Cuckoo Kick Cascade",
        "structure": "cuckoo",
        "params": {"num_buckets": 8, "bucket_size": 4},
        "stream": [f"key_{i}" for i in range(28)],
    },
}

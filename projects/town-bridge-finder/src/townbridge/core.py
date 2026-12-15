"""Find the roads (bridges) and junctions (articulation points) whose loss disconnects a town."""
from __future__ import annotations

import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import TypedDict

DATA = Path(__file__).resolve().parents[2] / "data" / "town.json"
Edge = tuple[str, str]


class TownError(ValueError):
    pass


@dataclass(frozen=True)
class Town:
    places: dict[str, tuple[float, float]]
    roads: list[Edge]

    def __post_init__(self) -> None:
        for name, (x, y) in self.places.items():
            if not math.isfinite(x) or not math.isfinite(y):
                raise TownError(f"bad coordinates for {name}")
        seen: set[frozenset[str]] = set()
        for a, b in self.roads:
            if a not in self.places or b not in self.places or a == b:
                raise TownError(f"bad road {a}-{b}")
            key = frozenset((a, b))
            if key in seen:
                raise TownError(f"duplicate road {a}-{b}")
            seen.add(key)

    def adjacency(self, skip: Edge | None = None) -> dict[str, list[str]]:
        adj: dict[str, list[str]] = {p: [] for p in self.places}
        for a, b in self.roads:
            if skip and {a, b} == set(skip):
                continue
            adj[a].append(b)
            adj[b].append(a)
        return adj


def load_town(path: Path = DATA) -> Town:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
        places = {k: (float(v[0]), float(v[1])) for k, v in raw["places"].items()}
        roads = [(a, b) for a, b in raw["roads"]]
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
        raise TownError(f"invalid town data: {e}") from e
    return Town(places, roads)


def components(adj: dict[str, list[str]]) -> list[list[str]]:
    seen: set[str] = set()
    out: list[list[str]] = []
    for s in adj:
        if s in seen:
            continue
        stack, comp = [s], []
        seen.add(s)
        while stack:
            u = stack.pop()
            comp.append(u)
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        out.append(sorted(comp))
    return out


def tarjan(adj: dict[str, list[str]]) -> tuple[list[Edge], list[str]]:
    """Bridges and articulation points in one depth-first pass (low-link values), iterative."""
    disc: dict[str, int] = {}
    low: dict[str, int] = {}
    bridges: list[Edge] = []
    cut: set[str] = set()
    t = 0
    for root in adj:
        if root in disc:
            continue
        disc[root] = low[root] = t = t + 1
        children = 0
        stack = [(root, "", iter(adj[root]))]
        while stack:
            u, parent, it = stack[-1]
            nxt = next(it, None)
            if nxt is not None:
                if nxt == parent:
                    continue
                if nxt in disc:
                    low[u] = min(low[u], disc[nxt])
                else:
                    disc[nxt] = low[nxt] = t = t + 1
                    stack.append((nxt, u, iter(adj[nxt])))
                    if u == root:
                        children += 1
            else:
                stack.pop()
                if stack:
                    p = stack[-1][0]
                    low[p] = min(low[p], low[u])
                    if low[u] > disc[p]:
                        bridges.append((p, u))
                    if p != root and low[u] >= disc[p]:
                        cut.add(p)
        if children > 1:
            cut.add(root)
    return sorted((min(a, b), max(a, b)) for a, b in bridges), sorted(cut)


def brute_bridges(town: Town) -> list[Edge]:
    """Slow check: remove each road in turn and see whether the number of pieces grows."""
    base = len(components(town.adjacency()))
    return sorted((min(a, b), max(a, b)) for a, b in town.roads if len(components(town.adjacency((a, b)))) > base)


def closure(town: Town, road: Edge) -> list[list[str]]:
    if not any({a, b} == set(road) for a, b in town.roads):
        raise TownError("no such road")
    return components(town.adjacency(road))


class RoadSuggestion(TypedDict):
    road: list[str]
    bridges_left: int
    components_left: int
    fixed: int


def best_new_roads(town: Town, top: int = 3) -> list[RoadSuggestion]:
    """Try every missing road; report the ones that remove the most weak links."""
    if top <= 0:
        return []
    have = {frozenset(r) for r in town.roads}
    names = sorted(town.places)
    before = len(tarjan(town.adjacency())[0])
    out: list[RoadSuggestion] = []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if frozenset((a, b)) in have:
                continue
            t2 = Town(town.places, town.roads + [(a, b)])
            adj2 = t2.adjacency()
            left = len(tarjan(adj2)[0])
            comp_left = len(components(adj2))
            out.append({"road": [a, b], "bridges_left": left, "components_left": comp_left, "fixed": before - left})
    out.sort(key=lambda r: (r["components_left"], r["bridges_left"], r["road"]))
    return out[:top]

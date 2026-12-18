"""2D Wave Function Collapse (WFC) procedural tilemap generator."""

from __future__ import annotations

import math
import random
from typing import Any

# Each tile has sockets [N, E, S, W], weight, and color
PRESETS: dict[str, dict[str, Any]] = {
    "island_coastline": {
        "title": "Island Coastline",
        "tiles": {
            "WATER": {"sockets": ["W", "W", "W", "W"], "weight": 3.0, "color": "#0284c7"},
            "SAND": {"sockets": ["S", "S", "S", "S"], "weight": 2.0, "color": "#eab308"},
            "GRASS": {"sockets": ["G", "G", "G", "G"], "weight": 3.0, "color": "#22c55e"},
            "COAST_N": {"sockets": ["W", "C", "S", "C"], "weight": 1.0, "color": "#38bdf8"},
            "COAST_S": {"sockets": ["S", "C", "W", "C"], "weight": 1.0, "color": "#38bdf8"},
        },
        "compat": {
            "W": ["W"],
            "S": ["S", "G"],
            "G": ["G", "S"],
            "C": ["C", "W", "S"],
        },
    },
    "circuit_traces": {
        "title": "Circuit Traces",
        "tiles": {
            "EMPTY": {"sockets": ["0", "0", "0", "0"], "weight": 3.0, "color": "#0f172a"},
            "H_LINE": {"sockets": ["0", "1", "0", "1"], "weight": 2.0, "color": "#38bdf8"},
            "V_LINE": {"sockets": ["1", "0", "1", "0"], "weight": 2.0, "color": "#38bdf8"},
            "CROSS": {"sockets": ["1", "1", "1", "1"], "weight": 1.0, "color": "#4ade80"},
        },
        "compat": {"0": ["0"], "1": ["1"]},
    },
    "dungeon_rooms": {
        "title": "Dungeon Rooms",
        "tiles": {
            "WALL": {"sockets": ["#", "#", "#", "#"], "weight": 2.5, "color": "#475569"},
            "FLOOR": {"sockets": [".", ".", ".", "."], "weight": 4.0, "color": "#1e293b"},
            "DOOR_H": {"sockets": ["#", ".", "#", "."], "weight": 1.0, "color": "#f59e0b"},
            "DOOR_V": {"sockets": [".", "#", ".", "#"], "weight": 1.0, "color": "#f59e0b"},
        },
        "compat": {"#": ["#", "."], ".": [".", "#"]},
    },
}

DIRS = [(-1, 0, 0, 2), (0, 1, 1, 3), (1, 0, 2, 0), (0, -1, 3, 1)]  # (dr, dc, my_side, nbr_side)


def _shannon_entropy(candidates: list[str], tiles: dict[str, Any]) -> float:
    if len(candidates) <= 1:
        return 0.0
    total_w = sum(tiles[t]["weight"] for t in candidates)
    return -sum((tiles[t]["weight"] / total_w) * math.log(tiles[t]["weight"] / total_w) for t in candidates)


def generate_wfc(
    preset: str = "circuit_traces",
    width: int = 10,
    height: int = 8,
    seed: int = 42,
    max_steps: int = 200,
) -> dict[str, Any]:
    """Run 2D Wave Function Collapse with AC-3 propagation."""
    p_data = PRESETS.get(preset, PRESETS["circuit_traces"])
    tiles = p_data["tiles"]
    compat = p_data["compat"]
    tile_names = list(tiles.keys())
    rng = random.Random(seed)

    wave: list[list[list[str]]] = [[list(tile_names) for _ in range(width)] for _ in range(height)]
    trace: list[str] = []
    contradictions = 0
    steps = 0

    for _ in range(max_steps):
        # Find uncollapsed cell with minimum entropy
        best_cell: tuple[int, int] | None = None
        best_ent = float("inf")
        for r in range(height):
            for c in range(width):
                cnt = len(wave[r][c])
                if cnt == 0:
                    contradictions += 1
                    return {
                        "grid": [[wave[rr][cc][0] if len(wave[rr][cc]) == 1 else None for cc in range(width)] for rr in range(height)],
                        "trace": trace,
                        "stats": {"steps": steps, "contradictions": contradictions, "solved": False},
                    }
                if cnt > 1:
                    ent = _shannon_entropy(wave[r][c], tiles) + rng.uniform(0, 1e-5)
                    if ent < best_ent:
                        best_ent = ent
                        best_cell = (r, c)

        if best_cell is None:
            break

        r, c = best_cell
        cands = wave[r][c]
        weights = [tiles[t]["weight"] for t in cands]
        chosen = rng.choices(cands, weights=weights, k=1)[0]
        wave[r][c] = [chosen]
        steps += 1
        trace.append(f"Step {steps}: collapsed ({r},{c}) -> {chosen}")

        # Propagate constraints (BFS)
        queue = [(r, c)]
        while queue:
            cr, cc = queue.pop(0)
            cur_opts = wave[cr][cc]
            for dr, dc, my_side, nbr_side in DIRS:
                nr, nc = cr + dr, cc + dc
                if not (0 <= nr < height and 0 <= nc < width):
                    continue
                allowed_nbr_sockets = set()
                for t in cur_opts:
                    s = tiles[t]["sockets"][my_side]
                    allowed_nbr_sockets.update(compat[s])

                new_nbr_opts = [
                    nt for nt in wave[nr][nc] if tiles[nt]["sockets"][nbr_side] in allowed_nbr_sockets
                ]
                if not new_nbr_opts:
                    contradictions += 1
                    wave[nr][nc] = []
                    return {
                        "grid": [[wave[rr][cc][0] if len(wave[rr][cc]) == 1 else None for cc in range(width)] for rr in range(height)],
                        "trace": trace,
                        "stats": {"steps": steps, "contradictions": contradictions, "solved": False},
                    }
                if len(new_nbr_opts) < len(wave[nr][nc]):
                    wave[nr][nc] = new_nbr_opts
                    queue.append((nr, nc))

    solved = all(len(wave[r][c]) == 1 for r in range(height) for c in range(width))
    grid = [[wave[r][c][0] if len(wave[r][c]) == 1 else None for c in range(width)] for r in range(height)]
    return {
        "grid": grid,
        "trace": trace,
        "stats": {"steps": steps, "contradictions": contradictions, "solved": solved},
    }

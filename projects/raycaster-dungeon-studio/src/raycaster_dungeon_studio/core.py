"""2D DDA raycaster and wall-sliding collision engine."""

from __future__ import annotations

import math
from typing import Any


def _cast_single_ray(
    grid: list[list[int]],
    px: float,
    py: float,
    ray_angle: float,
    player_angle: float,
) -> dict[str, Any]:
    rows = len(grid)
    cols = len(grid[0]) if rows else 0

    ray_dx = math.cos(ray_angle)
    ray_dy = math.sin(ray_angle)

    map_x = math.floor(px)
    map_y = math.floor(py)

    delta_dist_x = abs(1.0 / ray_dx) if abs(ray_dx) > 1e-12 else 1e30
    delta_dist_y = abs(1.0 / ray_dy) if abs(ray_dy) > 1e-12 else 1e30

    if ray_dx < 0:
        step_x = -1
        side_dist_x = (px - map_x) * delta_dist_x
    else:
        step_x = 1
        side_dist_x = (map_x + 1.0 - px) * delta_dist_x

    if ray_dy < 0:
        step_y = -1
        side_dist_y = (py - map_y) * delta_dist_y
    else:
        step_y = 1
        side_dist_y = (map_y + 1.0 - py) * delta_dist_y

    hit = False
    side = "EW"
    material = 1
    max_steps = rows + cols + 16

    for _ in range(max_steps):
        if side_dist_x < side_dist_y:
            side_dist_x += delta_dist_x
            map_x += step_x
            side = "EW"
        else:
            side_dist_y += delta_dist_y
            map_y += step_y
            side = "NS"

        if map_y < 0 or map_y >= rows or map_x < 0 or map_x >= cols:
            hit = True
            material = 1
            break
        if grid[map_y][map_x] > 0:
            hit = True
            material = int(grid[map_y][map_x])
            break

    if not hit:
        raw_dist = 20.0
    elif side == "EW":
        raw_dist = side_dist_x - delta_dist_x
    else:
        raw_dist = side_dist_y - delta_dist_y

    raw_dist = max(raw_dist, 1e-4)
    # Fisheye correction: project onto camera plane normal
    angle_diff = ray_angle - player_angle
    perp_dist = max(raw_dist * math.cos(angle_diff), 1e-4)

    hit_x = px + ray_dx * raw_dist
    hit_y = py + ray_dy * raw_dist

    wall_x = hit_y if side == "EW" else hit_x
    tex_u = wall_x - math.floor(wall_x)

    return {
        "dist": round(perp_dist, 4),
        "raw_dist": round(raw_dist, 4),
        "side": side,
        "material": material,
        "tex_u": round(tex_u, 4),
        "hit_x": round(hit_x, 4),
        "hit_y": round(hit_y, 4),
    }


def render_frame(
    grid: list[list[int]],
    player: dict[str, float],
    fov_deg: float = 60.0,
    width: int = 80,
) -> dict[str, Any]:
    """Cast `width` rays across the player's FOV and return column + ray data."""
    px = float(player["x"])
    py = float(player["y"])
    angle_deg = float(player.get("angle", 0.0))
    angle_rad = math.radians(angle_deg)
    fov_rad = math.radians(fov_deg)

    columns: list[dict[str, Any]] = []
    rays: list[dict[str, float]] = []

    for col in range(width):
        t = (col / max(1, width - 1)) - 0.5
        ray_angle = angle_rad + t * fov_rad
        res = _cast_single_ray(grid, px, py, ray_angle, angle_rad)
        columns.append(
            {
                "col": col,
                "angle_deg": round(math.degrees(ray_angle), 2),
                "dist": res["dist"],
                "side": res["side"],
                "material": res["material"],
                "tex_u": res["tex_u"],
            }
        )
        rays.append(
            {
                "x1": round(px, 4),
                "y1": round(py, 4),
                "x2": res["hit_x"],
                "y2": res["hit_y"],
            }
        )

    min_dist = min((c["dist"] for c in columns), default=0.0)
    max_dist = max((c["dist"] for c in columns), default=0.0)
    return {
        "columns": columns,
        "rays": rays,
        "stats": {
            "width": width,
            "fov_deg": fov_deg,
            "min_dist": min_dist,
            "max_dist": max_dist,
        },
    }


def _is_walkable(grid: list[list[int]], x: float, y: float, radius: float = 0.2) -> bool:
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    for ox in (-radius, radius):
        for oy in (-radius, radius):
            gx = math.floor(x + ox)
            gy = math.floor(y + oy)
            if gy < 0 or gy >= rows or gx < 0 or gx >= cols:
                return False
            if grid[gy][gx] != 0:
                return False
    return True


def step_player(
    grid: list[list[int]],
    player: dict[str, float],
    action: str,
    dt: float = 0.1,
) -> dict[str, float]:
    """Move or rotate player with wall-sliding collision detection."""
    px = float(player["x"])
    py = float(player["y"])
    angle = float(player.get("angle", 0.0))
    fov_deg = float(player.get("fov_deg", 60.0))

    move_speed = 3.0 * dt
    rot_speed = 90.0 * dt
    rad = math.radians(angle)

    dx = 0.0
    dy = 0.0
    if action == "forward":
        dx = math.cos(rad) * move_speed
        dy = math.sin(rad) * move_speed
    elif action == "backward":
        dx = -math.cos(rad) * move_speed
        dy = -math.sin(rad) * move_speed
    elif action == "strafe_left":
        dx = math.cos(rad - math.pi / 2) * move_speed
        dy = math.sin(rad - math.pi / 2) * move_speed
    elif action == "strafe_right":
        dx = math.cos(rad + math.pi / 2) * move_speed
        dy = math.sin(rad + math.pi / 2) * move_speed
    elif action == "turn_left":
        angle = (angle - rot_speed) % 360.0
    elif action == "turn_right":
        angle = (angle + rot_speed) % 360.0

    # Wall-sliding: test X and Y axes independently
    if _is_walkable(grid, px + dx, py):
        px += dx
    if _is_walkable(grid, px, py + dy):
        py += dy

    return {
        "x": round(px, 4),
        "y": round(py, 4),
        "angle": round(angle, 2),
        "fov_deg": fov_deg,
    }


PRESETS: dict[str, dict[str, Any]] = {
    "arena": {
        "title": "Arena",
        "player": {"x": 3.5, "y": 3.5, "angle": 0.0, "fov_deg": 60.0},
        "grid": [
            [1, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 2, 0, 0, 3, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 3, 0, 0, 2, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 1, 1, 1],
        ],
    },
    "maze": {
        "title": "Maze",
        "player": {"x": 1.5, "y": 1.5, "angle": 0.0, "fov_deg": 60.0},
        "grid": [
            [1, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 2, 0, 0, 1],
            [1, 1, 1, 0, 2, 0, 3, 1],
            [1, 0, 0, 0, 0, 0, 3, 1],
            [1, 0, 2, 2, 2, 0, 0, 1],
            [1, 0, 0, 0, 3, 3, 0, 1],
            [1, 0, 1, 0, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 1, 1, 1],
        ],
    },
    "pillars": {
        "title": "Pillars",
        "player": {"x": 1.5, "y": 4.0, "angle": 0.0, "fov_deg": 60.0},
        "grid": [
            [1, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 4, 0, 0, 4, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 4, 0, 0, 4, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 1, 1, 1],
        ],
    },
}

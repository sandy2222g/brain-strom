"""BVH AABB raytracer with Phong shading, hard shadows, and recursive reflections."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Vec3:
    x: float
    y: float
    z: float

    def __add__(self, o: Vec3) -> Vec3:
        return Vec3(self.x + o.x, self.y + o.y, self.z + o.z)

    def __sub__(self, o: Vec3) -> Vec3:
        return Vec3(self.x - o.x, self.y - o.y, self.z - o.z)

    def __mul__(self, s: float) -> Vec3:
        return Vec3(self.x * s, self.y * s, self.z * s)

    def dot(self, o: Vec3) -> float:
        return self.x * o.x + self.y * o.y + self.z * o.z

    def norm(self) -> Vec3:
        length = math.sqrt(self.dot(self))
        return self * (1.0 / length) if length > 1e-12 else Vec3(0.0, 0.0, 0.0)


@dataclass(frozen=True)
class Sphere:
    center: Vec3
    radius: float
    color: tuple[float, float, float]
    reflect: float = 0.25


@dataclass
class AABB:
    bmin: Vec3
    bmax: Vec3

    def hit(self, orig: Vec3, inv_d: Vec3, t_max: float) -> bool:
        t0x = (self.bmin.x - orig.x) * inv_d.x
        t1x = (self.bmax.x - orig.x) * inv_d.x
        if t0x > t1x:
            t0x, t1x = t1x, t0x
        t0y = (self.bmin.y - orig.y) * inv_d.y
        t1y = (self.bmax.y - orig.y) * inv_d.y
        if t0y > t1y:
            t0y, t1y = t1y, t0y
        t0z = (self.bmin.z - orig.z) * inv_d.z
        t1z = (self.bmax.z - orig.z) * inv_d.z
        if t0z > t1z:
            t0z, t1z = t1z, t0z
        tmin = max(0.001, t0x, t0y, t0z)
        tmax = min(t_max, t1x, t1y, t1z)
        return tmax >= tmin


@dataclass
class BVHNode:
    box: AABB
    left: BVHNode | None = None
    right: BVHNode | None = None
    prims: list[Sphere] | None = None
    depth: int = 0


def _sphere_box(s: Sphere) -> AABB:
    r = Vec3(s.radius, s.radius, s.radius)
    return AABB(s.center - r, s.center + r)


def _merge_box(a: AABB, b: AABB) -> AABB:
    return AABB(
        Vec3(min(a.bmin.x, b.bmin.x), min(a.bmin.y, b.bmin.y), min(a.bmin.z, b.bmin.z)),
        Vec3(max(a.bmax.x, b.bmax.x), max(a.bmax.y, b.bmax.y), max(a.bmax.z, b.bmax.z)),
    )


def build_bvh(spheres: list[Sphere], depth: int = 0) -> BVHNode:
    box = _sphere_box(spheres[0])
    for s in spheres[1:]:
        box = _merge_box(box, _sphere_box(s))
    if len(spheres) <= 2:
        return BVHNode(box=box, prims=list(spheres), depth=depth)
    ext = Vec3(box.bmax.x - box.bmin.x, box.bmax.y - box.bmin.y, box.bmax.z - box.bmin.z)
    axis = 0 if ext.x >= ext.y and ext.x >= ext.z else (1 if ext.y >= ext.z else 2)
    key_fn = (lambda s: s.center.x) if axis == 0 else ((lambda s: s.center.y) if axis == 1 else (lambda s: s.center.z))
    ordered = sorted(spheres, key=key_fn)
    mid = len(ordered) // 2
    return BVHNode(
        box=box,
        left=build_bvh(ordered[:mid], depth + 1),
        right=build_bvh(ordered[mid:], depth + 1),
        depth=depth,
    )


def _hit_sphere(s: Sphere, orig: Vec3, direction: Vec3, t_max: float) -> float | None:
    oc = orig - s.center
    b = oc.dot(direction)
    c = oc.dot(oc) - s.radius * s.radius
    disc = b * b - c
    if disc < 0:
        return None
    sq = math.sqrt(disc)
    t = -b - sq
    if 0.001 < t < t_max:
        return t
    t = -b + sq
    if 0.001 < t < t_max:
        return t
    return None


def _intersect_bvh(
    node: BVHNode, orig: Vec3, d: Vec3, inv_d: Vec3, t_max: float, counts: list[int]
) -> tuple[float, Sphere] | None:
    counts[0] += 1
    if not node.box.hit(orig, inv_d, t_max):
        return None
    if node.prims is not None:
        best_t = t_max
        best_s: Sphere | None = None
        for s in node.prims:
            counts[1] += 1
            t = _hit_sphere(s, orig, d, best_t)
            if t is not None:
                best_t = t
                best_s = s
        return (best_t, best_s) if best_s is not None else None
    left_hit = _intersect_bvh(node.left, orig, d, inv_d, t_max, counts) if node.left else None
    limit = left_hit[0] if left_hit is not None else t_max
    right_hit = _intersect_bvh(node.right, orig, d, inv_d, limit, counts) if node.right else None
    return right_hit if right_hit is not None else left_hit


def _intersect_brute(
    spheres: list[Sphere], orig: Vec3, d: Vec3, t_max: float, counts: list[int]
) -> tuple[float, Sphere] | None:
    best_t = t_max
    best_s: Sphere | None = None
    for s in spheres:
        counts[1] += 1
        t = _hit_sphere(s, orig, d, best_t)
        if t is not None:
            best_t = t
            best_s = s
    return (best_t, best_s) if best_s is not None else None


def _flatten_bvh(node: BVHNode, out: list[dict[str, Any]]) -> None:
    out.append(
        {
            "depth": node.depth,
            "min": [round(node.box.bmin.x, 3), round(node.box.bmin.y, 3), round(node.box.bmin.z, 3)],
            "max": [round(node.box.bmax.x, 3), round(node.box.bmax.y, 3), round(node.box.bmax.z, 3)],
            "leaf": node.prims is not None,
        }
    )
    if node.left:
        _flatten_bvh(node.left, out)
    if node.right:
        _flatten_bvh(node.right, out)


def render_scene(
    spheres: list[Sphere], width: int = 96, height: int = 72, max_bounces: int = 2, use_bvh: bool = True
) -> dict[str, Any]:
    if not spheres:
        raise ValueError("scene must contain at least one sphere")
    bvh = build_bvh(spheres)
    light = Vec3(4.0, 6.0, 2.0)
    counts = [0, 0]  # [ray_box_tests, ray_prim_tests]

    def trace(orig: Vec3, d: Vec3, depth: int) -> tuple[float, float, float]:
        inv_d = Vec3(
            1.0 / d.x if abs(d.x) > 1e-9 else 1e9,
            1.0 / d.y if abs(d.y) > 1e-9 else 1e9,
            1.0 / d.z if abs(d.z) > 1e-9 else 1e9,
        )
        hit = (
            _intersect_bvh(bvh, orig, d, inv_d, 1e6, counts)
            if use_bvh
            else _intersect_brute(spheres, orig, d, 1e6, counts)
        )
        if hit is None:
            t_bg = 0.5 * (d.y + 1.0)
            return (0.08 + 0.12 * t_bg, 0.10 + 0.18 * t_bg, 0.16 + 0.30 * t_bg)
        t, sp = hit
        p = orig + d * t
        n = (p - sp.center).norm()
        ldir = (light - p).norm()
        inv_l = Vec3(
            1.0 / ldir.x if abs(ldir.x) > 1e-9 else 1e9,
            1.0 / ldir.y if abs(ldir.y) > 1e-9 else 1e9,
            1.0 / ldir.z if abs(ldir.z) > 1e-9 else 1e9,
        )
        sh = (
            _intersect_bvh(bvh, p, ldir, inv_l, 1e6, counts)
            if use_bvh
            else _intersect_brute(spheres, p, ldir, 1e6, counts)
        )
        diff = 0.0 if sh is not None else max(0.0, n.dot(ldir))
        shade = 0.18 + 0.82 * diff
        col = (sp.color[0] * shade, sp.color[1] * shade, sp.color[2] * shade)
        if depth > 0 and sp.reflect > 0:
            refl_d = (d - n * (2.0 * d.dot(n))).norm()
            rc = trace(p, refl_d, depth - 1)
            k = sp.reflect
            col = (col[0] * (1 - k) + rc[0] * k, col[1] * (1 - k) + rc[1] * k, col[2] * (1 - k) + rc[2] * k)
        return col

    pixels: list[list[int]] = []
    aspect = width / height
    for y in range(height):
        v = 1.0 - 2.0 * (y + 0.5) / height
        for x in range(width):
            u = (2.0 * (x + 0.5) / width - 1.0) * aspect
            d = Vec3(u, v, -1.5).norm()
            r, g, b = trace(Vec3(0.0, 0.4, 3.8), d, max_bounces)
            pixels.append([min(255, int(r * 255)), min(255, int(g * 255)), min(255, int(b * 255))])

    bvh_nodes: list[dict[str, Any]] = []
    _flatten_bvh(bvh, bvh_nodes)
    return {
        "width": width,
        "height": height,
        "pixels_rgb": pixels,
        "bvh_nodes": bvh_nodes,
        "stats": {"ray_box_tests": counts[0], "ray_prim_tests": counts[1], "spheres": len(spheres)},
    }

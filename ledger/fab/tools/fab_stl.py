#!/usr/bin/env python3
"""fab_stl — dependency-free manifold mesh builder + binary STL I/O + validator.

Units: millimetres. Orientation: Z up (print orientation). Pure Python stdlib.
Supported constructions: extrude simple 2D polygon (ear clipping), cylinder,
stepped wheel (disk + integral shaft), plus read-back validation (watertight
manifold edge pairing, positive signed volume, connected components, bbox,
overhang area).
"""
from __future__ import annotations

import math
import struct

# --------------------------------------------------------------------------
# 2D helpers
# --------------------------------------------------------------------------

def poly_area(poly):
    a = 0.0
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        a += x1 * y2 - x2 * y1
    return a / 2.0


def _cross2(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _same2(p, q, eps=1e-9):
    return abs(p[0] - q[0]) <= eps and abs(p[1] - q[1]) <= eps


def clean_polygon(poly, eps=1e-9):
    pts = []
    for p in poly:
        p = (float(p[0]), float(p[1]))
        if not pts or not _same2(pts[-1], p):
            pts.append(p)
    if len(pts) > 1 and _same2(pts[0], pts[-1]):
        pts.pop()
    # remove collinear vertices that lie between neighbours
    changed = True
    while changed and len(pts) > 3:
        changed = False
        out = []
        n = len(pts)
        for i in range(n):
            a, b, c = pts[(i - 1) % n], pts[i], pts[(i + 1) % n]
            if abs(_cross2(a, b, c)) <= eps:
                # collinear: remove b if it lies on segment a-c
                if min(a[0], c[0]) - eps <= b[0] <= max(a[0], c[0]) + eps and min(a[1], c[1]) - eps <= b[1] <= max(a[1], c[1]) + eps:
                    changed = True
                    continue
            out.append(b)
        if changed:
            pts = out
    if poly_area(pts) < 0:
        pts.reverse()
    return pts


def _point_in_tri(p, a, b, c, eps=1e-12):
    d1 = _cross2(a, b, p)
    d2 = _cross2(b, c, p)
    d3 = _cross2(c, a, p)
    neg = (d1 < -eps) or (d2 < -eps) or (d3 < -eps)
    pos = (d1 > eps) or (d2 > eps) or (d3 > eps)
    return not (neg and pos)


def ear_clip(poly):
    pts = clean_polygon(poly)
    n = len(pts)
    if n < 3:
        raise ValueError("polygon needs >=3 vertices")
    idx = list(range(n))
    tris = []
    guard = 0
    while len(idx) > 3:
        guard += 1
        if guard > 5000:
            raise ValueError("ear clipping did not converge")
        m = len(idx)
        found = False
        for k in range(m):
            i0, i1, i2 = idx[(k - 1) % m], idx[k], idx[(k + 1) % m]
            a, b, c = pts[i0], pts[i1], pts[i2]
            if _cross2(a, b, c) <= 1e-12:
                continue  # reflex or degenerate
            ok = True
            for j in idx:
                if j in (i0, i1, i2):
                    continue
                p = pts[j]
                if _same2(p, a) or _same2(p, b) or _same2(p, c):
                    continue
                if _point_in_tri(p, a, b, c):
                    ok = False
                    break
            if ok:
                tris.append((i0, i1, i2))
                idx.pop(k)
                found = True
                break
        if not found:
            # fallback: drop a near-collinear vertex
            dropped = False
            for k in range(m):
                a, b, c = pts[idx[(k - 1) % m]], pts[idx[k]], pts[idx[(k + 1) % m]]
                if abs(_cross2(a, b, c)) < 1e-7:
                    idx.pop(k)
                    dropped = True
                    break
            if not dropped:
                raise ValueError("no ear found; polygon may self-intersect")
    tris.append((idx[0], idx[1], idx[2]))
    area_tris = sum(abs(_cross2(pts[a], pts[b], pts[c])) / 2.0 for a, b, c in tris)
    if abs(area_tris - abs(poly_area(pts))) > 1e-5 * max(1.0, abs(poly_area(pts))):
        raise ValueError("triangulation area mismatch: %.6f vs %.6f" % (area_tris, abs(poly_area(pts))))
    return pts, tris


# --------------------------------------------------------------------------
# Mesh
# --------------------------------------------------------------------------

class Mesh:
    def __init__(self):
        self.tris = []  # list of ((x,y,z),(x,y,z),(x,y,z))

    def add(self, a, b, c):
        self.tris.append((tuple(map(float, a)), tuple(map(float, b)), tuple(map(float, c))))

    def add_quad(self, a, b, c, d):
        self.add(a, b, c)
        self.add(a, c, d)

    def transform(self, fn):
        self.tris = [tuple(fn(p) for p in t) for t in self.tris]

    def translate(self, dx=0.0, dy=0.0, dz=0.0):
        self.transform(lambda p: (p[0] + dx, p[1] + dy, p[2] + dz))

    def bbox(self):
        xs = [p[0] for t in self.tris for p in t]
        ys = [p[1] for t in self.tris for p in t]
        zs = [p[2] for t in self.tris for p in t]
        return (min(xs), min(ys), min(zs), max(xs), max(ys), max(zs))


def extrude_polygon(poly_xy, height, z0=0.0):
    """Extrude CCW simple polygon (with open notches allowed) along +Z."""
    pts, tris = ear_clip(poly_xy)
    mesh = Mesh()
    z1 = z0 + height
    bot = [(x, y, z0) for x, y in pts]
    top = [(x, y, z1) for x, y in pts]
    # top (+Z) and bottom (-Z)
    for a, b, c in tris:
        mesh.add(top[a], top[b], top[c])
        mesh.add(bot[a], bot[c], bot[b])
    # side walls (outward)
    n = len(pts)
    for i in range(n):
        j = (i + 1) % n
        mesh.add_quad(bot[i], bot[j], top[j], top[i])
    return mesh


def ring(r, n, z, cx=0.0, cy=0.0):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n), z) for i in range(n)]


def cylinder(r, h, n=48, z0=0.0, cx=0.0, cy=0.0):
    mesh = Mesh()
    bot = ring(r, n, z0, cx, cy)
    top = ring(r, n, z0 + h, cx, cy)
    cb = (cx, cy, z0)
    ct = (cx, cy, z0 + h)
    for i in range(n):
        j = (i + 1) % n
        mesh.add(cb, bot[j], bot[i])      # bottom -Z
        mesh.add(ct, top[i], top[j])      # top +Z
        mesh.add_quad(bot[i], bot[j], top[j], top[i])  # side
    return mesh


def wheel_with_shaft(radius=15.0, disk_t=6.0, shaft_r=1.9, shaft_len=17.5, n=64, z0=0.0,
                     collar_r=3.0, collar_t=1.0):
    """Solid wheel disk on z0..z0+disk_t, coaxial collar (axial standoff) on top,
    then integral shaft. One watertight boundary (no internal faces)."""
    mesh = Mesh()
    z_d = z0 + disk_t
    z_c = z_d + collar_t
    z_s = z_c + shaft_len
    bot = ring(radius, n, z0)
    dtop = ring(radius, n, z_d)
    cbot = ring(collar_r, n, z_d)
    ctop = ring(collar_r, n, z_c)
    sbot = ring(shaft_r, n, z_c)
    stop = ring(shaft_r, n, z_s)
    cb = (0.0, 0.0, z0)
    ct = (0.0, 0.0, z_s)
    for i in range(n):
        j = (i + 1) % n
        # bottom disk (-Z)
        mesh.add(cb, bot[j], bot[i])
        # outer cylinder wall (outward)
        mesh.add_quad(bot[i], bot[j], dtop[j], dtop[i])
        # disk top annulus (+Z) between collar and rim
        mesh.add_quad(cbot[i], dtop[i], dtop[j], cbot[j])
        # collar wall (outward)
        mesh.add_quad(cbot[i], cbot[j], ctop[j], ctop[i])
        # collar top annulus (+Z) between shaft and collar
        mesh.add_quad(sbot[i], ctop[i], ctop[j], sbot[j])
        # shaft wall (outward)
        mesh.add_quad(sbot[i], sbot[j], stop[j], stop[i])
        # shaft top (+Z)
        mesh.add(ct, stop[i], stop[j])
    return mesh


# --------------------------------------------------------------------------
# Binary STL I/O
# --------------------------------------------------------------------------

def _normal(a, b, c):
    ux, uy, uz = b[0] - a[0], b[1] - a[1], b[2] - a[2]
    vx, vy, vz = c[0] - a[0], c[1] - a[1], c[2] - a[2]
    nx, ny, nz = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
    l = math.sqrt(nx * nx + ny * ny + nz * nz)
    if l < 1e-15:
        return (0.0, 0.0, 0.0)
    return (nx / l, ny / l, nz / l)


def write_stl_binary(mesh, path, header="nemesis pixels-fab part"):
    hdr = header.encode("ascii", "replace")[:80].ljust(80, b" ")
    with open(path, "wb") as f:
        f.write(hdr)
        f.write(struct.pack("<I", len(mesh.tris)))
        for a, b, c in mesh.tris:
            n = _normal(a, b, c)
            f.write(struct.pack("<12fH", n[0], n[1], n[2], a[0], a[1], a[2], b[0], b[1], b[2], c[0], c[1], c[2], 0))


def read_stl_binary(path):
    with open(path, "rb") as f:
        data = f.read()
    if len(data) < 84:
        raise ValueError("STL too short")
    count = struct.unpack("<I", data[80:84])[0]
    expect = 84 + count * 50
    if len(data) != expect:
        raise ValueError("STL size mismatch: %d != %d" % (len(data), expect))
    tris = []
    off = 84
    for _ in range(count):
        vals = struct.unpack("<12fH", data[off:off + 50])
        off += 50
        tris.append(((vals[3], vals[4], vals[5]), (vals[6], vals[7], vals[8]), (vals[9], vals[10], vals[11])))
    return tris, data[0:80].decode("ascii", "replace").strip()


# --------------------------------------------------------------------------
# Validation
# --------------------------------------------------------------------------

def validate_stl(path):
    tris, header = read_stl_binary(path)
    q = lambda p: (round(p[0], 4), round(p[1], 4), round(p[2], 4))
    edges = {}
    verts = {}
    degenerate = 0
    area = 0.0
    vol = 0.0
    overhang_area = 0.0
    min_z = min(p[2] for t in tris for p in t) if tris else 0.0
    for a, b, c in tris:
        n = _normal(a, b, c)
        ar = 0.5 * math.sqrt(sum((x * 3.0) ** 2 for x in n)) if False else 0.0
        # area from cross product
        ux, uy, uz = b[0] - a[0], b[1] - a[1], b[2] - a[2]
        vx, vy, vz = c[0] - a[0], c[1] - a[1], c[2] - a[2]
        cr = (uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx)
        tri_area = 0.5 * math.sqrt(cr[0] ** 2 + cr[1] ** 2 + cr[2] ** 2)
        if tri_area < 1e-10:
            degenerate += 1
        area += tri_area
        vol += (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])) / 6.0
        cz = (a[2] + b[2] + c[2]) / 3.0
        if n[2] < -0.5 and cz > min_z + 0.2:
            overhang_area += tri_area
        for p, r in ((a, b), (b, c), (c, a)):
            qp, qr = q(p), q(r)
            verts[qp] = True
            edges.setdefault(tuple(sorted((qp, qr))), []).append((qp, qr))
    boundary = 0
    nonmanifold = 0
    orientation_bad = 0
    for e, lst in edges.items():
        if len(lst) == 1:
            boundary += 1
        elif len(lst) > 2:
            nonmanifold += 1
        else:
            if lst[0] == lst[1]:
                orientation_bad += 1
    # connected components via shared vertices
    parent = {}
    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[ry] = rx
    for e in edges:
        union(e[0], e[1])
    comps = len({find(v) for v in verts})
    xs = [p[0] for t in tris for p in t]
    ys = [p[1] for t in tris for p in t]
    zs = [p[2] for t in tris for p in t]
    bbox = {"x": [min(xs), max(xs)], "y": [min(ys), max(ys)], "z": [min(zs), max(zs)]}
    dims = [round(max(xs) - min(xs), 3), round(max(ys) - min(ys), 3), round(max(zs) - min(zs), 3)]
    watertight = (boundary == 0 and nonmanifold == 0 and orientation_bad == 0 and degenerate == 0)
    return {
        "file": path, "bytes": len(open(path, "rb").read()), "triangles": len(tris), "vertices": len(verts),
        "header": header, "edges": len(edges), "boundary_edges": boundary, "nonmanifold_edges": nonmanifold,
        "orientation_bad_edges": orientation_bad, "degenerate_triangles": degenerate,
        "watertight_manifold": watertight, "components": comps,
        "signed_volume_mm3": round(vol, 3), "volume_cm3": round(vol / 1000.0, 3),
        "surface_area_mm2": round(area, 2), "bbox_mm": bbox, "dimensions_mm": dims,
        "overhang_area_mm2": round(overhang_area, 2),
        "ok": bool(watertight and comps == 1 and vol > 0 and degenerate == 0),
    }

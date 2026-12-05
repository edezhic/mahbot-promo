#!/usr/bin/env python3
"""Where do things land in a 1080x1920 frame? A throwaway numeric probe.

vork's camera K is f_px = lens_mm * max(W, H) / 36.0: the 36 mm sensor is
mapped to the frame's LONGER side. Checked twice - the landscape render's own
camera dump (52 mm at 1920x1080 gave fx = 2773.3 = 52*1920/36) and a probe of
two lit spheres at 1 m off axis in a 1080x1920 frame (f_px 2785, not the 1560
that a width rule would give). So a portrait frame at the landscape lens is a
long lens with a very narrow horizontal field, and the portrait cut needs a
shorter one. This prints screen fractions for the points that decide the
composition.
"""
import math
import sys


def look_at(c, t, roll=0.0):
    f = [t[i] - c[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in f))
    f = [v / n for v in f]
    up0 = [0.0, 1.0, 0.0]
    r = [f[1] * up0[2] - f[2] * up0[1], f[2] * up0[0] - f[0] * up0[2],
         f[0] * up0[1] - f[1] * up0[0]]
    n = math.sqrt(sum(v * v for v in r))
    r = [v / n for v in r]
    u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2],
         r[0] * f[1] - r[1] * f[0]]
    return f, r, u


def project(c, t, lens, w, h, p):
    f, r, u = look_at(c, t)
    d = [p[i] - c[i] for i in range(3)]
    z = sum(d[i] * f[i] for i in range(3))
    x = sum(d[i] * r[i] for i in range(3))
    y = sum(d[i] * u[i] for i in range(3))
    fp = lens * max(w, h) / 36.0
    return (0.5 + 0.5 * fp * x / z / (w / 2.0), 0.5 - 0.5 * fp * y / z / (h / 2.0), z)


def report(c, t, lens, pts, w=1080, h=1920):
    print(f"cam {c} -> {t}  lens {lens}  fx {lens * w / 36.0:.0f}")
    for name, p in pts:
        sx, sy, z = project(c, t, lens, w, h, p)
        print(f"  {name:22s} x {sx:6.3f}  y {sy:6.3f}   depth {z:5.2f}")


def solve(targets, lens, w=1080, h=1920):
    """Coarse search for a camera that puts the given points at the given
    screen heights. targets: [(name, world_point, wanted_y_fraction), ...]"""
    best = None
    for cy in [0.6 + 0.05 * i for i in range(40)]:          # camera height
        for cz in [2.2 + 0.1 * i for i in range(40)]:       # camera distance
            for ty in [-0.2 + 0.05 * i for i in range(50)]:  # aim height
                for tz in [-1.2 + 0.1 * i for i in range(12)]:
                    c = [0.0, cy, cz]
                    t = [0.0, ty, tz]
                    err = 0.0
                    for name, p, want in targets:
                        _, sy, _ = project(c, t, lens, w, h, p)
                        err += (sy - want) ** 2
                    if best is None or err < best[0]:
                        best = (err, c, t)
    return best


if __name__ == "__main__":
    # portrait layout candidate: front row (docs, media) near, back row further
    FRONT_Z, BACK_Z = 0.62, -0.62
    FRONT_X, BACK_X = 0.62, 0.62
    pts = []
    for nm, x, z in (("docs", -FRONT_X, FRONT_Z), ("media", FRONT_X, FRONT_Z),
                     ("code", -BACK_X, BACK_Z), ("net", BACK_X, BACK_Z)):
        base = -0.60
        pts.append((f"{nm} base", [x, base, z]))
        pts.append((f"{nm} headtop", [x, base + 0.52 + 0.165, z]))
        pts.append((f"{nm} hands", [x, base + 0.28, z + 0.30]))
    pts.append(("mark centre", [0.0, 2.10, -1.55]))
    pts.append(("mark top", [0.0, 2.28, -1.55]))
    pts.append(("bench front edge", [0.0, -0.60, 1.80]))
    pts.append(("bench far edge", [0.0, -0.60, -4.20]))
    c = [float(v) for v in sys.argv[1].split(",")] if len(sys.argv) > 1 else [0.0, 1.30, 3.10]
    t = [float(v) for v in sys.argv[2].split(",")] if len(sys.argv) > 2 else [0.0, 0.30, -0.30]
    lens = float(sys.argv[3]) if len(sys.argv) > 3 else 40.0
    report(c, t, lens, pts)

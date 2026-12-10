#!/usr/bin/env python3
"""Measures the ring round the hero's eye in delivery pixels, at any thickness.

This is the probe this round needed and the old one could not give: at a
1.25 mm tube the ring is ~1.4 px wide in the landscape cut, where the face
probe's `rim` width reads 0 px - the same reading it gives a face with no ring
at all. A width that disappears exactly at the thickness being judged is not a
measurement, so this tool reports two figures that stay readable:

  geometric   the ring's band width in pixels, computed from the scene itself:
              the inner and outer circles are projected through vork's camera
              and their mean screen radii subtracted. This is exact at any
              thickness and needs no threshold. For a ringless face it is the
              lens's own rim, i.e. the edge the eye actually has.
  rendered    what the frame shows of that band. Along 360 rays from the eye's
              axis it samples the luma every quarter pixel across the band and
              a couple of pixels outside it, and reports
                eq     the EQUIVALENT WIDTH: the darkness integrated across the
                       band divided by its own peak contrast (skull - darkest).
                       A fully dark band of width w reads w; a band that is half
                       anti-aliased reads its optical area, so a 1.4 px line
                       that is really there reads ~1.2 and one that has broken
                       up reads far less;
                min    the median darkest luma on the rays, against the skull
                       just outside;
                sep    the share of rays whose darkest sample is below
                       skull - 25, i.e. how much of the circumference still
                       separates the eye;
                rel    the same share against a RELATIVE threshold, 20 % of the
                       skull beside the band. A fixed 25 luma is not scale-free:
                       on the shadowed side of the head the skull is ~90 luma and
                       the fixed threshold asks for a 28 % drop, where on the lit
                       side at ~190 it asks for 13 %. Both are printed, and
                       neither replaces the other.

Nothing here is a gate: it prints and exits zero, and ./build.sh never runs it.

It refuses a still and a scene that are not the same frame, with the same check
`tools/face_probe.py` makes - the digest `tools/faces_render.py` writes beside
every still at render time, the image's size, the frame's time and the plate the
still's name declares - and prints why instead of a measurement. The band's
radii are projected from the scene's own torus, so a still measured against
another face's scene would otherwise print that face's geometry against this
frame's pixels, which is exactly what a record must never contain.

BOTH EYES ARE MEASURED BY DEFAULT, because they are not the same frame: the head
is lit from one side, so the eye facing away from the key sits against a skull
half as bright, and that is the one where the ring gives out first - measured on
the landscape day still, the left eye separated on 100 % of its circumference
while the right read 69 %. A table holding one eye can say "100 %" about a face
that does not hold it.

    python3 tools/ring_probe.py STILL.png --scene SCENE.json --time 5.0
                                   [--eye assistHeadEye-1] [--rim 0.0350]
"""
import argparse
import json
import math
import os
import re
import sys

# A band reads as a line when it is this much darker than the skull beside it.
# Relative, because a fixed luma threshold is not: see the docstring.
REL_FRAC = 0.20

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from face_probe import (check_pair, luma, read_png, view_at,  # noqa: E402
                        project_px)


def find_eye(scene, eye):
    """The eye node's transform at t, read from the scene JSON's own nodes."""
    js = json.load(open(scene))
    stack = list(js.get("nodes", []))
    while stack:
        n = stack.pop()
        if n.get("name") == eye:
            return n
        stack.extend(n.get("children", []))
    return None


def eyes_in(scene, prefix="assistHeadEye"):
    """Every eye of the hero's head, in the order the scene builds them.

    The head has two and they are lit differently, so a measurement of one is
    not a measurement of the face. Found by name rather than by a flag for the
    same reason the ring's rim is read from the mesh: a list written down by
    hand is a list that goes stale.
    """
    js = json.load(open(scene))
    pat = re.compile(r"^" + re.escape(prefix) + r"-?\d+$")
    out, stack = [], list(js.get("nodes", []))
    while stack:
        n = stack.pop(0)
        nm = n.get("name", "")
        if pat.match(nm):
            out.append(nm)
        stack.extend(n.get("children", []))
    return out


def ring_spec(scene, eye, rim=None):
    """(inner, outer, z) of the dark band round the eye, in metres.

    Read from the scene: a torus child of the eye node is the ring, and its
    inner/outer circles are radius -+ tube. A face with no ring uses the lens's
    own rim, which is what its edge is - and that rim is read from the lens
    MESH's own vertices, not from a flag: the cap's widest ring of POSITION is
    its rim, and the dome's is its skull intersection. `rim` overrides it for a
    part the mesh cannot describe.

    A flag was wrong here and silently so: `--rim` defaulted to 0.0350, and when
    a ringless face's cap grew from 0.0350 to 0.0390 the probe went on reporting a
    39.4 px eye against a 43.9 px one - the same class of defect as a table
    nobody rebuilds, a figure that no longer describes the frame it is printed
    beside.
    """
    n = find_eye(scene, eye)
    if n:
        for c in n.get("children", []):
            g = c.get("geometry") or {}
            if g.get("std") == "torus":
                r, t = float(g["radius"]), float(g["tube"])
                z = float(c.get("translation", [0, 0, 0])[2])
                return r - t, r + t, z, "torus " + c.get("name", "")
        if rim is None:
            best = 0.0
            for c in n.get("children", []):
                g = c.get("geometry") or {}
                pos = ((g.get("attributes") or {}).get("POSITION") or {}).get("data")
                for p in pos or ():
                    best = max(best, math.hypot(p[0], p[1]))
            if best > 0.0:
                return best, best, 0.0, "lens rim (mesh)"
    if rim is None:
        rim = 0.0350
    return rim, rim, 0.0, "lens rim"


def eye_matrix(scene, eye, t):
    """The eye node's 4x4 transform at t, as vork reports it."""
    import subprocess
    r = subprocess.run(["vork", "ask", scene, "-"],
                       input=json.dumps([{"node": eye, "read": "transform",
                                          "at": [t]}]),
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr.strip() or "vork ask failed")
    return json.loads(r.stdout)[0][0]


def local_to_world(m, p):
    """A point in the eye node's frame, in the world."""
    return [m[12 + i] + m[i] * p[0] + m[4 + i] * p[1] + m[8 + i] * p[2]
            for i in range(3)]


def bilinear(rows, w, h, x, y):
    x0, y0 = int(math.floor(x)), int(math.floor(y))
    if not (0 <= x0 < w - 1 and 0 <= y0 < h - 1):
        return None
    fx, fy = x - x0, y - y0
    a, b = luma(rows[y0][x0]), luma(rows[y0][x0 + 1])
    c, d = luma(rows[y0 + 1][x0]), luma(rows[y0 + 1][x0 + 1])
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def ray_radii(m, view, w, h, centre, r_in, r_out, z, rays=360, samples=1440):
    """The band's own screen radii on each ray, not one mean for the circle.

    The ring is a circle in the eye's plane and the eye sits on a curved head:
    projected, its radius runs 17.5 px on one side of the eye and 22.0 on the
    other, a 4.5 px spread. One mean radius for all 360 rays therefore reads the
    band off centre by up to 1.6 px - it samples the ring's outer edge on one
    side and its inner edge on the other, and at either edge the reading is a
    blend with the band's neighbour, not the band.

    The radii are projected from the same torus the scene names, and the
    projection has to be inverted rather than sampled at the ray's own angle:
    a circle seen obliquely projects to an ELLIPSE, and the point of the circle
    at parameter t does not land on the screen ray of angle t. Reading it that
    way is what made this probe call a continuous ring broken at 32.0 s of the
    landscape plate - it reported a 0.0 luma arc on an eye whose band reads 40
    luma there by direct sampling. So the circle is projected at 1440 points,
    each point's screen angle and radius are tabulated, and each of the 360 rays
    takes the radius of the point whose screen angle is nearest its own.
    """
    import bisect
    rin, rout = [None] * rays, [None] * rays
    for rad, acc in ((r_in, rin), (r_out, rout)):
        pts = []
        for k in range(samples):
            t = 2.0 * math.pi * k / samples
            p = project_px(local_to_world(m, [rad * math.cos(t),
                                              rad * math.sin(t), z]), view, w, h)
            if p:
                dx, dy = p[0] - centre[0], p[1] - centre[1]
                pts.append((math.atan2(dy, dx) % (2.0 * math.pi),
                            math.hypot(dx, dy)))
        if not pts:
            continue
        pts.sort()
        angs = [a for a, _ in pts]
        n = len(pts)
        for deg in range(rays):
            want = 2.0 * math.pi * deg / rays
            i = bisect.bisect_left(angs, want)
            best = None
            for j in (i - 1, i, i + 1):
                a = angs[j % n]
                d = abs((a - want + math.pi) % (2.0 * math.pi) - math.pi)
                if best is None or d < best[0]:
                    best = (d, pts[j % n][1])
            acc[deg] = best[1]
    return rin, rout


def measure(rows, w, h, centre, r_in, r_out, rin=None, rout=None):
    """The band's rendered darkness: equivalent width, darkest luma, share."""
    eqs, mins, seps, skulls, rels = [], [], [], [], []
    step = 0.25
    for deg in range(360):
        a = math.radians(deg)
        dx, dy = math.cos(a), math.sin(a)
        bi, bo = (rin[deg], rout[deg]) if rin and rin[deg] and rout[deg] \
            else (r_in, r_out)
        prof = []
        r = bi - 0.75
        while r <= bo + 2.5:
            v = bilinear(rows, w, h, centre[0] + dx * r, centre[1] + dy * r)
            if v is None:
                prof = []
                break
            prof.append((r, v))
            r += step
        if not prof:
            continue
        skull = sorted(v for rr, v in prof if rr >= bo + 1.0)
        if not skull:
            continue
        skull = skull[len(skull) // 2]
        band = [(rr, v) for rr, v in prof if bi - 0.5 <= rr <= bo + 1.5]
        mn = min(v for rr, v in band)
        if skull - mn < 8.0:
            eqs.append(0.0)
        else:
            area = sum(max(0.0, skull - v) for rr, v in band) * step
            eqs.append(area / (skull - mn))
        mins.append(mn)
        skulls.append(skull)
        seps.append(1 if mn < skull - 25.0 else 0)
        rels.append(1 if skull - mn >= REL_FRAC * skull else 0)
    if not mins:
        return None

    def med(v):
        s = sorted(v)
        return s[len(s) // 2]
    contrasts = [s - m for s, m in zip(skulls, mins)]
    return {"eq": med(eqs), "min": med(mins), "skull": med(skulls),
            "sep": sum(seps) / float(len(seps)),
            "rel": sum(rels) / float(len(rels)), "rays": len(mins),
            "weak": sorted(contrasts)[len(contrasts) // 10],
            "contrasts": contrasts}


def arcs(contrasts, width):
    """Median contrast per arc of `width` degrees, and the worst one.

    A ring can be intact on the whole circumference by the median and still be
    gone over a stretch of it: the eye reads as unringed exactly where the
    stretch is, and a circumference-wide median hides that. So the circumference
    is cut into arcs and each arc is read on its own. The worst arc is reported
    against the median arc, because that ratio is what the eye sees - a band
    that is half as dark over a sixth of the circle is a break, not a texture.
    """
    n = max(1, int(round(360.0 / width)))
    out = []
    for i in range(n):
        a, b = i * len(contrasts) // n, (i + 1) * len(contrasts) // n
        chunk = sorted(contrasts[a:b])
        if chunk:
            out.append((i * width, chunk[len(chunk) // 2]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("still")
    ap.add_argument("--scene", required=True)
    ap.add_argument("--time", type=float, required=True)
    ap.add_argument("--eye", default=None,
                    help="one eye only; the default measures every eye of the "
                         "hero's head, which is what the face has")
    ap.add_argument("--rim", type=float, default=None,
                    help="override the rim radius a ringless face's mesh gives")
    ap.add_argument("--arc", type=float, default=30.0,
                    help="arc width in degrees for the per-arc contrast profile")
    a = ap.parse_args()
    w, h, rows = read_png(a.still)
    # The still and the scene must be the same frame before a single figure is
    # printed. The band's radii are projected from the scene's own torus, so a
    # still measured against another face's scene reports THAT face's geometry
    # against THIS frame's pixels and looks entirely plausible: run on the drawn
    # face's still with another face's scene it printed a 2.73 px ring and a
    # 35.5 px eye, and nothing in the output said so. face_probe's check is the
    # same one - the still's own .scene.json digest, its size, its frame and the
    # plate its name declares - so the two probes cannot disagree about identity.
    why = check_pair(a.still, w, h, a.scene, a.time)
    if why:
        print(f"{why}")
        return 0
    view = view_at(a.scene, a.time)
    if not view:
        raise SystemExit("no camera in the scene")
    names = [a.eye] if a.eye else eyes_in(a.scene)
    if not names:
        raise SystemExit(f"no eye node in {a.scene}")
    print(f"{os.path.basename(a.still)}  {len(names)} eye(s)")
    worst_of_all = None
    for name in names:
        m = eye_matrix(a.scene, name, a.time)
        centre = project_px(m[12:15], view, w, h)
        r_in, r_out, z, what = ring_spec(a.scene, name, a.rim)
        pin, pout = [], []
        for deg in range(72):
            t = 2.0 * math.pi * deg / 72.0
            for rad, acc in ((r_in, pin), (r_out, pout)):
                p = project_px(local_to_world(m, [rad * math.cos(t),
                                                  rad * math.sin(t), z]),
                               view, w, h)
                if p:
                    acc.append(math.hypot(p[0] - centre[0], p[1] - centre[1]))
        rin, rout = sum(pin) / len(pin), sum(pout) / len(pout)
        rrin, rrout = ray_radii(m, view, w, h, centre, r_in, r_out, z)
        res = measure(rows, w, h, centre, rin, rout, rrin, rrout)
        print(f" {name}  axis ({centre[0]:.1f},{centre[1]:.1f})  band from {what}")
        print(f"  geometric  inner {rin:6.2f} px  outer {rout:6.2f} px  "
              f"width {rout - rin:5.2f} px  (visible eye {2 * rin:5.1f} px across)"
              f"  per ray {min(rrin):5.2f}..{max(rrin):5.2f}")
        if not res:
            print("  rendered   nothing to read - the band fell outside the frame")
            continue
        print(f"  rendered   eq width {res['eq']:4.2f} px  darkest {res['min']:5.1f} "
              f"luma  skull {res['skull']:5.1f}  contrast "
              f"{res['skull'] - res['min']:5.1f} (weakest tenth {res['weak']:4.1f})")
        print(f"  separates  {100.0 * res['sep']:3.0f}% of {res['rays']} rays by "
              f">= 25 luma, {100.0 * res['rel']:3.0f}% by >= "
              f"{100.0 * REL_FRAC:.0f}% of the skull")
        prof = arcs(res["contrasts"], a.arc)
        med = sorted(c for _, c in prof)[len(prof) // 2]
        deg, worst = min(prof, key=lambda p: p[1])
        print(f"  arcs       {len(prof)} x {a.arc:.0f} deg  median {med:5.1f} luma  "
              f"worst {worst:5.1f} at {deg:3.0f}-{deg + a.arc:3.0f} deg  "
              f"ratio {med / worst if worst > 0 else 0:4.2f}x")
        if worst_of_all is None or worst < worst_of_all[1]:
            worst_of_all = (name, worst, deg, 100.0 * res["sep"])
    if len(names) > 1:
        name, worst, deg, sep = worst_of_all
        print(f"  face       weakest arc {worst:.1f} luma on {name} at "
              f"{deg:.0f}-{deg + a.arc:.0f} deg, that eye separating on {sep:.0f}%")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Reads one emitted scene and reports what the background row actually does.

This is a probe, not a gate: it is not wired into build.sh, nothing it prints
can fail anything, and it exists so the numbers behind a claim about the row can
be reproduced. It answers the questions a viewer's eye asks, in numbers:

  * how fast does a head turn, and does its body turn with it on that frame?
  * what is the worst single-frame step of any palm?
  * does a prop that moves have a hand on it - a hand SURFACE within 20 mm of the
    prop's SURFACE, palm or finger, not a node origin and not a prop centre? A
    prop that moves without one is reported with how long before that frame the
    hand was last on it, so a page settling after the hand let go and a prop
    travelling on its own read apart.
  * is the same round of work played again? (the wrist path against itself at
    every period the module could have)

Usage:
    python3 row_probe.py SCENE.json [--fps N] [--from T] [--to T]

The window defaults to the whole plate, not to the film: a round of work that
falls outside the film's 32.8 s still has to obey the same rules, and a probe
that stops at the film's end silently skips the last round.

Exit code is always 0.
"""
import json
import math
import re
import sys

# WHAT IS NOT CARRIED, and why it may move without a hand. A prop that is not
# named here is a thing the row carries, and it has to be held. This table is
# applied, not decorative: a pattern that suggests protection it does not give
# is worse than no pattern at all.
NOT_CARRIED = [
    (r"^cut(Bar|Blade|Handle)$",
     "the media station's cutter: the bar and blade follow the handle the hand "
     "presses"),
    (r"^strip(Piece|Mark)",
     "the film strip: the gate pulls it apart after the cut"),
    (r"^penTip$",
     "the marker on the canvas: it is pinned to the palm and moves with it"),
    (r"^cursor$", "drawn on the code terminal's glass"),
    (r"^(typed|bit|keyLit|keySendLit)",
     "drawn on the code terminal: a character appears, a key lights"),
]
# A prop is held when a hand's surface is this close to the prop's surface.
HELD = 0.020
PALMS = re.compile(r"^arm_(\w+)_(-?\d+)Wrist$")
HANDS = re.compile(r"^arm_\w+_-?\d+(Palm|Jaw\dF)$")
HEADS = re.compile(r"^head_(docs|code|media|net)$")
# The props of the row: everything else that can leave the bench.
PROP = re.compile(r"^(sheet\w*|pileSheet\d+|pileLine\d+|typed\d|keyLit\d|"
                  r"keySendLit|bit\d_\d|stripPiece-?\d|netPlug\d+|cutBar|"
                  r"cutBlade|cutHandle|penTip|cursor)$")


def euler_quat(e):
    x, y, z = e
    cx, sx = math.cos(x / 2.0), math.sin(x / 2.0)
    cy, sy = math.cos(y / 2.0), math.sin(y / 2.0)
    cz, sz = math.cos(z / 2.0), math.sin(z / 2.0)
    return [sx * cy * cz - cx * sy * sz, cx * sy * cz + sx * cy * sz,
            cx * cy * sz - sx * sy * cz, cx * cy * cz + sx * sy * sz]


def quat_angle(a, b):
    d = abs(sum(a[i] * b[i] for i in range(4)))
    return math.degrees(2.0 * math.acos(max(-1.0, min(1.0, d))))


def qmul(a, b):
    ax, ay, az, aw = a
    bx, by, bz, bw = b
    return [aw * bx + ax * bw + ay * bz - az * by,
            aw * by - ax * bz + ay * bw + az * bx,
            aw * bz + ax * by - ay * bx + az * bw,
            aw * bw - ax * bx - ay * by - az * bz]


def qrot(q, v):
    x, y, z, w = q
    tx = 2 * (y * v[2] - z * v[1])
    ty = 2 * (z * v[0] - x * v[2])
    tz = 2 * (x * v[1] - y * v[0])
    return [v[0] + w * tx + (y * tz - z * ty),
            v[1] + w * ty + (z * tx - x * tz),
            v[2] + w * tz + (x * ty - y * tx)]


def qconj(q):
    return [-q[0], -q[1], -q[2], q[3]]


def yaw_step(q0, q1):
    """Signed turn about the world's up axis between two orientations, degrees."""
    dq = qmul(qconj(q0), q1)
    s = math.sqrt(dq[0] * dq[0] + dq[1] * dq[1] + dq[2] * dq[2])
    if s < 1e-9:
        return 0.0
    ang = 2.0 * math.atan2(s, dq[3])
    return math.degrees(ang * dq[1] / s)


def sample(keys, t):
    if t <= keys[0][0]:
        return keys[0][1]
    if t >= keys[-1][0]:
        return keys[-1][1]
    lo, hi = 0, len(keys) - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if keys[mid][0] <= t:
            lo = mid
        else:
            hi = mid
    t0, v0 = keys[lo]
    t1, v1 = keys[hi]
    u = 0.0 if t1 == t0 else (t - t0) / (t1 - t0)
    if isinstance(v0, (list, tuple)):
        return [v0[k] + (v1[k] - v0[k]) * u for k in range(len(v0))]
    return v0 + (v1 - v0) * u


def load(path):
    scene = json.load(open(path))
    tracks = {}
    for grp in scene["animation"]:
        for tr in grp.get("tracks", []):
            tracks[tuple(tr["path"])] = tr["keys"]
    rot, pos = {}, {}
    for path, keys in tracks.items():
        if len(path) != 3 or path[0] != "nodes" or not keys:
            continue
        _, name, field = path
        v0 = keys[0][1]
        if isinstance(v0, dict):
            if "euler" in v0:
                keys = [[k[0], k[1]["euler"]] for k in keys]
            elif "quaternion" in v0:
                keys = [[k[0], k[1]["quaternion"]] for k in keys]
        if field == "rotation":
            rot[name] = keys
        elif field == "translation":
            pos[name] = keys
    parent, base, kids = {}, {}, {}

    def walk(n, p):
        parent[n["name"]] = p
        base[n["name"]] = (n.get("translation") or [0.0, 0.0, 0.0],
                           n.get("rotation") or {}, n.get("scale") or [1, 1, 1])
        kids[n["name"]] = [c["name"] for c in n.get("children", [])]
        for c in n.get("children", []):
            walk(c, n["name"])
    for n in scene["nodes"]:
        walk(n, None)

    def world(name, t):
        bt, br, _bs = base.get(name, ([0, 0, 0], {}, [1, 1, 1]))
        tt = sample(pos[name], t) if name in pos else bt
        if not isinstance(tt, (list, tuple)):
            tt = list(bt)
        if name in rot:
            v = sample(rot[name], t)
            q = list(v) if len(v) == 4 else euler_quat(v)
        else:
            e = br.get("euler", [0.0, 0.0, 0.0]) if isinstance(br, dict) else [0, 0, 0]
            q = list(e) if len(e) == 4 else euler_quat(e)
        p = parent.get(name)
        if p is None:
            return list(tt), q
        pt, pq = world(p, t)
        off = qrot(pq, tt)
        return [pt[k] + off[k] for k in range(3)], qmul(pq, q)
    return scene, world, sorted(set(rot) | set(pos)), set(parent), base, kids


def half_extent(geo):
    """Local half-extents of one authored primitive."""
    if not geo:
        return None
    std = geo.get("std")
    if std in ("rounded_box", "box"):
        return [c / 2.0 for c in geo["size"]]
    if std == "sphere":
        return [geo["radius"]] * 3
    if std == "cylinder":
        return [geo["radius"], geo["height"] / 2.0, geo["radius"]]
    if std == "torus":
        return [geo["radius"] + geo["tube"]] * 3
    return None


def box_corners(pos, quat, half):
    """The box's centre and its eight corners, in world space."""
    out = [[pos[0], pos[1], pos[2]]]
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                off = qrot(quat, [sx * half[0], sy * half[1], sz * half[2]])
                out.append([pos[i] + off[i] for i in range(3)])
    return out


def point_to_box(p, pos, quat, half):
    """Distance from a world point to a box's surface (0 inside it)."""
    d = [p[i] - pos[i] for i in range(3)]
    l = qrot(qconj(quat), d)
    out = [max(abs(l[i]) - half[i], 0.0) for i in range(3)]
    return math.sqrt(sum(c * c for c in out))


def main():
    path = sys.argv[1]
    fps = 30.0
    t_from, t_to = 0.0, None
    for i, a in enumerate(sys.argv):
        if a == "--fps":
            fps = float(sys.argv[i + 1])
        elif a == "--from":
            t_from = float(sys.argv[i + 1])
        elif a == "--to":
            t_to = float(sys.argv[i + 1])
    scene, world, names, allnames, base, kids = load(path)
    dur = float(scene["render"]["duration"])
    if t_to is None:
        t_to = dur
    frames = [t_from + i / fps for i in range(int(round((t_to - t_from) * fps)) + 1)]
    print(f"{path}: {len(frames)} frames {t_from:.2f}..{t_to:.2f}s of a "
          f"{dur:.1f}s plate")
    palms = [n for n in names if PALMS.match(n)]
    print("\nHEADS (the head's worst single-frame turn and the body's turn on "
          "that same frame, in the same direction or against it; then every "
          "frame the head turns faster than 2 deg)")
    for n in sorted(names):
        if not HEADS.match(n):
            continue
        kind = HEADS.match(n).group(1)
        body = "bot_" + kind
        hq = [world(n, t)[1] for t in frames]
        hy = [yaw_step(hq[i - 1], hq[i]) for i in range(1, len(hq))]
        hi = max(range(len(hy)), key=lambda i: abs(hy[i]))
        if body not in allnames:
            print(f"  {n:12s} head {abs(hy[hi]):5.2f} deg/frame at "
                  f"{frames[hi + 1]:5.2f}s")
            continue
        bq = [world(body, t)[1] for t in frames]
        by = [yaw_step(bq[i - 1], bq[i]) for i in range(1, len(bq))]
        fast = [(hy[i], by[i]) for i in range(len(hy)) if abs(hy[i]) > 2.0]
        same = sum(1 for a, b in fast if a * b > 0.0)
        share = sorted(abs(b) / abs(a) for a, b in fast)
        med = share[len(share) // 2] if share else 0.0
        # Signed, both of them, and the relation spelled out: an absolute head
        # turn beside a signed body turn reads as a body going the wrong way
        # when it is following, and the pair is the whole point of the line.
        pair = "same way" if hy[hi] * by[hi] > 0.0 else "AGAINST it"
        print(f"  {n:12s} head {hy[hi]:+5.2f} deg/frame at "
              f"{frames[hi + 1]:5.2f}s, body on that frame {by[hi]:+5.2f} "
              f"deg/frame ({pair})")
        if fast:
            print(f"               {len(fast)} frame(s) over 2 deg/frame, body "
                  f"turning the same way on {same} of them, taking {med:.2f} "
                  f"of the angle")
    print("\nPALMS (worst single-frame travel; steps = frames far out of line "
          "with their own neighbours)")
    rows = []
    for n in palms:
        p = [world(n, t)[0] for t in frames]
        d = [math.dist(p[i], p[i - 1]) * 1000.0 for i in range(1, len(p))]
        k = max(range(len(d)), key=lambda i: d[i])
        steps = sum(1 for i, v in enumerate(d)
                    if v > 24.0 and 0 < i < len(d) - 1
                    and v > 2.5 * max(d[i - 1], d[i + 1]))
        rows.append((d[k], n, frames[k + 1], steps))
    for d, n, t, steps in sorted(rows, reverse=True)[:6]:
        print(f"  {n:22s} {d:6.1f} mm at {t:5.2f}s, {steps} step(s)")
    # The hand's surface is the palm and the two fingers, each its own box.
    geo_of = {}

    def collect(n):
        if n.get("geometry"):
            geo_of[n["name"]] = n["geometry"]
        for c in n.get("children", []):
            collect(c)
    for n in scene["nodes"]:
        collect(n)
    hands = []
    for n in sorted(allnames):
        if HANDS.match(n):
            h = half_extent(geo_of.get(n))
            if h:
                hands.append((n, h))
    # Each prop is one box: the union of its own meshes in the prop's frame.
    props = {}
    for n in sorted(names):
        if not PROP.match(n):
            continue
        lo, hi = [1e9] * 3, [-1e9] * 3
        g = half_extent(geo_of.get(n))
        if g:
            lo, hi = [-g[i] for i in range(3)], list(g)
        for c in kids.get(n, []):
            cg = half_extent(geo_of.get(c))
            if not cg:
                continue
            ct = base[c][0]
            for i in range(3):
                lo[i] = min(lo[i], ct[i] - cg[i])
                hi[i] = max(hi[i], ct[i] + cg[i])
        if lo[0] > 1e8:
            continue
        props[n] = ([(lo[i] + hi[i]) / 2.0 for i in range(3)],
                    [(hi[i] - lo[i]) / 2.0 for i in range(3)])

    def excluded(n):
        for pat, why in NOT_CARRIED:
            if re.match(pat, n):
                return why
        return None
    print(f"\nCARRIED (a prop is held when a hand's surface - palm or finger - is "
          f"within {HELD * 1000:.0f} mm of the prop's surface)")

    def hand_gap(pc, q, half, t):
        """Distance from the prop's surface to the nearest hand surface."""
        near = 1e9
        for hn, hh in hands:
            hp, hq = world(hn, t)
            if math.dist(hp, pc) > 0.45:
                continue
            for c in box_corners(hp, hq, hh):
                near = min(near, point_to_box(c, pc, q, half))
            if near > HELD:
                for c in box_corners(pc, q, half):
                    near = min(near, point_to_box(c, hp, hq, hh))
        return near

    unheld, held, skipped = [], [], []
    for n in sorted(props):
        off, half = props[n]
        why = excluded(n)
        if why:
            skipped.append((n, why))
            continue
        bad, worst_d, worst_t = 0, 0.0, 0.0
        slow, fast = 1e9, 0.0
        first_bad = last_bad = None
        prev = world(n, frames[0])[0]
        for i, t in enumerate(frames[1:], start=1):
            p, q = world(n, t)
            step = math.dist(p, prev) * 1000.0
            if step < 2.0:
                prev = p
                continue
            prev = p
            pc = [p[i2] + qrot(q, off)[i2] for i2 in range(3)]
            near = hand_gap(pc, q, half, t)
            if near > HELD:
                bad += 1
                if first_bad is None:
                    first_bad = i
                last_bad = i
                slow, fast = min(slow, step), max(fast, step)
                if near > worst_d:
                    worst_d, worst_t = near, t
        if bad:
            # How long before the worst frame was the hand last on it? A page
            # that settles the last millimetres into the pile after the hand let
            # go is not a prop travelling on its own; a prop that leaves every
            # hand's reach and keeps going is. Measured with the same 20 mm
            # rule, one second back, so the reading says which one it is
            # instead of asserting it.
            gap = None
            worst_i = max(1, int(round(worst_t * fps)) - int(round(frames[0] * fps)))
            for k in range(worst_i, max(0, worst_i - 31), -1):
                t = frames[k]
                p, q = world(n, t)
                pc = [p[i2] + qrot(q, off)[i2] for i2 in range(3)]
                if hand_gap(pc, q, half, t) <= HELD:
                    gap = frames[worst_i] - t
                    break
            unheld.append((n, bad, worst_d, worst_t, slow, fast, gap,
                           frames[last_bad] - frames[first_bad]))
        else:
            held.append(n)
    for n, bad, d, t, slow, fast, gap, span in sorted(unheld,
                                                      key=lambda r: -r[2]):
        if gap is None:
            why = "no hand on it in the second before that"
        else:
            why = f"the hand was on it {gap:.2f} s before that"
        print(f"  {n:22s} {bad} frame(s) over {span:.2f} s moving "
              f"{slow:.1f}-{fast:.1f} mm/frame, the nearest hand "
              f"{d * 1000:.0f} mm away at {t:.2f}s - {why}")
    if not unheld:
        print("  every carried prop is held wherever it moves")
    if held:
        print("  held: " + ", ".join(held))
    print("\nNOT CARRIED (moves by design, so it is not reported as a prop)")
    for n, why in skipped:
        print(f"  {n:22s} {why}")
    print("\nROUNDS (each station's wrist path against itself at every period the "
          "module could have; a round that is played twice sits on itself, so "
          "both the mean distance and the share of the working frames that are "
          "far apart stay near zero)")
    for kind in ("docs", "code", "media", "net"):
        n = f"arm_{kind}_1Wrist"
        if n not in names:
            continue
        p = [world(n, t)[0] for t in frames]
        sp = [0.0] + [math.dist(p[i], p[i - 1]) for i in range(1, len(p))]
        best = None
        for tau_ms in range(6000, 10001, 100):
            k = int(round(tau_ms / 1000.0 * fps))
            idx = [i for i in range(len(p) - k)
                   if sp[i] > 0.002 or sp[i + k] > 0.002]
            if len(idx) < 50:
                continue
            d = sum(math.dist(p[i], p[i + k]) for i in idx) / float(len(idx))
            far = sum(1 for i in idx
                      if math.dist(p[i], p[i + k]) > 0.030) / float(len(idx))
            if best is None or d < best[0]:
                best = (d, tau_ms / 1000.0, far)
        if best:
            print(f"  {kind:6s} closest repeat {best[0] * 1000:6.1f} mm at a "
                  f"{best[1]:.1f} s period, {best[2] * 100:3.0f}% of its working "
                  f"frames more than 30 mm apart")
    return 0


if __name__ == "__main__":
    sys.exit(main())

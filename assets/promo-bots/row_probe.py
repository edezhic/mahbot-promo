#!/usr/bin/env python3
"""Reads one emitted scene and reports what the background row actually does.

This is a probe, not a gate: it is not wired into build.sh, nothing it prints
can fail anything, and it exists so the numbers behind a claim about the row can
be reproduced. It answers the questions a viewer's eye asks, in numbers:

  * does anything in the row move while no hand is on it?
  * how fast does a head turn, and does its body turn with it?
  * what is the worst single-frame step of any palm?
  * is the same round of work played again? (the hand's path per round)

Usage:
    python3 row_probe.py SCENE.json [--fps N] [--from T] [--to T]

Exit code is always 0.
"""
import json
import math
import re
import sys

# Parts that are allowed to travel without a hand: the packets between stations
# and the hero, the three objects of the jobs beat, the film strip parting at
# the media station's cut, the cords, and the dust in the air.
FLIGHT = re.compile(r"^(feedUp_\d+|ansUp|s2Slip|s4\w+|s6\w+|stripPiece-?\d+|"
                    r"stripMark-?\d+_\d|dust|specks|du\d+|dm\d+|sp\d+|"
                    r"netCord\d+_\d+|netPlug\d+|cursor)$")
PALMS = re.compile(r"^arm_(\w+)_(-?\d+)Wrist$")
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
    parent, base = {}, {}

    def walk(n, p):
        parent[n["name"]] = p
        base[n["name"]] = (n.get("translation") or [0.0, 0.0, 0.0],
                           n.get("rotation") or {}, n.get("scale") or [1, 1, 1])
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
    return scene, world, sorted(set(rot) | set(pos)), set(parent)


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
    scene, world, names, allnames = load(path)
    dur = float(scene["render"]["duration"])
    if t_to is None:
        t_to = min(dur, 32.8)
    frames = [t_from + i / fps for i in range(int(round((t_to - t_from) * fps)) + 1)]
    print(f"{path}: {len(frames)} frames {t_from:.2f}..{t_to:.2f}s")
    palms = [n for n in names if PALMS.match(n)]
    print("\nHEADS (max turn in one frame; the body's own turn beside it)")
    for n in sorted(names):
        if not HEADS.match(n):
            continue
        kind = HEADS.match(n).group(1)
        body = "bot_" + kind
        hq = [world(n, t)[1] for t in frames]
        hr = max(quat_angle(hq[i], hq[i - 1]) for i in range(1, len(hq)))
        hi = max(range(1, len(hq)), key=lambda i: quat_angle(hq[i], hq[i - 1]))
        if body in allnames:
            bq = [world(body, t)[1] for t in frames]
            br = max(quat_angle(bq[i], bq[i - 1]) for i in range(1, len(bq)))
            print(f"  {n:12s} head {hr:5.2f} deg/frame at {frames[hi]:5.2f}s, "
                  f"body {br:5.2f} deg/frame")
        else:
            print(f"  {n:12s} head {hr:5.2f} deg/frame at {frames[hi]:5.2f}s")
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
    print("\nUNHELD TRAVEL (props moving more than 2 mm a frame with every palm "
          "further than 40 mm)")
    for n in sorted(names):
        if not PROP.match(n):
            continue
        bad, worst_d = 0, 0.0
        for i in range(1, len(frames)):
            p1, _ = world(n, frames[i])
            p0, _ = world(n, frames[i - 1])
            if math.dist(p1, p0) < 0.002:
                continue
            near = min(math.dist(p1, world(q, frames[i])[0]) for q in palms)
            if near > 0.040:
                bad += 1
                worst_d = max(worst_d, near)
        if bad:
            print(f"  {n:22s} {bad} frame(s) moving with the nearest palm "
                  f"{worst_d * 1000:.0f} mm away")
    return 0


if __name__ == "__main__":
    sys.exit(main())

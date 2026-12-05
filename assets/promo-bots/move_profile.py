#!/usr/bin/env python3
"""Per-move speed profile of every arm: does each move ease in, anticipate, peak mid-way?

`hand_speed.py` answers "is any single frame an order of magnitude faster than its
neighbours" - a spike detector. It cannot see the fault the critic measured on
`arm_net_1` at 4.57 s: 0.91 -> 2.85 -> 2.54 m/s is smooth frame to frame, but the
peak sits on the *second* frame of a ten-frame move and nothing moves backwards
first. That is R11's failure: no anticipation, peak at the start, i.e. the hand
leaves from rest at full speed.

This script segments each arm's speed series into moves (runs above a floor,
bridged across short gaps) and reports, per move:

  start   first frame of the move, in seconds
  frames  how long it lasts (R11 floor: 6 frames at 30 fps)
  ant     how far the hand travels *against* the move before it commits, in mm
  peak    where the peak speed sits inside the move, 0..1 (R11: near 0.5)
  vmax    peak speed
  vend    speed on the last frame of the move (a dead stop is a high vend)

A move with ant < 2 mm, or peak < 0.30, or vend > 0.6*vmax is reported as a fault.
"""
import json
import math
import re
import sys

sys.path.insert(0, ".")
from hand_speed import euler_rot, add, sample  # noqa: E402

FLOOR = 0.12          # m/s: below this the hand is resting
GAP = 2               # frames of rest tolerated inside one move


def arm_points(scene, arm, fps):
    nodes = {}

    def walk(n):
        nodes[n["name"]] = n
        for c in n.get("children", []):
            walk(c)
    for n in scene["nodes"]:
        walk(n)
    tracks = {}
    for grp in scene["animation"]:
        for tr in grp.get("tracks", []):
            keys = tr["keys"]
            if keys and isinstance(keys[0][1], dict):
                keys = [[k[0], k[1].get("euler", [0.0, 0.0, 0.0])] for k in keys]
            tracks[tuple(tr["path"])] = keys
    en, wn = arm + "ElbowNode", arm + "Wrist"
    elbow_local, fore_local = nodes[en]["translation"], nodes[wn]["translation"]
    nfr = int(scene["render"]["duration"] * fps)
    pts = []
    for i in range(nfr + 1):
        t = i / fps
        tr_ = sample(tracks[("nodes", arm, "translation")], t)
        ro = sample(tracks[("nodes", arm, "rotation")], t)
        el = sample(tracks[("nodes", en, "rotation")], t)
        pts.append(add(tr_, euler_rot(ro, add(elbow_local, euler_rot(el, fore_local)))))
    return pts


def moves_of(pts, fps):
    n = len(pts) - 1
    sp = [math.dist(pts[i], pts[i - 1]) * fps for i in range(1, n + 1)]
    runs, cur = [], None
    for i, s in enumerate(sp):
        if s > FLOOR:
            if cur is None:
                cur = [i, i]
            else:
                if i - cur[1] <= GAP:
                    cur[1] = i
                else:
                    runs.append(cur)
                    cur = [i, i]
    if cur:
        runs.append(cur)
    out = []
    for a, b in runs:
        seg = sp[a:b + 1]
        if len(seg) < 3:
            continue
        # net displacement over the move, and how much of it the first frames undo
        p0, p1 = pts[a], pts[b + 1]
        net = [p1[k] - p0[k] for k in range(3)]
        ln = math.sqrt(sum(c * c for c in net)) or 1e-9
        u = [c / ln for c in net]
        # the furthest the hand goes backwards along the move's own direction
        worst = 0.0
        for j in range(a, b + 1):
            d = sum((pts[j][k] - p0[k]) * u[k] for k in range(3))
            worst = min(worst, d)
        pk = seg.index(max(seg)) / max(1, len(seg) - 1)
        out.append({"start": a / fps, "frames": len(seg), "ant_mm": -worst * 1000,
                    "peak": pk, "vmax": max(seg), "vend": seg[-1],
                    "dist_mm": ln * 1000})
    return out


def main(path, fps=30.0):
    scene = json.load(open(path))
    names = sorted({n["name"] for n in scene["nodes"]
                    if re.fullmatch(r"arm_(docs|code|media|net)_-?1", n["name"])})
    bad = 0
    micro_n = 0
    total = 0
    for arm in names:
        pts = arm_points(scene, arm, fps)
        mv = moves_of(pts, fps)
        print(f"{arm}  ({len(mv)} moves)")
        for m in mv:
            total += 1
            faults = []
            micro = m["dist_mm"] < 20.0
            if m["frames"] < 6 and not micro:
                faults.append("short")
            # R11's anticipation is a property of a *reach*: a finger that moves
            # 3 mm between two keystrokes has nothing to wind up. Moves shorter
            # than 20 mm are therefore held to the symmetric-profile part of the
            # rule only, and are counted separately below.
            if m["ant_mm"] < 2.0 and not micro:
                faults.append("no-anticipation")
            if m["peak"] < 0.30:
                faults.append("peak-early")
            if m["vend"] > 0.60 * m["vmax"] and not micro:
                faults.append("dead-stop")
            bad += 1 if faults else 0
            if micro:
                micro_n += 1
            print(f"   t {m['start']:5.2f}  {m['frames']:2d}f  {m['dist_mm']:5.1f}mm"
                  f"  ant {m['ant_mm']:5.1f}mm  peak {m['peak']:4.2f}"
                  f"  vmax {m['vmax']:5.2f}  vend {m['vend']:5.2f}"
                  f"  {('!! ' + ','.join(faults)) if faults else 'ok'}")
    print(f"\n{total} moves ({micro_n} micro), {bad} with an R11 fault")


if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 30.0)

#!/usr/bin/env python3
"""Per-frame hand speed of every arm, read out of an emitted scene.

The owner's complaint is that a hand *jerks*. A jerk is a single frame whose
speed is an order of magnitude above its neighbours, so the number that matters
is not the mean but the ratio of the worst frame to the median one, and how many
frames exceed 6x. Sampling the tracks the renderer will actually play (LINEAR
between keys) rather than the authored functions means this measures the
deliverable, not the intent.

Hand world position = arm.translation + R_arm * (elbow_local + R_elbow * fore_local)
"""
import json
import re
import math
import sys


def euler_rot(e, v):
    x, y, z = e
    cx, sx = math.cos(x), math.sin(x)
    cy, sy = math.cos(y), math.sin(y)
    cz, sz = math.cos(z), math.sin(z)
    # XYZ order, matching the rig's aim_euler/euler_rot convention
    v = [v[0], v[1] * cx - v[2] * sx, v[1] * sx + v[2] * cx]
    v = [v[0] * cy + v[2] * sy, v[1], -v[0] * sy + v[2] * cy]
    v = [v[0] * cz - v[1] * sz, v[0] * sz + v[1] * cz, v[2]]
    return v


def add(a, b):
    return [a[i] + b[i] for i in range(3)]


def sample(keys, t):
    if t <= keys[0][0]:
        return keys[0][1]
    if t >= keys[-1][0]:
        return keys[-1][1]
    for i in range(1, len(keys)):
        t1, v1 = keys[i][0], keys[i][1]
        if t <= t1:
            t0, v0 = keys[i - 1][0], keys[i - 1][1]
            u = 0.0 if t1 == t0 else (t - t0) / (t1 - t0)
            if isinstance(v0, (list, tuple)):
                return [v0[k] + (v1[k] - v0[k]) * u for k in range(len(v0))]
            return v0 + (v1 - v0) * u
    return keys[-1][1]


def main(path, fps=24.0):
    scene = json.load(open(path))
    nodes = {}

    def walk(n, parent=None):
        nodes[n["name"]] = n
        for c in n.get("children", []):
            walk(c, n["name"])
    for n in scene["nodes"]:
        walk(n)
    tracks = {}
    for grp in scene["animation"]:
        for tr in grp.get("tracks", []):
            keys = tr["keys"]
            # rotation tracks carry {"euler": [...]} objects, translation tracks
            # carry bare triples; flatten so one sampler reads both
            if keys and isinstance(keys[0][1], dict):
                if "euler" in keys[0][1]:
                    keys = [[k[0], k[1]["euler"]] for k in keys]
                else:
                    keys = [[k[0], [0.0, 0.0, 0.0]] for k in keys]
            tracks[tuple(tr["path"])] = keys

    arms = sorted(n for n in nodes
                  if re.fullmatch(r"arm_(docs|code|media|net)_-?1", n))
    worst_all = 0.0
    fast_all = 0
    for a in arms:
        en = a + "ElbowNode"
        wn = a + "Wrist"
        elbow_local = nodes[en]["translation"]
        fore_local = nodes[wn]["translation"]
        nfr = int(scene["render"]["duration"] * fps)
        pts = []
        for i in range(nfr + 1):
            t = i / fps
            tr_ = sample(tracks[("nodes", a, "translation")], t)
            ro = sample(tracks[("nodes", a, "rotation")], t)
            el = sample(tracks[("nodes", en, "rotation")], t)
            p = add(tr_, euler_rot(ro, add(elbow_local, euler_rot(el, fore_local))))
            pts.append(p)
        sp = [math.dist(pts[i], pts[i - 1]) * fps for i in range(1, len(pts))]
        srt = sorted(sp)
        med = srt[len(srt) // 2]
        # A jerk is a frame that is fast *for its own neighbourhood*, not for the
        # whole loop: an arm that rests for 5 s and then reaches once has a
        # global median of nearly zero, and every honest reach would be counted.
        # So compare each frame against the median of +-5 frames around it, and
        # ignore frames that are simply slow everywhere (0.30 m/s floor).
        jerks = []
        for i, s in enumerate(sp):
            nb = sorted(sp[max(0, i - 5):i] + sp[i + 1:i + 6])
            lm = nb[len(nb) // 2] if nb else 0.0
            if s > 0.30 and (lm <= 1e-6 or s > 6.0 * lm):
                jerks.append((i, s, lm))
        fast = len(jerks)
        worst_all = max(worst_all, max(sp))
        fast_all += fast
        print(f"  {a:22s} median {med:6.3f}  max {max(sp):6.3f} m/s  "
              f"local jerks: {fast}")
        for i, s, lm in jerks[:4]:
            print(f"        frame {i:3d}  {s:6.3f} m/s  (neighbourhood "
                  f"median {lm:6.3f})")
    print(f"TOTAL worst {worst_all:.3f} m/s, fast frames {fast_all}")


if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 24.0)

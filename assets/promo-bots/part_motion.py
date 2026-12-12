#!/usr/bin/env python3
"""Per-frame audit of EVERY animated node in an emitted scene, in WORLD space.

`hand_speed.py` watches the eight station palms and `move_profile.py` shapes
their moves. Neither sees a head that turns 70 degrees between two keys, a
wrist whose euler flips 80 degrees, or a sheet that teleports: those are not
arms. This script reads the tracks the renderer will actually play (LINEAR
between keys) and reports, per node, the largest single-frame step of its world
translation (mm) and of its world rotation (degrees, as the angle of the
relative rotation between two consecutive frames, so an euler wrap that does
not move the body is not counted).

World, not local. A node's local translation can be dead still while its parent
turns: the integrations worker's yaw stepped 4 degrees inside one frame and
carried its head and both shoulders 16 mm - a visible teleport that this script
reported as zero because it read the local track. The whole parent chain is
composed here instead.

It also reports, per node, the longest stretch in which the node travels less
than a pixel: a hand that holds one pose for seven seconds is a statue, and that
is not a rotation or a step, so no other probe sees it.

Usage:
    python3 part_motion.py shot720.json [fps] [--from T] [--to T] [--top N]

Any scene the generator emits, at any resolution: the probe reads world units and
the scene's own frame rate, so a 720 scene and a 1080 one read the same.

Exit code is always 0: this is a probe, not a gate. It prints its readings:
every rigid node that turns faster than its limit, every node whose
travel steps against its own neighbourhood (a teleport rather than a fast part),
and every palm or body that holds still for longer than STILL_MAX. Nothing in
the build runs it, and no reading of it can fail anything. Cables are reported
apart: their segments are rebuilt from a curve every frame, so a segment's
orientation can swing while the cable itself barely moves.
"""
import json
import math
import re
import sys


def euler_quat(e):
    x, y, z = e
    cx, sx = math.cos(x / 2.0), math.sin(x / 2.0)
    cy, sy = math.cos(y / 2.0), math.sin(y / 2.0)
    cz, sz = math.cos(z / 2.0), math.sin(z / 2.0)
    return [sx * cy * cz - cx * sy * sz,
            cx * sy * cz + sx * cy * sz,
            cx * cy * sz - sx * sy * cz,
            cx * cy * cz + sx * sy * sz]


def quat_angle(a, b):
    d = abs(sum(a[i] * b[i] for i in range(4)))
    d = max(-1.0, min(1.0, d))
    return math.degrees(2.0 * math.acos(d))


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


def spikes(series, floor):
    """Frames whose step is a discontinuity, not a fast part.

    The test is against the two *neighbours*, not against the neighbourhood
    median: a hand that leaves a dwell at 1 mm a frame and reaches 30 mm a
    frame in the middle of an eased move is fast, but both of its neighbours are
    fast too, so it is a hump and not a step. A teleport is a frame that is far
    above *both* of the frames beside it.
    """
    n = 0
    for i, (frame, v) in enumerate(series):
        if v <= floor:
            continue
        prev = series[i - 1][1] if i > 0 else 0.0
        nxt = series[i + 1][1] if i + 1 < len(series) else 0.0
        if v > 2.5 * max(prev, nxt):
            n += 1
    return n


def main():
    path = sys.argv[1]
    fps = float(sys.argv[2]) if len(sys.argv) > 2 and not sys.argv[2].startswith("-") else 30.0
    t_from, t_to, top = 0.0, None, 14
    for i, a in enumerate(sys.argv):
        if a == "--from":
            t_from = float(sys.argv[i + 1])
        elif a == "--to":
            t_to = float(sys.argv[i + 1])
        elif a == "--top":
            top = int(sys.argv[i + 1])
    scene = json.load(open(path))
    dur = scene["render"]["duration"]
    if t_to is None:
        t_to = dur
    tracks = {}
    for grp in scene["animation"]:
        for tr in grp.get("tracks", []):
            tracks[tuple(tr["path"])] = tr["keys"]
    rot, pos, sca = {}, {}, {}
    for path, keys in tracks.items():
        if len(path) != 3 or path[0] != "nodes":
            continue
        _, name, field = path
        if not keys:
            continue
        v0 = keys[0][1]
        if isinstance(v0, dict):
            if "euler" in v0:
                keys = [[k[0], k[1]["euler"]] for k in keys]
                v0 = keys[0][1]
            elif "quaternion" in v0:
                keys = [[k[0], k[1]["quaternion"]] for k in keys]
                v0 = keys[0][1]
        if field == "rotation":
            if isinstance(v0, (list, tuple)) and len(v0) == 4:
                rot[name] = ("quat", keys)
            elif isinstance(v0, (list, tuple)) and len(v0) == 3:
                rot[name] = ("euler", keys)
        elif field == "translation":
            pos[name] = keys
        elif field == "scale":
            sca[name] = keys
    # A cable is not a joint. The integrations station's cords are six short
    # cylinders rebuilt every frame from a Bezier through a moving plug, so a
    # segment's *orientation* swings tens of degrees a frame when the plug is
    # yanked - while the cable itself moves a couple of centimetres and the
    # segment is rotationally symmetric. That is the curve bending, not a part
    # turning, so it is reported apart. Everything else - a head, a wrist,
    # a prop, a body - is held to the rule below.
    FLEX = re.compile(r"^(netCord\d+_\d+|.*[Ww]ire\d+_\d+|.*[Cc]ord\d+_\d+)$")
    # A part that must never be a statue: a palm or a body. A held prop is
    # legitimately still, and so is a head that is watching one thing.
    LIVING = re.compile(r"^(arm_\w+-?\d+Wrist|bot_\w+|assistBody)$")
    STILL_MAX = 3.0          # seconds a living part may hold one pose
    PX_MM = 2.40 if "vertical" in path else 2.85

    # Compose the parent chain: a node's own track is what it does, its world
    # transform is what is rendered.
    parent, base = {}, {}
    def walk(n, p):
        parent[n["name"]] = p
        base[n["name"]] = (n.get("translation") or [0.0, 0.0, 0.0],
                           n.get("rotation") or {},
                           n.get("scale") or [1.0, 1.0, 1.0])
        for c in n.get("children", []):
            walk(c, n["name"])
    for n in scene["nodes"]:
        walk(n, None)

    n0, n1 = int(round(t_from * fps)), int(round(t_to * fps))
    names = sorted(set(rot) | set(pos))
    hist = {name: [] for name in names}
    for i in range(n0, n1 + 1):
        t = i / fps
        cache = {}

        def world(name):
            if name in cache:
                return cache[name]
            bt, br, bs = base.get(name, ([0, 0, 0], {}, [1, 1, 1]))
            tt = sample(pos[name], t) if name in pos else bt
            if name in rot:
                kind, keys = rot[name]
                v = sample(keys, t)
                q = list(v) if kind == "quat" else euler_quat(v)
            else:
                _e = br.get("euler", [0.0, 0.0, 0.0]) if isinstance(br, dict) \
                    else list(br or [0.0, 0.0, 0.0])
                q = list(_e) if len(_e) == 4 else euler_quat(_e)
            if parent.get(name) is None:
                res = (list(tt), q)
            else:
                pt, pq = world(parent[name])
                off = [tt[k] * bs[k] for k in range(3)]
                res = ([pt[k] + qrot(pq, off)[k] for k in range(3)], qmul(pq, q))
            cache[name] = res
            return res
        for name in names:
            p, q = world(name)
            vis = 1.0
            if name in sca:
                v = sample(sca[name], t)
                vis = max(v) if isinstance(v, (list, tuple)) else v
            hist[name].append((p, q, vis))
    rows = []
    for name in names:
        h = hist[name]
        worst_r = (0.0, 0)
        worst_rp = (0.0, 0)      # worst turn while the part is not travelling
        worst_p = (0.0, 0)
        rser, pser = [], []
        run = 0
        still = (0.0, 0)
        cum = [0.0]
        for i in range(1, len(h)):
            p, q, vis = h[i]
            pp, pq, pvis = h[i - 1]
            a = d = 0.0
            if vis > 0.05 and pvis > 0.05:
                a = quat_angle(q, pq)
                d = math.dist(p, pp) * 1000.0
            rser.append((i, a))
            pser.append((i, d))
            cum.append(cum[-1] + d)
            if a > worst_r[0]:
                worst_r = (a, i)
            # A part that is flying across the frame turns fast because it is
            # travelling: the eye reads the path, and hand_speed.py owns that.
            # A part that turns IN PLACE has no path to justify it, so the
            # rotation rule is applied to those frames only.
            if d <= 24.0 and a > worst_rp[0]:
                worst_rp = (a, i)
            if d > worst_p[0]:
                worst_p = (d, i)
            if d < 0.3 and a < 0.05:
                run += 1
                if run / fps > still[0]:
                    still = (run / fps, i)
            else:
                run = 0
        # the longest window whose total travel stays under one pixel: a hand
        # that creeps 0.05 mm a frame for 30 s is a statue at delivery size
        j, wbest, wstart = 0, 0.0, 0
        for i in range(len(cum)):
            while cum[i] - cum[j] > PX_MM:
                j += 1
            if (i - j) / fps > wbest:
                wbest, wstart = (i - j) / fps, j
        rows.append((max(worst_r[0] / 8.0, worst_p[0] / 12.0), name,
                     worst_r[0], worst_r[1], worst_p[0], worst_p[1],
                     spikes(pser, 24.0), spikes(rser, 12.0),
                     wbest, n0 + wstart, worst_rp[0], worst_rp[1]))
    rows.sort(reverse=True)
    print(f"{'node':28s} {'max rot':>9s} {'frame':>6s} {'max move':>9s} {'frame':>6s}"
          f"  {'still s':>8s} {'from':>6s}  {'move spikes':>11s} {'rot spikes':>10s}")
    for score, name, r, ri, p, pi, sp, sr, st, sti, rp, rpi in rows[:top]:
        flag = " !!" if (sr or sp) else ""
        print(f"{name:28s} {r:8.2f}d {ri:6d} {p:8.1f}mm {pi:6d}"
              f"  {st:8.2f} {sti / fps:6.2f}  {sp:11d} {sr:10d}{flag}")
    flex = [r for r in rows if FLEX.match(r[1])]
    rigid = [r for r in rows if not FLEX.match(r[1])]
    # An arm or an elbow is a *joint*, not an orientation you can see: the rig
    # rate-limits each joint's swing to MAX_SWING_STEP (14.9 deg a frame) and
    # two axes moving at once can compose to about 18. What a viewer sees is the
    # palm's path, and hand_speed.py holds that to a spike-free 6x rule. Heads,
    # wrists, props and bodies *are* orientations on screen, and stay at 12.
    JOINTS = re.compile(r"^arm_\w+(-?\d)(ElbowNode)?$")
    bad_r = [r for r in rigid
             if r[10] > (18.0 if JOINTS.match(r[1]) else 12.0)]
    # A fast part is not a teleport: a card thrown across the row moves 180 mm
    # in a frame by design. What must not happen is a *discontinuity* - a frame
    # whose step is an order of magnitude above its own neighbourhood. So the
    # move rule reports the spike, and prints the raw speed for the record.
    bad_p = [r for r in rigid if r[6]]
    still_rows = [r for r in rigid if LIVING.match(r[1]) and r[8] > STILL_MAX]
    spike_rows = [r for r in rigid if r[6] or r[7]]
    if flex:
        print(f"  ({len(flex)} cable segment(s) turn faster than 12 deg/frame: "
              f"worst {max(f[2] for f in flex):.0f}d at "
              f"{max(flex, key=lambda f: f[2])[3] / fps:.2f}s - a deforming "
              f"cable, not a joint)")
    fast_p = [r for r in rigid if r[4] > 24.0]
    print(f"\n{n1 - n0 + 1} frames {t_from:.2f}..{t_to:.2f}s: "
          f"{len(bad_r)} part(s) turn faster than their limit, "
          f"{len(fast_p)} travel faster than 24 mm/frame "
          f"({len(bad_p)} of those as a step against their own neighbourhood)")
    for score, name, r, ri, p, pi, sp, sr, st, sti, rp, rpi in sorted(
            rows, key=lambda x: -(x[6] + x[7]))[:10]:
        if sp or sr:
            print(f"   spike {name:24s} move {sp:2d} rot {sr:2d}"
                  f"  (worst move {p:6.1f}mm @{pi / fps:5.2f}s,"
                  f" rot {r:6.1f}d @{ri / fps:5.2f}s)")
    for score, name, r, ri, p, pi, sp, sr, st, sti, rp, rpi in still_rows:
        print(f"   still {name:24s} {st:5.2f}s under one pixel, from "
              f"{sti / fps:5.2f}s")
    for score, name, r, ri, p, pi, sp, sr, st, sti, rp, rpi in bad_r[:6]:
        print(f"   turn  {name:24s} {rp:6.2f}d in place @{rpi / fps:5.2f}s")
    return 0



if __name__ == "__main__":
    sys.exit(main())

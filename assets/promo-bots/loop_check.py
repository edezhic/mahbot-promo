#!/usr/bin/env python3
"""Loop check: does every animated channel come back to where it started?

The clip is a background that has to loop without a step, so the scene is built
so that each channel's value at t = duration equals its value at t = 0. This
reports the worst channel, which is the number worth quoting.
"""
import json
import sys


def flat(v):
    if isinstance(v, (int, float)):
        return [float(v)]
    if isinstance(v, list):
        out = []
        for x in v:
            out += flat(x)
        return out
    if isinstance(v, dict):
        out = []
        for k in sorted(v):
            out += flat(v[k])
        return out
    return []


def main(path):
    s = json.load(open(path))
    groups = s["animation"]
    chans = [t for g in groups for t in g["tracks"]]
    keys = sum(len(t["keys"]) for t in chans)
    worst, worst_at, bad = 0.0, None, 0
    for t in chans:
        k = t["keys"]
        if len(k) < 2:
            continue
        a, b = flat(k[0][1]), flat(k[-1][1])
        if len(a) != len(b):
            continue
        d = max(abs(x - y) for x, y in zip(a, b))
        if d > 1e-6:
            bad += 1
        if d > worst:
            worst, worst_at = d, ".".join(map(str, t["path"]))
    dur = s["render"]["duration"]
    print(f"{path}")
    print(f"  tracks: {len(groups)} groups, {len(chans)} channels, {keys} keys, "
          f"duration {dur} s at {s['render']['fps']} fps")
    print(f"  loop: worst channel {worst_at} steps by {worst:.2e}")
    print(f"  channels not closing on their start: {bad}")
    return 0 if worst < 1e-5 else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))

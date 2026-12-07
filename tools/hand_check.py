#!/usr/bin/env python3
"""Fails when any frame of any scene shows a hand with other than two fingers.

Every hand in the film is a palm and two fingers, and that is a property of the
emitted scene, not of a picture: in the renders a finger is hidden by a prop, by
an overlay or by distance, and a hand at the back of the portrait cut is ten
pixels wide. So this reads the scene JSONs the plate renderer will read - every
key of every jaw track, in all four scenes - and checks the rig itself:

  - each of the ten arms still has both jaw nodes, and each jaw still carries
    its finger mesh, of the one size the rig builds (a finger is never resized
    by geometry, only by a scale on the node above it);
  - no jaw node has a scale, and no scale track is keyed on one: the round that
    turned the pointing hand into a single digit did it by scaling one jaw to a
    thousandth and retracting the other into the palm, which no picture of a
    distant hand can prove or disprove;
  - both jaws stand at the same distance from the palm's centre line at every
    key, on the palm's two edges and never on the centre line, so the pair is
    never collapsed into one digit and never splayed past the palm.

    tools/hand_check.py [--quiet]

It exits non-zero and names the scene, the node and the time of the first key
that breaks any of them. The four scene paths come from the same list the build
regenerates, so a scene that is absent is a failure too: a check that passes by
finding nothing is worse than no check.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCENES = ["assets/promo-bots/shot1080.json",
          "assets/promo-bots/shot1080-night.json",
          "assets/promo-bots/shot1080-vertical.json",
          "assets/promo-bots/shot1080-vertical-night.json"]
# What the rig builds, from build_scene.py's FINGER_* constants. A finger mesh
# whose size is not this has been resized somewhere other than the pose, and the
# scale checks below would not see it.
FINGER_SIZE = [0.0192, 0.038, 0.014]
FINGER_X = 0.017
# A hand that grips closes the pair by 3 mm - both fingers, the same 3 mm. That
# is the whole legal range of the pair's distance from the palm's centre line.
GRIP_CLOSE = 0.003
TOL = 1e-4


def walk(nodes, out):
    for n in nodes:
        out.append(n)
        walk(n.get("children") or [], out)


def check_scene(path):
    """Every hand in one scene, or the first thing that is wrong with it."""
    scene = json.load(open(path))
    flat = []
    walk(scene.get("nodes") or [], flat)
    by_name = {n.get("name"): n for n in flat}
    jaws = sorted(n for n in by_name if n.endswith(("Jaw0", "Jaw1")))
    if len(jaws) != 20:
        return f"{len(jaws)} jaws, expected 20 (ten arms, two fingers each)"
    frames = 0
    for name in jaws:
        node = by_name[name]
        sc = node.get("scale")
        if sc is not None and any(abs(c - 1.0) > TOL for c in sc):
            return f"{name} carries a scale {sc}"
        finger = by_name.get(name + "F")
        if finger is None:
            return f"{name} has no finger mesh"
        size = (finger.get("geometry") or {}).get("size")
        if not size or any(abs(size[i] - FINGER_SIZE[i]) > TOL for i in range(3)):
            return f"{name}F is {size}, not the rig's finger {FINGER_SIZE}"
    # The tracks are what the renderer plays, so they are what has to hold.
    tracks = {}
    for clip in scene.get("animation") or []:
        for tr in clip.get("tracks") or []:
            p = tr.get("path") or []
            if len(p) != 3 or p[0] != "nodes" or p[1] not in jaws:
                continue
            if p[2] == "scale":
                return f"{p[1]} has a scale track"
            if p[2] != "translation":
                continue
            keys = tr.get("keys") or []
            frames = max(frames, len(keys))
            tracks[p[1]] = [(t, v[0]) for t, v in keys]
            for t, x in tracks[p[1]]:
                if not (FINGER_X - GRIP_CLOSE - TOL <= abs(x) <= FINGER_X + TOL):
                    return (f"{p[1]} stands {abs(x) * 1000:.1f} mm off the palm's "
                            f"centre line at {t:.2f} s: the pair is built at "
                            f"{FINGER_X * 1000:.0f} and closes by "
                            f"{GRIP_CLOSE * 1000:.0f} mm when the hand grips")
    for name in jaws:
        if name not in tracks:
            return f"{name} has no translation track"
    # The two jaws of an arm are one pair: keyed on the same frames, and always
    # the same distance from the palm's centre line on either side of it. A pair
    # that disagreed would be one finger sliding out of the other.
    for name in jaws:
        if not name.endswith("Jaw0"):
            continue
        other = name[:-1] + "1"
        a, b = tracks[name], tracks[other]
        if len(a) != len(b):
            return f"{name} has {len(a)} keys, {other} has {len(b)}"
        for (ta, xa), (tb, xb) in zip(a, b):
            if abs(ta - tb) > 1e-3 or abs(xa + xb) > 2e-3:
                return (f"{name} and {other} are not one pair at {ta:.2f} s: "
                        f"{xa * 1000:+.1f} and {xb * 1000:+.1f} mm")
    return None


def main():
    quiet = "--quiet" in sys.argv[1:]
    bad = []
    for rel in SCENES:
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            bad.append((rel, "absent; run ./build.sh to generate the scenes"))
            continue
        why = check_scene(path)
        if why:
            bad.append((rel, why))
    for rel, why in bad:
        print(f"hand: {rel}: {why}")
    if bad:
        print(f"hand: {len(bad)} scene(s) with a hand that is not two fingers")
        return 1
    if not quiet:
        print("hand: two fingers on every hand, unscaled, at every key of the "
              "four scenes")
    return 0


if __name__ == "__main__":
    sys.exit(main())

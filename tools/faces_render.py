#!/usr/bin/env python3
"""Renders the hero's face the way its plate will be delivered.

This is the round's renderer, not a gate: nothing in ./build.sh runs it, and it
touches no canonical file. It writes only into the folder it is given.

For each of the four plates it builds the scene from the generator - the
landscape and the portrait cut, day and night - and renders six stills at the
moments that make the face comparable across states:

    shipped-landscape-day-neutral   5.0 s   samples 12, seed 4 (the landscape
    shipped-landscape-day-smile     4.0 s    day plate's own delivery settings)
    shipped-portrait-day-neutral    5.0 s   samples 8, seed 0 (every other plate)
    shipped-portrait-day-smile      4.0 s
    shipped-landscape-night         2.0 s of the night window, i.e. 23.7 s of
    shipped-portrait-night          2.0 s the plate, where no smile, brow or
                                            blink event falls: the neutral face

and a 1:1 crop of the face from each, `<name>-face.png`, cut at delivery pixel
size so nothing is enlarged. Beside every still it writes `<name>.png.scene.json`:
the digest of the scene that rendered it, taken at render time. That file is what
the probe checks a scene against - only the bytes of the scene identify it, so a
still measured against another scene fails loudly instead of printing figures.

`--out` IS REQUIRED and has no default, because there is no safe one: the folder
a round delivers is exactly the folder the next round compares against, so a
default would either overwrite this round's stills or write into a folder that
does not exist. A run that forgets the flag stops before rendering anything.

    python3 tools/faces_render.py --out generated/faces-v99
    python3 tools/faces_render.py --out /tmp/try --only portrait-day

It also writes `measurements.txt` into the output folder: the face probe's
reading of every still it rendered, and `ring-measurements.txt`: the ring
probe's reading of the same stills against the same scenes. Both tables are
written by the run that renders them, so neither can drift from the stills or
from each other.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCENES = os.path.join(ROOT, "assets", "promo-bots")
sys.path.insert(0, os.path.join(ROOT, "tools"))

# The night plate's own window, from timings.json's plate.night.render_window.
NIGHT_WINDOW = ("21.7", "26.6")
NIGHT_AT = 2.0

# cut -> state -> (resolution, [(moment, at, samples, seed)])
PLATES = {
    ("landscape", "day"): ("1920x1080", [("neutral", 5.0, 12, 4),
                                         ("smile", 4.0, 12, 4)]),
    ("portrait", "day"): ("1080x1920", [("neutral", 5.0, 8, 0),
                                        ("smile", 4.0, 8, 0)]),
    ("landscape", "night"): ("1920x1080", [("", NIGHT_AT, 8, 0)]),
    ("portrait", "night"): ("1080x1920", [("", NIGHT_AT, 8, 0)]),
}
CROP = {"landscape": (300, 260), "portrait": (400, 360)}


def build(cut, state, out):
    cmd = [sys.executable, os.path.join(SCENES, "build_scene.py"),
           "--layout", cut, "--res", PLATES[(cut, state)][0], "--state", state]
    if state == "night":
        cmd += ["--window", NIGHT_WINDOW[0], NIGHT_WINDOW[1]]
    cmd += ["--out", out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"build {cut} {state} failed:\n"
                         f"{r.stdout[-2000:]}{r.stderr[-2000:]}")


def scene_digest(scene, cut, state):
    """What the still records about the scene that rendered it.

    Written beside the still at render time, and the only thing that ties the two
    together: the digest of the scene file's own bytes. Node names cannot do it -
    the goggle's eye parts and the slit's are both <eye>Seat and <eye>Body, 821
    nodes each - so the bytes are what is recorded. Any other scene, however
    similar, fails it.
    """
    h = hashlib.md5()
    with open(scene, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return {"md5": h.hexdigest(), "bytes": os.path.getsize(scene),
            "cut": cut, "state": state}


def render(scene, out, at, samples, seed):
    cmd = ["vork", "render", scene, "--out", out, "--at", str(int(at)),
           "--profile", "std/final", "--set", f"samples={samples}",
           "--set", f"seed={seed}"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"render {out} failed:\n{r.stdout[-2000:]}{r.stderr[-2000:]}")


def head_box(scene, t):
    q = [{"node": "assistHeadShell", "read": "screen", "at": [t]}]
    r = subprocess.run(["vork", "ask", scene, "-"], input=json.dumps(q),
                       capture_output=True, text=True)
    if r.returncode:
        return None
    ans = json.loads(r.stdout)
    return ans[0][0]["box"] if ans and ans[0] and ans[0][0] else None


def face_crop(src, dst, cut, box):
    """The 1:1 crop the owner judges: the head, at delivery pixel size."""
    from face_probe import read_png
    w, h, rows = read_png(src)
    cw, ch = CROP[cut]
    if box:
        cx, cy = (box[0] + box[2]) / 2.0, (box[1] + box[3]) / 2.0
    else:
        cx, cy = w / 2.0, h / 2.0
    x0 = max(0, min(w - cw, int(round(cx - cw / 2.0))))
    y0 = max(0, min(h - ch, int(round(cy - ch / 2.0))))
    import struct
    import zlib
    raw = bytearray()
    for y in range(y0, y0 + ch):
        raw.append(0)
        for x in range(x0, x0 + cw):
            raw.extend(bytes(rows[y][x]))

    def chunk(t, b):
        return (struct.pack(">I", len(b)) + t + b
                + struct.pack(">I", zlib.crc32(t + b) & 0xffffffff))
    hdr = struct.pack(">IIBBBBB", cw, ch, 8, 2, 0, 0, 0)
    with open(dst, "wb") as fh:
        fh.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", hdr)
                 + chunk(b"IDAT", zlib.compress(bytes(raw))) + chunk(b"IEND", b""))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True,
                    help="a NEW folder for this round; never one already delivered")
    ap.add_argument("--only", default=None, metavar="CUT-STATE",
                    help="one plate only, e.g. portrait-day")
    ap.add_argument("--measure-only", action="store_true",
                    help="re-run both probes over stills already in --out and "
                         "rewrite measurements.txt and ring-measurements.txt, "
                         "rendering nothing")
    a = ap.parse_args()
    faces = [("shipped", None)]
    plates = list(PLATES)
    if a.only:
        want = tuple(a.only.split("-"))
        if want not in PLATES:
            raise SystemExit(f"--only takes one of "
                             f"{', '.join(f'{c}-{s}' for c, s in PLATES)}")
        plates = [want]
    # What this run is supposed to produce, worked out before anything is
    # measured. --measure-only used to walk the loop over a folder that held no
    # stills, measure nothing, write two empty tables and exit 0 - a table that
    # is the round's record, produced without a measurement in it. So the
    # expected stills are named first and a missing one stops the run.
    expected = []
    for cut, state in plates:
        for name, _ in faces:
            for moment, at, samples, seed in PLATES[(cut, state)][1]:
                expected.append("-".join(x for x in (name, cut, state, moment)
                                         if x))
    if a.measure_only:
        missing = [s for s in expected
                   if not (os.path.exists(os.path.join(a.out, s + ".png"))
                           and os.path.exists(os.path.join(
                               a.out, s + ".png.scene.json")))]
        if missing:
            raise SystemExit(
                f"--measure-only measures stills that are already in {a.out}, "
                f"and {len(missing)} of {len(expected)} are not there with the "
                f"scene digest they were rendered with:\n  "
                + "\n  ".join(missing)
                + "\nRender them first, without --measure-only.")
    os.makedirs(a.out, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="faces-")
    lines = []
    ring_lines = []
    try:
        for cut, state in plates:
            for name, _ in faces:
                scene = os.path.join(tmp, f"{name}-{cut}-{state}.json")
                build(cut, state, scene)
                digest = scene_digest(scene, cut, state)
                for moment, at, samples, seed in PLATES[(cut, state)][1]:
                    stem = "-".join(x for x in (name, cut, state, moment) if x)
                    png = os.path.join(a.out, stem + ".png")
                    if not a.measure_only:
                        render(scene, png, at, samples, seed)
                        box = head_box(scene, at)
                        face_crop(png, os.path.join(a.out, stem + "-face.png"),
                                  cut, box)
                        # Written at render time, never rebuilt: this is what
                        # the probe checks the scene against. --measure-only
                        # writes nothing, because a digest rebuilt later would
                        # be an inference, not a record.
                        with open(png + ".scene.json", "w") as fh:
                            json.dump(digest, fh, indent=1)
                    r = subprocess.run(
                        [sys.executable, os.path.join(ROOT, "tools", "face_probe.py"),
                         png, "--scene", scene, "--time", str(at),
                         "--label", stem],
                        capture_output=True, text=True)
                    lines.append(f"== {stem}\n{r.stdout.strip()}")
                    # The ring table comes out of the same loop as the face
                    # table, over the same stills and the same scenes, so the
                    # two can never describe different renders. It used to be
                    # 24 hand-run probe invocations, which is how a figure taken
                    # against the wrong scene could enter the record.
                    q = subprocess.run(
                        [sys.executable, os.path.join(ROOT, "tools", "ring_probe.py"),
                         png, "--scene", scene, "--time", str(at)],
                        capture_output=True, text=True)
                    ring_lines.append(f"== {stem}\n{q.stdout.strip()}")
                    print(f"{stem}: {r.stdout.splitlines()[1] if len(r.stdout.splitlines()) > 1 else ''}")
    finally:
        for f in os.listdir(tmp):
            os.unlink(os.path.join(tmp, f))
        os.rmdir(tmp)
    # Both tables say what they cover, because a table is only evidence if a
    # reader can tell a partial run from a complete one: `--only portrait-day`
    # writes two entries, and a table that just stopped after them would look
    # like the record of a round.
    head = (f"# {len(lines)} still(s): "
            f"{', '.join(n for n, _ in faces)} x "
            f"{', '.join(f'{c}-{s}' for c, s in plates)}"
            f"{' (measured only)' if a.measure_only else ''}\n")
    with open(os.path.join(a.out, "measurements.txt"), "w") as fh:
        fh.write(head + "\n".join(lines) + "\n")
    with open(os.path.join(a.out, "ring-measurements.txt"), "w") as fh:
        fh.write(head + "\n".join(ring_lines) + "\n")
    print(f"{'measured' if a.measure_only else 'wrote'} {len(lines)} stills, "
          f"measurements.txt and ring-measurements.txt to {a.out}")
    # A refusal is not a measurement: the probe prints why instead of a figure
    # when the still and the scene are not the same frame. That is the right
    # behaviour for the probe, but a run whose table holds refusals must not end
    # as if it had succeeded.
    refused = [ln.splitlines()[0][3:] for ln in lines + ring_lines
               if "no measurement" in ln]
    if refused:
        print(f"{len(refused)} probe run(s) measured nothing:")
        for r in sorted(set(refused)):
            print(f"  {r}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

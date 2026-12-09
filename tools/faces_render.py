#!/usr/bin/env python3
"""Renders the hero's face the way its plate will be delivered.

This is the round's renderer, not a gate: nothing in ./build.sh runs it, and it
touches no canonical file. It writes only into the folder it is given.

For each face it builds four scenes from the generator - the landscape and the
portrait cut, day and night - and renders six stills at the moments that make
faces comparable:

    <face>-landscape-day-neutral   5.0 s   samples 12, seed 4 (the landscape
    <face>-landscape-day-smile     4.0 s    day plate's own delivery settings)
    <face>-portrait-day-neutral    5.0 s   samples 8, seed 0 (every other plate)
    <face>-portrait-day-smile      4.0 s
    <face>-landscape-night         2.0 s of the night window, i.e. 23.7 s of
    <face>-portrait-night          2.0 s the plate, where no smile, brow or
                                          blink event falls: the neutral face

and a 1:1 crop of the face from each, `<name>-face.png`, cut at delivery pixel
size so nothing is enlarged. Beside every still it writes `<name>.png.scene.json`:
the digest of the scene that rendered it, taken at render time. That file is what
the probe checks a scene against, and nothing else can tell one face from
another - the shipped face and the reference carry the same node names, so only
the bytes of the scene identify it.

Faces: the shipped one (no `--face`, i.e. the scene a build renders) and the
reference (the old pupil face, `--face reference`), so the sheet carries what
the owner's change was measured against. `--face NAME` restricts the run.

    python3 tools/faces_render.py --out generated/faces-v93
    python3 tools/faces_render.py --out /tmp/try --face reference --only portrait-day

It also writes `measurements.txt` into the output folder: the face probe's
reading of every still it rendered.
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


def candidate_names():
    """The face names the generator still accepts by name, read from it."""
    out = subprocess.run([sys.executable, "-c",
                          "import sys; sys.path.insert(0, %r);"
                          "import build_scene as b;"
                          "print(' '.join(sorted(b.FACE_CHOICES)))"
                          % SCENES], capture_output=True, text=True)
    if out.returncode:
        raise SystemExit(out.stderr.strip() or "cannot read FACE_CHOICES")
    return out.stdout.split()


def build(face, cut, state, out):
    cmd = [sys.executable, os.path.join(SCENES, "build_scene.py"),
           "--layout", cut, "--res", PLATES[(cut, state)][0], "--state", state]
    if face:
        cmd += ["--face", face]
    if state == "night":
        cmd += ["--window", NIGHT_WINDOW[0], NIGHT_WINDOW[1]]
    cmd += ["--out", out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"build {face or 'shipped'} {cut} {state} failed:\n"
                         f"{r.stdout[-2000:]}{r.stderr[-2000:]}")


def scene_digest(scene, face, cut, state):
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
            "face": face or "shipped", "cut": cut, "state": state}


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
    ap.add_argument("--out", default=os.path.join(ROOT, "generated", "faces-v93"))
    ap.add_argument("--face", action="append", default=None,
                    help="render only these (shipped, or reference)")
    ap.add_argument("--only", default=None, metavar="CUT-STATE",
                    help="one plate only, e.g. portrait-day")
    ap.add_argument("--measure-only", action="store_true",
                    help="re-run the probe over stills already in --out and "
                         "rewrite measurements.txt, rendering nothing")
    a = ap.parse_args()
    faces = [("shipped", None)] + [(n, n) for n in candidate_names()]
    if a.face:
        faces = [(n, f) for n, f in faces if n in a.face]
        if not faces:
            raise SystemExit(f"no such face: {', '.join(a.face)}")
    plates = list(PLATES)
    if a.only:
        want = tuple(a.only.split("-"))
        if want not in PLATES:
            raise SystemExit(f"--only takes one of "
                             f"{', '.join(f'{c}-{s}' for c, s in PLATES)}")
        plates = [want]
    os.makedirs(a.out, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="faces-")
    lines = []
    try:
        for cut, state in plates:
            for name, face in faces:
                scene = os.path.join(tmp, f"{name}-{cut}-{state}.json")
                build(face, cut, state, scene)
                digest = scene_digest(scene, face, cut, state)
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
                    print(f"{stem}: {r.stdout.splitlines()[1] if len(r.stdout.splitlines()) > 1 else ''}")
    finally:
        for f in os.listdir(tmp):
            os.unlink(os.path.join(tmp, f))
        os.rmdir(tmp)
    with open(os.path.join(a.out, "measurements.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"wrote {len(lines)} stills and measurements.txt to {a.out}")


if __name__ == "__main__":
    main()

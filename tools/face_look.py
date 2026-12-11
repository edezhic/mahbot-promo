#!/usr/bin/env python3
"""The fast look mode: the hero's face as the film shows it, in seconds.

Builds the scene for each candidate face, renders a 1:1 CROP of the head through
the scene's own camera - the sensor is scaled with the resolution and `shift`
moves the frustum, so the crop is the same projection at the same pixel scale,
cut out - and lays it beside the same crop as the delivered film shows it.
Renders come back over `vork session`, so the shader install and the open scene
are paid once for a whole run.

    python3 tools/face_look.py --out generated/face-candidates-NEW  # a new folder
    python3 tools/face_look.py --out /tmp/try --face lens-core,core-rim \
        --only landscape-day

One row per candidate on look-<cut>-<state>.png, five columns cut from the same
boxes: the plate's 1:1 crop, the same crop as the film shows it, those two again
at 4x, and the plate's eyes at 4x a third of the way into a blink. Every row
carries the SAME glow (--glow, 1.0 by default), so no row differs from another
by brightness: the rows differ by design. The candidates are named and ordered in
the generator's FACE_CANDIDATES, and the sheet prints them in that order. A row
is numbered by its place in that menu, never by its place in this run, so
--face lens-core,core-rim gives rows 3 and 4, and a number read off a subset
sheet still names the face the full menu names.

The face the delivered film shows is the ANCHOR, not a row. It is built by the
canonical command - no --face and no --lens-glow - and checked against the scene
in assets/promo-bots/, and the film panel is the delivered film's own frame at
that moment plus each row's difference from the anchor, carried through the
film's own tone curve. The model's residual is printed by luma bin, and every
film number under it is marked with its own !, because such a number proves
nothing and one row's edge and centre can differ by an order of magnitude.

The SHEET is for the eyes: two lines of title, and one row per face with a
title and one short line - what carries that eye's edge, and whether it survives
this plate's film, with FAILED on every row that fails. No figures, no margins,
no model error, no explanation of how to read it: the owner points at a face,
not at a table, and none of that has any business in a bitmap font.

EVERY NUMBER lives in measurements.txt, one block per plate: the eye's EDGE
against the face, the LENS against the face, the CENTRE against its own body and
the shipped face's own value beside it (the centre measure carries the lens's own
curvature, so the shipped face is the zero it is read against), the brows and the
mouth against the face, the radial profile, the blink, the eye's parts, the film
model's residual by luma bin and the film's own tone curve - all signed, in both
domains, with a ! on every film number that does not clear the model's error by a
quarter. summary.txt is the same run as one line per row. The measures this
replaces counted darkness only, so a lit edge came back as no edge at all.

The verdict answers two questions separately, because they fail separately: what
the row is MADE OF - an ink seat, a pale one, a lit rim, the bare lens, a core in
the lens's own colours, lit or ink brows - read from the scene that was rendered
and not guessed from the light; and what THIS PLATE does with it - reads, carries
on its centre, is shown only on the plate, or fails. A bead is a boundary: the
verdict says it does not read as a line, never that the eye has no edge. A film
number counts only if it clears the model's error by a quarter, and the same line
drives the ! mark. A row with no core can never be carried by its centre: what
the glow alone measures there is printed per plate (+16 by day, +20 at night), so
the two cannot be confused.

What it cannot judge: anything outside the head is not in the picture at all, and
the film panel is a model of the film rather than the film - the real check
against the film's own wash and bloom happens at the next plate render.
"""
import argparse
import hashlib
import json
import math
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCENES = os.path.join(ROOT, "assets", "promo-bots")
sys.path.insert(0, SCENES)
import build_scene  # noqa: E402 - the candidate registry, so the names and
# their order live in one place and cannot drift from the generator's.
FACES = list(build_scene.FACE_CANDIDATES)

# The four plates, each at its own delivery settings: the landscape day plate is
# the only one at samples 12 / seed 4, the other three at 8 / 0. This mode
# renders all four at SAMPLES, which measured the same as 12 on this scene.
# `at_abs` is the moment on the 40 s plate, in seconds, and not a time inside a
# window: the night window is widened below, and a window-relative time would
# then mean two different moments.
PLATES = {
    ("landscape", "day"): {"res": (1920, 1080), "at_abs": 5.0, "seed": 4,
                           "samples": 12},
    ("portrait", "day"): {"res": (1080, 1920), "at_abs": 5.0, "seed": 0,
                          "samples": 8},
    ("landscape", "night"): {"res": (1920, 1080), "at_abs": 23.7, "seed": 0,
                             "samples": 8},
    ("portrait", "night"): {"res": (1080, 1920), "at_abs": 23.7, "seed": 0,
                            "samples": 8},
}
# The crop rendered, in delivery pixels, 1:1: the face crop the round has always
# judged (300x260 / 400x360) with room round it for the glow's halo.
CROP = {"landscape": (480, 420), "portrait": (560, 500)}
# The face panel cut out of the crop, at delivery pixel size, 1:1.
FACE = {"landscape": (300, 260), "portrait": (400, 360)}
# The eyes at 4x, nearest-neighbour, the same crop at every level.
ZOOM = {"landscape": (140, 100), "portrait": (200, 140)}
ZOOM_SCALE = 4
SAMPLES = 8
# The profile the delivered plates were rendered with: std/final v4, path
# traced, denoised. Pinned, never defaulted - and the crop uses the plate's own
# sample count and seed, so a candidate's edge is compared with the plate's edge
# at the same sampling. A candidate whose edge is carried by shading (2, 4) is
# the one this matters for.
PROFILE = "std/final"
# The film places the portrait plate 8 px lower than the still (css.plate.rule in
# src/cuts/portrait.json); the landscape plate sits at 1:1.
PLATE_DY = {"landscape": 0, "portrait": 8}

BG = (11, 15, 20)
INK = (201, 211, 217)
DIM = (120, 132, 140)
ACCENT = (70, 227, 192)

EYES_HERO = ("assistHeadEye-1", "assistHeadEye1")
STATIONS = tuple("head_%sEye%s" % (k, s)
                 for k in ("docs", "code", "media", "net") for s in ("-1", "1"))
# The hero's other features, which only the sixth candidate changes: the two
# brows and the three pieces of the mouth. Measured so that a face whose ink has
# been taken away is not left with the same numbers as the one it was built
# from.
BROWS = ("assistHeadBrowL", "assistHeadBrowR")
MOUTH = ("assistHeadMouthC", "assistHeadMouthL", "assistHeadMouthR")

# 5x7 glyphs, one string per row. Only what the labels need: no imaging library
# on this machine has text, and a sheet has to be reproducible from the
# workspace alone.
FONT = {
    "A": ".###.|#...#|#...#|#####|#...#|#...#|#...#",
    "B": "####.|#...#|#...#|####.|#...#|#...#|####.",
    "C": ".####|#....|#....|#....|#....|#....|.####",
    "D": "####.|#...#|#...#|#...#|#...#|#...#|####.",
    "E": "#####|#....|#....|####.|#....|#....|#####",
    "F": "#####|#....|#....|####.|#....|#....|#....",
    "G": ".###.|#...#|#....|#.###|#...#|#...#|.###.",
    "H": "#...#|#...#|#...#|#####|#...#|#...#|#...#",
    "I": "#####|..#..|..#..|..#..|..#..|..#..|#####",
    "J": "..###|...#.|...#.|...#.|...#.|#..#.|.##..",
    "K": "#...#|#..#.|#.#..|##...|#.#..|#..#.|#...#",
    "L": "#....|#....|#....|#....|#....|#....|#####",
    "M": "#...#|##.##|#.#.#|#...#|#...#|#...#|#...#",
    "N": "#...#|##..#|#.#.#|#..##|#...#|#...#|#...#",
    "O": ".###.|#...#|#...#|#...#|#...#|#...#|.###.",
    "P": "####.|#...#|#...#|####.|#....|#....|#....",
    "Q": ".###.|#...#|#...#|#...#|#.#.#|#..#.|.##.#",
    "R": "####.|#...#|#...#|####.|#.#..|#..#.|#...#",
    "S": ".####|#....|#....|.###.|....#|....#|####.",
    "T": "#####|..#..|..#..|..#..|..#..|..#..|..#..",
    "U": "#...#|#...#|#...#|#...#|#...#|#...#|.###.",
    "V": "#...#|#...#|#...#|#...#|#...#|.#.#.|..#..",
    "W": "#...#|#...#|#...#|#.#.#|#.#.#|#.#.#|.#.#.",
    "X": "#...#|#...#|.#.#.|..#..|.#.#.|#...#|#...#",
    "Y": "#...#|#...#|.#.#.|..#..|..#..|..#..|..#..",
    "Z": "#####|....#|...#.|..#..|.#...|#....|#####",
    "0": ".###.|#...#|#..##|#.#.#|##..#|#...#|.###.",
    "1": "..#..|.##..|..#..|..#..|..#..|..#..|.###.",
    "2": ".###.|#...#|....#|...#.|..#..|.#...|#####",
    "3": "####.|....#|....#|.###.|....#|....#|####.",
    "4": "...#.|..##.|.#.#.|#..#.|#####|...#.|...#.",
    "5": "#####|#....|####.|....#|....#|#...#|.###.",
    "6": "..##.|.#...|#....|####.|#...#|#...#|.###.",
    "7": "#####|....#|...#.|..#..|.#...|.#...|.#...",
    "8": ".###.|#...#|#...#|.###.|#...#|#...#|.###.",
    "9": ".###.|#...#|#...#|.####|....#|...#.|.##..",
    " ": ".....|.....|.....|.....|.....|.....|.....",
    "-": ".....|.....|.....|#####|.....|.....|.....",
    ".": ".....|.....|.....|.....|.....|.....|..#..",
    ":": ".....|..#..|.....|.....|.....|..#..|.....",
    "/": "....#|....#|...#.|..#..|.#...|#....|#....",
    "(": "...#.|..#..|.#...|.#...|.#...|..#..|...#.",
    ")": ".#...|..#..|...#.|...#.|...#.|..#..|.#...",
    "+": ".....|..#..|..#..|#####|..#..|..#..|.....",
    "%": "#...#|#..#.|...#.|..#..|.#...|.#..#|#...#",
    "=": ".....|.....|#####|.....|#####|.....|.....",
    ",": ".....|.....|.....|.....|.....|..#..|.#...",
    "!": "..#..|..#..|..#..|..#..|..#..|.....|..#..",
    "'": "..#..|..#..|.....|.....|.....|.....|.....",
}


# ---------------------------------------------------------------------------
# PNG in and out: one decoder, and a writer for the sheet.
def read_png_bytes(path):
    """(width, height, rows of RGB bytes) for an 8-bit non-interlaced PNG."""
    data = open(path, "rb").read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"{path}: not a PNG")
    i, idat, w, h, ctype = 8, [], 0, 0, 0
    while i < len(data):
        ln = struct.unpack(">I", data[i:i + 4])[0]
        typ = data[i + 4:i + 8]
        body = data[i + 8:i + 8 + ln]
        if typ == b"IHDR":
            w, h, depth, ctype, _, _, interlace = struct.unpack(">IIBBBBB", body)
            if depth != 8 or interlace or ctype not in (2, 6):
                raise SystemExit(f"{path}: only 8-bit RGB/RGBA, non-interlaced")
        elif typ == b"IDAT":
            idat.append(body)
        elif typ == b"IEND":
            break
        i += 12 + ln
    raw = zlib.decompress(b"".join(idat))
    bpp = 3 if ctype == 2 else 4
    stride = w * bpp
    rows, prev, pos = [], bytearray(stride), 0
    for _ in range(h):
        f = raw[pos]
        pos += 1
        line = bytearray(raw[pos:pos + stride])
        pos += stride
        if f == 1:
            for k in range(bpp, stride):
                line[k] = (line[k] + line[k - bpp]) & 0xFF
        elif f == 2:
            for k in range(stride):
                line[k] = (line[k] + prev[k]) & 0xFF
        elif f == 3:
            for k in range(stride):
                a = line[k - bpp] if k >= bpp else 0
                line[k] = (line[k] + ((a + prev[k]) >> 1)) & 0xFF
        elif f == 4:
            for k in range(stride):
                a = line[k - bpp] if k >= bpp else 0
                b = prev[k]
                c = prev[k - bpp] if k >= bpp else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                line[k] = (line[k] + pr) & 0xFF
        prev = bytearray(line) if bpp == 4 else line
        if bpp == 4:
            del line[3::4]
        rows.append(bytes(line))
    return w, h, rows


def read_png(path):
    """(width, height, rows of (r, g, b)) - the pixel view the measurements use."""
    w, h, rows = read_png_bytes(path)
    return w, h, [[(r[k], r[k + 1], r[k + 2]) for k in range(0, len(r), 3)]
                  for r in rows]


def write_png(path, w, h, rows):
    raw = bytearray()
    for row in rows:
        raw.append(0)
        raw.extend(row)

    def chunk(t, b):
        return (struct.pack(">I", len(b)) + t + b
                + struct.pack(">I", zlib.crc32(t + b) & 0xffffffff))
    hdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    with open(path, "wb") as fh:
        fh.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", hdr)
                 + chunk(b"IDAT", zlib.compress(bytes(raw))) + chunk(b"IEND", b""))


def luma(px):
    return 0.2126 * px[0] + 0.7152 * px[1] + 0.0722 * px[2]


def pct(vals, q):
    s = sorted(vals)
    return s[min(len(s) - 1, int(q * (len(s) - 1)))]


# ---------------------------------------------------------------------------
# The session: one process for the whole run.
class Vork:
    """`vork session`, kept open across every scene and every level of a run."""

    def __init__(self):
        try:
            self.p = subprocess.Popen(["vork", "session"], stdin=subprocess.PIPE,
                                      stdout=subprocess.PIPE,
                                      stderr=subprocess.DEVNULL, bufsize=0)
        except FileNotFoundError:
            raise SystemExit("vork is not on PATH: this mode renders with it, "
                             "so nothing can be judged without it")
        self.n = 0
        self.hello = self.req(op="hello")[0]

    def req(self, **kw):
        self.n += 1
        kw["id"] = self.n
        self.p.stdin.write((json.dumps(kw) + "\n").encode())
        self.p.stdin.flush()
        line = self.p.stdout.readline()
        if not line:
            raise SystemExit("vork session: no reply (the process died)")
        rep = json.loads(line)
        if not rep.get("ok"):
            raise SystemExit(f"vork session {kw.get('op')} refused: {rep}")
        pix = None
        p = rep.get("result", {}).get("pixels")
        if p:
            buf = b""
            while len(buf) < p["bytes"]:
                chunk = self.p.stdout.read(p["bytes"] - len(buf))
                if not chunk:
                    raise SystemExit("vork session: the pixel stream ended early")
                buf += chunk
            pix = (p["width"], p["height"], buf)
        return rep, pix

    def open(self, scene):
        return self.req(op="open", scene=scene)[0]

    def render(self, at, w, h, seed, samples=None):
        rep, pix = self.req(op="render", out={"reply": "rgba8"}, at=at,
                            profile=PROFILE,
                            set={"samples": samples or SAMPLES, "denoise": True,
                                 "seed": seed})
        if pix is None or pix[0] != w or pix[1] != h:
            raise SystemExit("render came back %s, asked for %s"
                             % (pix[:2] if pix else None, (w, h)))
        return pix[2], rep["timing"].get("wall_ms", 0.0) / 1000.0

    def ask(self, questions):
        return self.req(op="ask", questions=questions)[0]["answers"]

    def close(self):
        try:
            self.req(op="close")
        except Exception:
            pass


def rgba_to_rows(buf, w, h):
    """RGBA8 from the session, as rows of RGB bytes."""
    rows = []
    for y in range(h):
        line = bytearray(buf[y * w * 4:(y + 1) * w * 4])
        del line[3::4]
        rows.append(bytes(line))
    return rows


# ---------------------------------------------------------------------------
# The scene: built by the generator, then cropped by the camera.
def build(cut, state, glow, out, face=None, window=None):
    """The generator's scene at `glow`, written as `out`.

    The anchor is built by exactly the command the canonical scene is built by:
    no --lens-glow and no --face flag at all, so "the shipped face" is not a
    flag's default. A candidate face is named here and is the same scene with
    the hero's eye and ink replaced.
    """
    p = PLATES[(cut, state)]
    cmd = [sys.executable, os.path.join(SCENES, "build_scene.py"),
           "--layout", cut, "--res", "%dx%d" % p["res"], "--state", state]
    win = window if window is not None else (
        None if state == "day" else night_window())
    if win:
        cmd += ["--window"] + ["%g" % v for v in win]
    if glow:
        cmd += ["--lens-glow", "%g" % glow]
    if face:
        cmd += ["--face", face]
    cmd += ["--out", out, "--compact"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"build {cut} {state} glow {glow} face {face} failed:\n"
                         f"{r.stdout[-1500:]}{r.stderr[-1500:]}")
    return out


def timings():
    with open(os.path.join(ROOT, "timings.json")) as fh:
        return json.load(fh)


def night_window():
    return [float(v) for v in timings()["plate"]["night"]["render_window"]]


def film_time(state, at_abs):
    """The delivered film's own time for a moment on the plate.

    The film plays the day plate from its start and the night plate from the
    night beat, and a moment on the plate is a moment in the film either way.
    """
    return at_abs


def plate_window(state):
    """The window this mode builds a state's scenes in, or None for the whole plate.

    The night plate is a 4.9 s window and the hero does not blink inside it (his
    nearest blinks are at 20.34 s and 27.94 s, against a 21.7-26.6 s window), so
    a mid-blink frame cannot be cut from it. The window is therefore widened
    backwards until it holds one: the night's materials do not depend on time, so
    the widened scene is the night plate with more of it, and the moment the
    sheet judges is still the same absolute moment.
    """
    if state != "night":
        return None
    w0, w1 = night_window()
    return [round(w0 - 4.0, 4), w1]


def md5_of(path):
    h = hashlib.md5()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def camera_of(scene):
    stack = list(scene.get("nodes", []))
    while stack:
        n = stack.pop()
        if n.get("type") == "camera":
            return n
        stack.extend(n.get("children", []))
    raise SystemExit("the scene has no camera")


def crop_camera(scene, x0, y0, cw, ch, fix=None):
    """Turn the scene's camera into the crop, without moving it or its optics.

    The sensor is scaled with the resolution and `shift` moves the frustum, so
    f_px - the pixels per unit at the head - is unchanged and the crop is the
    same projection as the full frame, cut out. `shift` is in units of the fitted
    sensor, i.e. of the longer side of the image; the y sign is inverted because
    the image's y grows downward and the camera's upward.
    """
    W, H = scene["render"]["resolution"]
    cam = camera_of(scene)
    inp = cam.setdefault("material", {}).setdefault("inputs", {})
    sw = float(inp.get("sensor_width", 36.0))
    sh = float(inp.get("sensor_height", 24.0))
    used = sw if W >= H else sh
    k = max(cw, ch) / float(max(W, H))
    if cw >= ch:
        inp["sensor_width"] = round(used * k, 6)
        inp["sensor_height"] = round(used * k * ch / cw, 6)
    else:
        inp["sensor_height"] = round(used * k, 6)
        inp["sensor_width"] = round(used * k * cw / ch, 6)
    u = float(max(cw, ch))
    inp["shift"] = [round(((x0 + cw / 2.0) - W / 2.0) / u, 6),
                    round(-((y0 + ch / 2.0) - H / 2.0) / u, 6)]
    if fix:
        # What vork actually did with the optics, measured on the level-0 scene
        # of this plate (fit_crop): the formula above is only a first guess.
        inp["sensor_width"] = round(inp["sensor_width"] * fix["scale"], 6)
        inp["sensor_height"] = round(inp["sensor_height"] * fix["scale"], 6)
        inp["shift"] = [round(inp["shift"][0] + fix["dx"], 6),
                        round(inp["shift"][1] + fix["dy"], 6)]
    scene["render"]["resolution"] = [cw, ch]
    return scene


def remap_compositor(scene, W, H, x0, y0, cw, ch):
    """Point the compositor's screen-space effects at the FULL frame's uv.

    The scene's haze, matte, vignette and grade are authored in normalized image
    coordinates: bands at a given height, a vignette round the frame's centre, a
    warm gradient from top to bottom. Rendered into a crop those land on the
    crop, so the face would be graded by a vignette centred on itself and by
    bands at the crop's heights - which is not the film's picture and biases the
    ring. The crop's uv is therefore mapped back onto the full frame's before
    those shaders read it. The grain keeps the crop's own pixel grid: it is a
    per-pixel hash and has no frame-scale meaning.
    """
    sx, sy = cw / float(W), ch / float(H)
    ox, oy = x0 / float(W), y0 / float(H)
    aspect = W / float(H)
    subs = {
        "haze": [("float2 p = c.uv;",
                  "float2 p = c.uv * float2(%.6f, %.6f) + float2(%.6f, %.6f);"
                  % (sx, sy, ox, oy))],
        "matte": [("float wx = smoothstep(i.x0, i.x1, c.uv.x);",
                   "float wx = smoothstep(i.x0, i.x1, c.uv.x * %.6f + %.6f);"
                   % (sx, ox)),
                  ("float wy = 1.0 - smoothstep(i.y0, i.y1, c.uv.y);",
                   "float wy = 1.0 - smoothstep(i.y0, i.y1, c.uv.y * %.6f + %.6f);"
                   % (sy, oy))],
        "vignette": [("float2 d = (c.uv - 0.5) * float2(c.size.x / c.size.y, 1.0);",
                      "float2 d = ((c.uv * float2(%.6f, %.6f) + float2(%.6f, %.6f))"
                      " - 0.5) * float2(%.6f, 1.0);" % (sx, sy, ox, oy, aspect))],
        "grade": [("float y = 1.0 - c.uv.y;",
                   "float y = 1.0 - (c.uv.y * %.6f + %.6f);" % (sy, oy))],
    }
    for node in scene["composition"]["compositor"]:
        prog = (node.get("material") or {}).get("program")
        src = prog if isinstance(prog, str) else (prog or {}).get("source")
        if not src or node.get("name") not in subs:
            continue
        for a, b in subs[node["name"]]:
            if a not in src:
                raise SystemExit("compositor %s: cannot remap %r - the shader "
                                 "changed" % (node["name"], a))
            src = src.replace(a, b)
        if isinstance(prog, str):
            node["material"]["program"] = src
        else:
            node["material"]["program"]["source"] = src
    return scene


def fit_crop(vork, scene_path, full_box, target, at):
    """Measure what the crop camera did, and return the fix that makes it a crop.

    The sensor-and-shift formula is a convention, and it is wrong for the
    portrait cut: the sensor's long side there is not the number written into it,
    so the crop came out magnified 1.5x and 200 px low. Rather than encode a
    second convention, the mode asks vork where the head is and what size it is,
    and solves for both: the sensor is scaled until the head's box is the size it
    is in the full frame (1:1 pixels), then the shift is moved by the measured
    pixels-per-shift-unit until the box lands where the crop was cut from it.
    Costs about six asks, once per plate.
    """
    js = json.load(open(scene_path))
    inp = camera_of(js)["material"]["inputs"]
    want = full_box[2] - full_box[0]

    def ask_box():
        vork.open(scene_path)
        a = vork.ask([{"node": "assistHeadShell", "read": "screen", "at": [at]}])
        return a[0][0]["box"]

    def save():
        with open(scene_path, "w") as fh:
            json.dump(js, fh)
    scale = 1.0
    for _ in range(3):
        b = ask_box()
        got = b[2] - b[0]
        if abs(got - want) <= 0.5:
            break
        k = got / want
        inp["sensor_width"] *= k
        inp["sensor_height"] *= k
        scale *= k
        save()
    # The response of the box to one unit of shift, on each axis, measured.
    b0 = ask_box()
    base = list(inp["shift"])
    inp["shift"] = [base[0] + 0.1, base[1]]
    save()
    bx = ask_box()
    inp["shift"] = [base[0], base[1] + 0.1]
    save()
    by = ask_box()
    rx = ((bx[0] + bx[2]) / 2.0 - (b0[0] + b0[2]) / 2.0) / 0.1
    ry = ((by[1] + by[3]) / 2.0 - (b0[1] + b0[3]) / 2.0) / 0.1
    ex = target[0] - (b0[0] + b0[2]) / 2.0
    ey = target[1] - (b0[1] + b0[3]) / 2.0
    dx = ex / rx if abs(rx) > 1e-6 else 0.0
    dy = ey / ry if abs(ry) > 1e-6 else 0.0
    inp["shift"] = [base[0] + dx, base[1] + dy]
    save()
    b = ask_box()
    res = (target[0] - (b[0] + b[2]) / 2.0, target[1] - (b[1] + b[3]) / 2.0)
    return {"scale": scale, "dx": dx, "dy": dy}, (rx, ry), res


def camera_view(vork, scene_path, t):
    """(forward, right, up, position, lens) of the scene's own camera.

    The projection is done in the FULL frame's pixels, and the crop's coordinates
    are that minus the crop's origin - which is what the cropped sensor is built
    to make true, and what `crop_error` checks against vork on every run.
    """
    js = json.load(open(scene_path))
    cam = camera_of(js)
    lens = float(cam.get("material", {}).get("inputs", {}).get("lens", 50.0))
    m = vork.ask([{"node": cam["name"], "read": "transform", "at": [t]}])[0][0]
    right, up, back, pos = m[0:3], m[4:7], m[8:11], m[12:15]
    f = [-v for v in back]
    n = math.sqrt(sum(v * v for v in f)) or 1e-9
    return ([v / n for v in f], right, up, pos, lens)


def project_px(p, view, w, h):
    """The pixel a world point lands on in the FULL frame."""
    f, r, u, c, lens = view
    d = [p[i] - c[i] for i in range(3)]
    z = sum(d[i] * f[i] for i in range(3))
    if abs(z) < 1e-9:
        return None
    x = sum(d[i] * r[i] for i in range(3))
    y = sum(d[i] * u[i] for i in range(3))
    fp = lens * max(w, h) / 36.0
    return ((0.5 + 0.5 * fp * x / z / (w / 2.0)) * w,
            (0.5 - 0.5 * fp * y / z / (h / 2.0)) * h)


def calibrate(vork, scene_path, target, at, unit):
    """Nudge the crop's shift until vork's own box lands where the crop was cut.

    The shift formula is a convention (units of the fitted sensor), and the
    portrait cut is where it does not hold as written: the crop's aspect crosses
    the fit's own switch and the content came out 200 px low. So the formula only
    starts the crop; vork's own projection of the head finishes it, to under half
    a pixel. Returns the (dx, dy) correction, which the other levels of the same
    plate are given directly - they are the same camera.
    """
    js = json.load(open(scene_path))
    inp = camera_of(js)["material"]["inputs"]
    dx = dy = 0.0
    ex = ey = 0.0
    for _ in range(6):
        vork.open(scene_path)
        b = vork.ask([{"node": "assistHeadShell", "read": "screen",
                       "at": [at]}])[0][0]["box"]
        ex = target[0] - (b[0] + b[2]) / 2.0
        ey = target[1] - (b[1] + b[3]) / 2.0
        if abs(ex) < 0.4 and abs(ey) < 0.4:
            break
        dx += ex / unit
        dy += ey / unit
        inp["shift"] = [inp["shift"][0] + ex / unit,
                        inp["shift"][1] + ey / unit]
        with open(scene_path, "w") as fh:
            json.dump(js, fh)
    return dx, dy, ex, ey


def crop_error(vork, crop_path, full_path, x0, y0, t, node="assistHeadShell"):
    """How far the crop's own projection sits from the full frame's, in px.

    vork answers both boxes; the crop's must be the full frame's minus the crop's
    origin. A residual would put every measurement of the face a few pixels off,
    so it is measured on every run and printed, not assumed.
    """
    def box(path):
        a = vork.ask([{"node": node, "read": "screen", "at": [t]}])
        return a[0][0]["box"] if a and a[0] and a[0][0] else None
    bf, bc = box(full_path), box(crop_path)
    if not bf or not bc:
        return None
    return (bc[0] - (bf[0] - x0), bc[1] - (bf[1] - y0))


def ask_boxes(vork, nodes, t):
    a = vork.ask([{"node": n, "read": "screen", "at": [t]} for n in nodes])
    return {n: (a[i][0]["box"] if a[i] and a[i][0] else None)
            for i, n in enumerate(nodes)}


# ---------------------------------------------------------------------------
# Measurements, in the crop's own pixels.
def disc(rows, w, h, centre, rx, ry, frac=0.82):
    """Luma inside a centred ellipse, `frac` of the box's half-extent."""
    vals = []
    for y in range(max(0, int(centre[1] - ry)), min(h, int(centre[1] + ry) + 1)):
        row = rows[y]
        for x in range(max(0, int(centre[0] - rx)), min(w, int(centre[0] + rx)) + 1):
            if math.hypot((x - centre[0]) / rx, (y - centre[1]) / ry) <= frac:
                vals.append(luma(row[x * 3:x * 3 + 3]))
    return vals


def eye_brightness(rows, w, h, boxes, centres, names):
    out = {}
    for n in names:
        b, c = boxes.get(n), centres.get(n)
        if not b or not c:
            continue
        rx, ry = (b[2] - b[0]) / 2.0, (b[3] - b[1]) / 2.0
        vals = disc(rows, w, h, c, rx, ry)
        if not vals:
            continue
        out[n] = {"p90": pct(vals, 0.90), "p50": pct(vals, 0.50),
                  "mean": sum(vals) / len(vals), "max": max(vals),
                  "n": len(vals), "glint": sum(1 for v in vals if v >= 250.0)}
    return out


def feature_light(rows, w, h, boxes, names, face):
    """How each feature stands against the face around it.

    The shipped face draws its brows and its mouth in matte black ink on a pale
    skull, so both are holes in the face; the stations' mouth is emissive and
    their brows are glossy dark. Signed, like the edge, because the sixth
    candidate is exactly the question of a feature made of light - and a measure
    of darkness alone would report it as nothing at all.

    Two figures per feature: `light` is its median, which is the ink or the
    light the feature is made of, and `hot` is its 90th percentile, which on a
    glossy dark brow is the specular and on a lit one is its core. Reading the
    median alone would hide a lit feature's core; reading the percentile alone
    would call a glossy black brow a light.

    The reference is the sheet's own FACE band, the skull just outside the eye:
    one number for the whole face, so a brow and a mouth are read on the same
    scale as the eye beside them.
    """
    out = {}
    for n in names:
        b = boxes.get(n)
        if not b or face is None:
            continue
        c = ((b[0] + b[2]) / 2.0, (b[1] + b[3]) / 2.0)
        rx = max(1.5, (b[2] - b[0]) / 2.0)
        ry = max(1.5, (b[3] - b[1]) / 2.0)
        vals = disc(rows, w, h, c, rx, ry, 0.72)
        if len(vals) < 4:
            continue
        out[n] = {"light": pct(vals, 0.50) - face, "hot": pct(vals, 0.90) - face,
                  "n": len(vals), "box": b}
    return out


def r0(v):
    """One rounding for every figure, so the sheet and the file cannot differ."""
    return int(round(v)) if v is not None else 0


# A film number counts only if it clears the model's own error with room to
# spare. The error is the worst bin's p95, so a figure that merely beats it has a
# real chance of being the model's noise; a hard cut at the error declared two
# rows working on +16 against 14.5 and +17 against 15.0. A quarter is the
# smallest margin that puts every row this sheet calls "carries" clear of the
# rows that ride the error, and it is the same line the mark uses, so the sheet
# cannot mark a number `!` and still let it carry an eye.
MARGIN = 1.25

# An edge you can see on the plate: ten luma of separation. READ_TOL (three) is
# "something is there at all"; ten is "a person can see it in the 1:1 panel",
# and it is what a row with no centre has to show for the plate to be said to
# carry it at all.
RAW_EDGE = 10.0


def mark(value, err):
    """A film number, with a `!` when it does not clear the model's error.

    The mark is per number, not per line: within one row the edge and the centre
    can differ by an order of magnitude, and a single note on the line hid
    exactly the light-edge and centre figures this sheet exists to measure.
    """
    return "%+d%s" % (r0(value), "!" if abs(value) < err * MARGIN else "")


def num(v):
    """A signed figure, or ? when the measure did not land."""
    return "%+d" % r0(v) if v is not None else "?"


def feat_pair(feat, names, key="light"):
    """The strongest brow and the strongest mouth piece, or None."""
    v = [feat[n][key] for n in names if n in feat]
    return max(v) if v else None


def local_to_world(m, p):
    return [m[12 + i] + m[i] * p[0] + m[4 + i] * p[1] + m[8 + i] * p[2]
            for i in range(3)]


def bilinear(rows, w, h, x, y):
    x0, y0 = int(math.floor(x)), int(math.floor(y))
    if not (0 <= x0 < w - 1 and 0 <= y0 < h - 1):
        return None
    fx, fy = x - x0, y - y0

    def at(yy, xx):
        return luma(rows[yy][xx * 3:xx * 3 + 3])
    a, b = at(y0, x0), at(y0, x0 + 1)
    c, d = at(y0 + 1, x0), at(y0 + 1, x0 + 1)
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def ray_radii(m, view, w, h, centre, r_in, r_out, z, rays=360, samples=1440):
    """The band's own screen radius on each ray, projected from the torus.

    A circle seen obliquely projects to an ellipse, so the point of the circle at
    parameter t does not land on the screen ray of angle t: the circle is
    projected at `samples` points, each point's screen angle and radius are
    tabulated, and each of the `rays` takes the radius of the nearest angle.
    """
    import bisect
    rin, rout = [None] * rays, [None] * rays
    for rad, acc in ((r_in, rin), (r_out, rout)):
        pts = []
        for i in range(samples):
            t = 2.0 * math.pi * i / samples
            p = project_px(local_to_world(m, [rad * math.cos(t),
                                              rad * math.sin(t), z]),
                           view, w, h)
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


# ---------------------------------------------------------------------------
# The film: the delivered frame, the film's own gain, and the level's difference.
def film_frame(film, t, out):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", film,
                        "-frames:v", "1", "-y", out], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr.strip() or "ffmpeg failed")
    return out


def box_blur(vals, w, h, radius):
    """A separable box blur over a float field, edges clamped."""
    tmp = [0.0] * (w * h)
    for y in range(h):
        row = y * w
        acc = 0.0
        for x in range(-radius, radius + 1):
            acc += vals[row + min(w - 1, max(0, x))]
        for x in range(w):
            tmp[row + x] = acc / (2 * radius + 1)
            acc += (vals[row + min(w - 1, x + radius + 1)]
                    - vals[row + min(w - 1, max(0, x - radius))])
    out = [0.0] * (w * h)
    for x in range(w):
        acc = 0.0
        for y in range(-radius, radius + 1):
            acc += tmp[min(h - 1, max(0, y)) * w + x]
        for y in range(h):
            out[y * w + x] = acc / (2 * radius + 1)
            acc += (tmp[min(h - 1, y + radius + 1) * w + x]
                    - tmp[min(h - 1, max(0, y - radius)) * w + x])
    return out


def tone_curve(film_rows, crop0, x0, y0, cut):
    """The film's own transfer, as a curve from raw luma to film luma.

    Estimated on the level-0 pair: the median film luma in each 16-luma bin of
    raw luma, interpolated across the bins and made monotone. A single
    multiplicative gain cannot describe it: the wash multiplies, but the encode
    compresses the top, and a gain model's residual reached -10 luma at raw 200 -
    which is exactly the range a raised lens moves into. The curve is what makes
    the film panel a measurement of the level rather than of the model.
    """
    cw, ch = CROP[cut]
    dy = PLATE_DY[cut]
    bins = {}
    for y in range(ch):
        for x in range(cw):
            r = luma(crop0[y][x * 3:x * 3 + 3])
            f = luma(film_rows[y0 + dy + y][(x0 + x) * 3:(x0 + x) * 3 + 3])
            bins.setdefault(int(r // 16), []).append(f)
    knots = []
    for b in sorted(bins):
        v = sorted(bins[b])
        if len(v) >= 40:
            knots.append((b * 16 + 8, v[len(v) // 2]))
    if not knots:
        return [float(i) for i in range(256)]
    curve, k = [0.0] * 256, 0
    for i in range(256):
        while k + 1 < len(knots) and knots[k + 1][0] <= i:
            k += 1
        if i <= knots[0][0]:
            curve[i] = knots[0][1] * i / max(1.0, knots[0][0])
        elif k + 1 >= len(knots):
            curve[i] = knots[-1][1] + (i - knots[-1][0]) * 0.25
        else:
            (l0, v0), (l1, v1) = knots[k], knots[k + 1]
            curve[i] = v0 + (v1 - v0) * (i - l0) / float(l1 - l0)
    for i in range(1, 256):
        curve[i] = max(curve[i], curve[i - 1])
    return curve


def curve_at(curve, v):
    i = int(v)
    if i < 0:
        return curve[0]
    if i >= 255:
        return curve[255] + (v - 255.0) * 0.25
    return curve[i] + (curve[i + 1] - curve[i]) * (v - i)


def model_residual(film_rows, crop0, x0, y0, cut, curve):
    """The film model's error on the level-0 pair, binned by raw luma."""
    cw, ch = CROP[cut]
    dy = PLATE_DY[cut]
    bins = {}
    for y in range(ch):
        for x in range(cw):
            r = luma(crop0[y][x * 3:x * 3 + 3])
            f = luma(film_rows[y0 + dy + y][(x0 + x) * 3:(x0 + x) * 3 + 3])
            bins.setdefault(int(r // 32) * 32, []).append(f - curve_at(curve, r))
    out = []
    for b in sorted(bins):
        v = sorted(bins[b])
        if len(v) >= 60:
            out.append((b, len(v), sum(v) / len(v), v[int(0.95 * (len(v) - 1))]))
    return out


def film_panel(film_rows, crop0, cropk, x0, y0, cut, curve):
    """The delivered frame with this level's difference, through the film's curve.

    The difference is taken in the film's own tone domain, so a level that lifts
    the lens from 160 to 200 is carried as the film's 20 luma and not as the
    raw 40. It is added along the pixel's own colour, so the light the level adds
    to a teal lens is teal. At level 0 the difference is zero and the panel is
    the delivered frame's own pixels - the zero step on the sheet is not a
    reconstruction of the film, it is the film.
    """
    cw, ch = CROP[cut]
    dy = PLATE_DY[cut]
    out = []
    for y in range(ch):
        line = bytearray()
        for x in range(cw):
            ro = x * 3
            fo = (x0 + x) * 3
            l0 = luma(crop0[y][ro:ro + 3])
            lk = luma(cropk[y][ro:ro + 3])
            d = curve_at(curve, lk) - curve_at(curve, l0)
            if abs(d) < 0.01:
                line.extend(film_rows[y0 + dy + y][fo:fo + 3])
                continue
            k = d / max(8.0, lk)
            for c in range(3):
                line.append(max(0, min(255, int(round(
                    film_rows[y0 + dy + y][fo + c] + k * cropk[y][ro + c])))))
        out.append(bytes(line))
    return out


def plate_delta(plate_rows, crop0, cut, x0, y0):
    """This crop against the delivered plate's own frame, over the face panel.

    The plates were shot by an older renderer than the one installed now, so a
    level judged against a crop and remembered against the plate would compare
    two different faces. This measures the gap. It carries the encode and the
    crop-sized bloom as well as the renderer, so it is an upper bound on the
    renderer's own change.
    """
    cw, ch = CROP[cut]
    fcw, fch = FACE[cut]
    fx0 = max(0, min(cw - fcw, cw // 2 - fcw // 2))
    fy0 = max(0, min(ch - fch, ch // 2 - fch // 2))
    d = []
    for y in range(fch):
        py = y0 + fy0 + y
        for x in range(fcw):
            px = x0 + fx0 + x
            a = luma(crop0[fy0 + y][(fx0 + x) * 3:(fx0 + x) * 3 + 3])
            d.append(luma(plate_rows[py][px * 3:px * 3 + 3]) - a)
    d.sort()
    n = len(d)
    return (sum(d) / n, d[int(0.05 * (n - 1))], d[int(0.95 * (n - 1))])


def plate_path(cut, state):
    """The plate the film plays, from the one schedule that names it."""
    return os.path.join(ROOT, "assets", "promo-film", "assets",
                        timings()["plate"]["files"][cut][state])


# ---------------------------------------------------------------------------
# The eye as a radial profile: one set of numbers for a dark edge and a lit one.
def eye_rim(scene_path, eye):
    """(rho, z) of the lens's visible edge, read from the lens mesh itself.

    The eye's edge is where the lens's dome meets the skull, and the dome carries
    it as its outermost ring. Reading it from the mesh rather than from a
    constant means a candidate is measured where its edge actually is, and that
    "the eye's size did not change" is a measurement rather than an assumption.
    """
    js = json.load(open(scene_path))
    stack = list(js.get("nodes", []))
    node = None
    while stack:
        n = stack.pop()
        if n.get("name") == eye:
            node = n
            break
        stack.extend(n.get("children", []))
    if not node:
        return None
    best = None
    for c in node.get("children", []):
        g = c.get("geometry") or {}
        pos = (g.get("attributes") or {}).get("POSITION", {}).get("data")
        if not pos:
            continue
        for p in pos:
            r = math.hypot(p[0], p[1])
            if best is None or r > best[0] + 1e-9:
                best = (r, p[2])
            elif abs(r - best[0]) <= 1e-9 and p[2] > best[1]:
                best = (r, p[2])
    return best


def eye_radii(vork, scene_path, view, full_wh, eye, at):
    """Per-ray screen radius of the eye's edge circle, and its transform."""
    spec = eye_rim(scene_path, eye)
    if not spec:
        return None, None
    rho, z = spec
    m = vork.ask([{"node": eye, "read": "transform", "at": [at]}])[0][0]
    full = project_px(m[12:15], view, *full_wh)
    if not full:
        return None, None
    rin, _ = ray_radii(m, view, full_wh[0], full_wh[1], full, rho, rho, z,
                       rays=180)
    return rin, full


def radial_rays(rows, w, h, centre, radii, lo, hi, n=3):
    """Per-ray luma in the annulus lo..hi of each ray's own radius."""
    out = []
    for deg, R in enumerate(radii):
        if not R:
            out.append(None)
            continue
        a = math.radians(deg * 360.0 / len(radii))
        dx, dy = math.cos(a), math.sin(a)
        acc = []
        for k in range(n):
            r = R * (lo + (hi - lo) * (k / float(max(1, n - 1))))
            v = bilinear(rows, w, h, centre[0] + dx * r, centre[1] + dy * r)
            if v is not None:
                acc.append(v)
        out.append(sum(acc) / len(acc) if acc else None)
    return out


def radial(rows, w, h, centre, radii, lo, hi, n=3):
    """Median luma in the annulus lo..hi of each ray's own radius.

    The median over the rays is what makes a band comparable between a dark ring
    and a lit one: a brow's shadow, one glint or one bad ray cannot move it, and
    the number is the eye's own rather than the light's. The spread round the
    circle is printed beside it, because a bead that is bright on its lit side
    and dark on its shaded one has a median that describes neither.
    """
    vals = [v for v in radial_rays(rows, w, h, centre, radii, lo, hi, n)
            if v is not None]
    if not vals:
        return None
    vals.sort()
    return vals[len(vals) // 2]


PROFILE_BANDS = (("centre", 0.00, 0.18), ("core", 0.30, 0.42),
                 ("body", 0.55, 0.80), ("edge", 0.955, 1.015),
                 ("face", 1.12, 1.24))


def eye_profile(rows, w, h, centre, radii, skip=None):
    """The five bands the sheet is judged on, in luma.

    `edge` is whatever carries the eye's boundary - the ring's bead where there
    is a ring, the lens's own edge where there is not - and `face` is the skull
    just outside it, so `edge_face` is signed: a negative edge is darker than the
    face, a positive one is lighter. The old measures counted darkness only and
    would have reported a lit edge as no edge at all.

    `centre_body` is the eye's centre against its own body: a lift of the whole
    lens moves both and leaves this at zero, a core moves only the centre.
    """
    def keep(i):
        """The rays the FACE is measured on: not the sector towards the nose.

        The band outside the eye runs into the nose bridge on its inner side, and
        the bridge is the brightest part of the face. Measured on every ray, the
        face a candidate is compared against is half bridge and half cheek, and
        the two cuts mix them differently - the portrait's face read 40 luma
        above the landscape's for that reason alone.
        """
        if not skip:
            return True
        a = 2.0 * math.pi * i / len(radii)
        d = abs((a - skip[0] + math.pi) % (2.0 * math.pi) - math.pi)
        return d > skip[1]

    out = {}
    for name, lo, hi in PROFILE_BANDS:
        rays = radial_rays(rows, w, h, centre, radii, lo, hi)
        vals = sorted(v for i, v in enumerate(rays)
                      if v is not None and (name != "face" or keep(i)))
        out[name] = vals[len(vals) // 2] if vals else None
    if any(v is None for v in out.values()):
        return None
    out["edge_face"] = out["edge"] - out["face"]
    out["body_face"] = out["body"] - out["face"]
    out["centre_body"] = out["centre"] - out["body"]
    out["core_body"] = out["core"] - out["body"]
    # The edge's spread round the circle: a bead is bright on its lit side and
    # dark on its shaded one, and one median describes neither.
    e = radial_rays(rows, w, h, centre, radii, 0.955, 1.015)
    f = radial_rays(rows, w, h, centre, radii, 1.12, 1.24)
    d = sorted(a - b for i, (a, b) in enumerate(zip(e, f))
               if a is not None and b is not None and keep(i))
    if d:
        out["edge_lo"] = d[int(0.10 * (len(d) - 1))]
        out["edge_hi"] = d[int(0.90 * (len(d) - 1))]
    return out


def radial_table(rows, w, h, centre, radii, bins=13, top=1.30):
    """Luma against radius, in `bins` steps out to `top` of the eye's radius."""
    out = []
    for i in range(bins):
        out.append(radial(rows, w, h, centre, radii,
                          top * i / bins, top * (i + 1) / bins))
    return out


def blink_moment(scene_path, node, near, open_at=0.34):
    """(time, how much of the eye is left) for a moment part way into a blink.

    Read from the scene's own scale track: the blink is a squash of the eye node,
    so the moment is a time between an open key and a shut one, not a number this
    tool remembers. A third open is where a centre that does not squash with the
    eye shows as a round dot on the lid.
    """
    js = json.load(open(scene_path))
    best = None
    for clip in js.get("animation", []):
        for tr in clip.get("tracks", []):
            if tr["path"][:2] != ["nodes", node] or tr["path"][2:] != ["scale"]:
                continue
            keys = tr["keys"]
            for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
                if not (v0[1] > 0.9 and v1[1] < 0.5) or t1 <= t0:
                    continue
                u = (v0[1] - open_at) / max(1e-6, v0[1] - v1[1])
                t = t0 + (t1 - t0) * u
                if best is None or abs(t - near) < abs(best[0] - near):
                    best = (t, open_at)
    return best


def eye_parts(scene_path, eye):
    """The meshes under the eye's node, and which of them carry their own colour.

    This is the structural half of the blink evidence: the blink is a scale on
    the eye's node, so every mesh listed here squashes with the eye. A centre
    that lived in a node of its own would not, and would sit on the shut lid -
    which is why the eye has no node of its own for its centre at all.
    """
    js = json.load(open(scene_path))
    stack = list(js.get("nodes", []))
    node = None
    while stack:
        n = stack.pop()
        if n.get("name") == eye:
            node = n
            break
        stack.extend(n.get("children", []))
    if not node:
        return [], []
    names, colour = [], []
    for c in node.get("children", []):
        names.append(c.get("name", "?"))
        if "COLOR_0" in ((c.get("geometry") or {}).get("attributes") or {}):
            colour.append(c.get("name", "?"))
    return names, colour


def scene_node(js, name):
    """The node called `name` anywhere in the scene, or None."""
    stack = list(js.get("nodes", []))
    while stack:
        n = stack.pop()
        if n.get("name") == name:
            return n
        stack.extend(n.get("children", []))
    return None


def colour_luma(c):
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def face_traits(scene_path):
    """What the row's face is made of, read from the scene it rendered.

    Three structural facts the verdict needs and no luma measure can supply:

    - `ring`: whether the eye still has a seat round it, and whether that seat is
      ink (a base colour near black) or the face's own pale colour. Without this
      the ink ring had to be called a bead on the night plate that failed to show
      it dark, which said the opposite of what the row is.
    - `core`: whether the lens's own vertex colours carry a place brighter than
      its body. A glow lifts the whole lens and leaves this ratio at about 1; a
      core is 2.5 and up. This is the difference between "the eye has a centre"
      and "the eye is lit", read from the mesh rather than assumed.
    - `ink`: whether the brows and the mouth still emit nothing (matte dark) or
      emit light, which is the whole of the sixth candidate.

    All three come from the file the renderer was handed, so a row cannot drift
    from what the sheet says about it.
    """
    js = json.load(open(scene_path))
    out = {"ring": None, "core": False, "rim": False, "ink": True}
    eye = scene_node(js, EYES_HERO[0])
    if eye:
        for c in eye.get("children", []):
            if "Seat" not in c.get("name", ""):
                continue
            mats = c.get("materials") or [{}]
            base = (mats[0].get("inputs") or {}).get("base_color") or [0, 0, 0]
            out["ring"] = "ink" if colour_luma(base) < 0.02 else "pale"
        body = next((c for c in eye.get("children", [])
                     if c.get("name", "").endswith("Body")), None)
        at = ((body or {}).get("geometry") or {}).get("attributes") or {}
        pos, col = at.get("POSITION"), at.get("COLOR_0")
        if pos and col and isinstance(pos.get("data"), list) \
                and isinstance(col.get("data"), list) \
                and len(pos["data"]) == len(col["data"]):
            rho = max(math.hypot(v[0], v[1]) for v in pos["data"]) or 1.0
            cen, mid, edge = [], [], []
            for v, c in zip(pos["data"], col["data"]):
                u = math.hypot(v[0], v[1]) / rho
                if u < 0.15:
                    cen.append(colour_luma(c))
                elif 0.5 < u < 0.7:
                    mid.append(colour_luma(c))
                elif u > 0.94:
                    edge.append(colour_luma(c))
            if cen and mid:
                body_v = sum(mid) / len(mid)
                out["core"] = body_v > 0 and \
                    (sum(cen) / len(cen)) / body_v >= 1.5
                out["rim"] = body_v > 0 and bool(edge) and \
                    (sum(edge) / len(edge)) / body_v >= 1.5
    emit = 0.0
    for n in BROWS + MOUTH:
        nd = scene_node(js, n)
        if nd:
            mats = nd.get("materials") or [{}]
            emit = max(emit, (mats[0].get("inputs") or {})
                       .get("emission_luminance") or 0.0)
    out["ink"] = emit < 0.5
    return out


def centre_luma(rows, w, h, centre):
    """The luma at the eye's own centre, averaged over 3x3 px."""
    acc = []
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            x, y = int(centre[0]) + dx, int(centre[1]) + dy
            if 0 <= x < w and 0 <= y < h:
                acc.append(luma(rows[y][x * 3:x * 3 + 3]))
    return sum(acc) / len(acc) if acc else 0.0


def core_shape(rows, w, h, centre, half, half_y, threshold):
    """The bright part of the eye, as a box, inside the eye's own silhouette.

    The window is the eye's own ellipse at this moment, so the number is about
    the eye and not about the skull's sheen round it. A centre that is part of
    the lens squashes with it and comes back as a dash; a centre that is not part
    of the eye would stand out of the lid, which the 4x column shows.
    """
    ys, xs = [], []
    for y in range(int(centre[1] - half_y) - 1, int(centre[1] + half_y) + 2):
        if not (0 <= y < h):
            continue
        row = rows[y]
        for x in range(int(centre[0] - half) - 1, int(centre[0] + half) + 2):
            if not (0 <= x < w):
                continue
            if ((x - centre[0]) / half) ** 2 + ((y - centre[1]) / half_y) ** 2 > 1.0:
                continue
            if luma(row[x * 3:x * 3 + 3]) >= threshold:
                ys.append(y)
                xs.append(x)
    if not ys:
        return None
    return (max(ys) - min(ys) + 1, max(xs) - min(xs) + 1)


# ---------------------------------------------------------------------------
# The picture: crops, zooms, and the sheet.
def crop_rows(rows, x0, y0, cw, ch):
    return [rows[y][x0 * 3:(x0 + cw) * 3] for y in range(y0, y0 + ch)]


def zoom_rows(rows, cx, cy, cut):
    zw, zh = ZOOM[cut]
    w, h = len(rows[0]) // 3, len(rows)
    x = max(0, min(w - zw, int(round(cx - zw / 2.0))))
    y = max(0, min(h - zh, int(round(cy - zh / 2.0))))
    out = []
    for yy in range(y, y + zh):
        line = bytearray()
        for xx in range(x, x + zw):
            line.extend(bytes(rows[yy][xx * 3:xx * 3 + 3]) * ZOOM_SCALE)
        for _ in range(ZOOM_SCALE):
            out.append(bytes(line))
    return out


def draw_text(rows, x, y, s, scale, ink):
    """Blits one line of the bitmap font, 1 px per dot scaled by `scale`.

    An unknown character is an error, not a skip. Dropping it silently turned
    "A BEAD; THE CENTRE CARRIES" into "A BEAD  THE CENTRE CARRIES" and an arrow
    into a minus sign, and both of those went out on a delivered sheet. The
    font's alphabet is the sheet's alphabet.
    """
    ink_b = bytes(ink)
    up = s.upper()
    bad = sorted({ch for ch in up if ch not in FONT})
    if bad:
        raise SystemExit("the sheet's font cannot draw %s (in %r): write the "
                         "line in the alphabet the font has"
                         % (", ".join(repr(c) for c in bad), s))
    for i, ch in enumerate(up):
        g = FONT[ch]
        for gy, line in enumerate(g.split("|")):
            for gx, bit in enumerate(line):
                if bit != "#":
                    continue
                for dy in range(scale):
                    py = y + gy * scale + dy
                    if not (0 <= py < len(rows)):
                        continue
                    row = rows[py]
                    for dx in range(scale):
                        px = (x + (i * 6 + gx) * scale + dx) * 3
                        if 0 <= px < len(row) - 2:
                            row[px:px + 3] = ink_b


def paste(rows, x, y, src):
    x0 = x * 3
    for yy, srow in enumerate(src):
        py = y + yy
        if not (0 <= py < len(rows)):
            continue
        row = rows[py]
        n = min(len(srow), len(row) - x0)
        if n > 0:
            row[x0:x0 + n] = srow[:n]


def sheet(path, cut, head, rows_data):
    """One sheet: two lines of title, the column headings, then one row per face.

    The sheet is for the eyes. Each row is a title and ONE short line - what
    carries the eye's edge and whether it survives the film - beside the same
    five pictures: the plate's 1:1 crop, the same crop as the film shows it,
    those two again at 4x, and the plate's eyes at 4x a third of the way into a
    blink. Every figure lives in measurements.txt; nobody reads numbers off a
    bitmap font, and the owner points at a face, not at a table.
    """
    cw, ch = FACE[cut]
    zw, zh = ZOOM[cut]
    zW, zH = zw * ZOOM_SCALE, zh * ZOOM_SCALE
    lab_w = 360
    gap, pad = 14, 18
    head_h = 32 * len(head) + 24
    row_h = max(ch, zH) + 24
    w = pad * 2 + lab_w + cw * 2 + zW * 3 + gap * 5
    h = pad * 2 + head_h + 30 + row_h * len(rows_data)
    canvas = [bytearray(bytes(BG) * w) for _ in range(h)]
    for i, line in enumerate(head):
        draw_text(canvas, pad, pad + i * 32, line, 2,
                  ACCENT if i == 0 else DIM)
    y = pad + head_h + 30
    xs = [pad, pad + lab_w + gap, pad + lab_w + cw + gap * 2,
          pad + lab_w + cw * 2 + gap * 3,
          pad + lab_w + cw * 2 + zW + gap * 4,
          pad + lab_w + cw * 2 + zW * 2 + gap * 5]
    for label, x in zip(("PLATE 1:1", "IN THE FILM 1:1",
                         "PLATE 4X - THE EYES", "FILM 4X - THE EYES",
                         "PLATE 4X - MID-BLINK"), xs[1:]):
        draw_text(canvas, x, y - 24, label, 2, DIM)
    for i, (label_lines, panels) in enumerate(rows_data):
        yy = y + i * row_h
        # A label that runs past its column is a bug, not a layout choice: the
        # column is 6 px a character at scale 2, and an overlong title would run
        # into the gutter and then under the first picture.
        for line in label_lines:
            if len(line) * 6 * 2 > lab_w:
                raise SystemExit("row %d: %r is %d px wide, wider than the %d px "
                                 "label column - shorten the label"
                                 % (i + 1, line, len(line) * 12, lab_w))
        for k, line in enumerate(label_lines):
            draw_text(canvas, pad, yy + (row_h - 30 * len(label_lines)) // 2
                      + k * 30, line, 2, ACCENT if k == 0 else INK)
        rawc, filmc, rawz, filmz, blinkz = panels
        paste(canvas, xs[1], yy + (row_h - ch) // 2, rawc)
        paste(canvas, xs[2], yy + (row_h - ch) // 2, filmc)
        paste(canvas, xs[3], yy + (row_h - zH) // 2, rawz)
        paste(canvas, xs[4], yy + (row_h - zH) // 2, filmz)
        paste(canvas, xs[5], yy + (row_h - zH) // 2, blinkz)
    write_png(path, w, h, canvas)
    return w, h


# ---------------------------------------------------------------------------
# What the mode writes, so a run is never overwritten by accident.


# This mode's own files, by name and nothing else. A prefix test was not enough:
# it took any file called look-*, film-*, face* or blink-* for its own, refused a
# folder holding one of them as "already a run", and deleted it under --force. A
# file this tool did not write is not its to remove, whatever it is called.
# The scene files a run leaves behind (only with --keep-scenes), by the same
# naming rule: the cleanup must not take the sheet or the measurements with them.
SCENE_FILE = re.compile(r"^face[0-9]+-[a-z]+-(day|night)\.json$")

RUN_FILE = re.compile(
    r"^(look|film)-[a-z]+-(day|night)\.png$"
    r"|^(face|blink)[0-9]+-[a-z]+-(day|night)(-(raw|film))?\.(png|json)$"
    r"|^(measurements|summary)\.txt$")


def holds_a_run(path):
    """True if this folder already carries what the mode writes.

    A run is not overwritten by accident: the folder a sheet was delivered in is
    evidence, and a second run with fewer candidates would silently shrink it.
    Only the tool's own files count - a folder that happens to hold a file called
    look-something, or a directory of that name, is not a run.
    """
    for f in os.listdir(path):
        p = os.path.join(path, f)
        if os.path.isfile(p) and RUN_FILE.match(f):
            return True
    return False


def clear_run(path):
    """Remove this mode's own files from a folder, and nothing else."""
    for f in os.listdir(path):
        p = os.path.join(path, f)
        if os.path.isfile(p) and RUN_FILE.match(f):
            os.unlink(p)


def plate_files():
    return {"landscape": os.path.join(ROOT, "generated",
                                      "mahbot-promo-1920x1080.mp4"),
            "portrait": os.path.join(ROOT, "generated",
                                     "mahbot-promo-1080x1920.mp4")}


FACE_TITLES = {
    "today": "TODAY'S FACE",
    "pale-ring": "PALE RING",
    "lens-core": "NO RING, LIT CENTRE",
    "core-rim": "LIT CENTRE + RIM",
    "pale-core": "PALE RING + CENTRE",
    "lit-ink": "AS 5, LIT BROWS AND MOUTH",
}

# What each candidate costs, in one line, with the number it is a cost of.
# Written as a template because these were prose once and drifted from the
# figures: row 3 was called the dimmest eye when it is the brightest against the
# face, and the ink ring was called a socket on a night sheet where it measures
# +5. A cost that carries its own number cannot drift.
COSTS = {
    "today": "the only drawn contour of the six: edge {edge:+d} raw, {fedge:+d} "
             "in the film",
    "pale-ring": "a band of about 1.4 px with no ink in it and no centre behind "
                 "it: edge {edge:+d} raw, {fedge:+d} in the film",
    "lens-core": "the eye is the brightest lens of the six against the face "
                 "({lens:+d} raw, {flens:+d} in the film), so its boundary rests "
                 "on the body's own falloff",
    "core-rim": "the rim is a bright annulus round the eye: edge {fedge:+d} in "
                "the film, against {edge:+d} raw, and the widest-looking eye of "
                "the six",
    "pale-core": "two weak signals at once - a pale edge ({edge:+d} raw, "
                 "{fedge:+d} in the film) and a centre ({centre:+d} over its "
                 "body)",
    "lit-ink": "the brows and the mouth become the brightest marks on the face -"
               " brow {brow:+d}, mouth {mouth:+d}, against a lens at {lens:+d}",
}

# What the sheet says, in two parts: what carries the eye's edge, and whether it
# survives this plate's film. One line, in the font's own alphabet, with FAILED
# on every row that fails - the owner reads the sheet, so a failing face says so
# where he is looking.
SHORT_VERDICT = {
    ("contour", "reads"): "INK RING - SOCKET",
    ("contour", "centre"): "INK RING - SOCKET",
    ("contour", "plate"): "INK RING - PLATE ONLY",
    ("contour", "fail"): "INK RING - FAILED",
    ("bead", "reads"): "BEAD - READS",
    ("bead", "centre"): "BEAD + CORE - READS",
    ("bead", "plate"): "BEAD - PLATE ONLY",
    ("bead", "fail"): "BEAD - FAILED",
    ("rim", "reads"): "LIGHT RIM - READS",
    ("rim", "centre"): "LIGHT RIM + CORE - READS",
    ("rim", "plate"): "LIGHT RIM - PLATE ONLY",
    ("rim", "fail"): "LIGHT RIM - FAILED",
    ("body", "reads"): "LENS EDGE - READS",
    ("body", "centre"): "LIT CENTRE - READS",
    ("body", "plate"): "LIT CENTRE - PLATE ONLY",
    ("body", "fail"): "NO EDGE - FAILED",
}

# A reading is called from the raw plate, where the numbers are the renderer's
# own and not a model's; `err` belongs to the film column alone.
READ_TOL = 3.0


def describe_traits(t):
    """What the row is made of, in the file's words, beside its verdict."""
    bits = [{"ink": "an ink seat round the eye",
             "pale": "a pale seat round the eye",
             None: "no seat round the eye"}[t["ring"]]]
    if t["core"]:
        bits.append("a core in the lens's own vertex colours")
    if t["rim"]:
        bits.append("a lit rim on the lens's edge")
    bits.append("brows and mouth in ink" if t["ink"]
                else "brows and mouth of light")
    return "; ".join(bits)


def edge_kind(prof, fprof, err, traits, core_thr):
    """What the row's edge is made of, and what this plate does with it.

    Two questions, answered separately, because they fail separately.

    WHAT IT IS, from the scene the row rendered (`traits`): a DRAWN CONTOUR (a
    seat in ink), a BEAD (the seat is the face's own pale colour - a boundary,
    one side catching light and the other in its own groove, but a relief and not
    a line), a RING OF LIGHT (no seat; the lens's own edge is drawn bright), or
    THE LENS'S OWN BODY.

    WHAT THE PLATE DOES WITH IT: the edge clears the model's error by MARGIN
    (`reads`), or it does not but the eye's centre does (`centre`), or neither
    clears the film while the plate itself shows the eye - `plate`, which means
    "unproven in the film", not "failed" - or nothing does (`fail`). Only a
    centre, or an ink contour that closes on the plate, can be `plate`: a bead
    the plate shows is a relief, and a relief is not an edge the film reads, so
    a bead under the margin is failed and not excused.

    A row with no core can never be carried by its centre: what a no-core row
    measures there is the glow's own gradient, and the sheet prints what that is
    on each plate so the two cannot be confused.
    """
    if traits["ring"] == "ink":
        kind = "contour"
    elif traits["ring"] == "pale":
        kind = "bead"
    elif traits["rim"]:
        kind = "rim"
    else:
        kind = "body"
    thr = err * MARGIN
    if abs(fprof["edge_face"]) >= thr:
        status = "reads"
    elif traits["core"] and fprof["centre_body"] >= thr:
        status = "centre"
    elif traits["core"] and prof["centre_body"] >= core_thr:
        # The plate shows a centre the film model cannot confirm: what is
        # unproven is the film, not the face.
        status = "plate"
    elif kind == "contour" and abs(prof["edge_face"]) >= RAW_EDGE:
        # The ink closes on the plate and the film model cannot confirm it.
        status = "plate"
    else:
        # A bead whose film figure is under the margin is a failed candidate:
        # the plate showing a relief is not the eye getting an edge, and the
        # delivered size is where this row has to work.
        status = "fail"
    return kind, status


def edge_verdict(prof, fprof, err, traits, core_thr):
    """The same answer as one sentence, with the figures it rests on.

    It never says the eye has no boundary: a bead is a boundary and a bare lens
    is a boundary. What a bead does not do is read as a line, and the two are
    said separately because they are different failures.
    """
    kind, status = edge_kind(prof, fprof, err, traits, core_thr)
    lo, hi = r0(prof.get("edge_lo", 0)), r0(prof.get("edge_hi", 0))
    fe = r0(prof["edge_face"])
    film = mark(fprof["edge_face"], err)
    c, fc = r0(prof["centre_body"]), r0(fprof["centre_body"])
    thr = r0(err * MARGIN)
    if kind == "contour":
        if hi < 0:
            head = ("a drawn contour all the way round (%+d..%+d): the ink is an "
                    "edge, and an edge round a lighter area is an opening - the "
                    "socket reading" % (lo, hi))
        elif lo <= -READ_TOL:
            head = ("the row is an ink ring, and on this plate it does not close "
                    "(%+d..%+d round the circle): dark on one side and lit on the "
                    "other, so it reads as a relief and not as a contour"
                    % (lo, hi))
        else:
            head = ("the row is an ink ring, and on this plate it shows nowhere at "
                    "all (%+d..%+d round the circle): the face beside it is as dark "
                    "as the ink" % (lo, hi))
    elif kind == "bead":
        head = ("the eye's edge is a bead - %+d on its shaded side, %+d on its "
                "lit one - so it reads as a relief and not as a line"
                % (lo, hi))
    elif kind == "rim":
        head = ("light all the way round (%+d..%+d): the boundary is a ring of "
                "light, not ink" % (lo, hi))
    else:
        head = ("the edge is the lens's own body against the face: no ring, no "
                "line drawn on it (%+d over the face at the eye's edge)" % fe)
    if status == "reads":
        return head + ("; and it clears the model's +-%.0f by a quarter in the "
                       "film, at %s" % (err, film))
    if status == "centre":
        return head + ("; %s in the film, short of the %d that would count, and "
                       "its centre (%+d) clears that line and carries the eye"
                       % (film, thr, fc))
    if status == "plate":
        shown = ("its centre (%+d raw)" % c) if traits["core"] \
            else ("its edge (%+d raw)" % fe)
        return head + ("; %s in the film, short of the %d that would count, and "
                       "nothing in the film carries the eye instead: %s shows it "
                       "on the plate, so what is unproven here is the film, not "
                       "the face" % (film, thr, shown))
    return head + ("; %s in the film, short of the %d that would count, and "
                   "nothing on this plate carries the eye either%s - failed"
                   % (film, thr, "" if traits["core"] else " - no core, so the "
                      "glow is all the centre it has"))


def run_plate(vork, cut, state, out_dir, glow, faces, table, summary):
    """One plate: the anchor, then a row per candidate, then the sheet."""
    p = PLATES[(cut, state)]
    win = plate_window(state)
    at = round(p["at_abs"] - (win[0] if win else 0.0), 4)
    ft = film_time(state, p["at_abs"])
    fw, fh = p["res"]
    samples, seed = p.get("samples", SAMPLES), p["seed"]
    cw, ch = CROP[cut]
    fcw, fch = FACE[cut]
    tmp = tempfile.mkdtemp(prefix="look-")
    try:
        # The anchor: the shipped face, built by the canonical command - no
        # --face and no --lens-glow, so "the shipped face" is not a flag's
        # default. Its md5 is what says the film panel's base is the face the
        # delivered film actually shows.
        canon = build(cut, state, 0.0, os.path.join(tmp, "canonical.json"),
                      window=None if state == "day" else night_window())
        shipped = os.path.join(SCENES, "shot1080%s%s.json"
                               % ("" if cut == "landscape" else "-vertical",
                                  "" if state == "day" else "-night"))
        same = (os.path.exists(shipped)
                and json.load(open(shipped)) == json.load(open(canon)))
        table.append("\n== %s %s: the anchor scene %s the shipped %s "
                     "(md5 of the shipped file %s)"
                     % (cut, state, "IS" if same else "DIFFERS FROM",
                        os.path.basename(shipped),
                        md5_of(shipped) if os.path.exists(shipped) else "?"))
        if not same:
            raise SystemExit("%s %s: the anchor is not the shipped face - the "
                             "scene it built differs from %s, so no row on this "
                             "sheet would be a change to the film's own face"
                             % (cut, state, os.path.basename(shipped)))
        # The scenes the sheet is rendered from. On the night plate this is the
        # widened window, so it is a second build of the same materials; on the
        # day plate it is the canonical scene itself.
        anchor_src = canon
        if win and win != [round(v, 4) for v in night_window()]:
            anchor_src = build(cut, state, 0.0,
                               os.path.join(tmp, "anchor.json"), window=win)
        film_png = film_frame(plate_files()[cut], ft,
                              os.path.join(out_dir, "film-%s-%s.png" % (cut, state)))
        _, _, film_rows = read_png_bytes(film_png)
        vork.open(anchor_src)
        v0 = vork.ask([{"node": "assistHeadShell", "read": "screen",
                        "at": [at]}])[0][0]["box"]
        x0 = int(round((v0[0] + v0[2]) / 2.0 - cw / 2.0))
        y0 = int(round((v0[1] + v0[3]) / 2.0 - ch / 2.0))
        x0 = max(0, min(fw - cw, x0))
        y0 = max(0, min(fh - ch, y0))
        view0 = camera_view(vork, anchor_src, at)
        # The station bots' eyes do not change with the face, and they are
        # outside the face crop, so they are measured once per plate on the
        # delivered film's own frame - the domain the owner judges.
        names_all = list(EYES_HERO) + list(STATIONS)
        boxes_full = ask_boxes(vork, names_all, at)
        centres_full = {}
        for n in names_all:
            m = vork.ask([{"node": n, "read": "transform", "at": [at]}])[0][0]
            q = project_px(m[12:15], view0, fw, fh)
            if q:
                centres_full[n] = q
        dy = PLATE_DY[cut]
        film_boxes = {n: ([b[0], b[1] + dy, b[2], b[3] + dy] if b else None)
                      for n, b in boxes_full.items()}
        film_centres = {n: (c[0], c[1] + dy) for n, c in centres_full.items()}
        film_st = eye_brightness(film_rows, fw, fh, film_boxes, film_centres,
                                 STATIONS)
        st_p90 = sorted(v["p90"] for v in film_st.values())
        # The anchor crop, and the crop camera fitted once for the plate.
        anchor = os.path.join(tmp, "anchor.json")
        js = json.load(open(anchor_src))
        crop_camera(js, x0, y0, cw, ch)
        remap_compositor(js, fw, fh, x0, y0, cw, ch)
        with open(anchor, "w") as fh_:
            json.dump(js, fh_)
        target = ((v0[0] + v0[2]) / 2.0 - x0, (v0[1] + v0[3]) / 2.0 - y0)
        fix, resp, res = fit_crop(vork, anchor, v0, target, at)
        table.append("   crop fitted: sensor x%.4f, shift %+.4f/%+.4f, response "
                     "%.0f/%.0f px per unit, head box residual %+.2f/%+.2f px"
                     % (fix["scale"], fix["dx"], fix["dy"], resp[0], resp[1],
                        res[0], res[1]))
        vork.open(anchor)
        buf, wall = vork.render(at, cw, ch, seed, samples)
        base_rows = rgba_to_rows(buf, cw, ch)
        base_field = tone_curve(film_rows, base_rows, x0, y0, cut)
        res_bins = model_residual(film_rows, base_rows, x0, y0, cut, base_field)
        err = max(b[3] for b in res_bins) if res_bins else 0.0
        view = camera_view(vork, anchor, at)
        bc = vork.ask([{"node": "assistHeadShell", "read": "screen",
                        "at": [at]}])[0][0]["box"]
        perr = ((bc[0] + bc[2]) / 2.0 - (v0[0] + v0[2]) / 2.0 + x0,
                (bc[1] + bc[3]) / 2.0 - (v0[1] + v0[3]) / 2.0 + y0)
        # The eye's geometry, the face band and the crop's own frame, once for
        # the plate: the head does not change between candidates, only the
        # materials do. The anchor's own numbers are read here too, because a
        # row is only meaningful beside the face it is a change to: the shipped
        # face is the zero the centre is read against.
        radii, full = eye_radii(vork, anchor, view, (fw, fh), EYES_HERO[0], at)
        if not radii:
            raise SystemExit("the eye %s did not project in %s"
                             % (EYES_HERO[0], anchor))
        centre = (full[0] - x0, full[1] - y0)
        head_px = ((v0[0] + v0[2]) / 2.0 - x0, (v0[1] + v0[3]) / 2.0 - y0)
        skip = (math.atan2(head_px[1] - centre[1],
                           head_px[0] - centre[0]) % (2.0 * math.pi),
                math.radians(55.0))
        fx0 = max(0, min(cw - fcw, cw // 2 - fcw // 2))
        fy0 = max(0, min(ch - fch, ch // 2 - fch // 2))
        fcentre = (centre[0] - fx0, centre[1] - fy0)
        anchor_prof = eye_profile(base_rows, cw, ch, centre, radii, skip)
        anchor_filmc = crop_rows(film_rows, fx0, fy0, fcw, fch)
        anchor_fprof = eye_profile(anchor_filmc, fcw, fch, fcentre, radii, skip)
        if not anchor_prof or not anchor_fprof:
            raise SystemExit("the anchor's eye bands fell off %s" % anchor)
        table.append("   the shipped face, the zero every row is read against: "
                     "edge %+.1f, lens %+.1f, centre %+.1f raw; edge %+.1f, "
                     "centre %+.1f film"
                     % (anchor_prof["edge_face"], anchor_prof["body_face"],
                        anchor_prof["centre_body"],
                        anchor_fprof["edge_face"],
                        anchor_fprof["centre_body"]))
        # The brows and the mouth: geometry does not change with the face, so
        # the boxes are asked once and printed, because a feature measured
        # through a box that is not on it is worse than no measure at all.
        fboxes = ask_boxes(vork, BROWS + MOUTH, at)
        table.append("   the brows and the mouth, crop px: " + ", ".join(
            "%s %d,%d-%d,%d" % (n.replace("assistHead", ""), b[0], b[1],
                                b[2], b[3])
            for n, b in fboxes.items() if b))
        table.append("   crop %dx%d at (%d,%d); projection error %+.2f/%+.2f px; "
                     "anchor rendered in %.1f s at %s, %d samples, seed %d"
                     % (cw, ch, x0, y0, perr[0], perr[1], wall, PROFILE,
                        samples, seed))
        for b, n, mean, p95 in res_bins:
            table.append("   film model residual, raw luma %3d-%3d: n %5d mean "
                         "%+5.2f p95 %+5.2f" % (b, b + 31, n, mean, p95))
        table.append("   film model error used here: %+.1f luma (the worst "
                     "bin's p95)" % err)
        table.append("   the film's own curve, raw luma -> film luma: " + ", ".join(
            "%d->%.0f" % (v, curve_at(base_field, v))
            for v in (32, 64, 96, 128, 160, 192, 224, 248)))
        # The plate file is its own clip, and the night clip starts at the night
        # beat, so its own time for this moment is the plate-relative one.
        pt = p["at_abs"] - (timings()["plate"]["night"]["start"]
                            if state == "night" else 0.0)
        png = film_frame(plate_path(cut, state), pt,
                         os.path.join(tmp, "plate-%s-%s.png" % (cut, state)))
        _, _, plate_rows = read_png_bytes(png)
        delta = plate_delta(plate_rows, base_rows, cut, x0, y0)
        table.append("   the anchor crop against the delivered plate's own "
                     "frame, over the face: mean %+.2f, p5/p95 %+.2f/%+.2f luma "
                     "- renderer change, encode and bloom together" % delta)
        # The blink moment is the same on every row: the animation does not
        # change with the face, so it is read once from the anchor.
        blink = blink_moment(anchor_src, EYES_HERO[0], at)
        if not blink:
            raise SystemExit("%s: the hero's eye has no blink track, so a "
                             "centre's behaviour on the lid cannot be shown"
                             % os.path.basename(canon))
        tb, open_at = blink
        table.append("   mid-blink at %.3f s (the eye %.0f%% open), %.2f s "
                     "before the plate's moment" % (tb, open_at * 100, at - tb))
        recs = []
        for name in faces:
            # The row's number is the candidate's own number in the menu, not its
            # place in this run: a subset sheet that renumbered its rows would
            # make a number read off it pick a different face.
            i = FACES.index(name) + 1
            scene = os.path.join(out_dir, "face%d-%s-%s.json" % (i, cut, state))
            build(cut, state, glow, scene, face=name, window=win)
            js = json.load(open(scene))
            crop_camera(js, x0, y0, cw, ch, fix)
            remap_compositor(js, fw, fh, x0, y0, cw, ch)
            with open(scene, "w") as sfh:
                json.dump(js, sfh)
            vork.open(scene)
            buf, wall = vork.render(at, cw, ch, seed, samples)
            rows = rgba_to_rows(buf, cw, ch)
            # The eye's geometry, the face band and the crop's frame are the
            # anchor's: only the materials differ between rows.
            prof = eye_profile(rows, cw, ch, centre, radii, skip)
            if not prof:
                raise SystemExit("the eye's bands fell off %s" % scene)
            # The face panel, the film panel, and the eyes at 4x.
            rawc = crop_rows(rows, fx0, fy0, fcw, fch)
            panel = film_panel(film_rows, base_rows, rows, x0, y0, cut,
                               base_field)
            filmc = crop_rows(panel, fx0, fy0, fcw, fch)
            fprof = eye_profile(filmc, fcw, fch, fcentre, radii, skip)
            # The brows and the mouth, which the sixth candidate is about. The
            # boxes are the anchor's (asked once per plate, above) in the crop's
            # pixels, and the film crop is the same box moved by fx0/fy0.
            feat = feature_light(rows, cw, ch, fboxes, BROWS + MOUTH,
                                 prof["face"])
            ffeat = feature_light(filmc, fcw, fch,
                                  {n: ([b[0] - fx0, b[1] - fy0,
                                        b[2] - fx0, b[3] - fy0] if b else None)
                                   for n, b in fboxes.items()},
                                  BROWS + MOUTH, fprof["face"])
            # The eye's own parts: what the blink squashes, and which of them
            # carry a colour of their own. Whether the eye keeps a seat round it
            # is structure too, and face_traits() reads it with the seat's
            # material, so the verdict never has to guess it from the light.
            parts, colour = eye_parts(scene, EYES_HERO[0])
            mid = (centre[0], centre[1])
            zoom = zoom_rows(rows, mid[0], mid[1], cut)
            zoom_film = zoom_rows(panel, mid[0], mid[1], cut)
            # The blink: the same crop camera, the same scene, another moment.
            vork.open(scene)
            buf, _ = vork.render(tb, cw, ch, seed, samples)
            brows = rgba_to_rows(buf, cw, ch)
            bradii, bfull = eye_radii(vork, scene, view, (fw, fh),
                                      EYES_HERO[0], tb)
            bcentre = ((bfull[0] - x0, bfull[1] - y0) if bfull else centre)
            blinkz = zoom_rows(brows, bcentre[0], bcentre[1], cut)
            half = sorted(r for r in (radii or []) if r)[len(radii) // 2]
            # The bright part of the eye at mid-blink, boxed, as information:
            # a centre that squashes with the lid shows as a dash. It is not a
            # verdict - at mid-blink the squashed lens and the skull round it are
            # the same value, so no luma test can tell the eye from the face
            # there. What proves the centre closes is the scene itself, below.
            c0 = centre_luma(brows, cw, ch, bcentre)
            shape = core_shape(brows, cw, ch, bcentre, half, half * open_at,
                               c0 - 5.0)
            write_png(os.path.join(out_dir, "face%d-%s-%s-raw.png"
                                   % (i, cut, state)), fcw, fch, rawc)
            write_png(os.path.join(out_dir, "face%d-%s-%s-film.png"
                                   % (i, cut, state)), fcw, fch, filmc)
            write_png(os.path.join(out_dir, "blink%d-%s-%s.png"
                                   % (i, cut, state)), ZOOM[cut][0] * ZOOM_SCALE,
                      ZOOM[cut][1] * ZOOM_SCALE, blinkz)
            eye_h = 2.0 * half * open_at
            # What the row is made of, read from the scene it just rendered: the
            # seat's material, the lens's own vertex colours, the brows' and the
            # mouth's emission. The verdict rests on this, not on the light.
            traits = face_traits(scene)
            pre = [
                "   %d %-10s raw: edge %+6.1f (%+d..%+d round the circle)  lens "
                "%+6.1f  centre %+6.1f (the shipped face %+6.1f)  (centre %.0f, "
                "body %.0f, face %.0f, edge %.0f)  rendered %.1f s"
                % (i, name, prof["edge_face"], round(prof.get("edge_lo", 0)),
                   round(prof.get("edge_hi", 0)), prof["body_face"],
                   prof["centre_body"], anchor_prof["centre_body"],
                   prof["centre"], prof["body"], prof["face"], prof["edge"],
                   wall),
                "   %-12s film: edge %s  lens %s  centre %s  (centre %.0f, body "
                "%.0f, face %.0f, edge %.0f)"
                % ("", mark(fprof["edge_face"], err),
                   mark(fprof["body_face"], err),
                   mark(fprof["centre_body"], err),
                   fprof["centre"], fprof["body"], fprof["face"],
                   fprof["edge"]),
                "   %-12s brow %s  mouth %s  median over the face (p90 %s/%s); "
                "film %s/%s (p90 %s/%s)"
                % ("", num(feat_pair(feat, BROWS)), num(feat_pair(feat, MOUTH)),
                   num(feat_pair(feat, BROWS, "hot")),
                   num(feat_pair(feat, MOUTH, "hot")),
                   num(feat_pair(ffeat, BROWS)), num(feat_pair(ffeat, MOUTH)),
                   num(feat_pair(ffeat, BROWS, "hot")),
                   num(feat_pair(ffeat, MOUTH, "hot"))),
            ]
            post = [
                "   %-12s cost: %s" % ("", COSTS[name].format(**{
                    "edge": r0(prof["edge_face"]),
                    "fedge": r0(fprof["edge_face"]),
                    "lens": r0(prof["body_face"]),
                    "flens": r0(fprof["body_face"]),
                    "centre": r0(prof["centre_body"]),
                    "brow": r0(feat_pair(feat, BROWS) or 0),
                    "mouth": r0(feat_pair(feat, MOUTH) or 0)})),
                "   %-12s profile: %s" % ("", " ".join(
                    "%.0f" % v if v is not None else "?" for v in
                    radial_table(rows, cw, ch, centre, radii))),
                "   %-12s blink at %.3f s: the bright part of the eye is %s "
                "inside an eye %.0f px tall"
                % ("", tb, "%dx%d px" % shape if shape else "nothing", eye_h),
                "   %-12s eye node: %s; %s carries its own vertex colour, so the "
                "centre is part of the lens the blink squashes"
                % ("", ", ".join(p.replace("assistHeadEye-1", "") for p in parts),
                   ", ".join(c.replace("assistHeadEye-1", "") for c in colour)
                   or "nothing"),
                "   %-12s eye: %.1f mm radius, %.1f px on this plate, %.1f px "
                "off the head's centre"
                % ("", eye_rim(scene, EYES_HERO[0])[0] * 1000.0, half,
                   math.hypot(centre[0] - cw / 2.0, centre[1] - ch / 2.0)),
            ]
            recs.append({"i": i, "name": name, "prof": prof, "fprof": fprof,
                         "traits": traits, "feat": feat, "pre": pre, "post": post,
                         "imgs": (rawc, filmc, zoom, zoom_film, blinkz)})
        # A row with no core cannot be carried by its centre: what it measures
        # there is the glow's own gradient, +16 by day and +20 at night. So the
        # floor a real centre has to clear is measured on this plate, not written
        # down as a range - a fixed range is what let the ink ring be called a
        # carrying centre at night.
        no_core = [r["prof"]["centre_body"] for r in recs
                   if not r["traits"]["core"]]
        core_thr = (max(no_core) + 5.0) if no_core else \
            (anchor_prof["centre_body"] + 20.0)
        table.append(
            "   a centre the glow cannot buy: %+.1f raw or more (the rows with no "
            "core measure %s%s)"
            % (core_thr,
               "%+.1f..%+.1f" % (min(no_core), max(no_core)) if no_core
               else "nothing on this run",
               "; +5 on the highest" if no_core else ""))
        rows_data = []
        for r in recs:
            prof, fprof, feat = r["prof"], r["fprof"], r["feat"]
            kind, status = edge_kind(prof, fprof, err, r["traits"], core_thr)
            table.extend(r["pre"])
            table.append("   %-12s made of: %s"
                         % ("", describe_traits(r["traits"])))
            table.append("   %-12s reads: %s"
                         % ("", edge_verdict(prof, fprof, err, r["traits"],
                                             core_thr)))
            table.extend(r["post"])
            # Two lines: what the face is, and what carries its eye's edge and
            # whether that survives this plate's film. A row that fails says
            # FAILED here, where the owner is looking - that is the one thing on
            # the sheet that is not negotiable.
            label = [
                "%d %s" % (r["i"], FACE_TITLES.get(r["name"], r["name"].upper())),
                SHORT_VERDICT[(kind, status)],
            ]
            rows_data.append((label, r["imgs"]))
            summary.append("%s %s %d %-10s %-7s %-6s edge %+d film %+d centre %+d "
                           "film %+d brow %+d mouth %+d"
                           % (cut, state, r["i"], r["name"], kind, status,
                              r0(prof["edge_face"]), r0(fprof["edge_face"]),
                              r0(prof["centre_body"]), r0(fprof["centre_body"]),
                              r0(feat_pair(feat, BROWS) or 0),
                              r0(feat_pair(feat, MOUTH) or 0)))
        table.append("   station eyes p90 %.0f-%.0f in the film"
                     % (st_p90[0], st_p90[-1]))
        # Two lines of title, and nothing else: the sheet is for the eyes. Every
        # figure, margin, error and table lives in measurements.txt, where a
        # person can read it and nobody has to set it in a bitmap font.
        head = [
            "HERO FACE - %s %s - PLATE %.1f S"
            % (cut.upper(), state.upper(), p["at_abs"]),
            ("ONE GLOW (%g) ON EVERY ROW. PICK ONE NUMBER." % glow)
            if len(faces) == len(FACES) else
            ("THIS RUN SHOWS %d OF THE SIX. THE ROW NUMBERS ARE THE MENU'S."
             % len(faces)),
        ]
        out = os.path.join(out_dir, "look-%s-%s.png" % (cut, state))
        sw, sh = sheet(out, cut, head, rows_data)
        print("%s  %dx%d  %d candidate(s)" % (out, sw, sh, len(faces)))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True,
                    help="a NEW folder for this run; a folder that already "
                         "holds one is refused unless --force")
    ap.add_argument("--glow", default="1.0", metavar="G",
                    help="the one lens glow every row carries (default 1.0): the "
                         "rows differ by design, never by brightness")
    ap.add_argument("--face", default=None, metavar="NAMES",
                    help="the candidates to render, comma separated; all six by "
                         "default. " + ", ".join(FACES))
    ap.add_argument("--only", default=None, metavar="CUT-STATE",
                    help="one plate only, e.g. portrait-day")
    ap.add_argument("--keep-scenes", action="store_true",
                    help="leave the generated scenes in the output folder")
    ap.add_argument("--force", action="store_true",
                    help="write into a folder that already holds a run, "
                         "overwriting it")
    a = ap.parse_args()
    try:
        glow = float(a.glow)
    except ValueError:
        raise SystemExit("--glow takes one number, the glow every row carries - "
                         "got %r. A list is the old ladder: the rows of this "
                         "sheet differ by design, not by brightness." % a.glow)
    if not math.isfinite(glow):
        # `float("nan")` and `float("inf")` parse, compare false against every
        # bound below and would be forwarded into the lens's vertex colours,
        # where a NaN poisons the whole mesh instead of failing here.
        raise SystemExit("--glow takes a finite number, got %r - it becomes a "
                         "vertex colour of the lens, and a NaN there has no "
                         "meaning" % a.glow)
    if glow < 0:
        raise SystemExit("a glow level cannot be negative - 0 is the shipped "
                         "face and below it the lens would render darker than "
                         "it ships")
    faces = [f.strip() for f in a.face.split(",") if f.strip()] if a.face \
        else list(FACES)
    for f in faces:
        if f not in FACES:
            raise SystemExit("no candidate called %r; try one of %s"
                             % (f, ", ".join(FACES)))
    if len(set(faces)) != len(faces):
        # Two rows for one face would share a number and a file name, and the
        # menu would read "2 OF THE SIX (1, 1)".
        dup = sorted({f for f in faces if faces.count(f) > 1})
        raise SystemExit("--face names %s twice; each candidate is one row, so "
                         "give each name once" % ", ".join(dup))
    plates = list(PLATES)
    if a.only:
        want = tuple(a.only.split("-"))
        if want not in PLATES:
            raise SystemExit("--only takes one of "
                             + ", ".join("%s-%s" % cs for cs in PLATES))
        plates = [want]
    if os.path.exists(a.out) and not os.path.isdir(a.out):
        raise SystemExit("%s is a file, not a folder: --out takes a new folder "
                         "for this run, and the sheet is written into it" % a.out)
    films = plate_files()
    for cut, film in films.items():
        if not os.path.exists(film):
            raise SystemExit(f"{film}: the delivered film this mode builds its "
                             f"film panel from is not there")
    os.makedirs(a.out, exist_ok=True)
    if holds_a_run(a.out):
        if not a.force:
            raise SystemExit("%s already holds a run (look-*.png, face*.png or "
                             "measurements.txt); give a new folder, or pass "
                             "--force to overwrite it" % a.out)
        # --force replaces the run, it does not merge with it: a previous run's
        # files would otherwise sit beside this one's and be read as its.
        clear_run(a.out)
    tmp = tempfile.mkdtemp(prefix="look-")
    vork = Vork()
    summary = []
    table = ["# hero face look mode - vork %s, %s, the plate's own samples"
             % (vork.hello.get("vork", "?"), PROFILE),
             "# candidates: " + ", ".join(faces),
             "# one glow on every row: %g" % glow,
             "# rows are numbered by the candidate menu, not by this run's order",
             "# this file carries every figure; the sheet carries none",
             "# the sheet's one line per row is the verdict: what carries the "
             "eye's edge, and whether it survives the film",
             "# ! marks a film number that does not clear the model's error by "
             "a quarter (x%g): it proves nothing at this precision" % MARGIN,
             "# centre is the eye's centre minus its body, and carries the "
             "lens's curvature: read it against the shipped face's value, "
             "printed with each plate"]
    try:
        for cut, state in plates:
            run_plate(vork, cut, state, a.out, glow, faces, table, summary)
    finally:
        vork.close()
        if not a.keep_scenes:
            # Only this mode's own scene files: the folder is one the caller
            # named, and a file this tool did not write is not its to delete.
            for f in os.listdir(a.out):
                p = os.path.join(a.out, f)
                if os.path.isfile(p) and SCENE_FILE.match(f):
                    os.unlink(p)
        shutil.rmtree(tmp, ignore_errors=True)
    with open(os.path.join(a.out, "measurements.txt"), "w") as fh:
        fh.write("\n".join(table) + "\n")
    # The sheet's own figures as one machine-readable table: every report of this
    # round quoted cells that disagreed with the sheet, and a table copied from
    # the sheet cannot.
    with open(os.path.join(a.out, "summary.txt"), "w") as fh:
        fh.write("# cut state row candidate kind status edge film_edge "
                 "centre film_centre brow mouth\n")
        fh.write("\n".join(summary) + "\n")
    print("wrote measurements.txt and summary.txt to %s" % a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())

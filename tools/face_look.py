#!/usr/bin/env python3
"""The fast look mode: the hero's face as the film shows it, in seconds.

Builds the scene at the glow level asked for, renders a 1:1 CROP of the head
through the scene's own camera - the sensor is scaled with the resolution and
`shift` moves the frustum, so the crop is the same projection at the same pixel
scale, cut out - and lays it beside the same crop as the delivered film shows
it. Renders come back over `vork session`, so the shader install and the open
scene are paid once for a whole run.

    python3 tools/face_look.py --out generated/look-v101 --glow 0
    python3 tools/face_look.py --out generated/glow-v101 --glow 0,1,2,3
    python3 tools/face_look.py --out /tmp/try --glow 0 --only landscape-day

One row per level on look-<cut>-<state>.png, five columns cut from the same box:
the plate's 1:1 crop, the same crop as the film shows it, then both of those at
4x. Level 0 is the shipped face and the mode checks that against the scene in
assets/promo-bots/. The film panel is the delivered film's own frame at that
moment plus the level's difference from level 0, carried through the film's own
tone curve; its residual is printed by luma bin.

The sheet carries the ring's separation in both domains - on the crop and on the
film panel - and the margin between the lens and the station bots' eyes measured
on one frame, both in the film, because that is the domain the owner judges and
mixing the two makes the cap read wrong. It also prints what this crop measures
against the delivered plate's own frame: the renderer changed after the plates
were shot, and a level compared against a face that no longer exists would be
worse than no sheet.

What it cannot judge: the bloom is resolution-relative, so a crop's halo is a
couple of luma tighter than the full frame's, and anything outside the head is
not in the picture at all. --frame adds a whole frame at quarter scale as
context only.

Measurements, per level, in the crop's own pixels: the lens's P90 and mean luma,
the ring's band luma, the share of its circumference that separates and its
weakest 30 deg arc, and the station bots' eyes on the same basis (P90 inside the
node's box) for comparison. measurements.txt carries all of it, the film model's
residual and the crop's own fitting error.
"""
import argparse
import hashlib
import json
import math
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCENES = os.path.join(ROOT, "assets", "promo-bots")

# The four plates, each at its own delivery settings: the landscape day plate is
# the only one at samples 12 / seed 4, the other three at 8 / 0. This mode
# renders all four at SAMPLES, which measured the same as 12 on this scene.
PLATES = {
    ("landscape", "day"): {"res": (1920, 1080), "at": 5.0, "seed": 4},
    ("portrait", "day"): {"res": (1080, 1920), "at": 5.0, "seed": 0},
    ("landscape", "night"): {"res": (1920, 1080), "at": 2.0, "seed": 0},
    ("portrait", "night"): {"res": (1080, 1920), "at": 2.0, "seed": 0},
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
# The delivered plates were rendered by the path profile; the installed default
# is now a raster one that reproduces the picture worse. Pinned, never defaulted.
PROFILE = "std/path"
# A lens-to-station-eye margin under this is inside the film model's own
# residual (p95 4-15 luma by bin, printed per plate in measurements.txt), so it
# does not show the lens is below the station eyes and the sheet marks it.
THIN = 10.0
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

    def render(self, at, w, h, seed):
        rep, pix = self.req(op="render", out={"reply": "rgba8"}, at=at,
                            profile=PROFILE,
                            set={"samples": SAMPLES, "denoise": True,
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
def build(cut, state, glow, out):
    """The generator's scene at `glow`, written as `out`.

    Level 0 is built by exactly the command the canonical scene is built by: no
    --lens-glow flag at all, so "the shipped face" is not a flag's default.
    """
    p = PLATES[(cut, state)]
    cmd = [sys.executable, os.path.join(SCENES, "build_scene.py"),
           "--layout", cut, "--res", "%dx%d" % p["res"], "--state", state]
    if state == "night":
        cmd += ["--window"] + ["%g" % v for v in night_window()]
    if glow:
        cmd += ["--lens-glow", "%g" % glow]
    cmd += ["--out", out, "--compact"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"build {cut} {state} glow {glow} failed:\n"
                         f"{r.stdout[-1500:]}{r.stderr[-1500:]}")
    return out


def timings():
    with open(os.path.join(ROOT, "timings.json")) as fh:
        return json.load(fh)


def night_window():
    return [float(v) for v in timings()["plate"]["night"]["render_window"]]


def film_time(state, at):
    """The delivered film's own time for a plate moment."""
    if state == "night":
        return timings()["plate"]["night"]["start"] + at
    return at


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


def local_to_world(m, p):
    return [m[12 + i] + m[i] * p[0] + m[4 + i] * p[1] + m[8 + i] * p[2]
            for i in range(3)]


def ring_spec(scene_path, eye):
    """(inner, outer, z) of the ring round an eye, read from the scene itself."""
    js = json.load(open(scene_path))
    stack = list(js.get("nodes", []))
    node = None
    while stack:
        n = stack.pop()
        if n.get("name") == eye:
            node = n
            break
        stack.extend(n.get("children", []))
    if node:
        for c in node.get("children", []):
            g = c.get("geometry") or {}
            if g.get("std") == "torus":
                r, t = float(g["radius"]), float(g["tube"])
                return r - t, r + t, float(c.get("translation", [0, 0, 0])[2])
    return None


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


REL_FRAC = 0.20


def band_measure(rows, w, h, centre, r_in, r_out, rin, rout):
    """The band's rendered darkness: equivalent width, darkest luma, share."""
    eqs, mins, seps, skulls, rels = [], [], [], [], []
    step = 0.25
    for deg in range(360):
        a = math.radians(deg)
        dx, dy = math.cos(a), math.sin(a)
        bi, bo = (rin[deg], rout[deg]) if rin and rin[deg] and rout[deg] \
            else (r_in, r_out)
        prof = []
        r = bi - 0.75
        while r <= bo + 2.5:
            v = bilinear(rows, w, h, centre[0] + dx * r, centre[1] + dy * r)
            if v is None:
                prof = []
                break
            prof.append((r, v))
            r += step
        if not prof:
            continue
        skull = sorted(v for rr, v in prof if rr >= bo + 1.0)
        if not skull:
            continue
        skull = skull[len(skull) // 2]
        band = [(rr, v) for rr, v in prof if bi - 0.5 <= rr <= bo + 1.5]
        mn = min(v for rr, v in band)
        if skull - mn < 8.0:
            eqs.append(0.0)
        else:
            area = sum(max(0.0, skull - v) for rr, v in band) * step
            eqs.append(area / (skull - mn))
        mins.append(mn)
        skulls.append(skull)
        seps.append(1 if mn < skull - 25.0 else 0)
        rels.append(1 if skull - mn >= REL_FRAC * skull else 0)
    if not mins:
        return None

    def med(v):
        s = sorted(v)
        return s[len(s) // 2]
    contrasts = [s - m for s, m in zip(skulls, mins)]
    return {"eq": med(eqs), "min": med(mins), "skull": med(skulls),
            "sep": sum(seps) / float(len(seps)),
            "rel": sum(rels) / float(len(rels)), "rays": len(mins),
            "weak": sorted(contrasts)[len(contrasts) // 10],
            "contrasts": contrasts}


def arcs(contrasts, width):
    """Median contrast per arc of `width` degrees, and the worst one."""
    n = max(1, int(round(360.0 / width)))
    out = []
    for i in range(n):
        a, b = i * len(contrasts) // n, (i + 1) * len(contrasts) // n
        chunk = sorted(contrasts[a:b])
        if chunk:
            out.append((i * width, chunk[len(chunk) // 2]))
    return out


def ring_stats(vork, scene_path, view, full_wh, rows, w, h, t, ox, oy, names):
    """Ring band luma, separation and worst arc, in an image cut from the frame.

    `ox, oy` is where the image's own (0,0) sits in the full frame, so the same
    function measures the raw crop and the film panel - two images of the same
    face at different places in the frame.
    """
    out = {}
    for n in names:
        spec = ring_spec(scene_path, n)
        if not spec:
            continue
        r_in, r_out, z = spec
        m = vork.ask([{"node": n, "read": "transform", "at": [t]}])[0][0]
        full = project_px(m[12:15], view, *full_wh)
        centre = (full[0] - ox, full[1] - oy)
        pin, pout = [], []
        for deg in range(72):
            th = 2.0 * math.pi * deg / 72.0
            for rad, acc in ((r_in, pin), (r_out, pout)):
                p = project_px(local_to_world(m, [rad * math.cos(th),
                                                  rad * math.sin(th), z]),
                               view, *full_wh)
                if p:
                    acc.append(math.hypot(p[0] - full[0], p[1] - full[1]))
        if not pin:
            continue
        rin, rout = sum(pin) / len(pin), sum(pout) / len(pout)
        rrin, rrout = ray_radii(m, view, full_wh[0], full_wh[1], full,
                                r_in, r_out, z)
        res = band_measure(rows, w, h, centre, rin, rout, rrin, rrout)
        if not res:
            continue
        prof = arcs(res["contrasts"], 30.0)
        deg, worst = min(prof, key=lambda p: p[1])
        out[n] = {"band": res["min"], "skull": res["skull"],
                  "contrast": res["skull"] - res["min"], "weak": res["weak"],
                  "sep": 100.0 * res["sep"], "rel": 100.0 * res["rel"],
                  "eq": res["eq"], "geom": rout - rin,
                  "worst_arc": worst, "worst_deg": deg}
    return out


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
    """Blits one line of the bitmap font, 1 px per dot scaled by `scale`."""
    ink_b = bytes(ink)
    for i, ch in enumerate(s.upper()):
        g = FONT.get(ch)
        if not g:
            continue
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
    """One sheet: a header, a column heading row, then one row per level.

    Five columns, the same box at every level: the plate's 1:1 crop, the same
    crop as the film shows it, then those two again at 4x, so the film's ring can
    be looked at as closely as the plate's. The width is what the columns need and
    nothing more - the header is set small enough to fit inside it.
    """
    cw, ch = FACE[cut]
    zw, zh = ZOOM[cut]
    zW, zH = zw * ZOOM_SCALE, zh * ZOOM_SCALE
    lab_w = 330
    gap, pad = 14, 18
    head_h = 32 * len(head) + 24
    row_h = max(ch, zH) + 24
    w = pad * 2 + lab_w + cw * 2 + zW * 2 + gap * 4
    h = pad * 2 + head_h + 30 + row_h * len(rows_data)
    canvas = [bytearray(bytes(BG) * w) for _ in range(h)]
    for i, line in enumerate(head):
        draw_text(canvas, pad, pad + i * 32, line, 2,
                  ACCENT if i == 0 else DIM)
    y = pad + head_h + 30
    xs = [pad, pad + lab_w + gap, pad + lab_w + cw + gap * 2,
          pad + lab_w + cw * 2 + gap * 3,
          pad + lab_w + cw * 2 + zW + gap * 4]
    for label, x in zip(("PLATE 1:1", "IN THE FILM 1:1",
                         "PLATE 4X - THE EYES", "FILM 4X - THE EYES"), xs[1:]):
        draw_text(canvas, x, y - 24, label, 2, DIM)
    for i, (label_lines, panels) in enumerate(rows_data):
        yy = y + i * row_h
        for k, line in enumerate(label_lines):
            draw_text(canvas, pad, yy + 8 + k * 30, line, 2,
                      ACCENT if k == 0 else INK if k < 5 else DIM)
        rawc, filmc, rawz, filmz = panels
        paste(canvas, xs[1], yy + (row_h - ch) // 2, rawc)
        paste(canvas, xs[2], yy + (row_h - ch) // 2, filmc)
        paste(canvas, xs[3], yy + (row_h - zH) // 2, rawz)
        paste(canvas, xs[4], yy + (row_h - zH) // 2, filmz)
    write_png(path, w, h, canvas)
    return w, h


# ---------------------------------------------------------------------------
def holds_a_run(path):
    """True if this folder already carries what the mode writes.

    A run is not overwritten by accident: the folder a sheet was delivered in is
    evidence, and a second run with fewer levels would silently shrink it.
    """
    for f in os.listdir(path):
        if f == "measurements.txt" or f.startswith(("look-", "film-", "level")):
            return True
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True,
                    help="a NEW folder for this run; a folder that already "
                         "holds one is refused unless --force")
    ap.add_argument("--glow", default="0",
                    help="lens glow gains, lowest first; 0 is the shipped face")
    ap.add_argument("--only", default=None, metavar="CUT-STATE",
                    help="one plate only, e.g. portrait-day")
    ap.add_argument("--frame", action="store_true",
                    help="also render the whole frame at 1/4 scale, as context "
                         "only - it is not the judged picture and it costs more "
                         "than the face crop")
    ap.add_argument("--keep-scenes", action="store_true",
                    help="leave the generated scenes in the output folder")
    ap.add_argument("--force", action="store_true",
                    help="write into a folder that already holds a run, "
                         "overwriting it")
    a = ap.parse_args()
    try:
        levels = [float(v) for v in a.glow.split(",") if v.strip()]
    except ValueError:
        raise SystemExit("--glow takes numbers separated by commas, e.g. "
                         "0,1,2,3 - got %r" % a.glow)
    if not levels or levels[0] != 0.0:
        raise SystemExit("the levels must start at 0: the shipped face is the "
                         "zero step, and a run without it has nothing to compare")
    if any(v < 0 for v in levels):
        raise SystemExit("a glow level cannot be negative - the shipped face is "
                         "0, and below it the lens would render darker than it "
                         "ships")
    if levels != sorted(set(levels)):
        raise SystemExit("the levels must rise, each once: got "
                         + ", ".join("%g" % v for v in levels))
    plates = list(PLATES)
    if a.only:
        want = tuple(a.only.split("-"))
        if want not in PLATES:
            raise SystemExit("--only takes one of "
                             + ", ".join("%s-%s" % cs for cs in PLATES))
        plates = [want]
    os.makedirs(a.out, exist_ok=True)
    if holds_a_run(a.out):
        if not a.force:
            raise SystemExit("%s already holds a run (look-*.png or "
                             "measurements.txt); give a new folder, or pass "
                             "--force to overwrite it" % a.out)
        # --force replaces the run, it does not merge with it: a previous run's
        # level files would otherwise sit beside this one's and be read as its.
        for f in os.listdir(a.out):
            if f == "measurements.txt" or f.startswith(("look-", "film-", "level")):
                os.unlink(os.path.join(a.out, f))
    films = {"landscape": os.path.join(ROOT, "generated",
                                       "mahbot-promo-1920x1080.mp4"),
             "portrait": os.path.join(ROOT, "generated",
                                      "mahbot-promo-1080x1920.mp4")}
    for cut, film in films.items():
        if not os.path.exists(film):
            raise SystemExit(f"{film}: the delivered film this mode builds its "
                             f"film panel from is not there")
    tmp = tempfile.mkdtemp(prefix="look-")
    vork = Vork()
    table = ["# hero face look mode - vork %s, %s, %d samples, denoise on"
             % (vork.hello.get("vork", "?"), PROFILE, SAMPLES),
             "# levels: " + ", ".join("%g" % g for g in levels)]
    try:
        for cut, state in plates:
            p = PLATES[(cut, state)]
            ft = film_time(state, p["at"])
            fw, fh = p["res"]
            # The canonical scene at level 0, exactly as ./build.sh builds it:
            # its md5 is what says this run's zero step is the shipped face.
            canon = build(cut, state, 0.0, os.path.join(tmp, "canonical.json"))
            canon_md5 = md5_of(canon)
            shipped = os.path.join(SCENES, "shot1080%s%s.json"
                                   % ("" if cut == "landscape" else "-vertical",
                                      "" if state == "day" else "-night"))
            # The zero step is the shipped face only if the scene it renders is
            # the shipped scene. The mode writes its scenes compact (that is 7 s
            # of the generator's 9 s build), so the bytes differ and the CONTENT
            # is what is compared: same nodes, same tracks, same materials.
            same = (os.path.exists(shipped)
                    and json.load(open(shipped)) == json.load(open(canon)))
            table.append("\n== %s %s: level 0 scene %s the shipped %s "
                         "(md5 of the shipped file %s)"
                         % (cut, state, "IS" if same else "DIFFERS FROM",
                            os.path.basename(shipped),
                            md5_of(shipped) if os.path.exists(shipped) else "?"))
            if not same:
                raise SystemExit("%s %s: the zero step is not the shipped face - "
                                 "the scene it built differs from %s, so no level "
                                 "on this sheet would be a level of the film's "
                                 "face" % (cut, state, os.path.basename(shipped)))
            film_png = film_frame(films[cut], ft,
                                  os.path.join(a.out, "film-%s-%s.png" % (cut, state)))
            _, _, film_rows = read_png_bytes(film_png)
            # The crop's origin: the head's centre in the full frame, then the
            # crop put round it. The same box for every level, by construction.
            # Read from the canonical scene, which is open for the md5 check.
            vork.open(canon)
            v0 = vork.ask([{"node": "assistHeadShell", "read": "screen",
                            "at": [p["at"]]}])[0][0]["box"]
            cw, ch = CROP[cut]
            x0 = int(round((v0[0] + v0[2]) / 2.0 - cw / 2.0))
            y0 = int(round((v0[1] + v0[3]) / 2.0 - ch / 2.0))
            x0 = max(0, min(fw - cw, x0))
            y0 = max(0, min(fh - ch, y0))
            # The station bots' eyes do not change with the glow, and they are
            # outside the face crop, so they are measured once per plate on the
            # delivered film's own frame - the domain the owner judges.
            view0 = camera_view(vork, canon, p["at"])
            names_all = list(EYES_HERO) + list(STATIONS)
            boxes_full = ask_boxes(vork, names_all, p["at"])
            centres_full = {}
            for n in names_all:
                m = vork.ask([{"node": n, "read": "transform",
                               "at": [p["at"]]}])[0][0]
                q = project_px(m[12:15], view0, fw, fh)
                if q:
                    centres_full[n] = q
            # The film puts the portrait plate 8 px lower than the still, so the
            # station eyes have to be looked for where the film has them.
            dy = PLATE_DY[cut]
            film_boxes = {n: ([b[0], b[1] + dy, b[2], b[3] + dy] if b else None)
                          for n, b in boxes_full.items()}
            film_centres = {n: (c[0], c[1] + dy) for n, c in centres_full.items()}
            film_st = eye_brightness(film_rows, fw, fh, film_boxes, film_centres,
                                     STATIONS)
            # The plate the film plays, for the renderer comparison below.
            png = film_frame(plate_path(cut, state), p["at"],
                             os.path.join(tmp, "plate-%s-%s.png" % (cut, state)))
            _, _, plate_rows = read_png_bytes(png)
            rows_data = []
            fix = None
            base_rows = None
            base_field = None
            view = None
            delta = (0.0, 0.0, 0.0)
            for g in levels:
                scene = os.path.join(a.out, "level%g-%s-%s.json" % (g, cut, state))
                build(cut, state, g, scene)
                js = json.load(open(scene))
                crop_camera(js, x0, y0, cw, ch, fix)
                remap_compositor(js, fw, fh, x0, y0, cw, ch)
                if g == levels[0]:
                    with open(scene, "w") as sfh:
                        json.dump(js, sfh)
                    target = ((v0[0] + v0[2]) / 2.0 - x0,
                              (v0[1] + v0[3]) / 2.0 - y0)
                    fix, resp, res = fit_crop(vork, scene, v0, target, p["at"])
                    table.append("   crop fitted: sensor x%.4f, shift %+.4f/%+.4f, "
                                 "response %.0f/%.0f px per unit, head box residual "
                                 "%+.2f/%+.2f px"
                                 % (fix["scale"], fix["dx"], fix["dy"],
                                    resp[0], resp[1], res[0], res[1]))
                else:
                    with open(scene, "w") as sfh:
                        json.dump(js, sfh)
                vork.open(scene)
                buf, wall = vork.render(p["at"], cw, ch, p["seed"])
                rows = rgba_to_rows(buf, cw, ch)
                if g == levels[0]:
                    base_rows = rows
                    base_field = tone_curve(film_rows, rows, x0, y0, cut)
                    res_bins = model_residual(film_rows, rows, x0, y0, cut,
                                              base_field)
                    delta = plate_delta(plate_rows, rows, cut, x0, y0)
                    view = camera_view(vork, scene, p["at"])
                    # The crop is a crop, not a moved camera: vork's own box for
                    # the head in the crop must be the projected origin minus the
                    # crop's origin. Printed on every run, not assumed.
                    bc = vork.ask([{"node": "assistHeadShell", "read": "screen",
                                    "at": [p["at"]]}])[0][0]["box"]
                    err = ((bc[0] + bc[2]) / 2.0 - (v0[0] + v0[2]) / 2.0 + x0,
                           (bc[1] + bc[3]) / 2.0 - (v0[1] + v0[3]) / 2.0 + y0)
                    table.append("   crop %dx%d at (%d,%d); projection error "
                                 "%+.2f/%+.2f px; rendered in %.1f s"
                                 % (cw, ch, x0, y0, err[0], err[1], wall))
                    for b, n, mean, p95 in res_bins:
                        table.append("   film model residual, raw luma %3d-%3d: "
                                     "n %5d mean %+5.2f p95 %+5.2f"
                                     % (b, b + 31, n, mean, p95))
                    table.append("   this crop against the delivered plate's own "
                                 "frame, over the face: mean %+.2f, p5/p95 "
                                 "%+.2f/%+.2f luma - renderer change, encode and "
                                 "crop-sized bloom together" % delta)
                else:
                    table.append("   level %g rendered in %.1f s" % (g, wall))
                # Measurements, all in the crop's pixels.
                names = list(EYES_HERO) + list(STATIONS)
                # vork answers in the OPEN scene's pixels, which are the crop's.
                boxes = ask_boxes(vork, names, p["at"])
                centres = {}
                for n in names:
                    m = vork.ask([{"node": n, "read": "transform",
                                   "at": [p["at"]]}])[0][0]
                    q = project_px(m[12:15], view, fw, fh)
                    if q:
                        centres[n] = (q[0] - x0, q[1] - y0)
                hero = eye_brightness(rows, cw, ch, boxes, centres, EYES_HERO)
                ring = ring_stats(vork, scene, view, (fw, fh), rows, cw, ch,
                                  p["at"], x0, y0, EYES_HERO)
                # The face panel, the film panel, the eyes.
                fcw, fch = FACE[cut]
                fx0 = max(0, min(cw - fcw, cw // 2 - fcw // 2))
                fy0 = max(0, min(ch - fch, ch // 2 - fch // 2))
                rawc = crop_rows(rows, fx0, fy0, fcw, fch)
                panel = film_panel(film_rows, base_rows, rows, x0, y0, cut,
                                   base_field)
                filmc = crop_rows(panel, fx0, fy0, fcw, fch)
                # The same measurements on the film panel: the level as the
                # owner will actually see it.
                boxes_face = {n: ([b[0] - fx0, b[1] - fy0, b[2] - fx0, b[3] - fy0]
                                  if b else None) for n, b in boxes.items()}
                centres_face = {n: (c[0] - fx0, c[1] - fy0)
                                for n, c in centres.items()}
                hero_film = eye_brightness(filmc, fcw, fch, boxes_face,
                                           centres_face, EYES_HERO)
                ring_film = ring_stats(vork, scene, view, (fw, fh), filmc, fcw, fch,
                                       p["at"], x0 + fx0, y0 + fy0, EYES_HERO)
                mid = ((centres[EYES_HERO[0]][0] + centres[EYES_HERO[1]][0]) / 2.0,
                       (centres[EYES_HERO[0]][1] + centres[EYES_HERO[1]][1]) / 2.0)
                zoom = zoom_rows(rows, mid[0], mid[1], cut)
                zoom_film = zoom_rows(panel, mid[0], mid[1], cut)
                write_png(os.path.join(a.out, "level%g-%s-%s-raw.png"
                                       % (g, cut, state)), fcw, fch, rawc)
                write_png(os.path.join(a.out, "level%g-%s-%s-film.png"
                                       % (g, cut, state)), fcw, fch, filmc)
                hl = [hero[n] for n in EYES_HERO if n in hero]
                sl = list(film_st.values())
                if not hl or not sl:
                    raise SystemExit("an eye did not measure in %s" % scene)
                lens_p90 = max(v["p90"] for v in hl)
                lens_p90_min = min(v["p90"] for v in hl)
                lens_mean = sum(v["mean"] for v in hl) / len(hl)
                glint = sum(v["glint"] for v in hl)
                st_p90 = sorted(v["p90"] for v in sl)
                st_mean = sorted(v["mean"] for v in sl)
                f_p90 = max(v["p90"] for v in hero_film.values()) \
                    if hero_film else float("nan")
                f_mean = sum(v["mean"] for v in hero_film.values()) \
                    / max(1, len(hero_film))
                f_sep = [ring_film[n]["sep"] for n in EYES_HERO
                         if n in ring_film]
                sep = [ring[n]["sep"] for n in EYES_HERO if n in ring]
                band = [ring[n]["band"] for n in EYES_HERO if n in ring]
                worst = min(ring[n]["worst_arc"] for n in EYES_HERO if n in ring)
                table.append(
                    "   level %-4g raw: lens p90 %5.1f / %5.1f  mean %5.1f  "
                    "glint>=250 %3d  ring band %5.1f / %5.1f  sep %3.0f / %3.0f %%"
                    "  worst arc %4.1f"
                    % (g, lens_p90, lens_p90_min, lens_mean, glint,
                       band[0] if band else float("nan"),
                       band[1] if len(band) > 1 else float("nan"),
                       sep[0] if sep else float("nan"),
                       sep[1] if len(sep) > 1 else float("nan"), worst))
                margin = st_p90[0] - f_p90
                f_worst = min(ring_film[n]["worst_arc"] for n in EYES_HERO
                              if n in ring_film) if f_sep else float("nan")
                table.append(
                    "   level %-4g film: lens p90 %5.1f  mean %5.1f  ring sep %s"
                    "  worst arc %4.1f  margin over the dimmest station eye "
                    "%+5.1f%s"
                    % (g, f_p90, f_mean,
                       " / ".join("%.0f%%" % v for v in sorted(f_sep))
                       if f_sep else "n/a", f_worst, margin,
                       "  (thin: inside the model's error)" if margin < THIN else ""))
                label = ["LEVEL %g" % g,
                         "FILM LENS P90 %d" % round(f_p90),
                         "FILM MARGIN %+.0f%s" % (margin,
                                                  "!" if margin < THIN else ""),
                         "FILM RING %d-%d%%" % (round(min(f_sep)), round(max(f_sep)))
                         if f_sep else "FILM RING N/A",
                         "PLATE RING %d-%d%%" % (round(min(sep)), round(max(sep))),
                         "PLATE LENS P90 %d" % round(lens_p90)]
                rows_data.append((label, (rawc, filmc, zoom, zoom_film)))
            table.append("   station eyes p90 %.0f-%.0f (median %.0f), mean "
                         "%.0f-%.0f"
                         % (st_p90[0], st_p90[-1], st_p90[len(st_p90) // 2],
                            st_mean[0], st_mean[-1]))
            head = [
                "HERO FACE - %s %s - PLATE %.1f S - VORK %s"
                % (cut.upper(), state.upper(), p["at"], vork.hello.get("vork", "?")),
                "LEVEL 0 IS THE SHIPPED FACE. PICK ONE NUMBER: "
                + ", ".join("%g" % v for v in levels[:-1])
                + " OR " + "%g" % levels[-1] + ".",
                "P90 LUMA IN THE EYE'S BOX, THE SAME RULE FOR THE LENS AND FOR "
                "THE STATION EYES.",
                "STATION EYES IN THIS FRAME READ P90 %.0f-%.0f IN THE FILM, AND "
                "THAT IS THE CAP." % (st_p90[0], st_p90[-1]),
                "MARGIN = THE DIMMEST STATION EYE MINUS THE LENS, BOTH IN THE "
                "FILM; ! MEANS UNDER %.0f LUMA, INSIDE THE MODEL'S OWN ERROR, "
                "AND THE CAP IS NOT SHOWN TO HOLD." % THIN,
                "FILM = THE DELIVERED FRAME AT %.1f S PLUS THIS LEVEL'S "
                "DIFFERENCE, THROUGH THE FILM'S OWN TONE CURVE." % ft,
                "RING: PLATE IS THE 1:1 CROP AND READS STRONGER THAN A FULL "
                "FRAME; FILM IS THE PANEL. MEASUREMENTS.TXT HAS THE FULL-FRAME "
                "FIGURES.",
                "THE TOP LEVEL IS THE STRONGEST THAT STILL LEAVES THE RING A "
                "LINE IN THE FILM; A STRONGER ONE WAS MEASURED AND DROPPED.",
                "THIS CROP AGAINST THE DELIVERED PLATE'S OWN FRAME: MEAN %+.1f, "
                "P5/P95 %+.1f/%+.1f LUMA - THE RENDERER CHANGED AFTER THE PLATES "
                "WERE SHOT." % delta,
                "CUTS ARE NOT COMPARABLE AT 1:1: THE BLOOM IS "
                "RESOLUTION-RELATIVE.",
            ]
            if state == "night":
                head.insert(-1, "AT NIGHT THE STEPS ARE HARD TO TELL APART - THE "
                                "FILM COMPRESSES THE LENS AND THE RING CAPS THE "
                                "TOP. CHOOSE ON THE DAY PANELS AND ON THE FILM "
                                "RING.")
            out = os.path.join(a.out, "look-%s-%s.png" % (cut, state))
            sw, sh = sheet(out, cut, head, rows_data)
            print("%s  %dx%d  %d level(s)" % (out, sw, sh, len(levels)))
    finally:
        vork.close()
        if not a.keep_scenes:
            for f in os.listdir(a.out):
                if f.endswith(".json"):
                    os.unlink(os.path.join(a.out, f))
        shutil.rmtree(tmp, ignore_errors=True)
    with open(os.path.join(a.out, "measurements.txt"), "w") as fh:
        fh.write("\n".join(table) + "\n")
    print("wrote measurements.txt to %s" % a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())

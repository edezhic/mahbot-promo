#!/usr/bin/env python3
"""Measures the hero's eye and face on a rendered still, in delivery pixels.

This is a probe, not a gate: it prints what it reads and always exits zero.
Nothing in ./build.sh runs it.

It refuses a still and a scene that are not the same frame, before it measures
anything, and says why in one line. A figure taken from a still that belongs to
another plate is worse than no figure: a night still read against a day scene
reports a plausible 196 px face and a 94 luma skull, a portrait still read
against a landscape scene a 273 px face, and neither figure carries any mark of
being wrong.

The identity is a digest, not an inference. tools/faces_render.py writes
<still>.scene.json beside every still at render time: the md5 of the scene file
that vork rendered it from. The probe recomputes the md5 of the scene it is
asked to measure and refuses when the two differ, naming both. Nothing weaker
would do: two different faces render the same node names - a lens in a ring and
a plain lit eye are both <eye>Seat and <eye>Body, 821 nodes each - so names
cannot establish which face a still shows, and a probe that compared them
reported one face's node box as another's without a word. A still without
<still>.scene.json, or without vork's own <still>.meta.json, is refused: without
them the frame and the scene cannot be established at all.

Around the digest, three cheaper checks give a clearer line for the common
mistakes:

  size      the image's own width and height against the scene's render
            resolution. This is what a 1:1 crop or a contact sheet fails;
  time      the frame's time against the scene's duration (a night scene is
            emitted from a window, so its duration is the window's length), and
            against the time vork recorded in the still's own .meta.json;
  plate     the state the still's NAME declares (every still this round writes
            is <face>-<cut>-<state>[-<moment>].png) against the state the
            scene's duration puts it in, using the plate's duration and night
            window from timings.json.

A still that passes all of them is measured only if vork is on PATH; without it
the scene cannot be asked for a single box, and the probe says that in one line
instead of dying in subprocess.

Two bases are reported and they are NOT the same number, so both are named:

  visible   what the frame shows of the eye's LENS: the lit body that comes
            within 18 px of the eye's axis, found on the image itself. For the
            old pupil face that is the lit disc (the pupil sits inside it and
            does not change the span); for the hero it is the lens
            inside the rim. It is not the whole eye: a design's dark
            mount is not lit, so a mount is outside this number - the shipped
            face's rim is 68 px across in the portrait cut while its lens, which
            is what this reports, is 62 px. Two ways of reading it, and the output
            says which was used: a region of teal, lit pixels where the lens
            separates from the skull by hue, and chords along the eye's own axes
            where it does not - a lens whose lit body runs into its own lit mount
            or into the lit side of the skull. Both eyes of a face are always
            measured the same way. Where neither can separate the lens at all -
            the portrait day plate lights the skull teal, and the pill's night
            dome fades into it with no edge anywhere - the probe says so instead
            of printing a figure.
  node      vork's projected box of the eye's node in the scene. It is the
            geometry's extent and it is 10-30 % larger than what the frame
            shows, because a sphere sunk into a skull has part of its box
            inside the head, and a shallow dome's box is the whole sphere.

The eye's AXIS - the point the measurements are centred on - is the eye node's
own origin, read as a transform and projected through the scene's camera. It is
not a part's box centre: a deep lens (the squircle's is a sphere 45 mm behind the
face) has its box centre 9 px off the axis on the portrait plate, and a window
centred there measures the wrong pixels.

The face's own width is measured on ONE basis for every face: the lit silhouette
of the head across the eye row, thresholded between the background and the
SKULL'S OWN LUMA, which is sampled on the forehead - the centre column, between
22 % and 34 % of the head's box width above the eye row, clear of the brows and
of every eye design. It used to be sampled at the head box's centre, which on a
face with a wide dark mount lands on that mount: the threshold collapsed
towards the background and the scan stopped at the mount, reporting a face 50 %
narrower than it is.

It also reports the things the eye has to do besides being the right size:

  spread    the luma range over the whole lens (p10..p90 and the standard
            deviation). Most of it can be rim, so it is not the flatness test.
  interior  the luma of the lens's INSIDE, 22 % in from its box: the median of
            each quadrant, the largest minus the smallest of those, and the share
            of the area within +-5 luma of its median. This is the flatness test:
            a lens that is one value across its inside reads 3-6 luma with 60-80 %
            within +-5, a curved one 20-35 with 15-40 %. The squircle's first,
            flat tile read 5 and 69 % in the landscape night plate; the same
            design with a curved lens reads 24 and 42 %.
  edge      the mean luma step across the eye's boundary, against the skull,
            and which way it goes (a lit eye on a darker skull or the reverse).
            Read the number by what it samples: it is the luma 4 px outside the
            lens's box, and on the hero that is the SKULL in the
            landscape cut, because the rim is only 2.8 px wide there. It used to
            be the rim, so this figure changed meaning when the rim was halved;
            `rim` is the basis for the ring itself, below.
  rim       the dark band immediately outside the lens: the median of the
            darkest pixel on each of 360 rays, 1-8 px beyond the lens's own
            visible edge, and how many pixels of each ray stay below skull-25.
            This is the figure that says whether the eye is separated. It is
            the ring that separates it in both day plates - the lens is +7.6
            luma over the forehead in the landscape day (its p10 below the
            skull's) and a shade DARKER than the skull in the portrait day - and
            in both night plates the lens is far above the skull and reads on
            its own, with the rim framing rather than separating it. It does not
            depend on mount_outline's fit, which refuses when a second dark band
            falls on some rays.
  mount     for a design with ONE dark band round the lens: how far that band's
            outer outline is from an ellipse, in pixels peak-to-peak, read on
            360 rays and fitted with a shifted, tilted ellipse. A mount that
            meets the skull at a shallow angle is cut by the skull's facets and
            comes out as a polygon with notches, which no ellipse can follow; a
            ring standing proud of the skull is bounded by its own silhouette
            and scores low. Where a design has several dark bands round the eye
            the rays do not all stop at the same boundary and the probe says so
            instead of printing a number.

Usage:
    python3 tools/face_probe.py STILL.png --scene SCENE.json --time T
                                   [--head assistHeadShell]
                                   [--eye assistHeadEye-1] [--eye assistHeadEye1]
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
import zlib

# green above the mean of red and blue, in 8-bit units
TEAL_CUT = 15.0

# How close a teal group must come to the eye's centre to be the lens. The
# delivered eye's centre is its dark pupil (28 px across in the portrait), so
# the lens around it is ~14 px away and a tighter limit would miss it.
NEAR = 18

# A lens pixel must also be LIT: above this fraction of the skull's own luma.
# The lens's dark mount is teal too, so hue alone measures the mount as well as
# the lens. The fraction has to clear the mount's brightest face and the shadow
# line between the mount and the lens: at 0.62 the shadow line under a lit
# mount rim (100-130 luma against a 183 skull) passed, which bridged the lens to
# the skull's lit field, and the lens then read as wide as the mount (the
# squircle's left eye in the portrait day plate: 62 px against the right eye's
# 48 in the same frame, and the delivered eye 33 px wide, not 40).
LIT_FRAC = 0.75

# In the chord measurement, the lens's lit body ends where its own shading has
# fallen this far below the brightest pixel beside the axis. Measured on the
# lenses in this set, the body holds 70-100 % of the peak and the shadow line
# under it falls to 45-60 %, so a floor at 0.75 cuts at most the body's last row
# and never the middle of its own gradient (see axis_extent).
LENS_FLOOR = 0.75

# The interior of the lens is measured at this inset, as a fraction of the
# box's half-extent: far enough in to be off the rim, near enough to hold most
# of the lens.
INSET = 0.22

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read_png_bytes(path):
    """(width, height, rows of RGB bytes) for an 8-bit non-interlaced PNG.

    The decoder, one copy. `read_png` wraps these rows as pixels for the
    measurements; a tool that pastes whole frames takes them as they are, because
    a 1920x1080 frame is 2 M tuples read as pixels and 6 MB read as bytes, and
    the contact sheet holds five of them at delivery size.
    """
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
    rows, prev = [], bytearray(stride)
    pos = 0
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
        # prev is the row as filtered, alpha included: the filter runs on the
        # stride it was encoded with, whatever this reader keeps of it.
        prev = bytearray(line) if bpp == 4 else line
        if bpp == 4:
            del line[3::4]
        rows.append(bytes(line))
    return w, h, rows


def read_png(path):
    """(width, height, rows of (r, g, b)) - the pixel view the probe measures."""
    w, h, rows = read_png_bytes(path)
    return w, h, [[(r[k], r[k + 1], r[k + 2]) for k in range(0, len(r), 3)]
                  for r in rows]


def luma(px):
    return 0.2126 * px[0] + 0.7152 * px[1] + 0.0722 * px[2]


def teal(px):
    """Green above the mean of red and blue: the one axis on which the lens and
    the skull are far apart in every plate (the skull runs 1-16, the lens 18-42)."""
    return px[1] - 0.5 * (px[0] + px[2])


def pct(vals, q):
    if not vals:
        return 0.0
    v = sorted(vals)
    k = max(0, min(len(v) - 1, int(round(q * (len(v) - 1)))))
    return v[k]


_SCENE_CACHE = {}


def scene_json(path):
    """The scene's own JSON, parsed once per process.

    A scene is ~38 MB and the probe asks the same file several questions in one
    run - the render block, the renderable nodes, the camera's transform, the
    head's parts - so parsing it once keeps the pairing checks from costing more
    than the measurement they protect.
    """
    if path not in _SCENE_CACHE:
        try:
            _SCENE_CACHE[path] = json.load(open(path))
        except (OSError, ValueError):
            _SCENE_CACHE[path] = None
    return _SCENE_CACHE[path]


def scene_frame(scene):
    """The scene's own frame, from its render block: what a still of it must be.

    A still measured against a scene that did not render it gives figures that
    look plausible and are wrong - a night still read against a day scene
    reported a 96.6 luma skull, a portrait still read against a landscape scene
    a 273 px face - and neither says so. So the probe establishes first that the
    two belong together, and refuses with one line when they do not.
    """
    js = scene_json(scene)
    if not js:
        return None
    r = js.get("render") or {}
    res = r.get("resolution") or [0, 0]
    if len(res) != 2 or not res[0] or not res[1]:
        return None
    return {"w": int(res[0]), "h": int(res[1]),
            "fps": float(r.get("fps") or 0.0),
            "duration": float(r.get("duration") or 0.0)}


def still_sidecar(still):
    """What vork recorded beside the still it wrote, or {} if there is none.

    The sidecar is the only place a still says which frame it is: its own
    resolution and the time it was rendered at. A still without one cannot be
    established as any frame, and is refused rather than measured.
    """
    try:
        m = json.load(open(still + ".meta.json"))
    except (OSError, ValueError):
        return {}
    out = {}
    rs = m.get("render_settings") or {}
    res = rs.get("resolution")
    if res and len(res) == 2:
        out["w"], out["h"] = int(res[0]), int(res[1])
    fr = m.get("frames") or []
    if fr and isinstance(fr[0], dict) and fr[0].get("time") is not None:
        out["time"] = float(fr[0]["time"])
    return out


def still_scene(still):
    """The digest of the scene that rendered this still, or {} if it has none.

    Written by tools/faces_render.py at render time, beside the still, and the
    only exact identity there is: node names cannot tell two faces apart
    (the goggle's eye parts and the slit's are both <eye>Seat and <eye>Body, 821
    nodes each), so what is recorded is the digest of the scene file's bytes.
    """
    try:
        d = json.load(open(still + ".scene.json"))
    except (OSError, ValueError):
        return {}
    if not isinstance(d, dict) or not d.get("md5"):
        return {}
    return d


def file_md5(path):
    """The digest of a file's bytes, read in blocks: scenes are ~38 MB."""
    h = hashlib.md5()
    try:
        with open(path, "rb") as fh:
            for block in iter(lambda: fh.read(1 << 20), b""):
                h.update(block)
    except OSError:
        return None
    return h.hexdigest()


def plate_schedule():
    """The plate's duration and its night window length, from timings.json.

    A night scene is emitted from a WINDOW of the plate, so its duration is the
    window's length and a day scene's is the plate's. That is what tells the
    probe which state a scene belongs to, without a number invented here.
    """
    try:
        p = json.load(open(os.path.join(ROOT, "timings.json")))["plate"]
    except (OSError, ValueError, KeyError):
        return None
    try:
        w = p["night"]["render_window"]
        return {"day": float(p["duration"]), "night": float(w[1]) - float(w[0])}
    except (KeyError, IndexError, TypeError, ValueError):
        return None


def still_state(path):
    """The plate a still's NAME says it is, or None if the name does not say.

    Every still this round produces is named <face>-<cut>-<state>[-<moment>].png.
    A name that carries no state token cannot be checked this way, and the probe
    then checks only what it can - the size and the frame's time.
    """
    stem = os.path.splitext(os.path.basename(path))[0]
    for part in stem.split("-"):
        if part in ("day", "night"):
            return part
    return None


def check_pair(still, w, h, scene, t):
    """One line saying why this still cannot be measured against this scene, or
    None when they are the same frame.

    The identity is the digest the still carries of the scene that rendered it,
    and it is required: without it there is nothing to check a scene against, and
    the probe refuses rather than inferring one. Around it, three cheaper checks
    give a clearer line for the common mistakes - the image's size against the
    scene's resolution, the frame's time against the scene's duration and against
    the still's own sidecar, and the plate the still's name declares against the
    state the scene's duration puts it in.
    """
    sf = scene_frame(scene)
    if not sf:
        return f"{scene}: no render block - cannot tell what frame it is"
    if (w, h) != (sf["w"], sf["h"]):
        return (f"{still}: {w}x{h}, but the scene renders {sf['w']}x{sf['h']} "
                f"- not the same frame, no measurement")
    sc = still_sidecar(still)
    if not sc:
        return (f"{still}: no render sidecar, so neither its frame nor its "
                f"scene can be established - no measurement")
    ss = still_scene(still)
    if not ss:
        return (f"{still}: no scene digest beside it, so the scene that rendered "
                f"it cannot be established - no measurement")
    if t > sf["duration"] + 1e-6 or t < -1e-6:
        return (f"{still}: {t} s is outside the scene's {sf['duration']:.2f} s "
                f"- not the same frame, no measurement")
    if sc.get("w") and (sc["w"], sc["h"]) != (sf["w"], sf["h"]):
        return (f"{still}: rendered at {sc['w']}x{sc['h']}, the scene renders "
                f"{sf['w']}x{sf['h']} - not the same frame, no measurement")
    if sc.get("time") is not None and abs(sc["time"] - t) > 1e-6:
        return (f"{still}: the still is the {sc['time']:g} s frame and {t:g} s "
                f"was asked for - not the same frame, no measurement")
    sched = plate_schedule()
    state = still_state(still)
    if sched and state:
        scene_state = None
        for name, dur in sched.items():
            if abs(sf["duration"] - dur) < 0.05:
                scene_state = name
        if scene_state and scene_state != state:
            return (f"{still}: the name says {state}, the scene is a "
                    f"{scene_state} one ({sf['duration']:.2f} s of plate) "
                    f"- not the same plate, no measurement")
    # Last, because the checks above give the clearer line for a wrong plate, a
    # wrong moment or a crop. This is the one that cannot be fooled: the still
    # carries the digest of the scene file vork rendered it from, so any other
    # scene - another face's, another state's, an edited copy - fails it.
    got = file_md5(scene)
    if got != ss["md5"]:
        return (f"{still}: it was rendered from the {ss.get('face', '?')} "
                f"{ss.get('cut', '?')} {ss.get('state', '?')} scene, md5 "
                f"{ss['md5']}, but this scene is md5 {got} "
                f"- not the same scene, no measurement")
    return None


def ask_boxes(scene, names, t):
    """Projected boxes, or {} when the scene cannot answer: a name that does not
    exist in this face (a delivered eye has no Body part) fails the whole ask,
    and a probe must not stop for that."""
    q = [{"node": n, "read": "screen", "at": [t]} for n in names]
    try:
        r = subprocess.run(["vork", "ask", scene, "-"], input=json.dumps(q),
                           capture_output=True, text=True)
    except OSError:
        return {}
    if r.returncode:
        return {}
    try:
        ans = json.loads(r.stdout)
    except ValueError:
        return {}
    out = {}
    for n, a in zip(names, ans):
        out[n] = tuple(a[0]["box"]) if a and a[0] else None
    return out


def _forehead(rows, w, h, cx, eye_row, box_w):
    """The pixels of the forehead patch, shared by the luma and the teal reading."""
    y0 = int(eye_row - 0.34 * box_w)
    y1 = int(eye_row - 0.22 * box_w)
    x0, x1 = int(cx - 0.15 * box_w), int(cx + 0.15 * box_w)
    return [(x, y) for y in range(max(0, y0), min(h, y1))
            for x in range(max(0, x0), min(w, x1))]


def skull_luma(rows, w, h, cx, eye_row, box_w):
    """The skull's own luma, read on the forehead.

    A patch on the centre column between 22 % and 34 % of the head box's width
    above the eye row: above the brows and clear of every eye design, so the
    number does not move when the eye's mount grows or darkens. Sampling at the
    head box's centre row instead put the patch on the mount of a face with a
    wide dark seat, and every threshold built on it collapsed towards the
    background.
    """
    vals = [luma(rows[y][x]) for x, y in _forehead(rows, w, h, cx, eye_row, box_w)]
    if not vals:
        return None
    return pct(vals, 0.50)


def skull_teal(rows, w, h, cx, eye_row, box_w):
    """The skull's teal on the same patch: the reference the lens's hue is read
    against, so that a lit teal skull and a lit teal lens are compared with each
    other rather than with a fixed number."""
    vals = [teal(rows[y][x]) for x, y in _forehead(rows, w, h, cx, eye_row, box_w)]
    if not vals:
        return None
    return pct(vals, 0.50)


def _harmonics(radii):
    """Residual of the best-fitting ellipse-ish curve through a radial profile.

    The profile is fitted with 1 + cos t + sin t + cos 2t + sin 2t, which is any
    ellipse with its centre anywhere: a mount whose outline is a circle seen at
    an angle, or a centre that is a few pixels off, leaves almost nothing. What
    is left is the outline's own shape - the corners and notches a mount cut by
    the skull's facets shows.
    """
    n = len(radii)
    A = [[0.0] * 5 for _ in range(5)]
    B = [0.0] * 5
    rows = []
    for i in range(n):
        th = 2.0 * math.pi * i / n
        f = (1.0, math.cos(th), math.sin(th), math.cos(2 * th), math.sin(2 * th))
        rows.append((f, radii[i]))
        for a in range(5):
            B[a] += f[a] * radii[i]
            for b in range(5):
                A[a][b] += f[a] * f[b]
    for i in range(5):
        piv = max(range(i, 5), key=lambda k: abs(A[k][i]))
        A[i], A[piv], B[i], B[piv] = A[piv], A[i], B[piv], B[i]
        if abs(A[i][i]) < 1e-12:
            return None
        for k in range(i + 1, 5):
            fac = A[k][i] / A[i][i]
            for j in range(i, 5):
                A[k][j] -= fac * A[i][j]
            B[k] -= fac * B[i]
    c = [0.0] * 5
    for i in reversed(range(5)):
        c[i] = (B[i] - sum(A[i][j] * c[j] for j in range(i + 1, 5))) / A[i][i]
    return [v - sum(c[j] * f[j] for j in range(5)) for f, v in rows]


def rim_band(rows, w, h, centre, r_lens, skull, reach=8):
    """The dark band immediately outside the lens: its luma and its width.

    This is the basis the rim is reported on, and it is named because the
    probe's other figures move under a rim change. `step` samples 4 px outside
    the lens's box, which was on the ring while the ring was 5.6 px wide in the
    landscape cut; at half that thickness the same sample lands on the skull, so
    `step` now reports the lens-against-skull contrast and says nothing about the
    ring. `rim` walks OUT from the lens's own visible edge instead: on each of
    360 rays it takes the darkest pixel between 1 and 8 px beyond that edge, and
    the width is how many of those pixels stay below `skull - 25` (the same
    margin mount_outline uses). A ring is read where the ring is; a skull beside
    the ring cannot be mistaken for it.

    It is deliberately not built on mount_outline's fitted radius: that fit
    refuses when a second dark band (a brow's shadow) falls on some of the rays,
    and a measurement of separation cannot be allowed to disappear exactly on
    the eye that needs it most.
    """
    cx, cy = int(round(centre[0])), int(round(centre[1]))
    dark = skull - 25.0
    mins, widths = [], []
    for deg in range(360):
        a = math.radians(deg)
        dx, dy = math.cos(a), math.sin(a)
        vals = []
        for k in range(1, reach + 1):
            r = r_lens + k
            x, y = int(round(cx + dx * r)), int(round(cy + dy * r))
            if not (0 <= x < w and 0 <= y < h):
                break
            vals.append(luma(rows[y][x]))
        if not vals:
            continue
        mins.append(min(vals))
        n = 0
        for v in vals:
            if v < dark:
                n += 1
            else:
                break
        if n < len(vals):        # the run ended inside the reach: a real width
            widths.append(n)
    if len(mins) < 180:
        return None
    return {"luma": pct(mins, 0.50),
            "width": pct(widths, 0.50) if len(widths) >= 90 else None,
            "width_rays": len(widths), "rays": len(mins), "dark": dark}


def mount_outline(rows, w, h, centre, reach, skull):
    """How ragged the dark band around the lens is, as one number in pixels.

    The radius from the eye's centre to the outer edge of the FIRST dark band
    outside the lens is read on 360 rays and fitted with an ellipse; `resid` is
    the peak-to-peak of what the fit leaves, i.e. how far that outline is from
    being an ellipse. A mount that meets the skull at a shallow angle is cut by
    the skull's facets and comes out as a polygon with notches, which no ellipse
    can follow; a ring standing proud of the skull is bounded by its own
    silhouette and scores low.

    It measures the first dark band and not the outermost one on purpose: the
    outermost dark run on a lit face is often the shadow under a brow, which is
    not the mount. So the number describes a design whose mount is the only dark
    band round the lens - the goggle - and for a design with a lit ring inside a
    dark bowl (the halo) it describes the bowl's edge against the lens instead.

    The same fault was described to this round as "fitted-ellipse residual
    peak-to-peak 4.6 px" on the goggle in the portrait day plate; this measure
    reads 4.3 px on that same still, so the two agree and the number can be
    compared across faces and states.
    """
    cx, cy = int(round(centre[0])), int(round(centre[1]))
    radii = []
    for deg in range(360):
        a = math.radians(deg)
        dx, dy = math.cos(a), math.sin(a)
        vals = []
        for k in range(1, reach + 1):
            x, y = int(round(cx + dx * k)), int(round(cy + dy * k))
            if not (0 <= x < w and 0 <= y < h):
                break
            vals.append(luma(rows[y][x]))
        if len(vals) < 12:
            radii.append(None)
            continue
        # The edge is the steepest RISE out of the dark band, not a crossing of
        # a fixed luma: the face is lit from one side, so the skull beside the
        # outer eye reads 125-145 while the forehead reads 188, and one
        # threshold cannot sit between the band and the skull on both sides.
        m = min(vals)
        if m > vals[-1] - 25.0:
            radii.append(None)
            continue
        best, at = 0.0, None
        for k in range(1, len(vals) - 1):
            rise = (vals[k + 1] - vals[k - 1]) * 0.5
            if rise > best:
                best, at = rise, k
        radii.append(at + 1 if best >= 8.0 and at else None)
    got = [r for r in radii if r is not None]
    if len(got) < 270:
        return None
    filled = list(radii)
    for i, r in enumerate(filled):
        if r is None:
            for back in range(1, 90):
                prev = filled[(i - back) % 360]
                if prev is not None:
                    filled[i] = prev
                    break
    res = _harmonics([float(v) for v in filled])
    if res is None:
        return None
    return {"r": sum(got) / len(got), "resid": max(res) - min(res),
            "rms": math.sqrt(sum(v * v for v in res) / len(res)),
            "n": len(got)}


def teal_blob(rows, w, h, win, centre, skull):
    """The eye's lit lens: the group of pixels in the window that is TEAL -
    green above red - which the skull is not, in any cut or state.

    The group is chosen by three rules, and all three are needed:

      - it must come within NEAR px of the eye's centre. The centre of the
        delivered eye is its dark pupil, so the lens is an annulus around it and
        its nearest pixel is a pupil radius away, not at the centre itself.
      - it must NOT touch the window's border. On the portrait day plate the
        lit side of the skull is teal too (10-12 against the lens's 26-34), and
        the window centred on the outer eye reaches that lit field: a group that
        runs to the window's edge is skull, not lens. Without this rule the
        right eye in the portrait day plate measured 97x97 px - the whole window
        - against the left eye's 54x59 px in the same frame.
      - among those, the largest one.

    If nothing survives, it returns None and the caller prints that the lens does
    not separate from the skull in this frame. A figure that is really the
    window's own size is worse than no figure.
    """
    x0, y0, x1, y1 = [int(round(v)) for v in win]
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(w - 1, x1), min(h - 1, y1)
    vals = {(x, y): teal(rows[y][x]) for y in range(y0, y1 + 1)
            for x in range(x0, x1 + 1)}
    t_max = max(vals.values())
    edge = sorted(teal(rows[int(round(centre[1]))][x])
                  for x in (x0, x0 + 1, x1 - 1, x1))
    t_skull = edge[len(edge) // 2]
    # A fixed cut, because the eye and the skull are far enough apart on this
    # one axis in every state: measured on the delivered plate and the
    # faces, the lit lens runs 18-31 and the skull beside it 1-12.
    cut = TEAL_CUT
    # The eye's dark mount is teal too (it is a dark teal material), so the hue
    # alone measures the frame as well as the lens in the portrait, where the
    # mount's tealness runs 11-23 and the lens's 23-36. The lens is also LIT:
    # it is well above the skull's own luma, the mount is far below it. The
    # skull's luma comes from the forehead, not from the window's own corners:
    # a window centred on the outer eye reaches the head's silhouette, and the
    # corners then sample the background and the cut collapses.
    luma_cut = LIT_FRAC * skull
    mask = {p for p, v in vals.items()
            if v > cut and luma(rows[p[1]][p[0]]) > luma_cut}
    if not mask:
        return None
    # The group that holds the eye: the one containing the eye's centre, or -
    # where the centre is the delivered face's dark pupil - every group that
    # comes within 12 px of it. Taking every teal pixel in the window instead
    # lets one stray teal reflection on the skull stretch the box over the whole
    # window, which is what the portrait day plate did.
    seen, groups = set(), []
    for p in mask:
        if p in seen:
            continue
        stack, grp = [p], []
        seen.add(p)
        while stack:
            qx, qy = stack.pop()
            grp.append((qx, qy))
            for q in ((qx + 1, qy), (qx - 1, qy), (qx, qy + 1), (qx, qy - 1)):
                if q in mask and q not in seen:
                    seen.add(q)
                    stack.append(q)
        groups.append(grp)
    cxi, cyi = int(round(centre[0])), int(round(centre[1]))
    near, keep = [], []
    for grp in groups:
        if min(max(abs(x - cxi), abs(y - cyi)) for x, y in grp) <= NEAR:
            near.append(grp)
            # A group that runs to the window's edge is the skull's lit field,
            # not the lens: the lens is a compact shape inside the window.
            if not any(x in (x0, x1) or y in (y0, y1) for x, y in grp):
                keep.append(grp)
    if not keep:
        return None
    grp = max(keep, key=len)
    if len(max(near, key=len)) >= 4 * len(grp):
        # The largest teal group near the eye touches the window's border - it
        # is the lens merged with the lit skull - and what is left is a stray
        # sliver. Reporting the sliver would be a wrong figure, so report none.
        return None
    pix = grp
    xs = [p[0] for p in pix]
    ys = [p[1] for p in pix]
    return {"box": (min(xs), min(ys), max(xs), max(ys)), "n": len(pix),
            "t_max": t_max, "t_skull": t_skull, "cut": cut,
            "luma_cut": luma_cut, "pixels": pix,
            "border": (min(xs) <= x0 or max(xs) >= x1
                       or min(ys) <= y0 or max(ys) >= y1)}


def interior(rows, w, h, box):
    """Whether the lens's lit area falls off, or is a flat fill.

    The spread over the WHOLE lens is not the question: on a lit tile the rim
    contributes most of it, and a lens can carry a wide p10..p90 while its
    inside is one value (the squircle in the landscape night plate: spread 25,
    interior spread 3). So this reads the inside only, at INSET in from the
    box's edge, and reports three things:

      quad    the median luma of each quadrant of that inset area; `spread` is
              the largest minus the smallest. A falloff across the lens moves
              these; a flat fill leaves them equal.
      p10..p90  the range over the whole inset area.
      within    the share of the inset area within +-5 luma of its median: a
              flat fill is 80 % and up, a graded lens well below.
    """
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
    ix = max(2, int(round(0.5 * (x1 - x0 + 1) * (1.0 - INSET))))
    iy = max(2, int(round(0.5 * (y1 - y0 + 1) * (1.0 - INSET))))
    sx0, sx1 = max(0, int(cx - ix)), min(w - 1, int(cx + ix))
    sy0, sy1 = max(0, int(cy - iy)), min(h - 1, int(cy + iy))
    mx, my = int(cx), int(cy)
    quads = []
    for qx0, qx1, qy0, qy1 in ((sx0, mx, sy0, my), (mx, sx1, sy0, my),
                               (sx0, mx, my, sy1), (mx, sx1, my, sy1)):
        vals = [luma(rows[y][x]) for y in range(qy0, qy1 + 1)
                for x in range(qx0, qx1 + 1)]
        if vals:
            quads.append(pct(vals, 0.5))
    vals = [luma(rows[y][x]) for y in range(sy0, sy1 + 1)
            for x in range(sx0, sx1 + 1)]
    if len(vals) < 24 or len(quads) < 4:
        return None
    p50 = pct(vals, 0.50)
    return {"quad": quads, "q_spread": max(quads) - min(quads),
            "p10": pct(vals, 0.10), "p90": pct(vals, 0.90),
            "within": sum(1 for v in vals if abs(v - p50) <= 5.0) / len(vals),
            "n": len(vals)}


def view_at(scene, t):
    """The camera's view at time t, from the scene itself.

    A 3D node's `screen` box is the projection of its geometry, so its centre is
    NOT the eye's axis once a part is deep: the squircle's lens is a sphere whose
    centre sits 45 mm behind the face along the eye's normal, which on the
    portrait plate is 20 deg off the view axis, and its box centre lands 9 px to
    the side of the eye. The eye's axis is the eye NODE's origin - the point
    where the axis leaves the skull - so it is read as a transform and projected
    here with vork's own camera convention (36 mm sensor on the long side).

    Returns (forward, right, up, position, lens) or None if the scene will not
    answer.
    """
    js = scene_json(scene)
    if not js:
        return None
    cam = next((n for n in js.get("nodes", []) if n.get("type") == "camera"),
               None)
    if not cam:
        return None
    lens = float(cam.get("material", {}).get("inputs", {}).get("lens", 50.0))
    try:
        r = subprocess.run(["vork", "ask", scene, "-"],
                           input=json.dumps([{"node": cam["name"],
                                              "read": "transform",
                                              "at": [t]}]),
                           capture_output=True, text=True)
    except OSError:
        return None
    if r.returncode:
        return None
    try:
        m = json.loads(r.stdout)[0][0]
    except (ValueError, IndexError, TypeError):
        return None
    right, up, back, pos = m[0:3], m[4:7], m[8:11], m[12:15]
    f = [-v for v in back]
    n = math.sqrt(sum(v * v for v in f)) or 1e-9
    return ([v / n for v in f], right, up, pos, lens)


def project_px(p, view, w, h):
    """The pixel a world point lands on, through the view view_at returns."""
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


def eye_axis(scene, node, t, view, w, h):
    """The eye's axis on screen: the eye node's own origin, projected."""
    if not view:
        return None
    r = subprocess.run(["vork", "ask", scene, "-"],
                       input=json.dumps([{"node": node, "read": "transform",
                                          "at": [t]}]),
                       capture_output=True, text=True)
    if r.returncode:
        return None
    try:
        m = json.loads(r.stdout)[0][0]
        return project_px(m[12:15], view, w, h)
    except (ValueError, IndexError, TypeError):
        return None


def axis_extent(rows, w, h, win, centre, skull, skull_t, box):
    """The lens's lit body, measured along the eye's own two axes.

    The fallback for a lens the hue group cannot isolate: where the lens's lit
    body runs into its own lit mount, or into the lit side of the skull, no
    colour threshold separates them - the seat's lit end and the lens's shaded
    end are the same colour - and a flood either merges into the whole window or
    stops on the lens's specular ridge and reports the ridge as the eye. What
    the frame does show is where the body ends along the axis, so that is what
    is walked: outwards from the eye's centre in four directions, to the first
    pixel that is not lens.

    A pixel counts as lens when it passes BOTH tests:
      - it is part of the lens's own lit body: its luma is at least LENS_FLOOR of
        the brightest pixel within 2 px of the axis. A shadow line under the
        body ends the walk; the body's own falloff does not;
      - it is distinguishable from the skull on SOME axis: its teal is at least
        the skull's teal + 8, or its luma is 10 above the skull's, or 25 below
        it. No single axis works on every design - the slit's lit body
        desaturates to teal 11 where it faces the key light, which is the
        skull's own teal, and the pill's lit body is only 20 luma above a lit
        skull.

    The walk also stops at the lens node's projected box: the lens cannot be
    larger than its own geometry, which is what bounds a body that merges into
    the skull with no boundary in between. It refuses if a walk reaches the
    window's edge, because then the threshold is following the face, and it
    refuses if an axis is bounded by the geometry on BOTH sides, because then no
    boundary was found at all and the figure would be the node box in disguise.

    This is a chord measurement, not a region's box, so on a lens whose lit body
    is smaller than its silhouette it reads the body - which is the thing the
    frame shows. Both eyes of one face are always measured the same way (see
    main), so a block of measurements never mixes the two bases.
    """
    x0, y0, x1, y1 = [int(round(v)) for v in win]
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(w - 1, x1), min(h - 1, y1)
    cx, cy = int(round(centre[0])), int(round(centre[1]))
    if not (x0 <= cx <= x1 and y0 <= cy <= y1):
        return None
    near = [rows[y][x] for y in range(max(y0, cy - 2), min(y1, cy + 2) + 1)
            for x in range(max(x0, cx - 2), min(x1, cx + 2) + 1)]
    peak = max(luma(c) for c in near)
    t_lens = pct([teal(c) for c in near], 0.50)
    s_luma = pct([luma(c) for c in near], 0.50)
    if abs(s_luma - skull) < 8.0 and t_lens - skull_t < 8.0:
        # Neither axis separates the lens from the skull: nothing to measure.
        return None
    # Two conditions, and a pixel has to pass both: it must be part of the
    # lens's own lit body (its shading has not fallen away towards the mount or
    # the shadow line), and it must be distinguishable from the skull on SOME
    # axis - hue where the lens is saturated, luma where it is brighter or much
    # darker than the skull. Neither axis alone works on every design: the
    # slit's lit body desaturates to teal 11 where it faces the key light, which
    # is the skull's own teal, and the pill's lit body is only 20 luma above a
    # lit skull.
    cut_t = skull_t + 8.0
    floor = LENS_FLOOR * peak

    def is_lens(c):
        if luma(c) < floor:
            return False
        return (teal(c) >= cut_t or luma(c) >= skull + 10.0
                or luma(c) <= skull - 25.0)
    bx0, by0, bx1, by1 = [int(round(v)) for v in box] if box else (x0, y0, x1, y1)
    lim = (max(x0, bx0), max(y0, by0), min(x1, bx1), min(y1, by1))
    if not (lim[0] <= cx <= lim[2] and lim[1] <= cy <= lim[3]):
        return None
    ends, bounded = [], {}
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        x, y = cx, cy
        while True:
            nx, ny = x + dx, y + dy
            if not (lim[0] <= nx <= lim[2] and lim[1] <= ny <= lim[3]):
                break
            if not is_lens(rows[ny][nx]):
                break
            x, y = nx, ny
        if lim[0] <= x <= lim[2] and lim[1] <= y <= lim[3]:
            if (x, y) in ((lim[0], cy), (lim[2], cy), (cx, lim[1]), (cx, lim[3])) \
                    and (lim[0] == x0 or lim[2] == x1 or lim[1] == y0 or lim[3] == y1):
                # The walk ran to the window: it is following the face, not the
                # lens.
                return None
            bounded[dx, dy] = (x, y) in ((lim[0], cy), (lim[2], cy),
                                         (cx, lim[1]), (cx, lim[3]))
        else:
            bounded[dx, dy] = True
        ends.append((x, y))
    # A chord that stopped at the lens's own geometry on BOTH sides of an axis
    # found no boundary at all along it: the figure would be the node box in
    # disguise, which is not what the frame shows (the pill's night dome fades
    # into a lit skull with no edge anywhere). Refuse instead.
    if (bounded.get((1, 0)) and bounded.get((-1, 0))) or \
            (bounded.get((0, 1)) and bounded.get((0, -1))):
        return None
    xs = [p[0] for p in ends] + [cx]
    ys = [p[1] for p in ends] + [cy]
    bx = (min(xs), min(ys), max(xs), max(ys))
    pix = [(x, y) for y in range(bx[1], bx[3] + 1)
           for x in range(bx[0], bx[2] + 1) if is_lens(rows[y][x])]
    if len(pix) < 12:
        return None
    return {"box": bx, "n": len(pix), "pixels": pix, "chords": True}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("still")
    ap.add_argument("--scene", required=True)
    ap.add_argument("--time", type=float, required=True)
    ap.add_argument("--head", default="assistHeadShell")
    ap.add_argument("--eye", action="append", default=None)
    ap.add_argument("--label", default="")
    a = ap.parse_args()
    eyes = a.eye or ["assistHeadEye-1", "assistHeadEye1"]
    try:
        w, h, rows = read_png(a.still)
    except (OSError, SystemExit, ValueError, struct.error, zlib.error) as exc:
        print(f"{a.still}: no measurement - {exc}")
        return 0
    # Before anything is measured: is this still a frame of this scene at all?
    # A figure taken from a still that belongs to another plate is worse than no
    # figure, because nothing in the output says it is wrong.
    why = check_pair(a.still, w, h, a.scene, a.time)
    if why:
        print(f"{why}")
        return 0
    # Without vork the scene cannot be asked for a single box, and every figure
    # below would be missing or invented. Say that, rather than dying in
    # subprocess with a traceback: a probe that crashes has said nothing.
    if not shutil.which("vork"):
        print(f"{a.still}: no measurement - vork is not on PATH, so the scene "
              f"cannot be asked for its boxes")
        return 0
    # The centre of the eye is the centre of its LENS, not of the assembly: a
    # face's seat is a sphere sunk in the skull whose projected box sits
    # behind and around the lens, and a window centred on the union measures the
    # wrong pixels. The lens part is called <eye>Body and is centred on the
    # eye's own axis in every design.
    boxes = ask_boxes(a.scene, [a.head] + eyes, a.time)
    boxes.update(ask_boxes(a.scene, [f"{e}Body" for e in eyes], a.time))
    view = view_at(a.scene, a.time)
    scene_nodes = (scene_json(a.scene) or {}).get("nodes", [])

    def all_names(nodes):
        for n in nodes:
            yield n.get("name") or ""
            yield from all_names(n.get("children") or [])

    # The delivered face's pupil is a sibling of its eye under the head, so the
    # whole tree is searched, not just the top level. Its name is <head>Pupil<side>
    # and the head's shell is <head>Shell.
    stem = a.head[:-5] if a.head.endswith("Shell") else a.head
    has_pupil = any(n.startswith(stem + "Pupil") for n in all_names(scene_nodes))
    tag = f"{a.label} " if a.label else ""
    hb = boxes.get(a.head)
    head_w = None
    eye_row = None
    skull = None
    for e in eyes:
        lens = boxes.get(f"{e}Body") or boxes.get(e)
        if lens:
            eye_row = int((lens[1] + lens[3]) / 2)
            break
    if hb and eye_row is not None:
        hx0, hy0, hx1, hy1 = [int(round(v)) for v in hb]
        box_w = hx1 - hx0
        # One basis for every face: the lit silhouette at the eye row, cut
        # between the background and the skull's own luma, which is read on the
        # forehead (skull_luma) rather than at the head box's centre, where a
        # wide dark mount would set the threshold.
        bg = min(luma(rows[eye_row][x])
                 for x in (max(0, hx0 - 40), max(0, hx0 - 20),
                           min(w - 1, hx1 + 20), min(w - 1, hx1 + 40)))
        skull = skull_luma(rows, w, h, (hx0 + hx1) / 2.0, eye_row, box_w)
        st = skull_teal(rows, w, h, (hx0 + hx1) / 2.0, eye_row, box_w)
        cut = bg + 0.45 * (skull - bg)
        l = max(0, hx0 - 60)
        while l < w - 1 and luma(rows[eye_row][l]) < cut:
            l += 1
        r = min(w - 1, hx1 + 60)
        while r > 0 and luma(rows[eye_row][r]) < cut:
            r -= 1
        head_w = r - l - 1
        print(f"{tag}face  visible {head_w:3d} px wide at row {eye_row}   "
              f"node box {box_w}x{int(hy1 - hy0)} px (with the antenna)   "
              f"skull {skull:5.1f} bg {bg:5.1f}")
    # The basis is chosen for the FACE, not for the eye: if the hue group fails
    # on either eye, both are measured as axis chords. A block of measurements
    # that mixes a region's box with a chord would put the two eyes on different
    # bases and invite a comparison that means nothing.
    plan = {}
    for e in eyes:
        b = boxes.get(e)
        if not b:
            print(f"{tag}eye   {e}: no box")
            continue
        lens = boxes.get(f"{e}Body") or b
        # The eye's axis, from the scene, not from a part's box: see eye_axis.
        axis = eye_axis(a.scene, e, a.time, view, w, h)
        if axis:
            cx, cy = int(round(axis[0])), int(round(axis[1]))
        else:
            cx = int((lens[0] + lens[2]) / 2)
            cy = int((lens[1] + lens[3]) / 2)
        # A window sized off the HEAD, not off the node: a face's lens is a
        # shallow sphere whose node box is the whole sphere (68 px for a 33 px
        # eye), so a window grown from it reaches the teal rim light on the
        # skull's edge and measures the head instead of the eye.
        half = max(22, 0.13 * head_w) if head_w else 34
        win = (cx - half, cy - half, cx + half, cy + half)
        plan[e] = {"box": b, "lens": lens, "cx": cx, "cy": cy, "win": win,
                   "half": half,
                   "blob": teal_blob(rows, w, h, win, (cx, cy),
                                     skull if skull else 160.0)}
    # The chord path needs the axis inside the lens, which the delivered face's
    # dark pupil is not: a chord from there would measure the pupil.
    use_chords = (not has_pupil) and any(v["blob"] is None
                                         for v in plan.values())
    for e, v in plan.items():
        b, lens = v["box"], v["lens"]
        cx, cy, win, half = v["cx"], v["cy"], v["win"], v["half"]
        blob = v["blob"]
        if use_chords:
            blob = axis_extent(rows, w, h, win, (cx, cy),
                               skull if skull else 160.0,
                               st if st is not None else 8.0, lens)
        if not blob:
            print(f"{tag}eye   {e}: the lens does not separate from the skull in "
                  f"this frame (centre ({cx},{cy}))")
            continue
        bx = blob["box"]
        ew, eh = bx[2] - bx[0] + 1, bx[3] - bx[1] + 1
        if blob.get("chords"):
            print(f"{tag}eye   {e}: the lens's lit body runs into its mount or "
                  f"the skull, so it is measured as chords along its axes")
        if blob.get("border") and ew * eh > 0.85 * (2 * half + 1) ** 2:
            # The group fills the window: it is the window, not the eye.
            print(f"{tag}eye   {e}: the lens does not separate from the skull in "
                  f"this frame (the teal group fills the {2 * half + 1} px window)")
            continue
        lum = [luma(rows[y][x]) for x, y in blob["pixels"]]
        p10, p50, p90 = pct(lum, 0.10), pct(lum, 0.50), pct(lum, 0.90)
        mean = sum(lum) / len(lum)
        sd = math.sqrt(sum((v - mean) ** 2 for v in lum) / len(lum))
        ring = [luma(rows[y][x]) for x, y in
                ((bx[0] - 4, cy), (bx[2] + 4, cy),
                 (cx, bx[1] - 4), (cx, bx[3] + 4))
                if 0 <= x < w and 0 <= y < h]
        ring_mean = sum(ring) / len(ring)
        print(f"{tag}eye   {e}  lens {ew:3d}x{eh:3d} px  "
              f"node box {int(b[2] - b[0])}x{int(b[3] - b[1])} px  "
              f"at ({bx[0]},{bx[1]})-({bx[2]},{bx[3]})")
        mo = mount_outline(rows, w, h, ((bx[0] + bx[2]) / 2.0, (bx[1] + bx[3]) / 2.0),
                           int(0.5 * max(ew, eh) + 22), skull if skull else 160.0)
        if mo and mo["rms"] <= 1.5:
            print(f"{tag}mount outline r {mo['r']:5.1f} px  ellipse resid "
                  f"{mo['resid']:4.1f} px pp (rms {mo['rms']:4.2f}, "
                  f"{mo['n']}/360 rays)")
        elif mo:
            # Several dark bands round the eye, so the 360 rays do not all stop
            # at the same boundary and a fit through them says nothing. A number
            # here would be a lie, so none is printed.
            print(f"{tag}mount outline: several dark bands round the eye, "
                  f"not measured")
        print(f"{tag}      luma p10 {p10:5.1f}  p50 {p50:5.1f}  p90 {p90:5.1f}  "
              f"spread {p90 - p10:5.1f}  sd {sd:5.2f}  "
              f"skull beside {ring_mean:5.1f}  step {p50 - ring_mean:+6.1f}")
        rb = rim_band(rows, w, h, (cx, cy), 0.5 * max(ew, eh),
                      skull if skull else 160.0)
        if rb:
            wd = (f"width {rb['width']:3.0f} px ({rb['width_rays']}/360 rays "
                  f"ended inside 8 px)" if rb["width"] is not None
                  else f"width not read ({rb['width_rays']}/360 rays ended "
                       f"inside 8 px)")
            print(f"{tag}      rim {rb['luma']:5.1f} luma  {wd}  "
                  f"(1-8 px beyond the lens edge; "
                  f"rim-skull {rb['luma'] - (skull if skull else 160.0):+6.1f}  "
                  f"rim-lens {rb['luma'] - p50:+6.1f})")
        it = interior(rows, w, h, bx)
        if it:
            print(f"{tag}      interior (22 % in) quadrants "
                  + " ".join(f"{v:5.1f}" for v in it["quad"])
                  + f"  spread {it['q_spread']:4.1f}  p10-p90 "
                  f"{it['p90'] - it['p10']:4.1f}  within +-5 {100 * it['within']:3.0f}%")
    return 0


if __name__ == "__main__":
    # A probe that crashes has said nothing; one that prints a wrong figure has
    # lied. Anything unforeseen is reported as one line and exits zero, the same
    # as a refused pair.
    try:
        sys.exit(main())
    except (IndexError, KeyError, ZeroDivisionError, AttributeError,
            OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f"internal error, no measurement: {type(exc).__name__}: {exc}")
        sys.exit(0)

#!/usr/bin/env python3
"""Measures a line of text as the renderer draws it, not as the DOM measures it.

A line that fits its box in a browser measurement can still wrap in the
delivered film. hyperframes resolves "Inter" to its own bundled face, which is
wider than the system fallback the DOM probes run against, so a row measured at
566 px can render at 600 px and break onto a second line inside a box built for
one. The DOM cannot answer the question; only the renderer can, and this probe
asks the renderer.

    python3 tools/text_fit.py assets/promo-film/index-vertical-es-ES.html
    python3 tools/text_fit.py COMPOSITION.html --at 13.4,14.2
    python3 tools/text_fit.py COMPOSITION.html --step 0.25

Every line of text is found in the page itself - each element whose own child is
a text node and which has no element children - together with the window of the
scene it belongs to, so nothing has to be listed and kept in step. At each
moment it takes the renderer's own still (`hyperframes snapshot`) and the box
the DOM gives that line at that moment, and compares the two:

It answers one question: does the line render on more lines than the
composition lays out? Ink taller than the box is exactly that, and it is the
defect a DOM measurement cannot see.

A line outside its scene's window is skipped: it is in the page but not on
screen, and hyperframes is what stops drawing it. A line whose effective opacity
is under 0.05 is skipped for the same reason. A box the still carries no ink in
is counted, not named: a line mid-fade can be under the ink threshold, and that
is not the question this asks.

It prints figures and always exits zero, and it says nothing about how a line
looks.
"""
import argparse
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HYPERFRAMES = os.path.expanduser(
    "~/.mahbot/hyperframes/node_modules/hyperframes/bin/hyperframes.mjs")
# A box height is rounded to whole pixels and a descender can sit a pixel past
# it, so a line is only "taller than its box" past this slack.
SLACK = 2
# The largest seam inside one wrapped line, in pixels, as opposed to the gap
# between two blocks.
GAP = 6


def read_png(path):
    """An 8-bit PNG as (width, height, channels, pixels)."""
    data = open(path, "rb").read()
    i, idat, w, h, depth, colour = 8, b"", 0, 0, 0, 0
    while i < len(data):
        length = struct.unpack(">I", data[i:i + 4])[0]
        kind, body = data[i + 4:i + 8], data[i + 8:i + 8 + length]
        i += 12 + length
        if kind == b"IHDR":
            w, h, depth, colour = struct.unpack(">IIBB", body[:10])
        elif kind == b"IDAT":
            idat += body
        elif kind == b"IEND":
            break
    if depth != 8:
        sys.exit("text_fit: only 8-bit stills are read, got %d" % depth)
    ch = {0: 1, 2: 3, 4: 2, 6: 4}[colour]
    raw = zlib.decompress(idat)
    stride = w * ch
    out = bytearray(w * h * ch)
    prev = bytearray(stride)
    pos = 0
    for y in range(h):
        kind = raw[pos]
        pos += 1
        line = bytearray(raw[pos:pos + stride])
        pos += stride
        if kind == 1:
            for x in range(ch, stride):
                line[x] = (line[x] + line[x - ch]) & 255
        elif kind == 2:
            for x in range(stride):
                line[x] = (line[x] + prev[x]) & 255
        elif kind == 3:
            for x in range(stride):
                left = line[x - ch] if x >= ch else 0
                line[x] = (line[x] + ((left + prev[x]) >> 1)) & 255
        elif kind == 4:
            for x in range(stride):
                a = line[x - ch] if x >= ch else 0
                b = prev[x]
                c = prev[x - ch] if x >= ch else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                near = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                line[x] = (line[x] + near) & 255
        out[y * stride:(y + 1) * stride] = line
        prev = line
    return w, h, ch, out


def ink_run(png, box, box_h, threshold=150):
    """The run of ink rows that the box's own line belongs to.

    The window reaches half a box height above and below, because a line that
    wrapped overflows the box it was laid out for. What it finds there is only
    counted when it joins the ink inside the box: a wrapped line sits directly
    under the first with at most a seam of a few pixels between the glyphs, a
    separate block sits further off, so the run tells the two apart without
    knowing the layout. Returns the run as (first row, last row), or None when
    the box carries no ink."""
    w, h, ch, px = png
    x0, y0, x1, y1 = box
    pad = min(30, int(box_h * 0.6))
    x0, x1 = max(0, x0), min(w, x1)
    rows = []
    for y in range(max(0, y0 - pad), min(h, y1 + pad)):
        start = (y * w + x0) * ch
        end = (y * w + x1) * ch
        if end > start and max(px[start:end]) >= threshold:
            rows.append(y)
    if not rows:
        return None
    # Glyphs of two stacked lines do not touch - at a line height of 1 there is
    # a seam of a pixel or two - so a run may step over a small gap. A separate
    # block sits further away than this, which is what keeps the two apart.
    runs, run = [], [rows[0]]
    for y in rows[1:]:
        if y - run[-1] <= GAP:
            run.append(y)
        else:
            runs.append(run)
            run = [y]
    runs.append(run)
    best = None
    for run in runs:
        overlap = min(run[-1], y1) - max(run[0], y0)
        if overlap > 0 and (best is None or overlap > best[0]):
            best = (overlap, run)
    if best is None:
        return None
    return best[1][0], best[1][-1]


def dom_lines(composition, step_frames):
    """Every line of text and its box per frame, from the composition itself."""
    out = tempfile.mktemp(suffix=".json")
    run = subprocess.run(["node", os.path.join(ROOT, "tools", "dom_path.mjs"),
                          composition, "--text", out, str(step_frames)],
                         capture_output=True)
    if run.returncode != 0:
        sys.exit("text_fit: the composition could not be read: "
                 + run.stderr.decode()[:300])
    data = json.load(open(out))
    os.unlink(out)
    return data


def stills(composition, times):
    """The renderer's own still at each moment, as {frame: png path}."""
    folder = tempfile.mkdtemp(prefix="text-fit-")
    run = subprocess.run(["node", HYPERFRAMES, "snapshot", composition,
                          "--at", ",".join("%.4f" % t for t in times),
                          "--no-end", "-o", folder], capture_output=True)
    if run.returncode != 0:
        sys.exit("text_fit: the renderer gave no stills: "
                 + run.stderr.decode()[-300:])
    found = {}
    for name in os.listdir(folder):
        if not name.startswith("frame-"):
            continue
        at = float(name.split("-at-")[1][:-5])
        found[round(at * 30)] = os.path.join(folder, name)
    return found, folder


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("composition")
    ap.add_argument("--at", help="comma-separated moments in seconds")
    ap.add_argument("--step", type=float, default=0.5,
                    help="seconds between moments (default 0.5)")
    ap.add_argument("--fps", type=int, default=30)
    args = ap.parse_args()

    # A named moment has to be read at that frame, so the boxes come per frame;
    # an even sweep can afford to step.
    step_frames = 1 if args.at else max(1, int(round(args.step * args.fps)))
    data = dom_lines(args.composition, step_frames)
    duration = data["duration"]
    if args.at:
        frames = [round(float(t) * args.fps) for t in args.at.split(",")]
    else:
        frames = list(range(0, int(duration * args.fps), step_frames))
    times = [n / args.fps for n in frames]
    shots, folder = stills(args.composition, times)

    windows = {l["selector"]: (l["start"], l["end"]) for l in data["lines"]}
    by_frame = {f["frame"]: f for f in data["frames"]}
    name = os.path.basename(args.composition)
    bad = 0
    seen = 0
    empty = 0
    for n, t in zip(frames, times):
        frame = by_frame.get(n)
        png_path = shots.get(n)
        if not frame or not png_path:
            continue
        png = read_png(png_path)
        for sel, boxes in frame["boxes"].items():
            start, end = windows.get(sel, (0, None))
            if end is not None and not (start - 1e-6 <= t < end + 1e-6):
                continue
            for box in boxes:
                x0, y0, x1, y1 = box
                if x1 - x0 < 4 or y1 - y0 < 4:
                    continue
                span = ink_run(png, box, y1 - y0)
                if span is None:
                    empty += 1
                    continue
                seen += 1
                ink_h = span[1] - span[0] + 1
                box_h = y1 - y0
                if ink_h > box_h * 1.35 + SLACK:
                    print("%s f%d t=%.2f %s renders on more lines than its box: "
                          "box %d px, ink %d px, box %s"
                          % (name, n, t, sel, box_h, ink_h, box))
                    bad += 1
    shutil.rmtree(folder, ignore_errors=True)
    print("%s: %d line-boxes measured, %d on more lines than their box, "
          "%d with no ink in the still" % (name, seen, bad, empty))
    return 0


if __name__ == "__main__":
    sys.exit(main())

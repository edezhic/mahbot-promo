#!/usr/bin/env python3
"""Builds the round's contact sheets: every face as a whole frame and a 1:1 crop.

The owner judges the faces on these sheets, so each panel says which face it is
and the sheet says which plate and which moment. A face is shown twice over, side
by side: its whole frame at delivery size - 1920x1080 or 1080x1920, never scaled,
because the ticket's question is how the eye reads in the picture - and a 1:1
crop of the face at delivery pixel size beside it, where the ring is counted. The
labels are drawn with a 5x7 bitmap font kept in this file: no imaging library on
this machine has text, and the sheet has to be reproducible from the workspace
alone.

    python3 tools/contact_sheet.py --dir generated/faces-v99

Writes one sheet per cut, state and moment: contact-<cut>-day-neutral.png,
contact-<cut>-day-smile.png and contact-<cut>-night.png. Panels: the face that
ships, raw; the same face as the delivered film shows it, cut from the film's own
frame and captioned with the moment it was cut at - which is not the sheet's
moment, and a panel that did not say so would put two different moments under one
header. `--faces` sets the list.

The smile moment is a sheet of its own because it is the state the brow cant and
the wider mouth are for: at 4.0 s both brows lift and the mouth widens,
and a sheet that only showed the neutral face would leave the owner judging the
one thing the round changed about the mouth on the one frame it is not doing
anything.
"""
import argparse
import json
import os
import struct
import subprocess
import sys
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from face_probe import read_png_bytes  # noqa: E402  (the probe's reader, one copy)

BG = (11, 15, 20)
INK = (201, 211, 217)
DIM = (120, 132, 140)
ACCENT = (70, 227, 192)

# 5x7 glyphs, one string per row. Only what the labels need.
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
    "W": "#...#|#...#|#...#|#...#|#.#.#|##.##|#...#",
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
}

# sheet -> (cut, state, moment, header)
SHEETS = {
    "contact-landscape-day-neutral.png":
        ("landscape", "day", "neutral", "LANDSCAPE DAY - NEUTRAL - 5.0 S"),
    "contact-landscape-day-smile.png":
        ("landscape", "day", "smile", "LANDSCAPE DAY - SMILE - 4.0 S"),
    "contact-landscape-night.png":
        ("landscape", "night", "", "LANDSCAPE NIGHT - NEUTRAL - 2.0 S INTO THE NIGHT WINDOW"),
    "contact-portrait-day-neutral.png":
        ("portrait", "day", "neutral", "PORTRAIT DAY - NEUTRAL - 5.0 S"),
    "contact-portrait-day-smile.png":
        ("portrait", "day", "smile", "PORTRAIT DAY - SMILE - 4.0 S"),
    "contact-portrait-night.png":
        ("portrait", "night", "", "PORTRAIT NIGHT - NEUTRAL - 2.0 S INTO THE NIGHT WINDOW"),
}
CROP = {"landscape": (300, 260), "portrait": (400, 360)}
GAP = 12
PAD = 14
# The sheet is 2260 or 1520 px wide because the whole frames are on it at
# delivery size, so a label that was legible on the old 950 px sheet would be
# half its size when this one is fitted to a screen. The text is sized for the
# sheet it is drawn on, not for the pixel.
HEADER_SCALE = 4
LABEL_SCALE = 3
LABEL_H = 40
HEADER_H = 44

# What the delivered panel is, written into the empty frame column beside its
# crop: the panel is the one thing on the sheet that is not a raw still, and a
# reader who does not know that will judge the face against the wrong picture.
CALIBRATION = (
    "THE FACE THAT SHIPS AS THE DELIVERED FILM SHOWS IT",
    "DARK WASH AND H.264 ENCODE - NOT A RAW STILL",
    "CUT AT THE MOMENT NAMED BELOW",
    "JUDGE THE FACE AGAINST THIS PANEL",
)


def text_w(s, scale):
    return len(s) * 6 * scale - scale


def draw_text(rows, x, y, s, scale, ink):
    """Blits one line of the bitmap font, 1 px per dot scaled by `scale`.

    The canvas is rows of RGB bytes, so one glyph pixel is a 3-byte write.
    """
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
    """Copies a decoded PNG's rows onto the canvas at (x, y), 1:1, clipped."""
    x0 = x * 3
    for yy, srow in enumerate(src):
        py = y + yy
        if not (0 <= py < len(rows)):
            continue
        row = rows[py]
        n = min(len(srow), len(row) - x0)
        if n > 0:
            row[x0:x0 + n] = srow[:n]


def png_size(path):
    """(width, height) from a PNG's own header, without decoding the frame."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"{path}: not a PNG")
    return struct.unpack(">II", head[16:24])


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


def panels(folder, cut, state, moment, faces):
    """(label, whole frame or None, 1:1 crop, note) per panel, in reading order.

    The face is on the sheet twice: raw, and as the delivered film shows it -
    the film's dark wash and its encode are what the owner actually sees, and the
    ring is the first thing a wash can swallow. The delivered panel is a crop of
    the film's own frame, so it has no raw frame beside it and its note carries
    the moment the frame was cut at: the sheet's header names a different moment,
    and two panels of the same face under one header without saying so would read
    as the same moment. Each panel has its whole frame at delivery size and its
    crop beside it.
    """
    out = []
    for name in faces:
        if name == "delivered":
            if moment not in ("", "neutral"):
                # The film's own frame is cut where the face is clear of its
                # panels, and that is the neutral face: pasting it into a sheet
                # of another moment would label a 12.0 s face as 4.0 s.
                print(f"delivered panel is the neutral moment: skipped on the "
                      f"{moment} sheet")
                continue
            src = os.path.join(folder, f"delivered-{cut}-{state}-face.png")
            stamp = os.path.join(folder, f"delivered-{cut}-{state}.json")
            if not (os.path.exists(src) and os.path.exists(stamp)):
                # The film's own frame is cut where the face is clear of its
                # panels; there is such a moment in the day plate, and the
                # night beat has the stats sitting over his face. A sheet
                # without it is still a sheet, and says so. Without the crop's
                # own record of its moment there is no honest caption for it,
                # so the panel is skipped rather than guessed at.
                why = ("no crop" if not os.path.exists(src)
                       else "no record of the moment it was cut at")
                print(f"delivered panel skipped on {cut} {state}: {why}")
                continue
            with open(stamp) as fh:
                at = float(json.load(fh)["time"])
            out.append(("IN THE FILM", None, src, f"CUT AT {at:.1f} S"))
            continue
        stem = "-".join(v for v in (name, cut, state, moment) if v)
        note = {"shipped": "AS THE SCENE BUILDS IT"}.get(name, "")
        out.append((name.upper(), os.path.join(folder, stem + ".png"),
                    os.path.join(folder, stem + "-face.png"), note))
    return out


def sheet(folder, fname, cut, state, moment, header, faces):
    """One row per panel: the whole frame at delivery size, the crop beside it."""
    cw, ch = CROP[cut]
    cells = []
    for label, frame, crop, note in panels(folder, cut, state, moment, faces):
        for src in (frame, crop):
            if src and not os.path.exists(src):
                raise SystemExit(f"missing still: {src}")
        fw, fh = png_size(frame) if frame else (0, 0)
        cells.append((label, frame, crop, note, fw, fh))
    fcol = max(c[4] for c in cells)
    w = PAD * 2 + fcol + (GAP if fcol else 0) + cw
    row_h = [max(fh, ch) for _, _, _, _, _, fh in cells]
    h = (PAD * 2 + HEADER_H + sum(r + LABEL_H for r in row_h)
         + GAP * (len(cells) - 1))
    rows = [bytearray(bytes(BG) * w) for _ in range(h)]
    draw_text(rows, PAD, PAD, header, HEADER_SCALE, INK)
    y = PAD + HEADER_H
    for (label, frame, crop, note, fw, fh), rh in zip(cells, row_h):
        if frame:
            paste(rows, PAD, y, read_png_bytes(frame)[2])
        else:
            # Nothing to show in the frame column: the panel says what it is.
            for k, line in enumerate(CALIBRATION):
                draw_text(rows, PAD, y + rh // 2 - 90 + k * 44, line,
                          LABEL_SCALE, DIM)
        paste(rows, PAD + fcol + GAP, y + (rh - ch) // 2,
              read_png_bytes(crop)[2])
        ink = ACCENT if note else INK
        draw_text(rows, PAD, y + rh + 10, label, LABEL_SCALE, ink)
        if note:
            draw_text(rows, PAD + text_w(label, LABEL_SCALE) + 16, y + rh + 10,
                      note, LABEL_SCALE, DIM)
        y += rh + LABEL_H + GAP
    out = os.path.join(folder, fname)
    write_png(out, w, h, rows)
    print(f"{out}  {w}x{h}  {len(cells)} panels")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--faces", default=None,
                    help="comma-separated panel names, in sheet order; the "
                         "default is the face as rendered, then the film's own "
                         "frame of it")
    a = ap.parse_args()
    if a.faces:
        faces = [n.strip() for n in a.faces.split(",") if n.strip()]
    else:
        # Two panels: the face as it is rendered, and the same face as the
        # delivered film shows it.
        faces = ["shipped", "delivered"]
    for fname, (cut, state, moment, header) in SHEETS.items():
        sheet(a.dir, fname, cut, state, moment, header, faces)
    return 0


if __name__ == "__main__":
    sys.exit(main())

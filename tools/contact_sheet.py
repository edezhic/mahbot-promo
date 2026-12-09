#!/usr/bin/env python3
"""Builds the round's contact sheets: every face's 1:1 crop, labelled.

The owner judges the faces on these sheets, so each panel says which face it
is and the sheet says which plate and which moment. The crops are pasted at
1:1 - no scaling, because an enlarged face lies about how it reads - and the
labels are drawn with a 5x7 bitmap font kept in this file: no imaging library
on this machine has text, and the sheet has to be reproducible from the
workspace alone.

    python3 tools/contact_sheet.py --dir generated/faces-v93

Writes contact-landscape-day-neutral.png, contact-landscape-night.png and
contact-portrait-day-neutral.png into that folder, panels in the order the
shipped face first and then the reference, which is the only other face the
generator still renders.
"""
import argparse
import os
import struct
import subprocess
import sys
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from face_probe import read_png  # noqa: E402  (the probe's reader, one copy)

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
    "contact-landscape-night.png":
        ("landscape", "night", "", "LANDSCAPE NIGHT - NEUTRAL - 2.0 S INTO THE NIGHT WINDOW"),
    "contact-portrait-day-neutral.png":
        ("portrait", "day", "neutral", "PORTRAIT DAY - NEUTRAL - 5.0 S"),
}
CROP = {"landscape": (300, 260), "portrait": (400, 360)}
GAP = 12
PAD = 14
LABEL_H = 26
HEADER_H = 34


def text_w(s, scale):
    return len(s) * 6 * scale - scale


def draw_text(rows, x, y, s, scale, ink):
    """Blits one line of the bitmap font, 1 px per dot scaled by `scale`."""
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
                    for dx in range(scale):
                        px = x + (i * 6 + gx) * scale + dx
                        if 0 <= px < len(rows[0]):
                            rows[py][px] = ink


def write_png(path, w, h, rows):
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        for x in range(w):
            raw.extend(bytes(rows[y][x]))

    def chunk(t, b):
        return (struct.pack(">I", len(b)) + t + b
                + struct.pack(">I", zlib.crc32(t + b) & 0xffffffff))
    hdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    with open(path, "wb") as fh:
        fh.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", hdr)
                 + chunk(b"IDAT", zlib.compress(bytes(raw))) + chunk(b"IEND", b""))


def names():
    """The shipped face, then the reference - the order the sheets are read in."""
    out = subprocess.run([sys.executable, "-c",
                          "import sys; sys.path.insert(0, %r);"
                          "import build_scene as b;"
                          "print(' '.join(sorted(b.FACE_CHOICES)))"
                          % os.path.join(ROOT, "assets", "promo-bots")],
                         capture_output=True, text=True)
    if out.returncode:
        raise SystemExit(out.stderr.strip() or "cannot read FACE_CHOICES")
    return ["shipped"] + out.stdout.split()


def sheet(folder, fname, cut, state, moment, header, panels):
    cw, ch = CROP[cut]
    cols = 3
    nrows = (len(panels) + cols - 1) // cols
    cell_h = ch + LABEL_H
    w = PAD * 2 + cols * cw + (cols - 1) * GAP
    h = PAD * 2 + HEADER_H + nrows * cell_h + (nrows - 1) * GAP
    rows = [[BG] * w for _ in range(h)]
    draw_text(rows, PAD, PAD, header, 2, INK)
    for i, name in enumerate(panels):
        r, c = divmod(i, cols)
        x = PAD + c * (cw + GAP)
        y = PAD + HEADER_H + r * (cell_h + GAP)
        stem = "-".join(v for v in (name, cut, state, moment) if v)
        src = os.path.join(folder, stem + "-face.png")
        if not os.path.exists(src):
            raise SystemExit(f"missing crop: {src}")
        sw, sh, crows = read_png(src)
        for yy in range(min(sh, ch)):
            rows[y + yy][x:x + min(sw, cw)] = list(crows[yy][:cw])
        label = name.upper()
        ink = ACCENT if name == "delivered" else INK
        draw_text(rows, x, y + ch + 8, label, 2, ink)
        if name == "delivered":
            draw_text(rows, x + text_w(label, 2) + 12, y + ch + 8,
                      "- SHIPS TODAY", 2, DIM)
    out = os.path.join(folder, fname)
    write_png(out, w, h, rows)
    print(f"{out}  {w}x{h}  {len(panels)} panels")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    a = ap.parse_args()
    panels = names()
    for fname, (cut, state, moment, header) in SHEETS.items():
        sheet(a.dir, fname, cut, state, moment, header, panels)
    return 0


if __name__ == "__main__":
    sys.exit(main())

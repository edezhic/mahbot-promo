#!/usr/bin/env python3
"""Cuts the hero's face out of the delivered film, for the calibration panel.

A raw still is not what the owner sees. The film lays a dark wash over the
plate and encodes it to H.264 yuv420p, and the ring round the eye is exactly
the thing a wash can swallow: a 1.4 px line at 76 luma in a raw frame is a
softer, dimmer line in the delivered one. So the sheet carries the face twice -
raw, and as the film shows it - and the ring is judged against what the owner
will actually see rather than against a brighter picture.

The crop must come from a film that carries THIS face: the delivered pair is one
plate render behind the generator until the plates are rebuilt, and a crop cut
from an older film would put a face the scene no longer builds under a caption
saying "in the film".

The frame is cut from the delivered film at a moment the face is clear of the
film's panels, and the crop is placed by the same head box the stills use: the
film plays the plate 1:1, so the scene's own projection at that time gives the
crop's centre. Nothing is scaled.

    python3 tools/delivered_face.py --film generated/mahbot-promo-1920x1080.mp4 \
        --scene assets/promo-bots/shot1080.json --time 12.0 --cut landscape \
        --out generated/faces-v99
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
from face_probe import read_png_bytes  # noqa: E402

CROP = {"landscape": (300, 260), "portrait": (400, 360)}


def head_box(scene, t):
    q = [{"node": "assistHeadShell", "read": "screen", "at": [t]}]
    r = subprocess.run(["vork", "ask", scene, "-"], input=json.dumps(q),
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr.strip() or "vork ask failed")
    ans = json.loads(r.stdout)
    return ans[0][0]["box"] if ans and ans[0] and ans[0][0] else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--film", required=True)
    ap.add_argument("--scene", required=True)
    ap.add_argument("--time", type=float, required=True)
    ap.add_argument("--cut", default="landscape", choices=sorted(CROP))
    ap.add_argument("--state", default="day")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    frame = os.path.join(a.out, f"delivered-{a.cut}-{a.state}.png")
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a.time), "-i", a.film,
                        "-frames:v", "1", "-y", frame],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr.strip() or "ffmpeg failed")
    w, h, rows = read_png_bytes(frame)
    box = head_box(a.scene, a.time)
    cw, ch = CROP[a.cut]
    cx, cy = ((box[0] + box[2]) / 2.0, (box[1] + box[3]) / 2.0) if box \
        else (w / 2.0, h / 2.0)
    x0 = max(0, min(w - cw, int(round(cx - cw / 2.0))))
    y0 = max(0, min(h - ch, int(round(cy - ch / 2.0))))
    raw = bytearray()
    for y in range(y0, y0 + ch):
        raw.append(0)
        raw.extend(rows[y][x0 * 3:(x0 + cw) * 3])

    def chunk(t, b):
        return (struct.pack(">I", len(b)) + t + b
                + struct.pack(">I", zlib.crc32(t + b) & 0xffffffff))
    hdr = struct.pack(">IIBBBBB", cw, ch, 8, 2, 0, 0, 0)
    dst = os.path.join(a.out, f"delivered-{a.cut}-{a.state}-face.png")
    with open(dst, "wb") as fh:
        fh.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", hdr)
                 + chunk(b"IDAT", zlib.compress(bytes(raw))) + chunk(b"IEND", b""))
    # The crop's moment, written beside it. The contact sheet captions this
    # panel with it: the sheet is built at the neutral moment of the raw stills,
    # and a panel of another moment under the same header has to say which.
    with open(os.path.join(a.out, f"delivered-{a.cut}-{a.state}.json"), "w") as fh:
        json.dump({"film": os.path.basename(a.film), "time": a.time,
                   "crop": [x0, y0, cw, ch]}, fh, indent=1)
        fh.write("\n")
    print(f"{frame} and {dst}  crop ({x0},{y0}) {cw}x{ch} from the head box, "
          f"cut at {a.time:.1f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Measures the send: where the typed line is, frame by frame, against the plate.

The chat beat's message is one DOM object that leaves the composer and flies
into the hero's palm. Two things about it can only be measured, never eyeballed:
how it comes to rest (the last visible steps of the two cuts, which must match)
and how close it passes to a head or a lit limb.

    tools/send_probe.py --cut both

It reads the message's rect from the composition itself (`tools/dom_path.mjs`,
seeking the timeline that will be rendered) and the plate's own boxes from the
scene JSON (`vork ask`), then prints:

  - the per-frame rect and its edge steps through the send;
  - the gap from the rect to each head, both as the head's projected BOX and as
    its SILHOUETTE (the ellipse inscribed in that box - a head is a sphere, so
    the ellipse is what the lens actually draws);
  - the gap to the forearms and palms the line passes;
  - the arrival, the last visible steps of both cuts side by side.

A gap is positive when the rect clears the shape and negative by the depth of
the overlap. It is a diagnostic: it prints its readings and always exits zero.
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMPOSITIONS = {"landscape": "assets/promo-film/index.html",
                "portrait": "assets/promo-film/index-vertical.html"}
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build_film  # the one place a language's composition name is decided


def composition_tag(cut, lang=None):
    """The resolution tag of the composition on disk for this cut: read from the
    composition itself, because a diagnostic that assumed a size would measure a
    1080 scene against a 720 composition and call the difference a fault. None
    when the composition is absent or declares a size the schedule does not
    define."""
    lang = lang or build_film.DEFAULT_LANG
    path = os.path.join(ROOT, "assets", "promo-film",
                        build_film.out_name(cut, lang))
    try:
        with open(path) as fh:
            text = fh.read()
    except OSError:
        return None
    m = re.search(r'data-width="(\d+)"\s+data-height="(\d+)"', text)
    if not m:
        return None
    wh = (int(m.group(1)), int(m.group(2)))
    for tag in build_film.sizes():
        if build_film.frame(cut, tag) == wh:
            return tag
    return None


def scene_of(cut, lang):
    """The scene to measure the composition against: the one at the composition's
    own resolution, and nothing when there is none at that resolution."""
    tag = composition_tag(cut, lang)
    if tag is None:
        return None
    return build_film.scene_path(cut, "day", tag)


HEADS = {"hero": "assistHeadShell", "docs": "head_docsShell",
         "code": "head_codeShell", "media": "head_mediaShell",
         "net": "head_netShell"}
LIMBS = ["arm_assist_1Fore", "arm_assist_1Palm", "arm_assist_-1Fore",
         "arm_docs_1Fore", "arm_docs_-1Fore", "arm_docs_1Palm",
         "arm_docs_-1Palm", "arm_media_-1Fore", "arm_media_1Fore",
         "arm_code_1Fore", "arm_net_1Fore"]
FPS = 30


def dom_rects(cut, lang="ru", step=1):
    """The message's client rect per frame, from the composition's own timeline."""
    comp = os.path.join(ROOT, "assets", "promo-film",
                        build_film.out_name(cut, lang))
    tag = "" if lang == "ru" else "-" + lang
    sel = os.path.join(ROOT, "build", f"send-probe-selectors-{cut}{tag}.json")
    out = os.path.join(ROOT, "build", f"send-probe-path-{cut}{tag}.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(sel, "w") as fh:
        json.dump([{"selector": "#sent", "label": "sent", "start": 6.6,
                    "duration": 3.4}], fh)
    r = subprocess.run(["node", os.path.join(ROOT, "tools", "dom_path.mjs"),
                        comp, sel, out, str(step)],
                       capture_output=True, text=True)
    if r.returncode:
        print(f"send: cannot read the composition ({r.stderr.strip()[:200]})")
        return None
    with open(out) as fh:
        data = json.load(fh)
    return {f["frame"]: (tuple(f["boxes"]["#sent"][0])
                         if f["boxes"].get("#sent") else None)
            for f in data["frames"]}


def ask(scene, names, times):
    """Projected screen boxes of the named plate nodes at every time."""
    qs = [{"node": n, "read": "screen", "at": times} for n in names]
    r = subprocess.run(["vork", "ask", os.path.join(ROOT, scene), "-"],
                       input=json.dumps(qs), capture_output=True, text=True)
    if r.returncode:
        print(f"send: vork ask did not answer ({r.stderr.strip()[:200]})")
        return None
    ans = json.loads(r.stdout)
    out = {}
    for n, per in zip(names, ans):
        out[n] = [tuple(a["box"]) if a and a.get("inside", 0) > 0 else None
                  for a in per]
    return out


def box_gap(rect, box):
    """Signed gap between a rect and a box; negative is the overlap depth."""
    if box is None:
        return None
    dx = max(box[0] - rect[2], rect[0] - box[2])
    dy = max(box[1] - rect[3], rect[1] - box[3])
    if dx > 0 and dy > 0:
        return math.hypot(dx, dy)
    if dx > 0:
        return dx
    if dy > 0:
        return dy
    return -min(rect[2] - box[0], box[2] - rect[0],
                rect[3] - box[1], box[3] - rect[1])


def ellipse_gap(rect, box, samples=90):
    """Signed gap between a rect and the ellipse inscribed in box.

    Positive: the rect clears the ellipse (the nearest ellipse point to the
    rect). Negative: how deep the rect reaches into it. The ellipse is sampled
    finely and the distance is taken to the nearest sampled point, which is
    exact enough at 1080p for a reading in pixels.
    """
    if box is None:
        return None
    cx, cy = (box[0] + box[2]) / 2.0, (box[1] + box[3]) / 2.0
    rx, ry = (box[2] - box[0]) / 2.0, (box[3] - box[1]) / 2.0
    if rx <= 0 or ry <= 0:
        return None
    best = None
    inside = False
    n = 720
    for i in range(n):
        a = 2.0 * math.pi * i / n
        px, py = cx + rx * math.cos(a), cy + ry * math.sin(a)
        dx = max(rect[0] - px, 0.0, px - rect[2])
        dy = max(rect[1] - py, 0.0, py - rect[3])
        d = math.hypot(dx, dy)
        if best is None or d < best:
            best = d
        if rect[0] <= px <= rect[2] and rect[1] <= py <= rect[3]:
            inside = True
    if not inside:
        return best
    # Inside: report how far the deepest ellipse point reaches past the rect edge.
    depth = 0.0
    for i in range(n):
        a = 2.0 * math.pi * i / n
        px, py = cx + rx * math.cos(a), cy + ry * math.sin(a)
        if rect[0] <= px <= rect[2] and rect[1] <= py <= rect[3]:
            depth = max(depth, min(px - rect[0], rect[2] - px,
                                   py - rect[1], rect[3] - py))
    return -depth


def steps(rows, key):
    """Per-frame deltas of one rect edge over the rows, as (frame, delta)."""
    out = []
    for prev, cur in zip(rows, rows[1:]):
        if prev[1] is None or cur[1] is None:
            continue
        out.append((cur[0], cur[1][key] - prev[1][key]))
    return out


def plate_frame(plate, frame, crop, fps=FPS):
    """One frame of a delivered plate as rows of luma, cropped to (x, y, w, h)."""
    x, y, w, h = crop
    t = frame / float(fps) + 0.5 / fps
    # format=gray first: on the plate's own yuv420p a crop would round x and w
    # to even numbers, and the reading would be of a box one pixel off.
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.4f}", "-i",
                        plate, "-frames:v", "1", "-vf",
                        f"format=gray,crop={w}:{h}:{x}:{y}", "-f", "rawvideo",
                        "-pix_fmt", "gray", "-"], capture_output=True)
    if r.returncode or len(r.stdout) != w * h:
        return None
    return [r.stdout[i * w:(i + 1) * w] for i in range(h)]


def head_on_plate(plate, frame, box, pad=18):
    """Where the head actually is on the delivered frame.

    Finds the lit body inside the projected box (expanded by pad) at half the
    step from the local background to the peak, so the bloom around the head is
    excluded and the sphere's own edge is what is measured. Returns the bbox
    and how far its centre sits from the projected box's centre - the reading
    that says the plate is where the measurement thinks it is.
    """
    x0, y0, x1, y1 = [int(v) for v in box]
    cw, ch = (x1 - x0) + 2 * pad, (y1 - y0) + 2 * pad
    got = plate_frame(plate, frame, (x0 - pad, y0 - pad, cw, ch))
    if got is None:
        return None
    rows = got
    ring = []
    for i in range(cw):
        ring += [rows[0][i], rows[1][i], rows[-1][i], rows[-2][i]]
    for j in range(ch):
        ring += [rows[j][0], rows[j][1], rows[j][-1], rows[j][-2]]
    ring.sort()
    bg = ring[len(ring) // 2]
    peak = max(max(r) for r in rows)
    th = bg + 0.5 * (peak - bg)
    lo_x = lo_y = 10 ** 6
    hi_x = hi_y = -1
    for j, row in enumerate(rows):
        for i, v in enumerate(row):
            if v >= th:
                lo_x, hi_x = min(lo_x, i), max(hi_x, i)
                lo_y, hi_y = min(lo_y, j), max(hi_y, j)
    if hi_x < 0:
        return None
    cx = (x0 - pad) + (lo_x + hi_x) / 2.0
    cy = (y0 - pad) + (lo_y + hi_y) / 2.0
    return (cx - (x0 + x1) / 2.0, cy - (y0 + y1) / 2.0,
            (hi_x - lo_x + 1) - (x1 - x0), (hi_y - lo_y + 1) - (y1 - y0))


def delivered(args, cut, rects, boxes, times):
    """The two readings only the delivered plate can give.

    - the light under the message's ink: what the words are seen against, as
      the plate's luma where they are (mean, worst, and the contrast ratio to
      the ink's own near-white);
    - the heads' rendered edge, measured on the frame: the gap from the
      message to the first lit pixel of the nearest head, so the clearance is
      read off the delivered picture and not off a box that promises it.
    """
    if args.plate_file:
        plate = args.plate_file
    else:
        # The plate this cut plays at its own resolution, from the one place
        # that decides which set that is - not a hardcoded 1080 file.
        import media
        set_ = media.played_set(composition_tag(cut) or build_film.default_size())
        plate = os.path.join(ROOT, "assets/promo-film/assets",
                             set_["files"][cut]["day"] if set_ else "")
    if not os.path.exists(plate):
        print(f"\n  delivered: no plate at {os.path.relpath(plate, ROOT)}")
        return
    print(f"\n  delivered plate: {os.path.relpath(plate, ROOT)}")
    print("  frame   ink rect               plate under the ink (mean/max)"
          "   CR    nearest head")
    for i, n in enumerate(range(args.f0, args.f1 + 1)):
        r = rects.get(n)
        if r is None:
            continue
        x0, y0 = int(r[0]), int(r[1])
        w, h = max(int(r[2]) - x0, 1), max(int(r[3]) - y0, 1)
        rows = plate_frame(plate, n, (x0, y0, w, h))
        if rows is None:
            continue
        vals = [v for row in rows for v in row]
        mean = sum(vals) / len(vals)
        mx = max(vals)

        def rel(v):
            c = v / 255.0
            return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
        cr = (rel(240) + 0.05) / (rel(mx) + 0.05)
        near = None
        for label, node in HEADS.items():
            bx = boxes[node][i]
            if bx is None:
                continue
            g = box_gap(r, bx)
            if near is None or g < near[1]:
                near = (label, g, bx, ellipse_gap(r, bx))
        tail = ""
        if near:
            tail = (f"{near[0]} box {near[1]:.0f}px / silhouette "
                    f"{near[3]:.0f}px")
            got = head_on_plate(plate, n, near[2])
            if got:
                tail += (f"; its lit body on the frame sits "
                         f"{got[0]:+.0f},{got[1]:+.0f} px from the box centre")
        print(f"  {n:5d}  ({x0},{y0})-({x0+w},{y0+h})   {mean:6.1f} / {mx:3d}"
              f"       {cr:4.2f}   {tail}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cut", default="both",
                    choices=["landscape", "portrait", "both"])
    ap.add_argument("--lang", default="ru",
                    help="the language of the composition to read (ru)")
    ap.add_argument("--from", dest="f0", type=int, default=198)
    ap.add_argument("--to", dest="f1", type=int, default=299)
    ap.add_argument("--arrival", type=int, default=8,
                    help="how many of the last moving frames to show")
    ap.add_argument("--plate", action="store_true",
                    help="also read the delivered plate's pixels: the light "
                         "under the ink and the heads' lit extent")
    ap.add_argument("--plate-file", dest="plate_file", default=None,
                    help="read this plate instead of the one timings.json names")
    ap.add_argument("--lit", type=int, default=80,
                    help="luma above which a plate pixel counts as lit (80)")
    args = ap.parse_args()

    cuts = ["landscape", "portrait"] if args.cut == "both" else [args.cut]
    times = [n / FPS for n in range(args.f0, args.f1 + 1)]
    summary = {}
    for cut in cuts:
        rects = dom_rects(cut, args.lang)
        if rects is None:
            continue
        names = list(HEADS.values()) + LIMBS
        scene = scene_of(cut, args.lang)
        if scene is None:
            print(f"\n=== {cut} ({args.lang}): the composition declares no frame "
                  "the schedule defines; nothing measured")
            continue
        boxes = ask(scene, names, times)
        if boxes is None:
            continue
        print(f"\n=== {cut} ({args.lang}): frames {args.f0}-{args.f1} "
              f"({len(times)} times, plate {os.path.relpath(scene, ROOT)})")
        rows = [(n, rects.get(n)) for n in range(args.f0, args.f1 + 1)]
        print("frame      rect                  head gaps (box / silhouette) "
              "   closest limb")
        tight = {}
        for i, (n, r) in enumerate(rows):
            if r is None:
                continue
            hg = []
            for label, node in HEADS.items():
                bx = boxes[node][i]
                gb = box_gap(r, bx)
                ge = ellipse_gap(r, bx)
                if gb is None:
                    continue
                hg.append((label, gb, ge))
                if gb < tight.get(label, (1e9, None))[0]:
                    tight[label] = (gb, n)
            worst = min(hg, key=lambda t: t[1]) if hg else None
            limb = []
            for node in LIMBS:
                g = box_gap(r, boxes[node][i])
                if g is not None and g < 12:
                    limb.append(f"{node.replace('arm_', '')}:{g:.0f}")
            mark = ""
            if worst and worst[1] < 8:
                mark = f"  << {worst[0]} {worst[1]:.0f}px"
            print(f"{n:5d} ({r[0]:4.0f},{r[1]:4.0f})-({r[2]:4.0f},{r[3]:4.0f})"
                  f"  " + " ".join(f"{l}:{gb:5.1f}/{ge:5.1f}" for l, gb, ge in hg)
                  + ("  " + " ".join(limb) if limb else "") + mark)
        print("closest approach to each head (box): "
              + ", ".join(f"{k} {v[0]:.1f}px at f{v[1]}" for k, v in tight.items()))
        # Arrival: the last frames where the rect still moves.
        moving = [n for n, r in rows if r is not None]
        # The last frame on which the block still moves: after it the rect holds.
        last = moving[-1]
        for n, r in rows:
            if r is not None and n > moving[0] and r != rects.get(n - 1):
                last = n
        print(f"\n  arrival, {cut}: last visible steps of the block "
              f"(x0, x1 = left/right edge, y1 = bottom)")
        tail = [(n, rects[n]) for n in moving if n >= last - args.arrival - 1]
        prev_r = None
        arr = []
        for n, r in tail:
            if prev_r is None:
                d = (0, 0, 0)
            else:
                d = (r[0] - prev_r[0], r[2] - prev_r[2], r[3] - prev_r[3])
            arr.append((n, r, d))
            prev_r = r
        for n, r, d in arr:
            print(f"  f{n}  ({r[0]:.0f},{r[1]:.0f})-({r[2]:.0f},{r[3]:.0f})  "
                  f"w={r[2]-r[0]:.0f} h={r[3]-r[1]:.0f}  "
                  f"steps dx0={d[0]:+.1f} dx1={d[1]:+.1f} dy1={d[2]:+.1f}")
        summary[cut] = arr
        if args.plate:
            delivered(args, cut, rects, boxes, times)

    if len(summary) == 2:
        print("\n=== arrival side by side (right edge and bottom, px per frame)")
        a = summary["landscape"]
        b = summary["portrait"]
        n = max(len(a), len(b))
        print(f"{'frame':>6} {'landscape':>22} {'portrait':>22}")
        for k in range(n):
            fa = a[k] if k < len(a) else None
            fb = b[k] if k < len(b) else None
            sa = f"f{fa[0]} dx1={fa[2][1]:+.1f} dy1={fa[2][2]:+.1f}" if fa else ""
            sb = f"f{fb[0]} dx1={fb[2][1]:+.1f} dy1={fb[2][2]:+.1f}" if fb else ""
            print(f"{k:6d} {sa:>22} {sb:>22}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Fails when an overlay card or line of text lands on a bot's head, bead or hand.

The plate is a background and the film's DOM sits on top of it, so the two can
only be compared in screen space: this reads the overlay boxes the composition
itself reports per frame (`tools/dom_path.mjs`, from the timeline that will be
rendered) and the projected boxes of the plate's own objects (`vork ask`, from
the scene JSON that will be rendered), and intersects them.

    tools/overlap_check.py --cut portrait

It runs before the film render, on the day scene and the composition, and says
which frame, which object and which overlay. Coverage is the share of the
object's own box the overlay covers. A run of coverage at or above
`--min-coverage` (default 0.85) that lasts no longer than `--max-frames`
(default 3) is a failure: the object flashes out of the picture for a few
frames. A longer steady run is a note, because that is composition - a tagline
sitting over the hero's bead for its whole beat. Overlaps within `--tolerance`
(default 2.0 px) at the edges are ignored.
"""
import argparse
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TIMINGS = json.load(open(os.path.join(ROOT, "timings.json")))
SCENES = {"landscape": "assets/promo-bots/shot1080.json",
          "portrait": "assets/promo-bots/shot1080-vertical.json"}
COMPOSITIONS = {"landscape": "assets/promo-film/index.html",
                "portrait": "assets/promo-film/index-vertical.html"}

HEADS = ["head_docs", "head_code", "head_media", "head_net", "assistHead"]
BEADS = ["head_docsTip", "head_codeTip", "head_mediaTip", "head_netTip",
         "assistHeadTip"]
PALMS = [f"arm_{station}_{side}Palm"
         for station in ("docs", "code", "media", "net", "assist")
         for side in (1, -1)]


def ask_boxes(scene, names, times):
    """Projected screen boxes of the named 3D nodes at every time, via vork."""
    questions = [{"node": n, "read": "screen", "at": times} for n in names]
    r = subprocess.run(["vork", "ask", scene, "-"],
                       input=json.dumps(questions), capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"vork ask failed: {r.stderr.strip()}")
    answers = json.loads(r.stdout)
    out = {}
    for name, per_time in zip(names, answers):
        boxes = []
        for a in per_time:
            boxes.append(tuple(a["box"]) if a and a.get("inside", 0) > 0 else None)
        out[name] = boxes
    return out


def dom_path(cut, step):
    scene = os.path.join(ROOT, COMPOSITIONS[cut])
    sel = os.path.join(ROOT, "build", f"dom-selectors-{cut}.json")
    out = os.path.join(ROOT, "build", f"dom-path-{cut}.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(TIMINGS["dom"], open(sel, "w"))
    subprocess.run(["node", os.path.join(ROOT, "tools", "dom_path.mjs"),
                    scene, sel, out, str(step)], check=True)
    return json.load(open(out))


def overlap(a, b):
    x0, y0 = max(a[0], b[0]), max(a[1], b[1])
    x1, y1 = min(a[2], b[2]), min(a[3], b[3])
    if x1 <= x0 or y1 <= y0:
        return 0.0
    inter = (x1 - x0) * (y1 - y0)
    area = max(1.0, (a[2] - a[0]) * (a[3] - a[1]))
    return inter / area


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cut", default="landscape", choices=sorted(SCENES))
    ap.add_argument("--step", type=int, default=1,
                    help="sample every Nth frame (default every frame: a single "
                         "frame is enough for an object to flash out of the picture)")
    ap.add_argument("--min-coverage", type=float, default=0.85,
                    help="coverage at which the object is gone from the picture")
    ap.add_argument("--max-frames", type=int, default=3,
                    help="a covered run no longer than this is a flicker")
    ap.add_argument("--tolerance", type=float, default=2.0,
                    help="pixels of overlap ignored at the edges")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    path = dom_path(args.cut, args.step)
    times = [f["t"] for f in path["frames"]]
    names = HEADS + BEADS + PALMS
    boxes = ask_boxes(os.path.join(ROOT, SCENES[args.cut]), names, times)

    windows = {d["selector"]: (d["start"], d["start"] + d["duration"])
               for d in TIMINGS["dom"]}
    labels = {d["selector"]: d["label"] for d in TIMINGS["dom"]}

    # Coverage of every object by every overlay, frame by frame. A steady
    # overlap is composition (the tagline sits over the hero's bead for its
    # whole beat); a short run that appears and disappears is the defect: the
    # object flashes out of the picture for a few frames.
    series = {}
    for i, fr in enumerate(path["frames"]):
        t = fr["t"]
        for sel, rects in fr["boxes"].items():
            a, b = windows[sel]
            if not (a <= t < b):
                continue
            for name in names:
                obj = boxes[name][i]
                if not obj:
                    continue
                cov = 0.0
                for rect in rects:
                    c = overlap(obj, rect)
                    w, h = obj[2] - obj[0], obj[3] - obj[1]
                    if w * c >= args.tolerance and h * c >= args.tolerance:
                        cov = max(cov, c)
                series.setdefault((sel, name), []).append((i, t, cov, obj, rects))

    failures, notes = [], []
    for (sel, name), rows in series.items():
        runs, run = [], []
        for row in rows:
            if row[2] >= args.min_coverage:
                run.append(row)
            elif run:
                runs.append(run)
                run = []
        if run:
            runs.append(run)
        for run in runs:
            i0, t0, cov0 = run[0][0], run[0][1], run[0][2]
            i1 = run[-1][0]
            before = next((r[2] for r in rows if r[0] == i0 - 1), 0.0)
            after = next((r[2] for r in rows if r[0] == i1 + 1), 0.0)
            flicker = len(run) <= args.max_frames
            record = {"frame": i0, "time": round(t0, 3), "object": name,
                      "overlay": sel, "label": labels[sel],
                      "coverage": round(cov0, 3), "frames": len(run),
                      "object_box": list(run[0][3])}
            (failures if flicker else notes).append(record)
    # Cases listed in timings.json overlap.known are reported, not failed.
    known = TIMINGS.get("overlap", {}).get("known", [])
    for r in list(failures):
        if any(k["object"] == r["object"] and k["overlay"] == r["overlay"]
               and abs(k["frame"] - r["frame"]) <= 2 for k in known):
            r["known"] = True
            failures.remove(r)
            notes.append(r)
    failures.sort(key=lambda r: r["frame"])
    notes.sort(key=lambda r: -r["coverage"])

    if args.json:
        print(json.dumps({"cut": args.cut, "failures": failures,
                          "notes": notes}, indent=1))
    else:
        for r in failures:
            print(f"frame {r['frame']}, object {r['object']}, "
                  f"overlaps {r['label']} ({r['overlay']}) "
                  f"by {r['coverage']:.0%} for {r['frames']} frame(s) at {r['time']:.2f}s")
        for r in notes:
            mark = "known" if r.get("known") else "note"
            print(f"{mark}: frame {r['frame']}, object {r['object']}, "
                  f"{r['label']} covers it by {r['coverage']:.0%} "
                  f"for {r['frames']} frame(s) at {r['time']:.2f}s")
        print(f"{args.cut}: {len(failures)} blocking, {len(notes)} notes")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())

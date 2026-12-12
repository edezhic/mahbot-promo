#!/usr/bin/env python3
"""Reports where an overlay card or line of text lands on a bot's head, bead or hand.

A diagnostic, not a gate. The plate is a background and the film's DOM sits on
top of it, so the two can only be compared in screen space: this reads the
overlay boxes the composition itself reports per frame (`tools/dom_path.mjs`,
from the timeline that will be rendered) and the projected boxes of the plate's
own objects (`vork ask`, from the scene JSON that will be rendered), and
intersects them.

    tools/overlap_check.py --cut portrait

Coverage is the share of the object's own box the overlay covers. A run of
coverage at or above `--min-coverage` (default 0.85) that lasts no longer than
`--max-frames` (default 3) is printed as a `short cover`: the object would be
out of the picture for a few frames. A longer steady run is printed as a
`steady cover`, because that is composition - a tagline sitting over the hero's
bead for its whole beat. Overlaps within `--tolerance` (default 2.0 px) at the
edges are ignored.

It prints what it measured and always exits zero. Nothing in ./build.sh runs
it, and no reading of it can fail anything. When it cannot measure - no
renderer, no browser, no scene - it says so and still exits zero.
"""
import argparse
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build_film  # the one place a language's composition name and a scene's
                   # resolution are decided


def composition_frame(cut, lang):
    """The frame the composition on disk declares, and the resolution tag it is.

    A diagnostic compares a plate against the film that plays it, and the two
    only mean anything in the same pixel space: a 1080 scene against a 720
    composition is two different pictures. So the composition is asked for its
    own size - data-width/data-height, which the build wrote from the schedule -
    and the scene is looked for at that resolution. None when the composition is
    absent or declares a size the schedule does not define."""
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
    w, h = int(m.group(1)), int(m.group(2))
    for tag in build_film.sizes():
        if build_film.frame(cut, tag) == (w, h):
            return tag, (w, h)
    return None


COMPOSITIONS = {"landscape": "assets/promo-film/index.html",
                "portrait": "assets/promo-film/index-vertical.html"}

HEADS = ["head_docs", "head_code", "head_media", "head_net", "assistHead"]
BEADS = ["head_docsTip", "head_codeTip", "head_mediaTip", "head_netTip",
         "assistHeadTip"]
PALMS = [f"arm_{station}_{side}Palm"
         for station in ("docs", "code", "media", "net", "assist")
         for side in (1, -1)]


def say(msg):
    """One observation line; this tool reports, it does not judge."""
    print(f"overlap: {msg}")


def ask_boxes(scene, names, times):
    """Projected screen boxes of the named 3D nodes at every time, via vork.

    None when the renderer cannot answer: no scene, no vork, or output that is
    not the JSON the query promised. Every one of those is said out loud and
    none of them stops the run.
    """
    if not os.path.exists(scene):
        rel = os.path.relpath(scene, ROOT)
        say(f"no scene at {rel if not rel.startswith('..') else scene}; "
            "nothing measured")
        return None
    questions = [{"node": n, "read": "screen", "at": times} for n in names]
    try:
        r = subprocess.run(["vork", "ask", scene, "-"],
                           input=json.dumps(questions), capture_output=True,
                           text=True)
    except OSError as e:
        say(f"cannot run vork ({e.strerror}); nothing measured")
        return None
    if r.returncode:
        why = r.stderr.strip().splitlines()
        say("vork ask did not answer"
            + (f" ({why[-1]})" if why else "") + "; nothing measured")
        return None
    try:
        answers = json.loads(r.stdout)
        out = {}
        for name, per_time in zip(names, answers):
            out[name] = [tuple(a["box"]) if a and a.get("inside", 0) > 0 else None
                         for a in per_time]
    except (ValueError, KeyError, TypeError) as e:
        say(f"vork ask returned no boxes ({e}); nothing measured")
        return None
    return out


def dom_path(cut, lang, step, dom):
    """The composition's own overlay boxes per frame, or None when unreadable."""
    comp = os.path.join("assets", "promo-film", build_film.out_name(cut, lang))
    if not os.path.exists(os.path.join(ROOT, comp)):
        say(f"no composition at {comp}; nothing measured")
        return None
    # The Russian run keeps the names the check has always written; a language
    # sits beside them under its tag, so the two cannot overwrite each other.
    tag = "" if lang == "ru" else "-" + lang
    sel = os.path.join(ROOT, "build", f"dom-selectors-{cut}{tag}.json")
    out = os.path.join(ROOT, "build", f"dom-path-{cut}{tag}.json")
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(sel, "w") as fh:
            json.dump(dom, fh)
    except OSError as e:
        say(f"cannot write {os.path.relpath(sel, ROOT)} ({e.strerror}); "
            "nothing measured")
        return None
    try:
        r = subprocess.run(["node", os.path.join(ROOT, "tools", "dom_path.mjs"),
                            os.path.join(ROOT, comp), sel, out, str(step)],
                           capture_output=True, text=True)
    except OSError as e:
        say(f"cannot run node ({e.strerror}); nothing measured")
        return None
    if r.returncode:
        why = (r.stderr or r.stdout).strip().splitlines()
        say("the browser probe did not finish"
            + (f" ({why[-1]})" if why else "") + "; nothing measured")
        return None
    try:
        with open(out) as fh:
            return json.load(fh)
    except (OSError, ValueError) as e:
        say(f"the browser probe left no readable path ({e}); nothing measured")
        return None


def overlap(a, b):
    x0, y0 = max(a[0], b[0]), max(a[1], b[1])
    x1, y1 = min(a[2], b[2]), min(a[3], b[3])
    if x1 <= x0 or y1 <= y0:
        return 0.0
    inter = (x1 - x0) * (y1 - y0)
    area = max(1.0, (a[2] - a[0]) * (a[3] - a[1]))
    return inter / area


def measure(args, timings):
    """Every short and steady cover, or None when there was nothing to measure."""
    frame = composition_frame(args.cut, args.lang)
    if frame is None:
        say(f"the {args.cut} composition does not declare a frame the schedule "
            "defines; nothing measured")
        return None
    tag, (w, h) = frame
    path = dom_path(args.cut, args.lang, args.step, timings["dom"])
    if path is None:
        return None
    times = [f["t"] for f in path["frames"]]
    names = HEADS + BEADS + PALMS
    scene = build_film.scene_path(args.cut, "day", tag)
    if not os.path.exists(scene):
        say(f"the composition is {w}x{h} ({tag}) and there is no scene at that "
            f"resolution ({os.path.relpath(scene, ROOT)}); nothing measured - a "
            "scene at another resolution is a different pixel grid")
        return None
    boxes = ask_boxes(scene, names, times)
    if boxes is None:
        return None
    say(f"{args.cut} ({args.lang}): composition {w}x{h}, scene "
        f"{os.path.relpath(scene, ROOT)}")

    windows = {d["selector"]: (d["start"], d["start"] + d["duration"])
               for d in timings["dom"]}
    labels = {d["selector"]: d["label"] for d in timings["dom"]}

    # Coverage of every object by every overlay, frame by frame. A steady
    # cover is composition (a tagline sits over the hero's bead for its whole
    # beat); a short run that appears and disappears is the one to look at:
    # the object would be out of the picture for a few frames.
    series = {}
    for i, fr in enumerate(path["frames"]):
        t = fr["t"]
        for sel, rects in fr["boxes"].items():
            if sel not in windows:
                continue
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

    short, steady = [], []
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
            record = {"frame": i0, "time": round(t0, 3), "object": name,
                      "overlay": sel, "label": labels[sel],
                      "coverage": round(cov0, 3), "frames": len(run),
                      "object_box": list(run[0][3])}
            (short if len(run) <= args.max_frames else steady).append(record)
    # Cases listed in timings.json overlap.known are steady covers: someone has
    # already looked at them and called them composition.
    known = timings.get("overlap", {}).get("known", [])
    for r in list(short):
        if any(k["object"] == r["object"] and k["overlay"] == r["overlay"]
               and abs(k["frame"] - r["frame"]) <= 2 for k in known):
            r["known"] = True
            short.remove(r)
            steady.append(r)
    short.sort(key=lambda r: r["frame"])
    steady.sort(key=lambda r: -r["coverage"])
    return short, steady


def main():
    ap = argparse.ArgumentParser(
        description="Report where the film's overlays land on the plate's "
                    "heads, beads and palms. A diagnostic: it always exits 0.")
    ap.add_argument("--cut", default="landscape",
                    choices=sorted(COMPOSITIONS))
    ap.add_argument("--lang", default="ru",
                    help="the language of the composition to measure (ru)")
    ap.add_argument("--step", type=int, default=1,
                    help="sample every Nth frame (default every frame)")
    ap.add_argument("--min-coverage", type=float, default=0.85,
                    help="coverage at which the object counts as covered")
    ap.add_argument("--max-frames", type=int, default=3,
                    help="a covered run no longer than this is a short cover")
    ap.add_argument("--tolerance", type=float, default=2.0,
                    help="pixels of overlap ignored at the edges")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    try:
        with open(os.path.join(ROOT, "timings.json")) as fh:
            timings = json.load(fh)
        found = measure(args, timings)
        if found is None:
            if args.json:
                print(json.dumps({"cut": args.cut, "lang": args.lang,
                                  "measured": False}, indent=1))
            return 0
        short, steady = found
        if args.json:
            print(json.dumps({"cut": args.cut, "lang": args.lang,
                              "measured": True, "short": short,
                              "steady": steady}, indent=1))
            return 0
        for r in short:
            print(f"short cover: frame {r['frame']}, {r['object']} under "
                  f"{r['label']} ({r['overlay']}) by {r['coverage']:.0%} "
                  f"for {r['frames']} frame(s) at {r['time']:.2f}s")
        for r in steady:
            mark = "known" if r.get("known") else "steady cover"
            print(f"{mark}: frame {r['frame']}, {r['object']} under "
                  f"{r['label']} ({r['overlay']}) by {r['coverage']:.0%} "
                  f"for {r['frames']} frame(s) at {r['time']:.2f}s")
        print(f"{args.cut} ({args.lang}): {len(short)} short cover(s), "
              f"{len(steady)} steady cover(s)")
    except Exception as e:  # a diagnostic never fails anything that calls it
        say(f"could not measure ({e.__class__.__name__}: {e}); nothing measured")
    return 0


if __name__ == "__main__":
    sys.exit(main())

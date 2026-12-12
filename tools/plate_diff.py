#!/usr/bin/env python3
"""Compare two plates over the frames they share, in luma.

    python3 tools/plate_diff.py --old old.mp4 --new new.mp4

Two renders of the same scene are not byte-identical: both are H.264, so the
codec's own round trip is in every number here. That is the point of the figure.
The project's floor - what one render of a scene against another render of the
same scene comes to - is mean |dluma| 0.89 with 0.001 % of pixels more than 10
codes apart (measured by `tools/frame_diff.py` on a still against the frame of
the plate made from the same scene). A pair materially above that is a different
picture; a pair at it is the same picture.

Both files are decoded twice, by ffmpeg's own filters, so no frame ever passes
through Python: once as the absolute difference (`blend=difference`) for the mean
and the largest difference per frame, and once with every pixel above 10 codes
pushed to white for the share that is more than a codec apart. The share is what
a mean alone hides: a uniform shift of one code moves the mean and leaves every
pixel under 10.

`--json` prints the same figures as one object, for a report that has to quote
them without retyping them. It is a report, not a gate: it exits 0 whatever it
finds, and 2 only when a file cannot be read.
"""
import argparse
import json
import re
import subprocess
import sys

FRAME = re.compile(r"^frame:\s*(\d+)")
YAVG = re.compile(r"lavfi\.signalstats\.YAVG=([0-9.]+)")
YMAX = re.compile(r"lavfi\.signalstats\.YMAX=([0-9.]+)")
# The codec floor this project measures against: mean |dluma| and the share of
# pixels more than 10 codes apart, from tools/frame_diff.py on the same scene.
FLOOR_MEAN = 0.89
FLOOR_OVER10 = 0.001


def frames(path):
    """How many frames the video track holds, from the container's index."""
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
         "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", path],
        capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f"cannot read {path}: " + (out.stderr or "").strip())
    try:
        return int(out.stdout.strip().splitlines()[0])
    except (ValueError, IndexError):
        sys.exit(f"cannot read {path}: no frame count")


def measure(old, new, limit, prefilter):
    """Per-frame (mean, max) of the difference between the two files, or, with
    `prefilter`, of the pixels over 10 codes."""
    # Both inputs are converted to luma before they meet: blending yuv420p frames
    # and reading the result as luma is not the same picture (it comes out as a
    # flat grey whatever the inputs are), and the two files are the same size and
    # format anyway.
    chain = ("[0:v]format=gray[a];[1:v]format=gray[b];"
             "[a][b]blend=all_expr='abs(A-B)',"
             + ("lutyuv=y='if(gt(val,10),255,0)'," if prefilter else "")
             + "signalstats,metadata=print:file=-[o]")
    cmd = ["ffmpeg", "-v", "error", "-i", old, "-i", new,
           "-filter_complex", chain, "-map", "[o]",
           "-frames:v", str(limit), "-f", "null", "-"]
    run = subprocess.run(cmd, capture_output=True, text=True)
    if run.returncode != 0:
        sys.exit(f"cannot measure {old} against {new}: "
                 + (run.stderr or "").strip().splitlines()[-1])
    out, at = [], None
    for line in run.stdout.splitlines():
        m = FRAME.match(line)
        if m:
            at = int(m.group(1))
            continue
        m = YAVG.search(line)
        if m and at is not None:
            out.append([at, float(m.group(1)), 0.0])
            continue
        m = YMAX.search(line)
        if m and out:
            out[-1][2] = float(m.group(1))
    # The filter prints one block per frame it sees, which can be one more than
    # the range asked for; only the frames both files have are compared.
    return out[:limit]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--old", required=True)
    ap.add_argument("--new", required=True)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    n = min(frames(a.old), frames(a.new))
    if n <= 0:
        sys.exit("no frames to compare")
    luma = measure(a.old, a.new, n, prefilter=False)
    over = measure(a.old, a.new, n, prefilter=True)
    if len(luma) != n or len(over) != n:
        sys.exit(f"decoded {len(luma)} and {len(over)} frames of {n}")
    # The share pass counts a white pixel as 255, so its own mean over 255 is the
    # share of pixels more than 10 codes apart.
    shares = [f[1] / 255.0 for f in over]
    mean = sum(f[1] for f in luma) / n
    worst = max(luma, key=lambda f: f[1])
    report = {"frames": n,
              "mean": round(mean, 4),
              "worst_frame": worst[0],
              "worst_mean": round(worst[1], 4),
              "max": round(max(f[2] for f in luma), 1),
              "over10": round(100.0 * sum(shares) / n, 6),
              "worst_over10_frame": max(range(n), key=lambda i: shares[i]),
              "worst_over10": round(100.0 * max(shares), 6),
              "floor_mean": FLOOR_MEAN, "floor_over10": FLOOR_OVER10}
    if a.json:
        print(json.dumps(report))
        return
    print(f"{n} frames compared")
    print(f"mean |dluma|  {report['mean']:.4f}   (floor {FLOOR_MEAN})")
    print(f"worst frame   {report['worst_frame']}: mean {report['worst_mean']:.4f}")
    print(f"max |dluma|   {report['max']:.0f}")
    print(f"over 10 codes {report['over10']:.4f} %   (floor {FLOOR_OVER10} %)")
    print(f"worst frame   {report['worst_over10_frame']}: "
          f"{report['worst_over10']:.4f} %")


if __name__ == "__main__":
    main()

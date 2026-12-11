#!/usr/bin/env python3
"""Compare one rendered still with one frame of a delivered plate, in luma.

    python3 tools/frame_diff.py --still new.png --plate assets/promo-film/assets/bots-v100.mp4 \
        --frame 150 --box 840,680,1079,937

The still is the renderer's own PNG; the plate frame is decoded from the
delivered H.264, so a still never equals its own frame bit for bit - the codec
round trip and the colour conversion are in every number here. That is the
point: the tool exists to state the floor a difference has to clear. Render the
same frame from the scene the plate was made from and you have the floor; render
it from a changed scene and the question is whether the number outside a box
around the change is still the floor.

`--box x0,y0,x1,y1` names the region to leave out (the hero's face, when the
change is his face). Both halves are reported: inside the box and outside it,
each as mean |dluma|, p99, p99.9, the largest difference, and the share of
pixels over 10 codes - a mean alone is confounded by the colour conversion,
because a uniform shift of one code moves the mean and leaves every pixel under
10.

`--json` prints the same figures as one object, for a report that has to quote
them without retyping them. It is a report, not a gate: it exits 0 whatever it
finds, and 2 only when a file cannot be read or the box is not four numbers.
"""
import argparse
import json
import subprocess
import sys


def raw(path, frame=None):
    """Decode an image, or one frame of a video, to rgb24 bytes."""
    cmd = ["ffmpeg", "-v", "error"]
    if frame is not None:
        cmd += ["-i", path, "-vf", f"select=eq(n\\,{frame})",
                "-fps_mode", "passthrough", "-frames:v", "1"]
    else:
        cmd += ["-i", path, "-frames:v", "1"]
    cmd += ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    try:
        out = subprocess.run(cmd, capture_output=True, check=True).stdout
    except FileNotFoundError:
        sys.exit("ffmpeg is not on PATH")
    except subprocess.CalledProcessError as e:
        why = (e.stderr or b"").decode("utf-8", "replace").strip().splitlines()
        sys.exit(f"cannot read {path}" + (f": {why[-1]}" if why else ""))
    if not out:
        sys.exit(f"cannot read {path}: nothing decoded")
    return out


def size(path, frame=None):
    cmd = ["ffprobe", "-v", "error", "-select_streams", "v:0",
           "-show_entries", "stream=width,height", "-of", "csv=p=0"]
    if frame is None:
        cmd = ["ffprobe", "-v", "error", "-show_entries",
               "stream=width,height", "-of", "csv=p=0", path]
    else:
        cmd += [path]
    out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    w, h = (int(v) for v in out.strip().splitlines()[0].split(","))
    return w, h


def stats(diffs):
    """mean, p99, p99.9, max and the share over 10 codes, of a list of ints."""
    n = len(diffs)
    if not n:
        return None
    s = sorted(diffs)
    return {"n": n,
            "mean": round(sum(s) / n, 4),
            "p99": s[min(n - 1, int(n * 0.99))],
            "p999": s[min(n - 1, int(n * 0.999))],
            "max": s[-1],
            "over10": round(100.0 * sum(1 for v in s if v > 10) / n, 4)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--still", required=True, help="the renderer's own PNG")
    ap.add_argument("--plate", required=True, help="a delivered plate")
    ap.add_argument("--frame", type=int, default=0, help="the plate's frame index")
    ap.add_argument("--box", default=None, metavar="x0,y0,x1,y1",
                    help="the region to leave out of the outside figure")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    w, h = size(a.still)
    pw, ph = size(a.plate, a.frame)
    if (w, h) != (pw, ph):
        sys.exit(f"size differs: still {w}x{h}, plate frame {pw}x{ph}")
    A, B = raw(a.still), raw(a.plate, a.frame)
    if len(A) != len(B):
        sys.exit(f"decoded sizes differ: {len(A)} vs {len(B)} bytes")
    box = None
    if a.box:
        try:
            box = tuple(int(v) for v in a.box.split(","))
            assert len(box) == 4
        except (ValueError, AssertionError):
            sys.exit(f"--box wants x0,y0,x1,y1; got {a.box!r}")
    inside, outside = [], []
    for i in range(0, len(A), 3):
        d = abs((0.2126 * A[i] + 0.7152 * A[i + 1] + 0.0722 * A[i + 2])
                - (0.2126 * B[i] + 0.7152 * B[i + 1] + 0.0722 * B[i + 2]))
        v = int(round(d))
        if box:
            px = (i // 3) % w
            py = (i // 3) // w
            (inside if box[0] <= px <= box[2] and box[1] <= py <= box[3]
             else outside).append(v)
        else:
            outside.append(v)
    res = {"still": a.still, "plate": a.plate, "frame": a.frame,
           "size": [w, h], "box": list(box) if box else None,
           "all": stats(inside + outside),
           "inside": stats(inside) if box else None,
           "outside": stats(outside)}
    if a.json:
        print(json.dumps(res))
        return
    print(f"{a.still} vs {a.plate} frame {a.frame}, {w}x{h}"
          + (f", box {box}" if box else ""))
    for key in ("all", "inside", "outside"):
        s = res[key]
        if not s:
            continue
        print(f"  {key:8s} n {s['n']:9d}  mean {s['mean']:7.4f}  p99 {s['p99']:3d}"
              f"  p99.9 {s['p999']:3d}  max {s['max']:3d}  over10 {s['over10']:6.3f}%")


if __name__ == "__main__":
    main()

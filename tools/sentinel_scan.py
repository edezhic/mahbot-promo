#!/usr/bin/env python3
"""Count the renderer's non-finite sentinel in delivered media.

vork writes a refused sample as saturated magenta and records it in the render's
meta.json. The two do not always agree - a sample can be present in a still and
absent from the encoded video - so what a viewer sees is what this script
counts, frame by frame, over every frame of the file.

    python3 tools/sentinel_scan.py generated/mahbot-promo-1920x1080.mp4
    python3 tools/sentinel_scan.py assets/promo-film/assets/assets/promo-film/assets/*.mp4

The mask is magenta = R >= 100, B >= 110, G <= 80. The violet the film itself
uses (#9b8cff) sits around (156,140,255) and the documents station's authored
seal is the same family, so neither can fire: the delivered set (v102) fires on
no frame of the four plates or the two films, and the earlier set (v100) fired on
two frames of the landscape day plate, described in the generator's header. It is
still a colour threshold, not a semantic one - read a hit's coordinates against
the frame before believing it.

This is a report, not a gate: it exits 0 whether it finds a mark or not, and
exits 2 only if a file could not be read to its end - a missing path, a file
that is not a video, or a truncated one. A partial decode is never reported as a
clean file: ffmpeg's exit status, anything it writes to stderr (it runs at
-v error) and the decoded count against the container's own are all checked, so
a truncated stream that exits 0 with a quiet container count is still caught.
It is not part of ./build.sh - decoding a whole plate takes ten seconds and
belongs in a review, not in an instant manifest check.
"""
import argparse
import subprocess
import sys
import tempfile

# Byte-value thresholds, applied through bytes.translate: one lookup table per
# channel, then the three masks are ANDed as big integers, which keeps the whole
# frame in C and a plate of a thousand frames down to about ten seconds.
T_R = bytes(1 if i >= 100 else 0 for i in range(256))
T_G = bytes(1 if i <= 80 else 0 for i in range(256))
T_B = bytes(1 if i >= 110 else 0 for i in range(256))


def probe(path):
    """Return (width, height, expected_frames) for the first video stream.

    expected_frames is the container's own count, or None where ffprobe does
    not state one. Raises ValueError with a readable message for anything
    ffprobe cannot measure - a missing path, a directory, a file that is not a
    video.
    """
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height,nb_frames", "-of",
             "csv=p=0", path],
            capture_output=True, text=True, check=True).stdout.strip()
    except FileNotFoundError:
        raise ValueError("ffprobe is not on PATH")
    except subprocess.CalledProcessError as exc:
        detail = (exc.stderr or "").strip().splitlines()
        raise ValueError(detail[-1] if detail else "ffprobe could not read it")
    if not out:
        raise ValueError("no video stream")
    try:
        fields = out.splitlines()[0].split(",")
        w, h = int(fields[0]), int(fields[1])
        expected = int(fields[2]) if len(fields) > 2 and fields[2].isdigit() else None
        return w, h, expected
    except (ValueError, IndexError):
        raise ValueError(f"unexpected ffprobe output: {out!r}")


def scan(path, w, h, limit=8):
    """Decode every frame and return (frames, hits, ffmpeg_status, stderr)."""
    fs = w * h * 3
    err = tempfile.TemporaryFile()
    proc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-i", path, "-f", "rawvideo",
         "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stderr=err,
        bufsize=0)
    hits, frame = [], 0
    try:
        while True:
            chunks, got = [], 0
            while got < fs:                      # a pipe read may come short
                chunk = proc.stdout.read(fs - got)
                if not chunk:
                    break
                chunks.append(chunk)
                got += len(chunk)
            if got < fs:
                break
            buf = chunks[0] if len(chunks) == 1 else b"".join(chunks)
            r = int.from_bytes(buf[0::3].translate(T_R), "big")
            b = int.from_bytes(buf[2::3].translate(T_B), "big")
            if r & b:
                m = r & b & int.from_bytes(buf[1::3].translate(T_G), "big")
                if m:
                    raw = m.to_bytes(w * h, "big")
                    for j in [k for k in range(len(raw)) if raw[k]][:limit]:
                        x, y = j % w, j // w
                        o = (y * w + x) * 3
                        hits.append((frame, x, y, buf[o], buf[o + 1], buf[o + 2]))
            frame += 1
    finally:
        proc.stdout.close()
        status = proc.wait()
        err.seek(0)
        message = err.read().decode("utf-8", "replace").strip()
        err.close()
    return frame, hits, status, message


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("files", nargs="+")
    args = ap.parse_args()
    unreadable = 0
    for path in args.files:
        name = path.rsplit("/", 1)[-1]
        try:
            w, h, expected = probe(path)
            frames, hits, status, message = scan(path, w, h)
        except (ValueError, OSError) as exc:
            print(f"{name}: cannot read - {exc}")
            unreadable += 1
            continue
        # A partial decode must never read as a clean file. Three independent
        # signals, because a truncated stream does not always fail loudly:
        # ffmpeg's exit status, anything it wrote to stderr (we run at -v error,
        # so a message means a decode error), and the decoded count against the
        # container's own - which a remuxed stream may not state at all.
        if frames == 0:
            print(f"{name}: cannot read - no frames decoded")
            unreadable += 1
            continue
        if status != 0 or message:
            detail = message.splitlines()[-1] if message else f"exit {status}"
            print(f"{name}: cannot read to the end - decoded {frames} frames, "
                  f"ffmpeg said: {detail}")
            unreadable += 1
            continue
        if expected is not None and frames != expected:
            print(f"{name}: cannot read to the end - decoded {frames} of "
                  f"{expected} frames")
            unreadable += 1
            continue
        marks = sorted({f for f, *_ in hits})
        if not marks:
            print(f"{name}: {frames} frames, no sentinel")
        else:
            print(f"{name}: {frames} frames, sentinel on {len(marks)}: "
                  + ", ".join(str(f) for f in marks))
            for f, x, y, r, g, b in hits:
                print(f"    frame {f} ({f / 30:.3f} s) ({x},{y}) rgb {r},{g},{b}")
    # A report, not a gate: finding a mark is the answer, not a failure. Only a
    # file that could not be read to its end is an error.
    return 2 if unreadable else 0


if __name__ == "__main__":
    sys.exit(main())

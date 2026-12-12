#!/usr/bin/env python3
"""Compares two compositions of the same film at two resolutions.

The film is authored once, in the design frame, and a build lays it out at a
resolution by multiplying every length by one scale (tools/build_film.py). This
probe is the measurement of that sentence: it reads two generated compositions -
the same cut at two sizes - and checks, length by length, that the second is the
first multiplied by the ratio of their frames and nothing else.

    python3 tools/scale_probe.py --a 720.html --b 1080.html
    python3 tools/scale_probe.py --cut landscape --a 720 --b 1080

With `--a` and `--b` as resolution tags it builds both compositions into a
temporary folder instead of reading two files, so the proof is about the sources
as they stand and not about whatever was last written. Nothing is rendered.

What it compares, in the order each appears in the file:

  - the frame: data-width / data-height on #root, and the CSS frame variables;
  - every `Npx` length in the CSS and in the CSS strings the timeline carries;
  - every number that is the value of a pixel-valued timeline property (x, y,
    left, top, width, height, drift) and every relative move ("+=96").

A length that is one pixel or less at both sizes is a hairline and is counted
apart: the build keeps it where it is on purpose. Every other pair has to sit
within `--tolerance` (default 0.01 px) of `b * a_frame / b_frame`.

It also compares the words: every line with its numbers blanked out has to match
exactly, so a probe that finds the numbers right and a sentence different says
so. And it names the plates each composition plays, because two resolutions of
one film are two renders of two plates.

It prints figures and always exits zero.
"""
import argparse
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build_film

# The three kinds of length, in the order a line carries them: a CSS length, a
# pixel-valued timeline property, and the relative form. One pass, so the two
# files' lengths come out in the same order and can be compared pairwise.
# The same two kinds of length the build scales, with the same exclusions: a
# preceding hyphen keeps out the CSS `line-height` and `stroke-width`, which are a
# multiplier and a fraction of a viewBox and not lengths in the frame at all.
LENGTHS = re.compile(
    r"(?<![\w.-])(-?\d+(?:\.\d+)?)px\b"
    r"|(?<![\w.$-])(x|y|left|top|right|bottom|width|height|drift"
    r"|marginLeft|marginTop|marginRight|marginBottom|translateX|translateY)"
    r"(\s*:\s*)(-?\d+(?:\.\d+)?)(?![\w.%])"
    r"|([\"'])([+-]=)(\d+(?:\.\d+)?)\1")
NUMBER = re.compile(r"-?\d+(?:\.\d+)?")
FRAME = re.compile(r'data-width="(\d+)"\s+data-height="(\d+)"')
PLATE = re.compile(r'<video[^>]*src="assets/([^"]+)"')


def expand(text):
    """The file with the frame's own variables resolved.

    The frame is written twice in a composition - as `--fw`/`--fh` on the root,
    which the CSS uses, and as data-width/data-height on #root, which the
    renderer uses - so a length that is `var(--fw)` is a length all the same.
    Resolving it here keeps the length streams comparable when one build spells
    the frame out and another names it."""
    values = {}
    for name in ("--fw", "--fh"):
        m = re.search(re.escape(name) + r"\s*:\s*(-?\d+(?:\.\d+)?px)", text)
        if m:
            values[name] = m.group(1)
    for name, value in values.items():
        text = re.sub(r"var\(" + re.escape(name) + r"\)", value, text)
    # The declaration itself is the frame, which `frames:` reports; leaving it in
    # would put one extra length in the stream of whichever composition spells
    # the frame out, and shift every comparison after it by one.
    return re.sub(r"(--f[wh])\s*:\s*-?\d+(?:\.\d+)?px", r"\1: 0", text)


def lengths(text):
    """Every length in the file, in order: (kind, value, where)."""
    out = []
    for m in LENGTHS.finditer(text):
        line = text.count("\n", 0, m.start()) + 1
        if m.group(1) is not None:
            out.append(("css", float(m.group(1)), line))
        elif m.group(4) is not None:
            out.append(("js " + m.group(2), float(m.group(4)), line))
        else:
            out.append(("rel", float(m.group(7)), line))
    return out


def skeleton(text):
    """The file with every number blanked out: two compositions of one film
    differ in their numbers and in nothing else."""
    return [NUMBER.sub("#", line) for line in text.split("\n")]


def frame_of(text):
    m = FRAME.search(text)
    if not m:
        return None
    return int(m.group(1)), int(m.group(2))


def plates_of(text):
    return PLATE.findall(text)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--a", required=True,
                    help="a composition file, or a resolution tag")
    ap.add_argument("--b", required=True,
                    help="a composition file, or a resolution tag")
    ap.add_argument("--cut", default="landscape",
                    choices=sorted(build_film.CUTS))
    ap.add_argument("--lang", default=build_film.DEFAULT_LANG)
    ap.add_argument("--tolerance", type=float, default=0.01,
                    help="pixels a scaled length may miss its ratio by")
    args = ap.parse_args()

    import tempfile
    tmp = None
    try:
        if args.a in build_film.sizes() and args.b in build_film.sizes():
            # Built here, in memory, so the two texts are the sources as they
            # stand: no generated file has to be current for this to be true.
            known = build_film.languages()[args.lang]
            text_a = build_film.render(args.cut, args.lang, known, args.a)
            text_b = build_film.render(args.cut, args.lang, known, args.b)
            name_a, name_b = f"{args.cut}@{args.a}", f"{args.cut}@{args.b}"
        else:
            name_a, name_b = args.a, args.b
            with open(args.a) as fh:
                text_a = fh.read()
            with open(args.b) as fh:
                text_b = fh.read()
        print(f"scale: {name_a} against {name_b}")
        fa, fb = frame_of(text_a), frame_of(text_b)
        print(f"  frames: {fa[0]}x{fa[1]} and {fb[0]}x{fb[1]}" if fa and fb
              else "  frames: one of the two does not declare its size")
        if not fa or not fb:
            return 0
        want = fa[0] / float(fb[0])
        if abs(fa[1] / float(fb[1]) - want) > 1e-9:
            print(f"  the two frames are not the same shape: "
                  f"{fa[0] / fa[1]:.4f} against {fb[0] / fb[1]:.4f}")
        la, lb = lengths(expand(text_a)), lengths(expand(text_b))
        print(f"  lengths: {len(la)} in {name_a}, {len(lb)} in {name_b}")
        if len(la) != len(lb):
            print("  the two files do not carry the same lengths, so they are "
                  "not two resolutions of one layout")
        hair = scaled = 0
        worst = (0.0, None)
        for (ka, va, line), (kb, vb, _) in zip(la, lb):
            if ka != kb:
                print(f"  line {line}: {ka} against {kb}")
                continue
            if abs(vb) <= build_film.HAIRLINE and va == vb:
                hair += 1
                continue
            got = vb * want
            off = abs(va - got)
            scaled += 1
            if off > worst[0]:
                worst = (off, (line, ka, va, vb))
        print(f"  {scaled} length(s) scaled, {hair} hairline(s) held, "
              f"{len(la) - scaled - hair} pair(s) compared otherwise")
        if worst[1] is None:
            print("  every scaled length is exact")
        else:
            line, kind, va, vb = worst[1]
            print(f"  largest miss: line {line}, {kind} {vb:g} -> {va:g} "
                  f"against {vb * want:.4f} ({worst[0]:.4f} px)")
            print("  within tolerance" if worst[0] <= args.tolerance
                  else "  OUTSIDE TOLERANCE")
        sa, sb = skeleton(expand(text_a)), skeleton(expand(text_b))
        if len(sa) != len(sb):
            print(f"  words: {len(sa)} line(s) against {len(sb)}")
        else:
            diff = [i + 1 for i, (x, y) in enumerate(zip(sa, sb)) if x != y]
            print(f"  words: identical on every line" if not diff
                  else f"  words: {len(diff)} line(s) differ beyond their "
                       f"numbers, first at {diff[0]}")
        pa, pb = plates_of(text_a), plates_of(text_b)
        print(f"  plates: {', '.join(pa) or '-'} against {', '.join(pb) or '-'}")
    finally:
        if tmp:
            import shutil
            shutil.rmtree(tmp, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

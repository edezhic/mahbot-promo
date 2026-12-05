#!/usr/bin/env python3
"""Renders the film compositions from their sources and timings.json.

Every time the film shares with the plate - the cuts, the scene windows, the
plate's day and night windows, the audio - is written once in timings.json and
substituted into the composition here, so the HTML that hyperframes renders
carries literal values and nothing has to be fetched or computed at frame 0.

The per-cut plate files are chosen by the cut's own entry in timings.json.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILM = os.path.join(ROOT, "assets", "promo-film")
SRC = os.path.join(ROOT, "src")
TIMINGS = json.load(open(os.path.join(ROOT, "timings.json")))

# source -> rendered file, per cut
CUTS = {
    "landscape": ("index.src.html", "index.html"),
    "portrait": ("index-vertical.src.html", "index-vertical.html"),
}

TOKEN = re.compile(r"\{\{([a-z0-9_.]+)\}\}")


def num(x):
    """A time as the compositions write it: no trailing .0, no float tail."""
    x = round(float(x), 4)
    return str(int(x)) if x.is_integer() else repr(x)


def values(cut):
    film, plate = TIMINGS["film"], TIMINGS["plate"]
    beats = [float(b) for b in film["beats"]]
    v = {
        "fps": str(TIMINGS["fps"]),
        "film.duration": num(film["duration"]),
        "beats": ", ".join(num(b) for b in beats),
        "plate.day.start": num(plate["day"]["start"]),
        "plate.day.duration": num(plate["day"]["duration"]),
        "plate.day.media_start": num(plate["day"]["media_start"]),
        "plate.night.start": num(plate["night"]["start"]),
        "plate.night.duration": num(plate["night"]["duration"]),
        "plate.night.media_start": num(plate["night"]["media_start"]),
        "plate.day.file": plate["files"][cut]["day"],
        "plate.night.file": plate["files"][cut]["night"],
        "audio.file": TIMINGS["audio"]["file"],
        "audio.start": num(TIMINGS["audio"]["start"]),
        "audio.duration": num(TIMINGS["audio"]["duration"]),
    }
    for i, start in enumerate(beats, 1):
        end = beats[i] if i < len(beats) else float(film["duration"])
        v[f"scene.s{i}.start"] = num(start)
        v[f"scene.s{i}.duration"] = num(end - start)
        v[f"beat.s{i}"] = num(start)
    return v


def render(src_name, cut):
    text = open(os.path.join(SRC, src_name)).read()
    v = values(cut)
    missing = sorted({m.group(1) for m in TOKEN.finditer(text)} - set(v))
    if missing:
        sys.exit(f"{src_name}: no value for {', '.join(missing)}")
    return TOKEN.sub(lambda m: v[m.group(1)], text)


def main():
    for cut, (src, out) in CUTS.items():
        text = render(src, cut)
        path = os.path.join(FILM, out)
        open(path, "w").write(text)
        print(f"wrote {out}: {len(text.splitlines())} lines ({cut})")


if __name__ == "__main__":
    main()

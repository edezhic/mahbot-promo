#!/usr/bin/env python3
"""Renders the two film compositions from one template and two cut files.

`src/film.tmpl.html` is the film: its CSS, its markup and its timeline, written
once. `src/cuts/<cut>.json` carries only what a viewport decides - the frame's
size, where each object sits, the ids and shadows that differ, the plate files -
and `timings.json` carries the schedule. The generated `index.html` and
`index-vertical.html` hold literal values, so hyperframes renders exactly what
is on disk and nothing is fetched or computed at frame 0.

A token is `{{name}}`; a cut value may itself hold timing tokens, so the
substitution runs until the text is clean.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILM = os.path.join(ROOT, "assets", "promo-film")
TIMINGS = json.load(open(os.path.join(ROOT, "timings.json")))

CUTS = {
    "landscape": "index.html",
    "portrait": "index-vertical.html",
}

TOKEN = re.compile(r"\{\{([a-z0-9_.]+)\}\}")


def num(x):
    """A time as the compositions write it: no trailing .0, no float tail."""
    x = round(float(x), 4)
    return str(int(x)) if x.is_integer() else repr(x)


def schedule(cut):
    film, plate = TIMINGS["film"], TIMINGS["plate"]
    beats = [float(b) for b in film["beats"]]
    v = {
        "fps": str(TIMINGS["fps"]),
        # The one time the plate and the film share inside s6: the hero's point
        # has arrived. The film's first call-to-action pulse is cued by it.
        "settle": num(TIMINGS["settle"]),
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
    # The address in the finale, as the ink box it occupies on screen in this
    # cut. It is the one rectangle the film and the plate share: the film lays
    # the glyphs on it, and the plate aims the hero's hand at its centre, so a
    # change here moves both and the hand cannot point at where the address used
    # to be. A rectangle, not a time, but the same rule: it lives here once.
    x0, y0, x1, y1 = TIMINGS["s6"]["addr"][cut]
    v["s6.addr.x0"] = num(x0)
    v["s6.addr.y0"] = num(y0)
    v["s6.addr.x1"] = num(x1)
    v["s6.addr.y1"] = num(y1)
    v["s6.addr.w"] = num(x1 - x0)
    v["s6.addr.h"] = num(y1 - y0)
    v["s6.addr.cx"] = num((x0 + x1) / 2.0)
    v["s6.addr.cy"] = num((y0 + y1) / 2.0)
    return v


def render(cut):
    template = open(os.path.join(ROOT, "src", "film.tmpl.html")).read()
    values = schedule(cut)
    for key, value in json.load(open(os.path.join(ROOT, "src", "cuts",
                                                  f"{cut}.json"))).items():
        values[key] = TOKEN.sub(lambda m: values[m.group(1)], value)
    out = []
    for line in template.split("\n"):
        whole = TOKEN.fullmatch(line)
        if whole:
            value = values.get(whole.group(1))
            if value is None:
                sys.exit(f"{cut}: no value for {whole.group(1)}")
            if value:
                out.extend(value.split("\n"))
            continue
        out.append(TOKEN.sub(lambda m: values[m.group(1)], line))
    text = "\n".join(out)
    missing = sorted(set(TOKEN.findall(text)) - set(values))
    if missing:
        sys.exit(f"{cut}: no value for {', '.join(missing)}")
    return TOKEN.sub(lambda m: values[m.group(1)], text)


def main():
    for cut, out in CUTS.items():
        text = render(cut)
        open(os.path.join(FILM, out), "w").write(text)
        print(f"wrote {out}: {len(text.splitlines())} lines ({cut})")


if __name__ == "__main__":
    main()

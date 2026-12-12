#!/usr/bin/env python3
"""Renders the film compositions from one template, two cut files and a copy file.

`src/film.tmpl.html` is the film: its CSS, its markup and its timeline, written
once. `src/cuts/<cut>.json` carries only what a viewport decides - the frame's
size, where each object sits, the ids and shadows that differ, the plate files -
`src/lang/<tag>.json` carries every word a viewer reads, and `timings.json`
carries the schedule. The generated `index.html` and `index-vertical.html` hold
literal values, so hyperframes renders exactly what is on disk and nothing is
fetched or computed at frame 0.

The default language is Russian: a plain run writes `index.html` and
`index-vertical.html` and nothing else. A language version is produced only when
`--lang TAG` names it, and it is written beside the Russian pair as
`index-<tag>.html` / `index-vertical-<tag>.html`, declaring its own `lang`. A
language file may carry per-cut CSS overrides for a text block that the
translation makes longer or shorter; it may not change the Russian layout,
because the Russian run never reads it.

A token is `{{name}}`; a cut value may itself hold timing tokens, so the
substitution runs until the text is clean.
"""
import argparse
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
# The language the film ships in. Its files keep the names they have always had,
# so a build that names no language rewrites exactly the same two files.
DEFAULT_LANG = "ru"
LANG_DIR = os.path.join(ROOT, "src", "lang")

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


def languages():
    """Every language file in src/lang, by tag."""
    found = {}
    for name in sorted(os.listdir(LANG_DIR)):
        if name.endswith(".json"):
            data = json.load(open(os.path.join(LANG_DIR, name)))
            found[data["tag"]] = data
    return found


def copy_values(lang, data):
    """The seventeen strings, as `t.*` tokens. The set is checked against the
    template below, so a language that misses or invents a line fails loudly
    instead of leaving Russian on screen."""
    v = {}
    for key, text in data["copy"].items():
        v["t." + key] = text
    return v


def out_name(cut, lang):
    """The file a language's cut is written to. The Russian names are the ones
    the build has always written; a language sits beside them under its tag."""
    name = CUTS[cut]
    if lang == DEFAULT_LANG:
        return name
    return name[:-len(".html")] + "-" + lang + ".html"


def render(cut, lang, data):
    template = open(os.path.join(ROOT, "src", "film.tmpl.html")).read()
    values = schedule(cut)
    values["lang"] = lang
    values.update(copy_values(lang, data))
    for key, value in json.load(open(os.path.join(ROOT, "src", "cuts",
                                                  f"{cut}.json"))).items():
        values[key] = TOKEN.sub(lambda m: values[m.group(1)], value)
    # A translation is longer or shorter than the Russian, and the block it sits
    # in may need a size or a position of its own. Only that block: the
    # overrides a language file carries are the cut tokens above, re-decided for
    # this language, and the Russian run never reads them.
    for key, value in data.get("cuts", {}).get(cut, {}).items():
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


def template_copy_keys():
    """Every `t.*` token the template asks for - the definitive list of what a
    language has to translate."""
    text = open(os.path.join(ROOT, "src", "film.tmpl.html")).read()
    return sorted(k[len("t."):] for k in set(TOKEN.findall(text))
                  if k.startswith("t."))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--lang", action="append", default=None,
                    help="a language tag to write (repeatable); default: the "
                         f"Russian pair, {DEFAULT_LANG}")
    args = ap.parse_args()
    known = languages()
    wanted = args.lang or [DEFAULT_LANG]
    for lang in wanted:
        if lang not in known:
            sys.exit(f"no copy file for language {lang!r} in src/lang "
                     f"(have: {', '.join(sorted(known))})")
    need = template_copy_keys()
    for lang in wanted:
        have = sorted(known[lang]["copy"])
        if have != need:
            sys.exit(f"{lang}: copy keys do not match the template "
                     f"(missing: {sorted(set(need) - set(have))}; "
                     f"extra: {sorted(set(have) - set(need))})")
    for lang in wanted:
        for cut, _ in CUTS.items():
            text = render(cut, lang, known[lang])
            out = out_name(cut, lang)
            open(os.path.join(FILM, out), "w").write(text)
            print(f"wrote {out}: {len(text.splitlines())} lines ({cut}, {lang})")


if __name__ == "__main__":
    main()

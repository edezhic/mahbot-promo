#!/usr/bin/env python3
"""Renders the film compositions from one template, two cut files and a copy file.

`src/film.tmpl.html` is the film: its CSS, its markup and its timeline, written
once. `src/cuts/<cut>.json` carries only what a viewport decides - where each
object sits, the ids and shadows that differ - `src/lang/<tag>.json` carries
every word a viewer reads, and `timings.json` carries the schedule. The
generated `index.html` and `index-vertical.html` hold literal values, so
hyperframes renders exactly what is on disk and nothing is fetched or computed at
frame 0.

ONE LAYOUT, TWO RESOLUTIONS. The cut files and the template are authored in the
design frame (`frame.design` in the schedule), and every length in them is a
length in that frame. A build lays the same layout out at a resolution the
schedule defines (`frame.sizes`) by multiplying the whole thing by one scale, so
the 720 composition is a 720 layout - page, boxes, type sizes and glyph
rasterisation all at 720 - and the 1080 one stays derivable from the same
sources. Which set a composition plays, and why a render may not cut over
another size's plates, are in README.md, "Resolution"; require_played() is the
build's half of that rule.

Two passes apply that scale: every `Npx` in the text, and every number that is
the value of a pixel-valued timeline property (`x`, `y`, `width`, `height`,
`drift`, and the relative form `"+=96"`). A length of one pixel or less stays put
- a hairline is a hairline at any size. The few lengths the timeline computes
rather than states are written through `P()` (`v * scale`, in the composition's
own script), and a token that carries a length carries it in the design frame,
so the passes scale it with the text around it.

The default language is Russian: a plain run writes `index.html` and
`index-vertical.html` and nothing else. A language version is produced only when
`--lang TAG` names it, and it is written beside the Russian pair as
`index-<tag>.html` / `index-vertical-<tag>.html`, declaring its own `lang`. A
language file may carry per-cut CSS overrides for a text block that the
translation makes longer or shorter; it may not change the Russian layout,
because the Russian run never reads it. Its overrides are lengths in the design
frame like everything else, so they scale with the cut they belong to.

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
SCENES = os.path.join(ROOT, "assets", "promo-bots")
def _read_timings():
    """timings.json, read once. A file that is not there, or not JSON, is not a
    traceback out of an import: it is a state this module records and names,
    because ./build.sh promises that a schedule it cannot read is named and
    never traced back."""
    try:
        with open(os.path.join(ROOT, "timings.json")) as fh:
            return json.load(fh), None
    except OSError as e:
        return None, f"cannot be read: {e.strerror or e}"
    except ValueError as e:
        return None, f"is not JSON: {e}"


TIMINGS, TIMINGS_ERROR = _read_timings()

CUTS = {
    "landscape": "index.html",
    "portrait": "index-vertical.html",
}
# The language the film ships in. Its files keep the names they have always had,
# so a build that names no language rewrites exactly the same two files.
DEFAULT_LANG = "ru"
LANG_DIR = os.path.join(ROOT, "src", "lang")

TOKEN = re.compile(r"\{\{([a-z0-9_.]+)\}\}")
# A CSS length. Anything shorter than a pixel is a hairline and stays put.
PX = re.compile(r"(?<![\w.])(-?\d+(?:\.\d+)?)px\b")
HAIRLINE = 1.0
# The timeline properties that are lengths in pixels. `scale`, `opacity`,
# `duration`, `rotate` and every colour are not, and a property whose name merely
# ends in one of these is not either: `scaleX`, `dx`, and - the one that bit -
# the CSS `line-height` and `stroke-width`, where the number is a multiplier and
# a fraction of a viewBox rather than a length in the frame. The lookbehind
# excludes a preceding word character, a dot, a dollar and a hyphen, which is
# what makes `line-height: 1.4` and `stroke-width: 1.7` stay where they are while
# `y: 80` and `height: 262` scale.
JS_PX = re.compile(
    r"(?<![\w.$-])(x|y|left|top|right|bottom|width|height|drift"
    r"|marginLeft|marginTop|marginRight|marginBottom|translateX|translateY)"
    r"(\s*:\s*)(-?\d+(?:\.\d+)?)(?![\w.%])")
# The relative form a timeline uses for "move by": y: "+=96".
JS_REL = re.compile(r"([\"'])([+-]=)(\d+(?:\.\d+)?)\1")


def num(x):
    """A time as the compositions write it: no trailing .0, no float tail."""
    x = round(float(x), 4)
    return str(int(x)) if x.is_integer() else repr(x)


def _frame_shape(label, value):
    """Why a value is not a [width, height] in pixels, as [(label, why)]."""
    if (not isinstance(value, list) or len(value) != 2
            or not all(isinstance(v, (int, float)) and not isinstance(v, bool)
                       and v > 0 for v in value)):
        return [(label, f"is not [width, height] in pixels ({value!r})")]
    return []


def frame_problems():
    """Every way timings.json's frame block is not a frame block, as
    (label, why): empty when it is one.

    The block carries the design frame - the coordinate space the cut files and
    the template are written in - the resolution tags a build may lay the film
    out at, and the default one. Every length in the film, every scene name and
    every delivery name is read through it, so a block that is not one is named
    here, once, instead of failing later as a KeyError in a size read or a
    TypeError inside a delivery name. ./build.sh runs this before it reads a
    number."""
    if TIMINGS_ERROR:
        return [("timings.json", TIMINGS_ERROR)]
    if not isinstance(TIMINGS, dict):
        return [("timings.json", "is not an object")]
    block = TIMINGS.get("frame")
    if not isinstance(block, dict):
        return [("frame", "timings.json has no frame block (frame.design, "
                          "frame.sizes, frame.default)")]
    found = []
    design = block.get("design")
    if not isinstance(design, dict):
        found.append(("frame.design", "is not a map of cut to [width, height]"))
    else:
        for cut in ("landscape", "portrait"):
            found += _frame_shape("frame.design." + cut, design.get(cut))
    sizes = block.get("sizes")
    if not isinstance(sizes, dict) or not sizes:
        found.append(("frame.sizes",
                      "is not a map of resolution tag to [width, height] pairs"))
    else:
        for tag, frames in sizes.items():
            if not isinstance(frames, dict):
                found.append((f"frame.sizes.{tag}",
                              "is not a map of cut to [width, height]"))
                continue
            for cut in ("landscape", "portrait"):
                found += _frame_shape(f"frame.sizes.{tag}.{cut}",
                                      frames.get(cut))
    default = block.get("default")
    if not isinstance(default, str):
        found.append(("frame.default", f"is not a resolution tag ({default!r})"))
    elif isinstance(sizes, dict) and default not in sizes:
        found.append(("frame.default",
                      f"names {default!r}, which frame.sizes does not define "
                      f"(have: {', '.join(map(str, sizes)) or 'none'})"))
    return found


def _frame():
    """timings.json's frame block, checked: the one door every length in the
    film goes through, and a block that is not one stops here with a name."""
    problems = frame_problems()
    if problems:
        label, why = problems[0]
        raise SystemExit(f"schedule: {label} ({why}); fix timings.json")
    return TIMINGS["frame"]


def sizes():
    """The resolution tags the schedule defines, in its own order."""
    return list(_frame()["sizes"])


def default_size():
    """The resolution a build delivers without being asked: 720."""
    return _frame()["default"]


def size_tag(size=None):
    """A resolution tag, checked against the schedule: a size the schedule does
    not define has no frame and therefore no composition and no delivery name."""
    known = sizes()
    tag = size or default_size()
    if tag not in known:
        raise SystemExit(f"no resolution {tag!r} in the schedule (have: "
                         f"{', '.join(known)})")
    return tag


def frame(cut, size=None):
    """The frame a composition of this cut is laid out at: (width, height)."""
    w, h = _frame()["sizes"][size_tag(size)][cut]
    return int(w), int(h)


def design(cut):
    """The frame the cut file is authored in: (width, height)."""
    w, h = _frame()["design"][cut]
    return int(w), int(h)


def scale(cut, size=None):
    """The one number that turns the design frame into this build's frame: 2/3
    for both cuts at 720, because 1280 is two thirds of 1920 and 720 is two
    thirds of 1080. It is the whole of the resolution."""
    return frame(cut, size)[0] / float(design(cut)[0])


def scene_name(cut, state, size=None):
    """The generated scene a cut and state are rendered from, at a resolution:
    shot720.json, shot720-night.json, shot720-vertical.json and
    shot720-vertical-night.json. The size is in the name because a 720 plate and
    a 1080 plate are two different renders of the same acting."""
    return "shot%s%s%s.json" % (size_tag(size),
                                "-vertical" if cut == "portrait" else "",
                                "-night" if state == "night" else "")


def scene_path(cut, state, size=None):
    """Where that scene is written, absolute."""
    return os.path.join(SCENES, scene_name(cut, state, size))


def played_set(cut, size=None, exact=False):
    """The plate set a composition of this cut at this resolution plays, as
    media.py decides it - the set at its own resolution if that is on disk, and
    the first set that is otherwise. The rule lives there and nowhere else; the
    import is here because a composition names the plates it plays, and the
    plates a composition names are not a thing the film may decide alone.

    `exact` is for a resolution a request named: the first set at that size and
    no other, whole or not. The caller asks require_played(), which refuses."""
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import media
    return media.played_set(size_tag(size), exact=exact)


def require_played(size, exact):
    """The set the compositions at this resolution play, or a refusal naming what
    the resolution is missing.

    A build at the schedule's default, or one that is about to render the set
    itself, may play a set at another resolution while its own is not here: the
    720 set does not exist until the first 720 plate round, and a build that
    refused to lay the film out before that would have nothing to build. A build
    whose request named the resolution may not. The two sets at one resolution
    are two different renders of the same acting, and a delivered film was cut
    against one of them - so the first set at the named resolution is the only
    answer, and if it is not here whole the build stops instead of cutting a
    film against a picture nobody asked for."""
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import media
    tag = size_tag(size)
    s = media.played_set(tag, exact=exact)
    if s is None:
        sys.exit(f"{tag}: timings.json lists no plate set at this resolution "
                 "(plate.sets)")
    if exact:
        short = media.set_missing(s)
        if short:
            lines = [f"{tag}: the {s['name']} set is not whole, and a request for "
                     f"{tag} does not fall back to another set's plates:"]
            lines += [f"  {name} ({why})" for name, why in short]
            render = media.render_set(tag)
            if render is not None and render.get("name") == s.get("name"):
                lines.append("  ./build.sh --plates renders and places this set")
            else:
                lines.append("  no plate round writes this set - it is the plates a "
                             "delivered film was made from - so it is restored by hand")
            sys.exit("\n".join(lines))
    return s


def may_render(size, s=None):
    """Whether a plate round may write the set at this resolution - the one
    question every remedy in this file turns on. `s` is the set in hand, when
    the caller has it."""
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import media
    render = media.render_set(size_tag(size))
    return render is not None and (s is None or render.get("name") == s.get("name"))


def remedy_line(size, s=None):
    """The one remedy for a set that is not here: a plate round, or a hand."""
    if may_render(size, s):
        return "./build.sh --plates renders it"
    return ("no plate round writes this set - it is a delivered film's plates - so "
            "it is restored by hand")


def render_plates(size):
    """What a film render at this resolution needs: the set at its own
    resolution and the plates of it the folder does not hold whole, as
    (set or None, [(name, why)]). See render_refusal()."""
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import media
    s = media.played_set(size_tag(size), exact=True)
    if s is None:
        return None, []
    return s, media.set_missing(s)


def render_refusal(size):
    """Why a film render at this resolution cannot start, as lines - empty when
    it can. One shape, whatever the folder holds: what is not here, the names of
    what is missing, and the one remedy a single question decides. An unnamed
    build may fall back to another resolution's plates; a render may not, at any
    size (README, Resolution)."""
    tag = size_tag(size)
    s, short = render_plates(tag)
    if s is None:
        return [f"plates: timings.json lists no plate set at {tag} (plate.sets)"]
    if not short:
        return []
    lines = [f"plates: a film render at {tag} needs the {tag} plate set, and it is "
             "not here whole"]
    lines += [f"  {name} ({why})" for name, why in short]
    lines.append("  " + remedy_line(tag, s))
    return lines


def played_line(s, size):
    """The one line every build prints about the plates: which set the
    compositions play, and at what frame. It is a line of its own because it is
    the one thing a build decides from the folder rather than from the sources -
    the thing that went wrong silently once, and cannot go wrong silently now.

    The set it names is the one the compositions name, and that is not always a
    set the folder holds: a fresh checkout plays the set its resolution calls for
    before the first plate round has written a byte of it (media.played_set()
    answers with that set rather than "nothing", so the questions after it can
    name what has to be rendered). So the sentence says which of the two it is -
    a build that announced a set it has not got would be the same silent
    wrongness in the other direction.

    Presence, not wholeness, is the test, and it is the same one the rule itself
    uses (media._any_present(): is any plate of the set in the folder). A set
    that is half-written or made of empty files is a set that is here - the check
    is what calls it incomplete - and this line must not call it nothing on disk.
    The line is about the folder and the sources; it is printed by a build that
    is about to render the set and by one that is not, so it names the remedy and
    promises nothing about this run."""
    tag = size_tag(size)
    w, h = frame("landscape", size)
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import media
    if not media._any_present(s):
        return (f"playing the {s['name']} set at {w}x{h}: no plate of it is here "
                f"yet, and {remedy_line(size, s)}")
    if s.get("size") == tag:
        return f"playing the {s['name']} set at {w}x{h}"
    return (f"playing the {s['name']} set at {w}x{h}: the {tag} set is not here, "
            f"and {remedy_line(size)}")


def schedule(cut, size=None, exact=False):
    # The frame block first: everything below reads through it, and a schedule
    # that is not one stops here with a name rather than a KeyError below.
    _frame()
    film, plate = TIMINGS["film"], TIMINGS["plate"]
    beats = [float(b) for b in film["beats"]]
    dw, dh = design(cut)
    fw, fh = frame(cut, size)
    s = played_set(cut, size, exact)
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
        # The plates this composition plays: the set media.played_set() names,
        # which is the one at this composition's own resolution when that set is
        # on disk and the first set that is otherwise. A composition names the
        # files it plays; it does not decide which set that is.
        "plate.day.file": s["files"][cut]["day"] if s else "",
        "plate.night.file": s["files"][cut]["night"] if s else "",
        "plate.set": s["name"] if s else "",
        "audio.file": TIMINGS["audio"]["file"],
        "audio.start": num(TIMINGS["audio"]["start"]),
        "audio.duration": num(TIMINGS["audio"]["duration"]),
        # The design frame the cut file is authored in - a length token, scaled
        # by the passes - and the frame this build lays the same layout out at,
        # which is already final and is written without a `px` after it.
        "design.w": num(dw),
        "design.h": num(dh),
        "frame.w": num(fw),
        "frame.h": num(fh),
        "frame.size": size_tag(size),
        "scale": ("%.10g" % scale(cut, size)),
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


def _scaled(value, s):
    """One length, multiplied. A hairline stays a hairline: at 720 a one-pixel
    border scaled to 0.67px is a smudge, and a rule that is two pixels thick
    reads as a rule at either size."""
    if abs(value) <= HAIRLINE:
        return value
    return float("%.4f" % (value * s))


def _num(x):
    """A length as CSS and the timeline write it: no trailing .0, four decimals
    at most, and never an exponent."""
    x = round(float(x), 4)
    return str(int(x)) if x.is_integer() else repr(x)


def _kept(m, s):
    """The length a match states, multiplied - or the match's own text when the
    multiplication changes nothing. That is what makes these passes neutral at
    the design frame: a 1080 build writes the numbers it was given, digit for
    digit, so the 1080 composition stays exactly what it always was."""
    value = float(m.group(1))
    scaled = _scaled(value, s)
    if scaled == value:
        return m.group(0)
    return _num(scaled) + "px"


def scale_css(text, s):
    """Every `Npx` in the text, multiplied by the scale."""
    return PX.sub(lambda m: _kept(m, s), text)


def _kept_prop(m, s):
    value = float(m.group(3))
    scaled = _scaled(value, s)
    if scaled == value:
        return m.group(0)
    return m.group(1) + m.group(2) + _num(scaled)


def _kept_rel(m, s):
    value = float(m.group(3))
    scaled = _scaled(value, s)
    if scaled == value:
        return m.group(0)
    return m.group(1) + m.group(2) + _num(scaled) + m.group(1)


def scale_js(text, s):
    """Every pixel-valued property of the timeline, and every relative move,
    multiplied by the scale. A number that is not a length - a scale, an
    opacity, a duration, a colour channel - is not touched."""
    text = JS_PX.sub(lambda m: _kept_prop(m, s), text)
    return JS_REL.sub(lambda m: _kept_rel(m, s), text)


def render(cut, lang, data, size=None, exact=False):
    template = open(os.path.join(ROOT, "src", "film.tmpl.html")).read()
    values = schedule(cut, size, exact)
    values["lang"] = lang
    values.update(copy_values(lang, data))
    for key, value in json.load(open(os.path.join(ROOT, "src", "cuts",
                                                  f"{cut}.json"))).items():
        values[key] = TOKEN.sub(lambda m: values[m.group(1)], value)
    # A translation is longer or shorter than the Russian, and the block it sits
    # in may need a size or a position of its own. Only that block: the
    # overrides a language file carries are the cut tokens above, re-decided for
    # this language, and the Russian run never reads them. They are lengths in
    # the design frame like the cut's own, so they scale with it.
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
    text = TOKEN.sub(lambda m: values[m.group(1)], text)
    # The layout is complete in the design frame; these two passes are the
    # resolution, and they are the only place it is applied.
    s = scale(cut, size)
    return scale_js(scale_css(text, s), s)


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
    ap.add_argument("--size", default=None,
                    help="a resolution tag to lay the film out at ("
                         + ", ".join(sizes()) + "); default: the schedule's, "
                         + default_size() + ". Naming one is a request: the "
                         "compositions play the first plate set at that "
                         "resolution and the build refuses to fall back to "
                         "another set's plates")
    ap.add_argument("--fallback", action="store_true",
                    help="play the first set that is on disk when the set at "
                         "this resolution is not here yet; the build passes it "
                         "for the schedule's default resolution and for a round "
                         "that is about to render the set itself")
    args = ap.parse_args()
    size = size_tag(args.size)
    # Naming a resolution is a request; not naming one is the default build. A
    # request's set has to be here whole (require_played), the default's may play
    # what is on disk - and a round that renders the set itself passes
    # --fallback, because the set it is about to write is not there yet.
    exact = args.size is not None and not args.fallback
    played = require_played(size, exact)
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
            text = render(cut, lang, known[lang], size, exact)
            out = out_name(cut, lang)
            open(os.path.join(FILM, out), "w").write(text)
            print(f"wrote {out}: {len(text.splitlines())} lines ({cut}, {lang})")
    print(played_line(played, size))


if __name__ == "__main__":
    main()

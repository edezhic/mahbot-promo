#!/usr/bin/env python3
"""The delivery folder's own bookkeeping: the names a film render delivers
under, what it leaves beside them, and what it clears.

A film render writes its output to generated/ under two stable names, one per
cut, and those names are defined here and nowhere else: ./build.sh asks for
them with `plan`, and ./build.sh --check asks this module whether the folder
holds anything else. A name the build writes and a name the check expects
cannot drift apart, because there is one list.

A name carries its resolution, because two resolutions of one film are two
films: `mahbot-promo-1280x720.mp4` and `mahbot-promo-1920x1080.mp4`, neither ever
written over the other. The sizes come from timings.json (frame.sizes), the same
numbers the compositions are laid out at.

720 is the default and 1080 is a request (README, "Resolution"), so a 1080 pair
is produced only when a request names it, and a language version takes the
default unless its request names a resolution. The keep-list is therefore every
name this module can write, not only the pair the last build wrote: an earlier
delivery is a delivery, not a leftover, and nothing here removes one.

A language version is a delivery too, under its own names: the Russian pair is
written by a build, a language pair only when a request names the language
(`plan-lang`). The check keeps every language delivery it finds - it neither
requires one nor calls one stale - so a default build or a later check never
touches a language version that has already been delivered.

The film's own language - Russian - is not a language version and has no
language names: its delivery IS the pair. A name like
mahbot-promo-ru-1920x1080.mp4 is therefore a second copy of a film that already
has a delivery, so nothing here produces one, `plan-lang ru` is refused, and a
file under that name is a stray the check names and prune removes.

Only the top level of the folder is this module's business, and only files in it:
generated/plates/ belongs to media.py and nothing here touches it.

  python3 tools/delivery.py plan [SIZE]  the two deliveries at a resolution tag
                                      (default: the schedule's) and the
                                      temporary name each render writes before
                                      the move, one "NAME TEMP" line each,
                                      landscape first
  python3 tools/delivery.py plan-lang TAG [SIZE]
                                      the same for one language's pair. The
                                      film's own language is refused here: it
                                      is the pair, not a version, and a second
                                      copy under a language name is never
                                      written.
  python3 tools/delivery.py prune DIR [SIZE]
                                      list, then remove, what an earlier
                                      delivery left in DIR - a pair under an
                                      older name and a temporary file an
                                      interrupted render left behind. It
                                      removes only names this build writes and
                                      the schedule no longer names, never a
                                      delivery that is still a name here, never
                                      the pair it just wrote, never anything it
                                      does not recognise, and nothing at all
                                      unless that pair is in place first.
  python3 tools/delivery.py stray DIR   name every file in DIR that is not a
                                      delivery this module can name, with why it
                                      cannot stay; exit 1 if there is one. An
                                      absent folder holds nothing extra, and a
                                      missing pair is not this question - a
                                      fresh checkout has no delivery and that
                                      is not a stray.
"""
import json
import os
import sys

PREFIX = "mahbot-promo"
TEMP_SUFFIX = ".tmp.mp4"
# A Finder artefact is neither a delivery nor a person's file.
DS_STORE = ".DS_Store"
# The language tags, from the copy files themselves: a tag exists where its copy
# exists, so this list cannot drift from src/lang.
LANG_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                        "src", "lang")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_film  # the one place the film's own language and frame are decided

# The resolution tags the schedule defines, and the frame each cut is rendered
# at. A delivery's name is its frame - "1280x720" - so the two can never
# disagree about which size a file is.
SIZES = sorted(build_film.sizes())
# The default resolution: the one a build delivers without being asked.
DEFAULT_SIZE = build_film.default_size()


def frame_tag(cut, size=None):
    """The frame size as a delivery name carries it: 1280x720."""
    w, h = build_film.frame(cut, size)
    return f"{w}x{h}"


def cuts(size=None):
    """The two cuts' frame tags, landscape first: the two halves of every
    delivery name."""
    return [frame_tag(cut, size) for cut in ("landscape", "portrait")]


def names(size=None):
    """The two delivery names at a resolution, landscape first. The 1080 names
    are the ones every earlier build wrote and stay exactly as they are; a size
    the schedule defines but no film has been delivered at yet has the same
    shape."""
    return [f"{PREFIX}-{tag}.mp4" for tag in cuts(size)]


def is_version(lang):
    """Whether a tag names a language version. The film's own language is not
    one: its delivery is the pair every build writes, so it has no names of its
    own and a second copy under a language name is never produced."""
    return lang != build_film.DEFAULT_LANG



def languages():
    """Every language tag that has a copy file, sorted."""
    tags = []
    if os.path.isdir(LANG_DIR):
        for name in sorted(os.listdir(LANG_DIR)):
            if name.endswith(".json"):
                with open(os.path.join(LANG_DIR, name)) as fh:
                    tags.append(json.load(fh)["tag"])
    return tags


def language_names(lang, size=None):
    """One language's pair at a resolution, landscape first: its own names,
    never the pair's. The film's own language has no language names at all."""
    if not is_version(lang):
        raise ValueError("the film's own language has no language names: " + lang)
    return [f"{PREFIX}-{lang}-{tag}.mp4" for tag in cuts(size)]


def all_names():
    """Every name this module can write, at every resolution and in every
    language - what the folder may legitimately hold. It is not the pair the
    last build wrote: a 1080 pair, a 720 pair and a language pair all stay
    deliveries after a later build stops writing them, and the keep-list is what
    says so."""
    out = []
    for size in SIZES:
        out.extend(names(size))
        for lang in languages():
            if is_version(lang):
                out.extend(language_names(lang, size))
    return out


def temp_name(name):
    """The temporary name a render writes before it is moved onto `name`. A
    leading dot keeps it out of the way while it is being written."""
    stem = name[:-4] if name.lower().endswith(".mp4") else name
    return "." + stem + TEMP_SUFFIX


def plan(size=None):
    """The two deliveries at a resolution with the temporary name each render
    writes, landscape first: the one list ./build.sh reads its names from."""
    return [(name, temp_name(name)) for name in names(size)]


def plan_lang(lang, size=None):
    """One language's pair with its temporary names, landscape first. Raises
    ValueError for the film's own language, which is the pair itself."""
    return [(name, temp_name(name)) for name in language_names(lang, size)]


def _is_temp(name):
    return name.startswith("." + PREFIX) and name.endswith(TEMP_SUFFIX)


def _is_delivery(name):
    return name.startswith(PREFIX + "-") and name.lower().endswith(".mp4")


def _ours(name):
    """A name this build writes: a delivery under the current or an older name,
    or the temporary file a render writes before the move."""
    return _is_temp(name) or _is_delivery(name)


def _why_extra(name):
    if _is_temp(name):
        return "a temporary file an interrupted render left behind"
    if _is_delivery(name):
        return "a delivery this build no longer writes"
    return "a file this build did not put here"


def _extras(folder):
    """Every file at the top of the folder that is not a name this module can
    write, sorted. Subfolders are not files and are not listed."""
    if not os.path.isdir(folder):
        return []
    keep = set(all_names())
    found = []
    for name in sorted(os.listdir(folder)):
        if name in keep or name == DS_STORE:
            continue
        if os.path.isfile(os.path.join(folder, name)):
            found.append(name)
    return found


def strays(folder):
    """Every file in the folder that is not a delivery this module can name,
    with why it cannot stay. An absent folder holds nothing extra, and a pair
    that is not there is not this question: the check does not require a
    delivery."""
    return [(name, _why_extra(name)) for name in _extras(folder)]


def prune(folder, size=None):
    """Remove what an earlier delivery left at the top of the folder. The
    keep-list is every name this module can write - both resolutions, every
    language - so a 1080 pair and a language pair are never candidates however
    long ago they were written. Only names this build writes are candidates, and
    nothing is removed unless the pair just delivered is already in place."""
    if not os.path.isdir(folder):
        print("no delivery folder; nothing to prune")
        return 0
    pair = names(size)
    absent = [name for name in pair
              if not os.path.isfile(os.path.join(folder, name))]
    if absent:
        print("refusing to prune " + folder + ": the delivered pair is not in "
              "place:", file=sys.stderr)
        for name in absent:
            print("  missing " + name, file=sys.stderr)
        print("nothing was removed; an old file is cheaper than a lost delivery",
              file=sys.stderr)
        return 1
    doomed = [name for name in _extras(folder) if _ours(name)]
    if not doomed:
        print("nothing left over from an earlier delivery")
        return 0
    print("removing what an earlier delivery left in " + folder + ":")
    for name in doomed:
        print("  " + name)
    for name in doomed:
        os.remove(os.path.join(folder, name))
    print("removed %d file(s)" % len(doomed))
    return 0


USAGE = """usage: python3 tools/delivery.py plan [SIZE]
       python3 tools/delivery.py plan-lang TAG [SIZE]
       python3 tools/delivery.py prune DIR [SIZE]
       python3 tools/delivery.py stray DIR
       SIZE is a resolution tag the schedule defines: """ + "|".join(SIZES) + """
       the default is the schedule's own (""" + DEFAULT_SIZE + ")\"\"\""


def _size_arg(argv, at):
    """The resolution tag at argv[at], or the schedule's. A tag the schedule
    does not define is refused here rather than becoming a file name."""
    if len(argv) <= at:
        return DEFAULT_SIZE
    tag = argv[at]
    if tag not in SIZES:
        raise SystemExit("no resolution " + tag + " in the schedule (have: "
                         + ", ".join(SIZES) + ")")
    return tag


def main(argv):
    if len(argv) < 2 or argv[1] not in ("plan", "plan-lang", "prune", "stray"):
        print(USAGE, file=sys.stderr)
        return 2
    if argv[1] == "plan":
        for name, temp in plan(_size_arg(argv, 2)):
            print(name + " " + temp)
        return 0
    if argv[1] == "plan-lang":
        tag = argv[2] if len(argv) > 2 else ""
        if tag not in languages():
            print("no copy file for language " + tag
                  + " in src/lang (have: " + ", ".join(languages()) + ")",
                  file=sys.stderr)
            return 2
        if not is_version(tag):
            print(tag + " is the film's own version, not a language version: "
                  "the build writes it as the pair, and it has no names of its "
                  "own", file=sys.stderr)
            return 2
        for name, temp in plan_lang(tag, _size_arg(argv, 3)):
            print(name + " " + temp)
        return 0
    if len(argv) < 3:
        print(USAGE, file=sys.stderr)
        return 2
    folder = argv[2]
    if argv[1] == "prune":
        return prune(folder, _size_arg(argv, 3))
    found = strays(folder)
    for name, why in found:
        print("stray: " + os.path.join(folder, name) + " (" + why + ")")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

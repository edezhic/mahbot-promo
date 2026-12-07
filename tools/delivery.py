#!/usr/bin/env python3
"""The delivery folder's own bookkeeping: the two names a film render delivers
under, what it leaves beside them, and what it clears.

A film render writes its output to generated/ under two stable names, one per
cut, and those names are defined here and nowhere else: ./build.sh asks for
them with `plan`, and ./build.sh --check asks this module whether the folder
holds anything else. A name the build writes and a name the check expects
cannot drift apart, because there is one list.

Only the top level of the folder is this module's business, and only files in
it. generated/plates/ is where vork writes a plate before the build places it;
it is a subfolder, it belongs to media.py, and nothing here touches it.

  python3 tools/delivery.py plan      the two deliveries and the temporary name
                                      each render writes before the move, one
                                      "NAME TEMP" line each, landscape first
  python3 tools/delivery.py prune DIR list, then remove, what an earlier
                                      delivery left in DIR - a pair under an
                                      older name and a temporary file an
                                      interrupted render left behind. It
                                      removes only names this build writes,
                                      never the pair, never anything it does not
                                      recognise, and nothing at all unless both
                                      deliveries are in place first: leaving an
                                      old file behind is the cheap failure,
                                      losing the delivery is the expensive one.
  python3 tools/delivery.py stray DIR name every file in DIR that is not the
                                      pair, with why it cannot stay; exit 1 if
                                      there is one. An absent folder holds
                                      nothing extra, and a missing pair is not
                                      this question - a fresh checkout has no
                                      delivery and that is not a stray.
"""
import os
import sys

# The two deliveries, landscape first: the order the build renders them in and
# the order the check names them in. The prefix is what every delivery this
# build has ever written starts with - the pair above and the older
# mahbot-promo-<version>-<W>x<H>.mp4 - so prune() recognises its own leftovers
# without a glob that could also catch a file a person put there.
DELIVERIES = ("mahbot-promo-1920x1080.mp4", "mahbot-promo-1080x1920.mp4")
PREFIX = "mahbot-promo"
TEMP_SUFFIX = ".tmp.mp4"
# A Finder artefact is neither a delivery nor a person's file.
DS_STORE = ".DS_Store"


def names():
    """The two delivery names, landscape first."""
    return list(DELIVERIES)


def temp_name(name):
    """The temporary name a render writes before it is moved onto `name`. A
    leading dot keeps it out of the way while it is being written."""
    stem = name[:-4] if name.lower().endswith(".mp4") else name
    return "." + stem + TEMP_SUFFIX


def plan():
    """The two deliveries with the temporary name each render writes, landscape
    first: the one list ./build.sh reads its names from."""
    return [(name, temp_name(name)) for name in DELIVERIES]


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
    """Every file at the top of the folder that is not one of the pair, sorted.
    Subfolders are not files and are not listed."""
    if not os.path.isdir(folder):
        return []
    keep = set(DELIVERIES)
    found = []
    for name in sorted(os.listdir(folder)):
        if name in keep or name == DS_STORE:
            continue
        if os.path.isfile(os.path.join(folder, name)):
            found.append(name)
    return found


def strays(folder):
    """Every file in the folder that is not the current pair, with why it
    cannot stay. An absent folder holds nothing extra, and a pair that is not
    there is not this question: the check does not require a delivery."""
    return [(name, _why_extra(name)) for name in _extras(folder)]


def prune(folder):
    """Remove what an earlier delivery left at the top of the folder. The
    keep-list is the pair itself, only names this build writes are candidates,
    and nothing is removed unless both deliveries are already in place."""
    if not os.path.isdir(folder):
        print("no delivery folder; nothing to prune")
        return 0
    absent = [name for name in DELIVERIES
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


USAGE = """usage: python3 tools/delivery.py plan
       python3 tools/delivery.py prune DIR
       python3 tools/delivery.py stray DIR"""


def main(argv):
    if len(argv) < 2 or argv[1] not in ("plan", "prune", "stray"):
        print(USAGE, file=sys.stderr)
        return 2
    if argv[1] == "plan":
        for name, temp in plan():
            print(name + " " + temp)
        return 0
    if len(argv) < 3:
        print(USAGE, file=sys.stderr)
        return 2
    folder = argv[2]
    if argv[1] == "prune":
        return prune(folder)
    found = strays(folder)
    for name, why in found:
        print("stray: " + os.path.join(folder, name) + " (" + why + ")")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

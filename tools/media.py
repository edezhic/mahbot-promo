#!/usr/bin/env python3
"""The media folder's own bookkeeping: what the film plays, what a plate's
render record is, and how a plate and its record are placed together.

The media folder (assets/promo-film/assets/) is not in the repository. It holds
exactly what the current film reads - the four plates named in timings.json and
the sound bed - plus the renderer's lock file, and, once the build has rendered
them, the three records vork writes beside each plate (meta, camera, timings).
Nothing else belongs there: a plate the film does not play, or a record whose
plate is gone, is a leftover of an earlier round.

  python3 tools/media.py stray        name every plate or record the film does
                                      not play; exit 1 if there is one
  python3 tools/media.py prune        list, then remove, the previous plate set
  python3 tools/media.py place DIR    move the four rendered plates and their
                                      records from DIR into the media folder,
                                      rewriting the paths the records embed

A record names the output it wrote. Moving a record without rewriting that path
leaves it naming a place its plate is not, so place() rewrites the recorded
path to the plate's new home; stray() fails a live record that names a place
its plate is not. Neither stray() nor prune() touches any other file in the
folder - the bed, the lock and anything unrecognised are not their business.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEDULE = os.path.join(ROOT, "timings.json")
MEDIA = os.path.join(ROOT, "assets", "promo-film", "assets")
LOCK = ".vork-output.lock"
PLATE_EXTS = (".mp4", ".mov", ".webm")
RECORD_SUFFIXES = (".meta.json", ".camera.json", ".timings.json")


def current():
    """What the film plays: the four plates from the schedule and the bed."""
    with open(SCHEDULE) as fh:
        sched = json.load(fh)
    keep = set()
    for cut in ("landscape", "portrait"):
        for state in ("day", "night"):
            keep.add(sched["plate"]["files"][cut][state])
    keep.add(sched["audio"]["file"])
    return keep


def _is_record(name):
    return name.lower().endswith(RECORD_SUFFIXES)


def _is_plate(name):
    return name.lower().endswith(PLATE_EXTS)


def _base_of_record(name):
    """The plate a record belongs to, or None when the file is not a record."""
    for suf in RECORD_SUFFIXES:
        if name.lower().endswith(suf):
            return name[:-len(suf)]
    return None


def _why_not_used(name, keep):
    """Why a plate or record is not part of the current set, or None when the
    file is not a plate or record at all. Used by prune(), which removes only
    what belongs to an earlier round."""
    base = _base_of_record(name)
    if base is not None:
        return None if base in keep else \
            "render record of a plate the film does not play"
    if _is_plate(name):
        return None if name in keep else "plate the film does not play"
    return None


def _resolve(path):
    """A path a record embeds, resolved the way the build ran: relative to the
    repository root."""
    if os.path.isabs(path):
        return os.path.realpath(path)
    return os.path.realpath(os.path.join(ROOT, path))


def _strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, list):
        for v in obj:
            yield from _strings(v)
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from _strings(v)


def _paths_home(name, base, rec):
    """Every path a record embeds that names the plate, or the record itself,
    must resolve into the media folder. Paths to anything else are ignored."""
    plate = os.path.realpath(os.path.join(MEDIA, base))
    record = os.path.realpath(os.path.join(MEDIA, name))
    for s in _strings(rec):
        for token in re.findall(r"[^\s\"'\[\],()]+", s):
            if "/" not in token:  # a bare name is not a location
                continue
            if token.endswith(name):
                if _resolve(token) != record:
                    return False
            elif token.endswith(base):
                if _resolve(token) != plate:
                    return False
    return True


def _record_problem(name, keep):
    """Why a record that is present is not a sound record of a plate that is
    here, or None when it is sound. A record whose plate is gone, whose file
    cannot be read, or whose embedded paths name somewhere else is a problem:
    a surviving record must always name a place its plate is."""
    base = _base_of_record(name)
    if base is None:
        return None
    if base not in keep:
        return "render record of a plate the film does not play"
    if not os.path.isfile(os.path.join(MEDIA, base)):
        return "render record of a plate that is not here"
    try:
        with open(os.path.join(MEDIA, name)) as fh:
            rec = json.load(fh)
    except (OSError, ValueError):
        return "render record cannot be read, so its path cannot be verified"
    if not _paths_home(name, base, rec):
        return "render record names a place its plate is not"
    if name.lower().endswith(".timings.json"):
        outs = [o for o in (rec.get("output") or []) if isinstance(o, str)]
        if not outs:
            return "render record does not name its plate"
        actual = os.path.realpath(os.path.join(MEDIA, base))
        if not any(_resolve(o) == actual for o in outs):
            return "render record names a place its plate is not"
    return None


def strays():
    """Every plate or record in the media folder the current film does not play,
    every record whose plate is gone, and every record whose path cannot be
    verified or names a place its plate is not."""
    if not os.path.isdir(MEDIA):
        return []  # a fresh checkout has no media folder, and that is not an error
    keep = current()
    found = []
    for name in sorted(os.listdir(MEDIA)):
        if not os.path.isfile(os.path.join(MEDIA, name)):
            continue
        if name == LOCK:
            continue
        if _is_record(name):
            why = _record_problem(name, keep)
            if why:
                found.append((name, why))
        elif _is_plate(name) and name not in keep:
            found.append((name, "plate the film does not play"))
    return found


def prune():
    """Remove the previous plate set and its records. The keep-list is explicit:
    the four plate names from the schedule and the sound bed; no globs, the bed
    is never a candidate, and nothing is deleted until it has been listed."""
    if not os.path.isdir(MEDIA):
        print("no media folder; nothing to prune")
        return 0
    keep = current()
    doomed = []
    for name in sorted(os.listdir(MEDIA)):
        if not os.path.isfile(os.path.join(MEDIA, name)):
            continue
        if name in keep or name == LOCK:
            continue
        if _why_not_used(name, keep):
            doomed.append(name)
    if not doomed:
        print("media folder holds only the current set")
        return 0
    print("removing the previous plate set from "
          + os.path.relpath(MEDIA, ROOT) + ":")
    for name in doomed:
        print("  " + name)
    for name in doomed:
        os.remove(os.path.join(MEDIA, name))
    print("removed %d file(s)" % len(doomed))
    return 0


def _substituter(old_abs, new_abs):
    """Replace an embedded output path once, longest form first, so an absolute
    path is not rewritten twice through its own relative suffix."""
    old_rel = os.path.relpath(old_abs, ROOT)
    new_rel = os.path.relpath(new_abs, ROOT)
    pairs = [(old_abs, new_abs), (old_rel, new_rel)]
    pairs = [(a, b) for a, b in pairs if a and a != b]
    if not pairs:
        return lambda s: s
    pairs.sort(key=lambda p: -len(p[0]))
    pattern = re.compile("|".join(re.escape(a) for a, _ in pairs))
    table = dict(pairs)
    return lambda s: pattern.sub(lambda m: table[m.group(0)], s)


def _rewrite(obj, sub):
    if isinstance(obj, str):
        return sub(obj)
    if isinstance(obj, list):
        return [_rewrite(v, sub) for v in obj]
    if isinstance(obj, dict):
        return {sub(k) if isinstance(k, str) else k: _rewrite(v, sub)
                for k, v in obj.items()}
    return obj


def place(src, names):
    """Move each rendered plate and its three records into the media folder.
    Nothing moves unless all four plates and all twelve records are present."""
    src = os.path.abspath(src)
    missing = []
    for name in names:
        if not os.path.isfile(os.path.join(src, name)):
            missing.append(name)
        for suf in RECORD_SUFFIXES:
            if not os.path.isfile(os.path.join(src, name + suf)):
                missing.append(name + suf)
    if missing:
        print("render incomplete in " + src + ":", file=sys.stderr)
        for name in missing:
            print("  missing " + name, file=sys.stderr)
        print("nothing was moved; the renders stay where they are", file=sys.stderr)
        return 1
    os.makedirs(MEDIA, exist_ok=True)
    for name in names:
        with open(os.path.join(src, name + ".timings.json")) as fh:
            recorded = (json.load(fh).get("output") or [None])[0]
        old_abs = os.path.abspath(recorded) if recorded \
            else os.path.abspath(os.path.join(src, name))
        new_abs = os.path.abspath(os.path.join(MEDIA, name))
        sub = _substituter(old_abs, new_abs)
        os.replace(os.path.join(src, name), os.path.join(MEDIA, name))
        for suf in RECORD_SUFFIXES:
            with open(os.path.join(src, name + suf)) as fh:
                rec = json.load(fh)
            dest = os.path.join(MEDIA, name + suf)
            tmp = dest + ".tmp"
            with open(tmp, "w") as fh:
                json.dump(_rewrite(rec, sub), fh, indent=2, sort_keys=True)
            os.replace(tmp, dest)  # a record is never half-written
            os.remove(os.path.join(src, name + suf))
        print("placed " + name + " with its render record")
    return 0


USAGE = """usage: python3 tools/media.py stray
       python3 tools/media.py prune
       python3 tools/media.py place DIR PLATE [PLATE ...]"""


def main(argv):
    if len(argv) < 2 or argv[1] not in ("stray", "prune", "place"):
        print(USAGE, file=sys.stderr)
        return 2
    if argv[1] == "stray":
        found = strays()
        for name, why in found:
            print("stray: " + os.path.join(os.path.relpath(MEDIA, ROOT), name)
                  + " (" + why + ")")
        return 1 if found else 0
    if argv[1] == "prune":
        return prune()
    if len(argv) < 4:
        print(USAGE, file=sys.stderr)
        return 2
    return place(argv[2], argv[3:])


if __name__ == "__main__":
    sys.exit(main(sys.argv))

#!/usr/bin/env python3
"""The media folder's own bookkeeping: what the film plays, what a plate's
render record is, and how a plate and its record are placed together.

The media folder (assets/promo-film/assets/) is not in the repository. It holds
what the current film reads - the four plates named in timings.json and the
sound bed - plus the renderer's lock file, and, once the build has rendered
them, the three records vork writes beside each plate (meta, camera, timings).
It also holds the previous plate set, which the schedule keeps on purpose
(plate.kept): the delivered language compositions name those files, so a
language version stays re-renderable without baking a plate again, and the disk
is cheaper than the render. A plate neither played nor kept, or a record whose
plate is gone, is a leftover of an earlier round.

Five questions about that folder, and they are separate ones.

Is what the film plays actually there? That is missing(): nothing in the
repository produces the plates or the bed, so a fresh checkout has neither and
cannot render a film, and ./build.sh --check says so and fails. A file counts as
there only when it is a whole piece of media - a plate with its container and
its index intact, a bed with its header and its data chunk - never on its name
alone, so an empty or truncated file is named as missing.

Does each plate the film plays hold exactly the frames the film shows? That is
length(). A plate is rendered to a prefix of its baked scene, so its length is a
fact about the file: one frame short is a clip asking for a frame that is not
there, and one frame long is a frame nobody ever sees. Both are faults. The
schedule's own numbers are held to the same rule by schedule() - a plate duration
that runs past the film is the same frames nobody sees, and one that stops short
leaves the film with no picture at its end - and schedule() also states the two
facts the file cannot: the clip's length and the film's.

Does the kept set still serve the clips that name it? That is kept_problems().
A kept plate is not played, so its length is a floor and not a fact: the set was
rendered longer than the film plays on purpose, and only a file that is gone,
not whole, or shorter than the clip fails. A name in the schedule with no file
behind it fails; a schedule that names none keeps nothing, and that is not a
fault.

And is anything there that the film does not play? That is strays(). A render
record is never required: a plate set placed by hand legitimately has none.

  python3 tools/media.py stray        name every plate or record the film does
                                      not play; exit 1 if there is one. Presence
                                      is not this command's business - the
                                      check composes the two questions, and only
                                      it does.
  python3 tools/media.py prune        list, then remove, the previous plate set
  python3 tools/media.py place DIR    move the four rendered plates and their
                                      records from DIR into the media folder,
                                      rewriting the paths the records embed
  python3 tools/media.py selftest     prove the length rules against a schedule
                                      built for the purpose, in a temporary
                                      folder: exit 1 if a rule has drifted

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
# The two cuts and the two states, in the order the build renders the plates:
# landscape day, landscape night, portrait day, portrait night.
CUTS = ("landscape", "portrait")
STATES = ("day", "night")
# Bytes that identify a container, and the header each one needs before its
# payload: a whole file is more than a name and a size.
EBML = b"\x1a\x45\xdf\xa3"  # webm / matroska


def _schedule():
    with open(SCHEDULE) as fh:
        return json.load(fh)


def played():
    """What the film plays, in the schedule's own order: the four plates in
    render order, then the sound bed. The schedule is the only place these
    names live, so a new plate set changes this list by itself."""
    files = _schedule()["plate"]["files"]
    names = [files[cut][state] for cut in CUTS for state in STATES]
    names.append(bed())
    return names


def bed():
    """The sound bed. No step in the build produces it."""
    return _schedule()["audio"]["file"]


def current():
    """What the film plays, as a set, for the questions that do not care about
    order."""
    return set(played())


def _kept_map():
    """plate.kept, cut by state: the same shape as plate.files. An absent or
    empty map is legitimate - a schedule that names no kept set keeps nothing -
    and it is the only shape the check accepts as "none"."""
    return _schedule()["plate"].get("kept") or {}


def kept():
    """The previous plate set the schedule keeps: plate.kept, cut by state, the
    same shape as plate.files. It is not played - nothing in the Russian film
    reads it - but it is not a leftover either: the delivered language
    compositions name those files, and a language version must stay
    re-renderable without baking a plate again."""
    kept_map = _kept_map()
    return {kept_map[cut][state] for cut in CUTS for state in STATES
            if (kept_map.get(cut) or {}).get(state)}


def allowed():
    """Everything the media folder may hold: what the film plays and the set the
    schedule keeps."""
    return current() | kept()


def film_frames():
    """How many frames the film itself plays: film.duration at the film's frame
    rate, and the length every plate the film plays is measured against. The
    film's own length is not a plate's business to decide, which is why it is
    read here and not from plate.<state>.duration."""
    s = _schedule()
    return round(float(s["film"]["duration"]) * float(s["fps"]))


def clip(state):
    """Where a state's clip starts and ends in the film, in frames: (first, last),
    last exclusive. `plate.<state>.start` and `.duration` are seconds at the
    film's rate - the same numbers the composition writes into the <video>
    element - so the difference is the clip's own length, not a file's."""
    plate, fps = _schedule()["plate"], float(_schedule()["fps"])
    first = round(float(plate[state]["start"]) * fps)
    last = round((float(plate[state]["start"]) + float(plate[state]["duration"]))
                 * fps)
    return first, last


def needed(state):
    """How many frames the clip that plays this state asks for, and the frame
    count the schedule promises the file has.

    The clip's own length is its span in the film - `plate.<state>.start` and
    `.duration` at the film's frame rate, the same numbers the composition writes
    into the <video> element - and `plate.<state>.frames` is the file's length.
    They are two statements of one fact: schedule() compares them with each other
    and with the film, and length() holds the file to the first. A schedule that
    says 32.8 s and 984 frames agrees; one that does not is caught before a plate
    round is spent on it."""
    first, last = clip(state)
    stated = int(_schedule()["plate"][state]["frames"])
    return last - first, stated


def schedule():
    """Every way the schedule's numbers disagree with the film or with each
    other, as (label, why), in the order they are found.

    The film plays film_frames() frames and each state plays a clip of
    `plate.<state>.duration` seconds from `plate.<state>.start`. So the clips
    have to lie inside the film, together cover all of it, and each
    `plate.<state>.frames` has to be the clip's own length. In practice the day
    clip covers the whole film and the night clip lies inside it; the rule is
    coverage, not that split - no frame of the film may be left with no plate and
    none may lie past its end. A clip that runs past the film is frames nobody
    sees - the cost the prefix render exists to avoid - and it is the one fault a
    file-to-clip comparison cannot see, because the file and the schedule can
    agree with each other and both be wrong. That is what this asks."""
    frames = film_frames()
    found = []
    spans = []
    for state in STATES:
        first, last = clip(state)
        spans.append((first, last, state))
        if first < 0:
            found.append(("plate." + state,
                          f"the clip starts at frame {first}, before the film"))
        elif last > frames:
            found.append(("plate." + state,
                          f"the clip runs to frame {last} but the film plays "
                          f"{frames}: {last - frames} frame(s) nobody sees"))
        by_clip, stated = needed(state)
        if stated != by_clip:
            found.append(("plate." + state,
                          f"the schedule promises {stated} frame(s) for a clip of "
                          f"{by_clip}"))
    covered = 0
    for first, last, state in sorted(spans):
        if first > covered:
            found.append(("plate." + state,
                          f"frames {covered}..{first - 1} of the film are covered "
                          "by no plate"))
        covered = max(covered, last)
    if covered < frames:
        found.append(("film",
                      f"the clips cover frames 0..{covered - 1} of {frames}"))
    return found


def _atom_children(fh, start, end):
    """The top-level atoms of a byte range: (offset, kind, header length, size)."""
    off = start
    while off + 8 <= end:
        fh.seek(off)
        head = fh.read(8)
        if len(head) < 8:
            return
        n = int.from_bytes(head[:4], "big")
        kind = head[4:8]
        header = 8
        if n == 1:  # 64-bit size follows the type
            ext = fh.read(8)
            if len(ext) < 8:
                return
            n = int.from_bytes(ext, "big")
            header = 16
        elif n == 0:  # the last atom runs to the end of the range
            n = end - off
        if n < header or off + n > end:
            return
        yield off, kind, header, n
        off += n


def _find(fh, start, end, path):
    """The first atom reached by following a chain of container kinds, as
    (offset, header length, size), or None."""
    for off, kind, header, n in _atom_children(fh, start, end):
        if kind == path[0]:
            if len(path) == 1:
                return off, header, n
            found = _find(fh, off + header, off + n, path[1:])
            if found:
                return found
    return None


def _video_trak(fh, start, end):
    """The first track of a movie whose handler is 'vide', as (offset, header,
    size), or None."""
    for off, kind, header, n in _atom_children(fh, start, end):
        if kind != b"trak":
            continue
        hdlr = _find(fh, off + header, off + n, (b"mdia", b"hdlr"))
        if not hdlr:
            continue
        fh.seek(hdlr[0] + hdlr[1] + 8)  # version/flags, pre_defined, handler
        if fh.read(4) == b"vide":
            return off, header, n
    return None


def _mp4_frames(path):
    """How many frames the video track of an mp4/mov holds, or None when the file
    does not say. The count is the sum of the time-to-sample table's counts: the
    index every player reads, so it is the count a player would show, not a
    number derived from a duration."""
    size = os.path.getsize(path)
    with open(path, "rb") as fh:
        moov = _find(fh, 0, size, (b"moov",))
        if not moov:
            return None
        trak = _video_trak(fh, moov[0] + moov[1], moov[0] + moov[2])
        if not trak:
            return None
        stts = _find(fh, trak[0] + trak[1], trak[0] + trak[2],
                     (b"mdia", b"minf", b"stbl", b"stts"))
        if not stts:
            return None
        fh.seek(stts[0] + stts[1])
        payload = fh.read(min(stts[2] - stts[1], 8 + 8 * 100000))
        if len(payload) < 8:
            return None
        entries = int.from_bytes(payload[4:8], "big")
        total = 0
        for i in range(entries):
            at = 8 + 8 * i
            if at + 8 > len(payload):
                return None
            total += int.from_bytes(payload[at:at + 4], "big")
        return total


def _frame_problem(name, state):
    """Why a plate does not hold exactly the frames its clip asks for, or None.

    The clip's length is the schedule's own statement of what the film shows, so
    a file one frame over is as wrong as one frame under: the frame under is a
    clip asking for a frame that is not there, and the frame over is a frame
    nobody ever sees - the cost the prefix render exists to avoid."""
    path = os.path.join(MEDIA, name)
    by_clip, _ = needed(state)
    if not os.path.isfile(path):
        return None  # absent is missing()'s question, not this one
    low = name.lower()
    if not low.endswith((".mp4", ".mov")):
        return ("held in a container this check cannot count frames in; the clip "
                f"asks for {by_clip}")
    try:
        have = _mp4_frames(path)
    except OSError as e:
        return "cannot be read: " + (e.strerror or "error")
    if have is None:
        return "the file does not say how many frames it holds"
    if have < by_clip:
        return f"{have} frame(s), the clip asks for {by_clip}"
    if have > by_clip:
        return (f"{have} frame(s), the clip asks for {by_clip} - the plate is "
                "longer than the film plays, which is frames nobody sees")
    return None


def length():
    """Every plate the film plays whose frame count is not exactly the frames the
    film shows, in the schedule's order, with why - in either direction. A plate
    is rendered to a prefix of its baked scene, so this is the question that
    keeps a clip from asking for a frame the file does not have and the folder
    from holding frames no viewer gets: ./build.sh --check fails on it. A plate in
    a container this reader cannot index is named rather than passed unverified."""
    plate = _schedule()["plate"]
    found = []
    for cut in CUTS:
        for state in STATES:
            why = _frame_problem(plate["files"][cut][state], state)
            if why:
                found.append((plate["files"][cut][state], why))
    return found


def _mp4_problem(path):
    """Why an mp4/mov is not a whole file, or None. Walks the top-level atom
    chain: a file cut short has an atom that runs past its end, or has lost the
    moov atom that carries its index - which is the atom a truncated download
    loses first. Cheap: it seeks, it never reads the payload."""
    size = os.path.getsize(path)
    seen = set()
    off = 0
    with open(path, "rb") as fh:
        while off + 8 <= size:
            fh.seek(off)
            head = fh.read(8)
            if len(head) < 8:
                return "truncated"
            n = int.from_bytes(head[:4], "big")
            kind = head[4:8]
            if off == 0 and kind != b"ftyp":
                return "not an mp4"  # every whole mp4/mov starts with its type
            if n == 1:  # 64-bit size follows the type
                ext = fh.read(8)
                if len(ext) < 8:
                    return "truncated"
                n = int.from_bytes(ext, "big")
            elif n == 0:  # the last atom runs to the end of the file
                n = size - off
            if n < 8 or off + n > size:
                return "truncated"
            seen.add(kind)
            off += n
    if off != size:  # trailing bytes that belong to no atom
        return "truncated"
    if b"ftyp" not in seen:
        return "not an mp4"
    if b"moov" not in seen:
        return "truncated, no index"
    return None


def _wav_problem(path):
    """Why a wav is not a whole file, or None. RIFF header, then the chunk
    chain: a data chunk that runs past the end of the file is a cut-short bed."""
    size = os.path.getsize(path)
    seen = set()
    with open(path, "rb") as fh:
        head = fh.read(12)
        if len(head) < 12 or head[:4] != b"RIFF" or head[8:12] != b"WAVE":
            return "not a wav"
        off = 12
        while off + 8 <= size:
            fh.seek(off)
            hdr = fh.read(8)
            if len(hdr) < 8:
                return "truncated"
            n = int.from_bytes(hdr[4:8], "little")
            seen.add(hdr[:4])
            off += 8 + n + (n & 1)  # a chunk is padded to an even length
            if off > size + 1:  # some writers drop the last pad byte
                return "truncated"
    if b"fmt " not in seen or b"data" not in seen:
        return "truncated"
    return None


def _absence(path, name):
    """Why the film cannot play this file, or None when it can. A name is not
    enough: the file has to be there, hold something, and be whole."""
    if not os.path.isfile(path):
        return "not here"
    low = name.lower()
    try:
        if os.path.getsize(path) == 0:
            return "empty"
        if low.endswith((".mp4", ".mov")):
            return _mp4_problem(path)
        if low.endswith(".webm"):
            with open(path, "rb") as fh:
                if fh.read(4) != EBML:
                    return "not a webm"
            return None
        if low.endswith(".wav"):
            return _wav_problem(path)
    except OSError as e:
        return "cannot be read: " + (e.strerror or "error")
    return None


def missing():
    """Every file the film plays that the media folder does not hold whole, in
    the schedule's order: the four plates first, then the sound bed. An absent
    folder means all of them. A render record is never required - a plate set
    placed by hand has none and is a valid set."""
    return [(name, why) for name in played()
            for why in [_absence(os.path.join(MEDIA, name), name)] if why]


def _kept_problem(name, state):
    """Why a kept plate cannot serve the clip that names it, or None.

    A kept plate is not played: it is the plate set the delivered language
    compositions were cut against, and the schedule keeps it for them. So its
    length is a floor, not a fact - the set was rendered longer than the film
    plays on purpose (1200 and 147 frames against clips of 984 and 123) - and
    only a file that is gone, not whole, or shorter than the clip is a fault.
    The clip is the schedule's, the same number the played plate of that position
    is held to: `plate.<state>.duration` at the film's frame rate."""
    path = os.path.join(MEDIA, name)
    by_clip, _ = needed(state)
    if not os.path.isfile(path):
        return "not here"
    low = name.lower()
    try:
        if os.path.getsize(path) == 0:
            return "empty"
        if not low.endswith((".mp4", ".mov")):
            return ("held in a container this check cannot count frames in; the "
                    f"clip asks for at least {by_clip}")
        whole = _mp4_problem(path)
        if whole:
            # A file cut short is not a plate, however many frames its index
            # still claims: the frames past the cut are frames that are not there.
            return whole
        have = _mp4_frames(path)
    except OSError as e:
        return "cannot be read: " + (e.strerror or "error")
    if have is None:
        return "the file does not say how many frames it holds"
    if have < by_clip:
        return f"{have} frame(s), the clip asks for at least {by_clip}"
    return None


def kept_problems():
    """Every plate the schedule keeps that is not there, is not whole, or is
    shorter than the clip its position names, in the schedule's order, with why.
    A schedule that names no kept set keeps nothing and returns nothing: an
    empty kept set is legitimate, a name with no file behind it is not."""
    kept_map = _kept_map()
    found = []
    for cut in CUTS:
        for state in STATES:
            name = (kept_map.get(cut) or {}).get(state)
            if not name:
                continue
            why = _kept_problem(name, state)
            if why:
                found.append((name, why))
    return found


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
    """Every plate or record in the media folder that is neither played nor kept,
    every record whose plate is gone, and every record whose path cannot be
    verified or names a place its plate is not."""
    if not os.path.isdir(MEDIA):
        # An absent folder holds nothing extra. Whether it holds what the film
        # plays is missing()'s question, and ./build.sh --check fails on it.
        return []
    keep = allowed()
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
            found.append((name, "plate neither played nor kept by the schedule"))
    return found


def prune():
    """Remove a plate set and its records that neither the film plays nor the
    schedule keeps - a set from two rounds ago. The keep-list is explicit: the
    four plate names the film plays, the four the schedule keeps for the language
    compositions, and the sound bed; no globs, the bed is never a candidate, and
    nothing is deleted until it has been listed. The set the schedule keeps is
    never a candidate: it is media, not a leftover."""
    if not os.path.isdir(MEDIA):
        print("no media folder; nothing to prune")
        return 0
    keep = allowed()
    doomed = []
    for name in sorted(os.listdir(MEDIA)):
        if not os.path.isfile(os.path.join(MEDIA, name)):
            continue
        if name in keep or name == LOCK:
            continue
        if _why_not_used(name, keep):
            doomed.append(name)
    if not doomed:
        print("media folder holds only the current set and the kept one")
        return 0
    print("removing a plate set the film does not play from "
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


def _write_plate(path, frames):
    """A minimal mp4 holding `frames` one-frame samples and nothing else: the
    atoms the reader walks (ftyp, moov/trak/mdia/minf/stbl/stts) and no payload.
    selftest() is about the count, not about a picture."""
    def atom(kind, payload):
        return (8 + len(payload)).to_bytes(4, "big") + kind + payload
    stts = atom(b"stts", b"\0\0\0\0" + (1).to_bytes(4, "big")
                + int(frames).to_bytes(4, "big") + (1).to_bytes(4, "big"))
    hdlr = atom(b"hdlr", b"\0\0\0\0" + b"\0\0\0\0" + b"vide")
    moov = atom(b"moov", atom(b"trak", atom(
        b"mdia", hdlr + atom(b"minf", atom(b"stbl", stts)))))
    ftyp = atom(b"ftyp", b"isom" + b"\0\0\x02\0" + b"isomiso2")
    with open(path, "wb") as fh:
        fh.write(ftyp + moov)


def _selftest_schedule(day=None, night=None, kept=True, night_start=21.7):
    """A schedule of the same shape as timings.json, for selftest() only: a
    32.8 s film at 30 fps, a day clip that covers it from frame 0, a night clip
    that lies inside it, and - unless `kept` is false - a kept set."""
    day = day or {"duration": 32.8, "frames": 984}
    night = night or {"duration": 4.1, "frames": 123}
    plate = {
        "acting": 40,
        "day": dict(start=0, media_start=0, **day),
        "night": dict(start=night_start, media_start=0, **night),
        "files": {"landscape": {"day": "d.mp4", "night": "n.mp4"},
                  "portrait": {"day": "dv.mp4", "night": "nv.mp4"}},
    }
    if kept:
        plate["kept"] = {"landscape": {"day": "kd.mp4", "night": "kn.mp4"},
                         "portrait": {"day": "kdv.mp4", "night": "knv.mp4"}}
    return {"fps": 30, "film": {"duration": 32.8, "beats": []},
            "plate": plate,
            "audio": {"file": "bed.wav", "start": 0, "duration": 32.8}}


def selftest():
    """Prove the length rules and the schedule comparison against a schedule
    built for the purpose, in a temporary folder - no render, no media folder, no
    timings.json. A refactor that loosens either bound fails here.

    The rules, as the check applies them: a played plate holds exactly the frames
    its clip asks for, in both directions, because one frame over is a frame
    nobody sees; a kept plate only has to reach its clip, because the kept set is
    longer than the film plays by design; and the schedule's own numbers have to
    agree with the film. The plates are synthetic mp4s of a known frame count."""
    import shutil
    import tempfile
    global SCHEDULE, MEDIA
    saved = SCHEDULE, MEDIA
    root = tempfile.mkdtemp(prefix="media-selftest-")
    SCHEDULE = os.path.join(root, "timings.json")
    MEDIA = os.path.join(root, "media")
    os.makedirs(MEDIA)
    failed = []
    count = [0]

    def tree(sched, played_frames, kept_frames=()):
        with open(SCHEDULE, "w") as fh:
            json.dump(sched, fh)
        for name in os.listdir(MEDIA):
            os.remove(os.path.join(MEDIA, name))
        for name, frames in list(played_frames) + list(kept_frames):
            _write_plate(os.path.join(MEDIA, name), frames)

    def case(label, got, want):
        count[0] += 1
        if got != want:
            failed.append(label)
            print(f"  FAIL {label}: {got!r}, wanted {want!r}")

    def first_why(problems):
        """The reason the first problem gives, or "" when it reports none: a case
        that reads a message has to fail like a case, not raise IndexError, when
        the rule under test is loose enough to report nothing at all."""
        return problems[0][1] if problems else ""

    played = [("d.mp4", 984), ("dv.mp4", 984), ("n.mp4", 123), ("nv.mp4", 123)]
    kept_plates = [("kd.mp4", 1200), ("kdv.mp4", 1200),
                   ("kn.mp4", 147), ("knv.mp4", 147)]
    day_990 = [("d.mp4", 990), ("dv.mp4", 990)]
    night_126 = [("n.mp4", 126), ("nv.mp4", 126)]

    try:
        # A correct tree says nothing.
        tree(_selftest_schedule(), played, kept_plates)
        case("correct tree: schedule agrees with the film", schedule(), [])
        case("correct tree: played plates match exactly", length(), [])
        case("correct tree: kept plates reach their clips", kept_problems(), [])

        # A played plate is held to an exact count, in both directions.
        tree(_selftest_schedule(), [("d.mp4", 985)] + played[1:], kept_plates)
        got = length()
        case("played plate one frame long is a fault",
             [n for n, _ in got], ["d.mp4"])
        case("  and names both counts",
             ("985" in first_why(got), "984" in first_why(got)), (True, True))
        tree(_selftest_schedule(), [("d.mp4", 983)] + played[1:], kept_plates)
        case("played plate one frame short is a fault",
             [n for n, _ in length()], ["d.mp4"])

        # The schedule is held to the film, not only the file to the clip: a file
        # and the schedule can agree and both promise frames nobody sees.
        tree(_selftest_schedule(day={"duration": 33.0, "frames": 990}),
             day_990 + played[2:], kept_plates)
        got = schedule()
        case("a day clip past the film is a fault", len(got), 1)
        case("  and names the frames nobody sees",
             ("990" in first_why(got), "984" in first_why(got)), (True, True))
        tree(_selftest_schedule(day={"duration": 32.8, "frames": 990}),
             played, kept_plates)
        case("a stated count that is not its clip's is a fault",
             [why for _, why in schedule()],
             ["the schedule promises 990 frame(s) for a clip of 984"])
        tree(_selftest_schedule(day={"duration": 32.0, "frames": 960}),
             [("d.mp4", 960), ("dv.mp4", 960)] + played[2:], kept_plates)
        case("a day clip that stops short leaves the film blank",
             [why for _, why in schedule()],
             ["the clips cover frames 0..959 of 984"])
        tree(_selftest_schedule(night={"duration": 4.2, "frames": 126}),
             played[:2] + night_126, kept_plates)
        case("a night clip that lies inside the film is fine", schedule(), [])
        # The rule is coverage, not a particular split: a day clip that stops at
        # 20 s with a night clip that carries the film to its end is legitimate,
        # because no frame is unseen and no frame is left with no plate.
        tree(_selftest_schedule(day={"duration": 20.0, "frames": 600},
                                night={"duration": 12.8, "frames": 384},
                                night_start=20.0),
             [("d.mp4", 600), ("dv.mp4", 600),
              ("n.mp4", 384), ("nv.mp4", 384)], kept_plates)
        case("a film covered by a short day and a long night clip passes",
             (schedule(), length()), ([], []))

        # A kept plate is a floor: longer passes, shorter and absent do not.
        tree(_selftest_schedule(), played, kept_plates)
        case("a kept plate longer than its clip passes", kept_problems(), [])
        tree(_selftest_schedule(), played, [("kd.mp4", 100)] + kept_plates[1:])
        got = kept_problems()
        case("a kept plate shorter than its clip fails",
             [n for n, _ in got], ["kd.mp4"])
        case("  and says the floor", "at least 984" in first_why(got), True)
        tree(_selftest_schedule(), played, kept_plates[1:])
        case("a kept plate that is gone fails",
             [why for _, why in kept_problems()], ["not here"])
        tree(_selftest_schedule(kept=False), played)
        case("a schedule that keeps nothing is legitimate", kept_problems(), [])
        case("  and keeps nothing", kept(), set())
    except Exception as e:
        # A crash is a failed selftest, not a traceback: the summary still runs
        # and the temporary folder still goes.
        failed.append("the selftest itself raised")
        print(f"  FAIL the selftest itself raised {type(e).__name__}: {e}")
    finally:
        shutil.rmtree(root, ignore_errors=True)
        SCHEDULE, MEDIA = saved

    if failed:
        print(f"selftest: {len(failed)} of {count[0]} case(s) failed")
        return 1
    print(f"selftest: {count[0]} case(s) passed")
    return 0


USAGE = """usage: python3 tools/media.py stray
       python3 tools/media.py prune
       python3 tools/media.py selftest
       python3 tools/media.py place DIR PLATE [PLATE ...]"""


def main(argv):
    if len(argv) < 2 or argv[1] not in ("stray", "prune", "selftest", "place"):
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
    if argv[1] == "selftest":
        return selftest()
    if len(argv) < 4:
        print(USAGE, file=sys.stderr)
        return 2
    return place(argv[2], argv[3:])


if __name__ == "__main__":
    sys.exit(main(sys.argv))

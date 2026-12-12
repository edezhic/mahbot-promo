#!/usr/bin/env python3
"""The media folder's own bookkeeping: the plate sets, which one the film plays,
what a plate's render record is, and how a plate and its record are placed
together.

The media folder (assets/promo-film/assets/) is not in the repository. It holds
the sound bed, the renderer's lock file, and plate sets: groups of four plates,
one per cut and state, that were rendered together and belong together.
timings.json lists every set the workspace knows (plate.sets), because more than
one lives on disk at once and none of them is disposable:

  720        the set a plate round writes now, at the default render
             resolution. It does not exist until the first 720 round, and the
             schedule does not require it to: a set that has not been rendered
             yet is not a fault.
  1080       the set the delivered 1080 films were made from. Kept whole, so a
             later 1080 request renders from what is here and bakes nothing.
  1080-v100  the set the delivered language compositions name. Kept for the
             same reason: a language version stays re-renderable.

Which set the compositions play is a rule, not a constant: the first set at the
composition's own resolution that is on disk - whole or half - and failing that
the first set on disk anywhere. played_set() is that rule and the only place it
is written; a resolution a request named takes the first set at its size and no
other (exact=True). README.md, "Resolution", states it for a reader.

Six questions about that folder, and they are separate ones: is what the film
plays there and whole (missing() - a plate with its container and index intact, a
bed with its header and data chunk, never a name alone)? Does each played plate
hold exactly the frames the film shows (length())? Do the schedule's own numbers
agree with the film (schedule())? Do the sets that are here still serve the clips
that name them (set_problems() - a floor, not an exact count, because the kept
sets are longer than the film plays by design)? Does each composition play the
set its own resolution plays? And is anything there that belongs to no set at all
(strays(); a render record is never required)?

Nothing in the repository produces the plates, the bed or a kept set, so a fresh
checkout cannot pass the check - which is the point.

  python3 tools/media.py stray        name every plate or record that belongs to
                                      no set; exit 1 if there is one. Presence
                                      is not this command's business - the
                                      check composes the two questions, and only
                                      it does.
  python3 tools/media.py prune        list, then remove, plates and records that
                                      belong to no set - never a set
  python3 tools/media.py place DIR    move the four rendered plates and their
                                      records from DIR into the media folder,
                                      rewriting the paths the records embed
  python3 tools/media.py set [SIZE]   print the set the compositions play at a
                                      resolution tag (default: the schedule's)
  python3 tools/media.py selftest     prove the length and set rules against a
                                      schedule built for the purpose, in a
                                      temporary folder: exit 1 if one has drifted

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


def sets():
    """Every plate set the schedule knows, in its own order: plate.sets. A set
    is a name, the resolution it was rendered at, whether a plate round may
    write into it, and the four file names - one per cut and state."""
    return list(_schedule()["plate"].get("sets") or [])


def set_names(s):
    """The four plate names of a set, in render order: landscape day, landscape
    night, portrait day, portrait night."""
    files = s["files"]
    return [files[cut][state] for cut in CUTS for state in STATES]


def set_of(name):
    """The set with this name, or None."""
    for s in sets():
        if s.get("name") == name:
            return s
    return None


def render_set(size):
    """The set a plate round at a resolution tag may write: the first set whose
    resolution is that tag and whose `render` flag is true. None when the
    schedule names no such set - a set a round may not write is a set that
    already holds a delivered film's plates, and overwriting it is the one thing
    this folder must never do."""
    for s in sets():
        if s.get("size") == size and s.get("render"):
            return s
    return None


def size_of_set(s):
    """The resolution tag a set was rendered at."""
    return s.get("size")


def set_missing(s):
    """Which plates of a set the folder does not hold whole, in render order, as
    (name, why): empty when the set is whole. The reason is the same one
    missing() gives - absent, empty, truncated, not the container it claims - so
    a build that refuses a set and a check that names one say the same thing."""
    return [(name, why) for name in set_names(s)
            for why in [_absence(os.path.join(MEDIA, name), name)] if why]


def _whole(s):
    """Whether every plate of a set is in the folder and whole. A set with one
    file missing is not whole, and neither is one with a truncated plate."""
    return not set_missing(s)


def _any_present(s):
    """Whether any plate of a set is in the folder at all."""
    return any(os.path.isfile(os.path.join(MEDIA, name))
               for name in set_names(s))


def played_set(size=None, exact=False):
    """The set the compositions play, and the one rule that decides it.

    A composition plays the first set at its own resolution that is here at all
    - whole or half - and failing that the first set that is here anywhere.
    `size` is the resolution tag of the composition being built (default: the
    schedule's); it matters because a 1080 film must play the 1080 plates, not
    the 720 ones.

    A set that is here but not whole is not passed over. Half a set is a failed
    round, and it is still what the film plays: the questions that follow name
    what it is missing. It is not skipped for an older set at the same
    resolution that happens to be whole - those two are different renders of the
    same acting, and the film was cut against one of them.

    `exact` is for a resolution a request named, and it takes the choice away
    entirely: the answer is the first set at that resolution, whole or not, and
    the caller asks _whole() and refuses to build when it is not. A 1080 request
    that quietly played the other 1080 set would replace a delivered film's
    picture under its own name.

    Only when nothing at the resolution is here at all does the rule fall
    through to another resolution: the 720 composition before the first 720
    plate round plays the 1080 plates that are on disk.

    When no set is here at all - a fresh checkout - the set that matches the
    resolution is returned anyway, so the questions that follow name the files
    that have to be rendered rather than answering "nothing is played"."""
    known = sets()
    at = [s for s in known if size_of_set(s) == size]
    if exact:
        return at[0] if at else None
    for s in at:
        if _any_present(s):
            return s
    for s in known:
        if _any_present(s):
            return s
    if at:
        return at[0]
    return known[0] if known else None


def played(size=None, exact=False):
    """What the film plays, in the schedule's own order: the four plates of the
    set played_set() names, then the sound bed. The schedule is the only place
    these names live, so a new plate set changes this list by itself."""
    s = played_set(size, exact)
    names = set_names(s) if s else []
    names.append(bed())
    return names


def bed():
    """The sound bed. No step in the build produces it."""
    return _schedule()["audio"]["file"]


def current():
    """What the film plays at the schedule's own resolution, as a set, for the
    questions that do not care about order."""
    return set(played())


def kept():
    """Every plate of every set the schedule lists, the played one included: the
    files that are not a leftover. Nothing in the Russian film reads a set other
    than the one it plays, but a set that is not played is not disposable
    either - a delivered film was cut against it - so the schedule lists it and
    the folder keeps it."""
    return {name for s in sets() for name in set_names(s)}


def allowed():
    """Everything the media folder may hold: every set the schedule lists, and
    the sound bed."""
    return kept() | {bed()}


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


def length(size=None):
    """Every plate the film plays whose frame count is not exactly the frames the
    film shows, in the schedule's order, with why - in either direction. A plate
    is rendered to a prefix of its baked scene, so this is the question that
    keeps a clip from asking for a frame the file does not have and the folder
    from holding frames no viewer gets: ./build.sh --check fails on it. A plate in
    a container this reader cannot index is named rather than passed unverified.

    `size` is the resolution the film is laid out at: the plates held exactly are
    the ones at the composition's own resolution, not the default's."""
    s = played_set(size)
    found = []
    if not s:
        return found
    for cut in CUTS:
        for state in STATES:
            name = s["files"][cut][state]
            why = _frame_problem(name, state)
            if why:
                found.append((name, why))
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


def missing(size=None):
    """Every file the film plays that the media folder does not hold whole, in
    the schedule's order: the four plates first, then the sound bed. An absent
    folder means all of them. A render record is never required - a plate set
    placed by hand has none and is a valid set.

    `size` is the resolution the film is laid out at, so a build at a named
    resolution is asked about the plates it actually plays; the default is the
    schedule's."""
    return [(name, why) for name in played(size)
            for why in [_absence(os.path.join(MEDIA, name), name)] if why]


def _set_problem(name, state):
    """Why a plate of a set the film does not play cannot serve the clip that
    names its position, or None.

    Such a plate is not played: it is a set a delivered film was cut against, or
    the set the delivered language compositions name. So its length is a floor,
    not a fact - the kept sets were rendered longer than the film plays on
    purpose (1200 and 147 frames against clips of 984 and 123) - and only a file
    that is gone, not whole, or shorter than the clip is a fault. The clip is the
    schedule's, the same number the played plate of that position is held to:
    `plate.<state>.duration` at the film's frame rate."""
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


def set_problems(size=None):
    """Every set that is here but does not hold what its position asks for, as
    (name, why), in the schedule's order.

    Two rules, and the difference between them is what the set is for. A set
    that is not there at all is not a fault: the 720 set does not exist until a
    plate round writes it, and a check that failed on that would fail on every
    workspace that has not rendered one yet. A set with one plate here and three
    missing is a fault, because half a set is a failed round. A set that is here
    and whole is held to the floor its clip sets, never to an exact count: a
    delivered film was cut against it and the film's own set is the only one held
    exactly (length()).

    The set the film plays is not this question's business - length() holds it
    exactly, and both of them missing a plate would name it twice."""
    played = played_set(size)
    found = []
    for s in sets():
        if played is not None and s.get("name") == played.get("name"):
            continue
        present = [n for n in set_names(s)
                   if os.path.isfile(os.path.join(MEDIA, n))]
        if not present:
            continue
        for cut in CUTS:
            for state in STATES:
                name = s["files"][cut][state]
                why = _set_problem(name, state)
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
    """Every plate or record in the media folder that belongs to no set the
    schedule lists, every record whose plate is gone, and every record whose
    path cannot be verified or names a place its plate is not."""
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
            found.append((name, "a plate of no set the schedule lists"))
    return found


def prune():
    """Remove plates and their records that belong to no set the schedule lists -
    a set from two rounds ago. The keep-list is explicit: every plate of every
    set in plate.sets, and the sound bed; no globs, the bed is never a candidate,
    and nothing is deleted until it has been listed. A set the schedule lists is
    never a candidate, whether or not the film plays it: it is media, not a
    leftover, and a delivered film or a language snapshot was cut against it."""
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
        print("media folder holds only the sets the schedule lists")
        return 0
    print("removing plates and records of no set the schedule lists from "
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


def _selftest_schedule(day=None, night=None, kept=True, night_start=21.7,
                       second=None):
    """A schedule of the same shape as timings.json, for selftest() only: a
    32.8 s film at 30 fps, a day clip that covers it from frame 0, a night clip
    that lies inside it, a 720 set a round may write, and - unless `kept` is
    false - a 1080 set the schedule lists and does not play. `second` names a
    third set's files, for the cases about more than two."""
    day = day or {"duration": 32.8, "frames": 984}
    night = night or {"duration": 4.1, "frames": 123}
    sets = [{"name": "720", "size": "720", "render": True,
             "files": {"landscape": {"day": "d.mp4", "night": "n.mp4"},
                       "portrait": {"day": "dv.mp4", "night": "nv.mp4"}}}]
    if kept:
        sets.append({"name": "1080", "size": "1080", "render": False,
                     "files": {"landscape": {"day": "kd.mp4", "night": "kn.mp4"},
                               "portrait": {"day": "kdv.mp4",
                                            "night": "knv.mp4"}}})
    if second:
        sets.append({"name": "1080-v0", "size": "1080", "render": False,
                     "files": second})
    plate = {
        "acting": 40,
        "day": dict(start=0, media_start=0, **day),
        "night": dict(start=night_start, media_start=0, **night),
        "sets": sets,
    }
    return {"fps": 30, "film": {"duration": 32.8, "beats": []},
            "plate": plate,
            "audio": {"file": "bed.wav", "start": 0, "duration": 32.8}}


def selftest():
    """Prove the length and set rules and the schedule comparison against a
    schedule built for the purpose, in a temporary folder - no render, no media
    folder, no timings.json. A refactor that loosens any of them fails here.

    The rules, as the check applies them: the plates of the set the film plays
    hold exactly the frames their clips ask for, in both directions, because one
    frame over is a frame nobody sees; a set that is here but not played only has
    to reach its clip, because the kept sets are longer than the film plays by
    design; a set that is not here at all is not a fault, and half a set is;
    which set is played follows the composition's own resolution first; and the
    schedule's own numbers have to agree with the film. The plates are synthetic
    mp4s of a known frame count."""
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
        case("correct tree: sets that are here reach their clips",
             set_problems(), [])
        case("correct tree: the played set is the one at the film's own "
             "resolution", played_set().get("name"), "720")
        case("correct tree: every listed plate is kept",
             kept(), {"d.mp4", "dv.mp4", "n.mp4", "nv.mp4",
                      "kd.mp4", "kdv.mp4", "kn.mp4", "knv.mp4"})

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

        # A set that is here but not played is a floor: longer passes, shorter
        # and not whole do not.
        tree(_selftest_schedule(), played, kept_plates)
        case("a kept plate longer than its clip passes", set_problems(), [])
        tree(_selftest_schedule(), played, [("kd.mp4", 100)] + kept_plates[1:])
        got = set_problems()
        case("a kept plate shorter than its clip fails",
             [n for n, _ in got], ["kd.mp4"])
        case("  and says the floor", "at least 984" in first_why(got), True)

        # A set that has not been rendered yet is not a fault, and the film
        # plays the set that is here - at the composition's resolution first.
        tree(_selftest_schedule(), [], kept_plates)
        case("a set that is not here is not a fault", set_problems(), [])
        case("  and the film plays the set that is here",
             played_set("720").get("name"), "1080")
        case("  and a 1080 composition plays the 1080 set",
             played_set("1080").get("name"), "1080")
        case("  and its plates are the played ones",
             [n for n, _ in missing()], ["bed.wav"])
        # Half a set is a failed round, not a set on its way. The played set is
        # missing()'s question; a set the film does not play is this one's.
        tree(_selftest_schedule(), played, [("kd.mp4", 1200)])
        case("half a set is a fault",
             sorted(n for n, _ in set_problems()), ["kdv.mp4", "kn.mp4", "knv.mp4"])
        # Two sets at one resolution: the first in the schedule's order wins, so
        # a 720 composition never plays a 1080 plate when a 720 set is whole.
        tree(_selftest_schedule(), played, kept_plates)
        case("two whole sets: the resolution decides",
             (played_set("720").get("name"), played_set("1080").get("name")),
             ("720", "1080"))
        case("  and nothing is a fault", set_problems(), [])

        # A request that names a resolution takes the first set at it and no
        # other: the two sets at 1080 are two different renders, and a 1080
        # request that quietly played the second one would replace a delivery's
        # picture. So a named resolution does not fall back, and a set that is
        # here but not whole is refused rather than played.
        second = {"landscape": {"day": "od.mp4", "night": "on.mp4"},
                  "portrait": {"day": "odv.mp4", "night": "onv.mp4"}}
        older = [("od.mp4", 984), ("odv.mp4", 984), ("on.mp4", 123),
                 ("onv.mp4", 123)]
        tree(_selftest_schedule(second=second), older, kept_plates)
        case("a named resolution takes the first set at its size",
             played_set("1080", exact=True).get("name"), "1080")
        # The first set at 1080 is not here at all and a later one at the same
        # size is: the default build plays the one that is here, a request for
        # 1080 does not.
        tree(_selftest_schedule(second=second), older)
        case("a named resolution does not fall back to the next set at its size",
             played_set("1080", exact=True).get("name"), "1080")
        case("  and names every plate that is not here",
             [n for n, _ in set_missing(played_set("1080", exact=True))],
             ["kd.mp4", "kn.mp4", "kdv.mp4", "knv.mp4"])
        case("  where the default plays the set that is here",
             played_set("720").get("name"), "1080-v0")
        # Half a set at the resolution is not a reason to play another one: it is
        # a failed round, and the film plays the set it was meant to play so the
        # questions name what is missing.
        tree(_selftest_schedule(second=second), older, kept_plates[1:])
        case("a half set at the resolution stops the fallback",
             played_set("720").get("name"), "1080")
        case("  and the one plate it is missing is named",
             [n for n, _ in set_missing(played_set("720"))], ["kd.mp4"])
        # The same rule at the resolution itself: a half set there is not passed
        # over for an older set at the same size that happens to be whole. They
        # are two different renders of one acting, the film was cut against the
        # first, and answering with the second would report the wrong plates as
        # missing and hold the wrong ones to the clip's frame count.
        tree(_selftest_schedule(second=second), older, kept_plates[1:])
        case("a half set at its own resolution is not passed over for an older "
             "set at the same size",
             played_set("1080").get("name"), "1080")
        case("  and the plate it lacks is the one named",
             [n for n, _ in set_missing(played_set("1080"))], ["kd.mp4"])
        case("  and the plates it has are held to the clip, not the kept set",
             [n for n, _ in length("1080")], ["kn.mp4", "kdv.mp4", "knv.mp4"])
        tree(_selftest_schedule(), [("d.mp4", 984), ("dv.mp4", 984)],
             kept_plates)
        case("a half set at the film's own resolution is the one it plays",
             [n for n, _ in missing()], ["n.mp4", "nv.mp4", "bed.wav"])

        # A plate of no set the schedule lists is a stray, and prune is what
        # removes it - never a set the schedule lists, played or not.
        tree(_selftest_schedule(), played + [("x.mp4", 984)], kept_plates)
        case("a plate of no set is a stray",
             [n for n, _ in strays()], ["x.mp4"])
        case("  and nothing else is", len(strays()), 1)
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
       python3 tools/media.py set [SIZE]
       python3 tools/media.py place DIR PLATE [PLATE ...]"""


def main(argv):
    if len(argv) < 2 or argv[1] not in ("stray", "prune", "selftest", "set",
                                        "place"):
        print(USAGE, file=sys.stderr)
        return 2
    if argv[1] == "set":
        # The set a composition at this resolution plays: build_film asks for it
        # before it writes a word, so the plates a composition names and the
        # plates the check expects are one answer.
        s = played_set(argv[2] if len(argv) > 2 else None)
        if not s:
            print("the schedule lists no plate set", file=sys.stderr)
            return 2
        print(s["name"])
        return 0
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

#!/bin/sh
# Builds the whole promo: the plate scenes, the two films, the plates themselves
# and the manifest that records the generated sources.
#
#   ./build.sh              scenes, compositions, manifest (no render: seconds)
#   ./build.sh --check      fail on a generated file that differs or is absent,
#                           on a plate or the sound bed the film plays that is
#                           absent or incomplete, on a plate the film plays that
#                           does not hold exactly the frames the film shows (one
#                           frame over is as wrong as one frame under), on a
#                           number in timings.json that disagrees with the film or
#                           with another number there, on a timings.json that
#                           cannot be read as a schedule at all (named, never
#                           traced back), on a plate set that is here but not
#                           whole or shorter than the clip that names it, on a
#                           composition that does not play the set its own
#                           resolution plays, on a note, report or archive of a
#                           past round, on a plate or record in the media folder
#                           that belongs to no set the schedule lists, or on a
#                           file beside the delivered pair that this build could
#                           not have written. It neither requires a 1080 artefact
#                           nor fails because one exists, is stale or is absent.
#   ./build.sh --plates     also render the four plates (vork)
#   ./build.sh --films      also render both films (hyperframes)
#   ./build.sh --all        everything, in order
#   ./build.sh --size 1080  the same, at 1080 instead of the default 720. Naming
#                           a resolution is a request: it plays the first plate
#                           set at that resolution and no other, and stops if
#                           that set is not here whole (README, Resolution).
#   ./build.sh --lang TAG   one language version: its two compositions and both
#                           of its films, under its own names. Asked for on its
#                           own, never as part of another mode; it builds no
#                           scene, rewrites no Russian composition and touches
#                           no Russian delivery. Languages: en, es-ES. Russian
#                           is not one of them - it is the film's own version,
#                           written by a plain ./build.sh - so --lang ru is
#                           refused rather than delivering a second copy of the
#                           same film under a language name. It takes --size.
#
# 720 is the default and 1080 is a request; the rule, why a 720 film is a 720
# layout rather than a shrink, which set a composition plays, and why a render
# may not cut over another size's plates are all in README.md, "Resolution".
# Every build prints the set the compositions play, on its own line, and says so
# when no plate of it is on disk yet: that is the one thing it decides from the
# folder rather than from the sources, and it is a statement about the folder -
# not about what this run is going to do.
#
# What this build verifies is that it assembles and renders: that the scenes and
# the compositions are generated, that the plates and the sound bed the film
# plays are there and whole, that each plate holds exactly the frames the film
# shows and that the schedule agrees with the film about how many that is, that
# the sets that are here are whole and still long enough for the clips that name
# them, that the compositions play the set their own resolution plays, that the
# films render, and that the workspace holds nothing it should not. It does not
# police what the picture contains - the presence, count, size, place or motion
# of anything in a scene or in an overlay.
# The probes that measure those (tools/overlap_check.py, tools/text_fit.py - a
# line as the renderer draws it, not as the DOM measures it - and, beside the
# generator, part_motion.py, hand_speed.py, move_profile.py and row_probe.py)
# are diagnostics run by hand: they print and always exit zero, and no build
# mode runs them.
#
# Nothing is rendered unless asked. The manifest records the md5 of every
# generated file; a normal build rewrites it, so compare it against a saved copy,
# not against itself.
# The film has one language by default - Russian - and its words live in
# src/lang/ru.json. A language version (src/lang/<tag>.json) is produced only
# when a request names it, with --lang; the default build and --check concern
# the Russian version alone and neither require a language version nor fail
# because one exists, is stale or is absent. --all does not mean every language:
# it means everything the Russian version needs. A language delivery is a
# snapshot - a later build leaves it alone - and a later request for the same
# language re-renders it from the sources as they stand then.
# Taking it renders nothing. Deliveries have stable names, and those names live
# in tools/delivery.py and nowhere else: a build never names an output after a
# version that no longer exists, a film render leaves only the pair it delivered
# at the top of generated/, and --check names any other file that appears there.
#
# The media folder (assets/promo-film/assets/) is not in the repository, so a
# fresh checkout has none. It holds plate sets, and more than one lives there at
# a time: the 720 set a plate round writes, the 1080 set the delivered 1080 films
# were made from, and the 1080-v100 set the delivered language compositions name.
# timings.json lists every one of them (plate.sets) and no build deletes or
# overwrites any of them - a set a delivered film was cut against is media, not a
# leftover, and a later 1080 request has to be renderable from what is on disk
# without baking a plate again. plates() creates the folder, moves each rendered
# plate into it together with the three render records vork wrote beside it
# (rewriting the paths those records embed, so a record always names where its
# plate is), and then removes plates and records that belong to no set at all.
# --check asks six things about that folder and reports them apart: is what the
# film plays there and whole; which set it plays (README, Resolution); do the
# schedule's numbers agree with the film - clips inside it and covering it, each
# stated frame count equal to its clip; does each played plate hold exactly the
# frames the film shows, in both directions; do the sets that are here still serve
# the clips that name them (a floor, not a fact - the kept sets are 1200 and 147
# frames by design); do the compositions play the set their own resolution plays;
# and does the folder hold anything else. Nothing in this build produces a plate,
# a bed or a kept set, so a missing one is put back by a round that may write it
# or by hand. The rules are re-proved by `python3 tools/media.py selftest`; no
# build mode runs it.
#
# A build that needs media it cannot produce itself (the sound bed) names it and
# stops before the long work, never in the middle of a render or inside the
# film renderer.
#
# A PLATE IS A PREFIX OF ITS SCENE, NOT A FILE THE SCENE'S LENGTH DECIDES. The
# acting is baked over plate.acting seconds (40) and that clock is what every
# track is sampled against, so shortening it would resample the performance. What
# the film plays is shorter: plate.<state>.frames frames of the same baked scene -
# 984 for the day, 123 for the night - and plates() renders exactly that prefix
# with vork's --frame-start 0 --frame-end N-1. Every range starts at frame 0: a
# range that begins later does not reproduce the full render's frames, and the
# night's baking slice is never trimmed at either end for the same reason (a
# slice that drops tail keys changes the frames it does keep). The scene JSON is
# therefore identical to what a full-length round produced, and the plate is
# shorter than the scene - which is why --check counts the frames in the file
# (tools/media.py length()) instead of trusting its name, and holds the count to
# exactly what the film plays.
#
# prune() never removes a set plate.sets lists, so no round can take a delivered
# film's plates away.
#
# A round's record belongs to its ticket, not to this folder: no notes, review
# reports, ledgers or archives of past rounds are kept here. --check is what
# keeps that rule alive - it names every such file it finds in the tree, one
# line each, and fails. Build outputs (the manifest, build/, generated/, the
# media folder, the renderer's own state) are not records and are left alone by
# that scan; the media folder has its own scan, above.
set -eu

cd "$(dirname "$0")"

SCENES="assets/promo-bots"
FILM="assets/promo-film"
OUT="generated"
MANIFEST="scene-md5.txt"
HYPERFRAMES="$HOME/.mahbot/hyperframes/node_modules/hyperframes/bin/hyperframes.mjs"
# THE RENDERER IS PINNED, AND SO IS ITS PROFILE. The plates that ship were
# rendered by vork 0.6.3 with std/final version 4 - the renderer still kept
# beside the one on PATH - and nothing installed since reproduces that
# picture: one frame of the landscape day plate against the delivered frame
# comes out at mean |dluma| 0.89 with 0.001 % of pixels over 10 codes under
# 0.6.3, which is the codec's own floor, and at 1.4 / 0.9 % under the
# installed vork 0.9.1, whose std/final is version 5 and which cannot be
# talked back to v4 (the v4 schema is refused, and no v5 profile recovers the
# difference - `tools/frame_diff.py` is the measurement). So plates() renders
# with the pinned binary and names the profile on the command line instead of
# inheriting whatever the default is, and the default on PATH is left alone.
# VORK=/path/to/vork overrides the binary for a one-off; nothing overrides the
# profile, because a plate is a picture and this is the picture.
VORK=${VORK:-$HOME/.local/lib/vork-0.6.3.bak/vork}
PROFILE=std/final
# Per-plate sample counts, in render order. Nothing else about a plate's render
# settings is per-plate: one profile, one seed, one denoiser.
#
# The landscape day plate was at 12 samples because every 8-sample run of it had
# carried at least one non-finite mark, and no setting tried had come back clean
# (the generator's header, "THE NON-FINITE SAMPLE"). This round measured 8
# against 12 on the same 30 frames: 2294 ms/frame against 3053, 25 % of the
# plate's cost, and the pair differs by mean |dluma| 1.22 with 0.37 % of pixels
# over 10 codes - the codec-and-noise floor, not a different picture. At 1:1 in
# the darkest part of the frame (the documents worker's bench, x 60-480,
# y 760-1020) the two are the same picture. So 8 it is, and the plate is a
# quarter cheaper. 6 was tried as well and rejected: 2447 ms/frame - inside the
# noise of 8, no gain worth a softer eye highlight.
SAMPLES_DAY_L=8

# THE FRAME BLOCK IS CHECKED BEFORE ANYTHING ELSE READS IT. Every path in this
# file goes through it - the default size below, the scene names, the
# compositions' layout, the delivery names, the check's own questions - and so
# does every tool, so a block that is not a frame block (a removed frame, a
# frame.sizes that is a string, a default naming a tag that is not there) is
# named here, once, with a line per fault, instead of ending in a KeyError from
# the size read below or a TypeError inside a delivery name. That is the promise
# the header makes about a timings.json that cannot be read as a schedule: named,
# never traced back. It runs before --check too, so the check cannot be the one
# path that dies differently.
frame_report=$(python3 - <<'EOF'
import sys
sys.path.insert(0, "tools")
import build_film
for label, why in build_film.frame_problems():
    print(f"schedule: {label} ({why})")
EOF
)
if [ -n "$frame_report" ]; then
  printf '%s\n' "$frame_report" >&2
  echo "  fix timings.json - the frame block carries the design frame, the" >&2
  echo "  resolution tags and the default one, and every length in the film is" >&2
  echo "  read through it. Nothing was built or checked." >&2
  exit 1
fi

# THE RESOLUTION A BUILD TARGETS. 720 by default, 1080 only when a request names
# it (--size). The frame sizes themselves live in timings.json (frame.sizes), the
# scene names and the composition's layout are derived from them by
# tools/build_film.py, and the delivery names by tools/delivery.py - so this file
# carries the tag and nothing else. A size the schedule does not define is
# refused before any work starts.
#
# NAMING A SIZE IS A REQUEST, AND A REQUEST IS NOT REDIRECTED. A build that names
# no size lays the film out at the schedule's default and plays the plates that
# are on disk, because the default's own set does not exist until the first plate
# round writes it. A build that names one plays the first plate set at that
# resolution and no other: the schedule holds two sets at 1080 - the one the
# delivered film was made from and an older round's - and they are two different
# renders of the same acting, so a 1080 request that quietly played the other one
# would replace a delivery's picture under its own name. If that set is not here
# whole, the build stops and names what is missing. size_named says which kind of
# build this is; it is set by the option parser and read by nothing else.
SIZE=$(python3 -c "import json;print(json.load(open('timings.json'))['frame']['default'])")
size_named=0
frame_of() {
  python3 -c "import json,sys;print('%dx%d' % tuple(json.load(open('timings.json'))['frame']['sizes'][sys.argv[1]][sys.argv[2]]))" "$SIZE" "$1"
}
scene_of() {
  python3 -c "import sys;sys.path.insert(0,'tools');import build_film;print(build_film.scene_path(sys.argv[1], sys.argv[2], sys.argv[3]))" "$1" "$2" "$SIZE"
}

# How many frames a plate file holds. The schedule says what the film plays
# (`plate.<state>.frames`) and how long the performance is baked (`plate.acting`);
# the two are separate numbers, and only the first one is a file length. A render
# takes a prefix of the baked scene - frame 0 through frames-1 - because vork's
# --frame-end is inclusive and a range that starts anywhere but 0 does not
# reproduce the full render's frames.
plate_frames() {
  python3 -c "import json,sys;print(json.load(open('timings.json'))['plate'][sys.argv[1]]['frames'])" "$1"
}
# The acting slice the night scene is baked from, 21.7-26.6 s: longer than the
# beat shows, so the slice's own tail keys stay and the frames that are delivered
# are the same frames a full-length bake produced.
night_bake=$(python3 -c "import json;print(*json.load(open('timings.json'))['plate']['night']['bake'])")

# The four plate file names a plate round writes, in render order: landscape day,
# landscape night, portrait day, portrait night. timings.json is the only place a
# plate name lives; which set a round writes is the set whose resolution is this
# build's and whose `render` flag is true - the 720 set. A set marked `render:
# false` holds a delivered film's plates and is never written over.
plate_names() {
  python3 - "$SIZE" <<'EOF'
import json, sys
sys.path.insert(0, "tools")
import media
size = sys.argv[1]
s = media.render_set(size)
if not s:
    sys.exit("plates: the schedule has no set a plate round may write at "
             + size + " (plate.sets: render: true, size: " + size + ")")
for cut in ("landscape", "portrait"):
    for state in ("day", "night"):
        print(s["files"][cut][state])
EOF
}
# The set the compositions play at this build's resolution, as one word.
played_set_name() {
  python3 tools/media.py set "$SIZE"
}

# The sound bed has no generator, so the name comes from the schedule too.
bed_name() {
  python3 -c "import json;print(json.load(open('timings.json'))['audio']['file'])"
}

# Fail before any long work if the film render cannot read what it needs. The
# plates are not produced by the film step, so a build that runs plates() must
# not demand them beforehand; a render must (README, Resolution).
require_media() {
  need_plates=$1
  if [ "$need_plates" -eq 1 ]; then
    plate_refusal=$(python3 - "$SIZE" <<'EOF'
import sys
sys.path.insert(0, "tools")
import build_film
print("\n".join(build_film.render_refusal(sys.argv[1])))
EOF
)
    if [ -n "$plate_refusal" ]; then
      printf '%s\n' "$plate_refusal" >&2
      echo "  nothing was rendered" >&2
      exit 1
    fi
  fi
  bed=$(bed_name)
  missing_bed=
  [ -f "$FILM/assets/$bed" ] || missing_bed=" $bed"
  if [ -n "$missing_bed" ]; then
    echo "missing sound bed in $FILM/assets:$missing_bed" >&2
    echo "  no step produces it; it has to be put back by hand" >&2
    exit 1
  fi
}

scenes() {
  python3 "$SCENES/build_scene.py" --layout landscape --state day \
      --res "$(frame_of landscape)" --out "$(scene_of landscape day)"
  python3 "$SCENES/build_scene.py" --layout landscape --state night \
      --res "$(frame_of landscape)" --window $night_bake \
      --out "$(scene_of landscape night)"
  python3 "$SCENES/build_scene.py" --layout portrait --state day \
      --res "$(frame_of portrait)" --out "$(scene_of portrait day)"
  python3 "$SCENES/build_scene.py" --layout portrait --state night \
      --res "$(frame_of portrait)" --window $night_bake \
      --out "$(scene_of portrait night)"
}

manifest() {
  python3 - "$MANIFEST" "$SIZE" <<'EOF'
import hashlib, sys
sys.path.insert(0, "tools")
import build_film
size = sys.argv[2]
files = [build_film.scene_name(cut, state, size)
         for cut in ("landscape", "portrait")
         for state in ("day", "night")]
files = ["assets/promo-bots/" + f for f in files]
files += ["assets/promo-film/index.html",
          "assets/promo-film/index-vertical.html"]
with open(sys.argv[1], "w") as out:
    out.write("# md5 of the generated scenes and compositions; ./build.sh --check\n")
    for f in files:
        out.write(hashlib.md5(open(f, "rb").read()).hexdigest() + " " + f + "\n")
print("wrote " + sys.argv[1])
EOF
}

check() {
  python3 - "$MANIFEST" "$OUT" <<'EOF'
import hashlib, os, re, sys

# The media folder's bookkeeping lives beside this check so both agree on what
# the current film plays and what a plate's render record is; the delivery
# folder's names live there too, so the pair this check expects is the pair the
# build writes.
sys.path.insert(0, os.path.join(os.getcwd(), "tools"))
import build_film  # the schedule's frame sizes and the composition names
import media
import delivery

# A round's record belongs to its ticket, not to this folder. The check is what
# keeps that rule alive after the round that wrote it: a note, report, review,
# ledger or archive of a past round left in the tree is named here, one line
# each, and fails the check.
RECORD_DIRS = {"notes", "archive", "archives", "reviews", "reports",
               "ledger", "ledgers", "qa"}
RECORD_WORDS = ("review", "report", "ledger", "notes", "changelog")
# README.md is the folder's own documentation, not a record of a round.
RECORD_KEEP = {"readme.md"}
# Build outputs and the renderer's own state: regenerable, not records. The
# ban is about what a person writes about a round, so these are skipped whole.
SKIP = {"build", "generated", "assets/promo-film/assets", "assets/promo-bots/assets"}
SKIP_NAMES = {".git", ".hyperframes", "__pycache__"}


def stray_records():
    """Every note, report, review, ledger or archive left in the tree."""
    found = []
    for root, dirs, files in os.walk("."):
        rel = os.path.relpath(root, ".")
        rel = "" if rel == "." else rel
        kept = []
        for d in sorted(dirs):
            path = os.path.normpath(os.path.join(rel, d))
            if path in SKIP or d in SKIP_NAMES:
                continue
            if d.lower() in RECORD_DIRS:
                # An empty record folder is a stray of its own; a folder with
                # files in it is named file by file, as the walk descends.
                try:
                    empty = not os.listdir(os.path.join(root, d))
                except OSError:
                    empty = False
                if empty:
                    found.append((path + "/", "empty folder of round records"))
            kept.append(d)
        dirs[:] = kept
        for name in sorted(files):
            if name.lower() in RECORD_KEEP:  # a README at any depth is documentation
                continue
            path = os.path.normpath(os.path.join(rel, name))
            low = name.lower()
            if low.endswith(".md") or low.startswith("qa-") \
                    or any(w in low for w in RECORD_WORDS):
                found.append((path, "a round's record belongs to its ticket"))
    return found


# A missing generated file is not a difference: it is a file that has to be
# rebuilt, and it is named as such. A missing or unreadable manifest, or a
# listed path that is a directory, is a plain message, never a traceback.
manifest = sys.argv[1]
out_dir = sys.argv[2]
try:
    with open(manifest) as fh:
        lines = fh.readlines()
except OSError as e:
    sys.exit(f"cannot read the manifest {manifest}: {e.strerror}; rebuild it with ./build.sh")
missing, differ = [], []
for line in lines:
    if line.startswith('#') or not line.strip():
        continue
    parts = line.split()
    if len(parts) != 2:
        sys.exit(f"{manifest}: cannot parse line {line.strip()!r}; rebuild it with ./build.sh")
    want, path = parts
    if os.path.isdir(path):
        sys.exit(f"{path}: is a directory, not a generated file; rebuild it with ./build.sh")
    try:
        with open(path, "rb") as fh:
            got = hashlib.md5(fh.read()).hexdigest()
    except FileNotFoundError:
        missing.append(path)
    except OSError as e:
        sys.exit(f"{path}: cannot read: {e.strerror}; rebuild it with ./build.sh")
    else:
        if got != want:
            differ.append((path, got, want))
for path in missing:
    print(f"missing: {path}")
for path, got, want in differ:
    print(f"differs: {path} ({got} != {want})")
strays = stray_records()
for path, why in strays:
    print(f"stray: {path} ({why})")
# What the film plays, what the schedule says about it, what the sets that are
# here still hold, whether the compositions name the set the schedule says they
# play, and what the folder holds besides it are separate questions, and each is
# answered before the verdict. A plate is the fact and its render records are its
# shadow, so every plate question comes before the record scan: a plate that is
# gone is named before the records it left behind.
media_dir = os.path.relpath(media.MEDIA)
# The frame each Russian composition on disk declares, read before any question
# is asked: it is the resolution the media questions are asked AT. A build at a
# named resolution lays the compositions out at it and plays the plates at it, so
# the film the folder has to hold is the one those compositions describe - not
# the one the schedule's default would have written. An absent or sizeless
# composition is the manifest's question and the composition question's; the
# schedule's default is what is asked about until they say otherwise.
BY_SIZE = {}
try:
    for tag in build_film.sizes():
        for cut in ("landscape", "portrait"):
            BY_SIZE[(cut,) + tuple(build_film.frame(cut, tag))] = tag
except (KeyError, TypeError, ValueError, AttributeError):
    BY_SIZE = {}  # the schedule question names it; there is no size to ask at


def declared():
    """The compositions on disk: cut, file name, declared width and height, and
    the text, one row each. A file that is not there is not a row."""
    rows = []
    for cut, name in (("landscape", "index.html"),
                      ("portrait", "index-vertical.html")):
        path = os.path.join("assets", "promo-film", name)
        try:
            with open(path) as fh:
                text = fh.read()
        except OSError:
            continue
        m = re.search(r'data-width="(\d+)"\s+data-height="(\d+)"', text)
        rows.append((cut, name, int(m.group(1)) if m else None,
                     int(m.group(2)) if m else None, text))
    return rows


DECLARED = declared()
TAGS = {BY_SIZE[(cut, w, h)] for cut, _, w, h, _ in DECLARED
        if (cut, w, h) in BY_SIZE}
try:
    CHECK_SIZE = TAGS.pop() if len(TAGS) == 1 else build_film.default_size()
except (KeyError, TypeError, ValueError, AttributeError):
    CHECK_SIZE = None  # the media questions then ask at the schedule's own rule
# Every question below reads timings.json, so a schedule that is not shaped like a
# schedule - a clip with no duration, a frame count that is not a number, a set
# list that is a string - would end in a traceback instead of a name. It is caught
# once, here, and named: no answer about the media can be trusted after it.
schedule_unreadable = None
try:
    absent = media.missing(CHECK_SIZE)
    schedule_bad = media.schedule()
    length_bad = media.length(CHECK_SIZE)
    kept_bad = media.set_problems(CHECK_SIZE)
    media_bad = media.strays()
    played = media.played_set(CHECK_SIZE)
except (KeyError, TypeError, AttributeError, ValueError) as e:
    schedule_unreadable = f"{type(e).__name__}: {e}"
    absent, schedule_bad, length_bad, kept_bad, media_bad = [], [], [], [], []
    played = None
for name, why in absent:
    print(f"media missing: {os.path.join(media_dir, name)} ({why})")
# The schedule's own numbers, against the film's: the clips have to lie inside the
# film and together cover every frame of it, and none may run past its end. This
# is the comparison no file can make, because a file and the schedule can agree
# with each other and both be wrong. It comes first because it says what the
# plates are then measured against.
for label, why in schedule_bad:
    print(f"schedule: {label} ({why})")
# A plate is rendered to a prefix of its baked scene, so the length of the file
# is a fact about the file: one frame short is a clip asking for a frame that is
# not there, one frame long is a frame nobody sees. Neither direction passes.
for name, why in length_bad:
    print(f"media length: {os.path.join(media_dir, name)} ({why})")
# The kept set is not played, so it is held to a floor and not to an exact count:
# the language compositions were cut against plates longer than the film plays.
for name, why in kept_bad:
    print(f"media kept: {os.path.join(media_dir, name)} ({why})")
for name, why in media_bad:
    print(f"media stray: {os.path.join(media_dir, name)} ({why})")
# Do the compositions play the set the schedule says they play, at a size it
# defines? A composition names its plates when it is written, and the set it
# should name depends on the folder - so a plate round that placed a set without
# rebuilding them, or a composition laid out at a size the schedule no longer
# has, is a real fault that nothing else here would see. It is asked of the two
# Russian compositions only: a language version is a snapshot and is never
# rewritten by a default build.
composition_bad = []
composition_facts = []


def composition_problems():
    found = []
    if schedule_unreadable:
        return found
    for cut, name, w, h, text in DECLARED:
        if w is None:
            found.append((name, "does not declare its frame size"))
            continue
        tag = BY_SIZE.get((cut, w, h))
        if tag is None:
            found.append((name, f"{w}x{h} is not a resolution in the schedule"))
            continue
        want = media.played_set(tag)
        if want is None:
            continue
        expect = sorted(want["files"][cut][state]
                        for state in ("day", "night"))
        have = sorted(set(re.findall(r'src="assets/([^"]+\.mp4)"', text)))
        composition_facts.append((name, f"{w}x{h}", tag, want["name"]))
        if have != expect:
            found.append((name, f"plays {', '.join(have) or 'no plate'} at {tag}; "
                                f"the set at {tag} is {', '.join(expect)}"))
    return found


composition_bad = composition_problems()
for name, why in composition_bad:
    print(f"composition: {os.path.join('assets', 'promo-film', name)} ({why})")
# What sits beside the delivered pair is the delivery folder's own question,
# and a separate one again. The pair is never required to be there - a fresh
# checkout has no delivery at all - but anything else at the top of the folder
# is either something the build would clear or a file it never wrote, and either
# way it does not belong next to the delivery.
delivery_bad = delivery.strays(out_dir)
for name, why in delivery_bad:
    print(f"delivery stray: {os.path.join(out_dir, name)} ({why})")
# The remedy for a missing plate is a plate round only when a round may write the
# set that plate belongs to; "run --plates" for a delivered film's plates is
# advice the build itself refuses to take. Read once, used by every remedy line.
render_here = None
if played is not None:
    try:
        render_here = media.render_set(played.get("size"))
    except (KeyError, TypeError, ValueError):
        render_here = None

# One verdict line per fact, and a remedy on the failing one only. The manifest
# verdict is printed whether or not the media is there: it is a fact about the
# sources, and it does not stop being one on a machine that has never rendered a
# plate.
failed = False
if missing or differ:
    parts = []
    if missing:
        parts.append(f"{len(missing)} file(s) missing")
    if differ:
        parts.append(f"{len(differ)} file(s) differ")
    print("manifest: " + ", ".join(parts) + "; run ./build.sh to rebuild them")
    failed = True
else:
    print("manifest matches")
if strays:
    print(f"records: {len(strays)} record(s) of a past round; delete them - "
          "a round belongs to its ticket, not to this folder")
    failed = True
if schedule_unreadable:
    print("schedule: timings.json cannot be read as a schedule "
          f"({schedule_unreadable}); the media questions were skipped - fix "
          "timings.json first")
    failed = True
# What puts a plate back depends on whether a round may write its set at all;
# the remedy says only what the build will actually do.
bed = media.bed() if not schedule_unreadable else None
absent_plates = [name for name, _ in absent if name != bed]
absent_bed = [name for name, _ in absent if name == bed]
if absent_plates:
    if render_here is not None:
        print(f"media: {len(absent_plates)} plate(s) the film plays are absent or "
              f"incomplete; run ./build.sh --plates to render and place the "
              f"{render_here['name']} set")
    else:
        print(f"media: {len(absent_plates)} plate(s) the film plays are absent or "
              "incomplete; no plate round writes a set at this resolution - these "
              "are the plates a delivered film was made from, so they are "
              "restored by hand")
    failed = True
if absent_bed:
    print("media: the sound bed the film plays is absent or incomplete; no step "
          "produces it, so it has to be put back by hand")
    failed = True
if schedule_bad:
    print(f"schedule: {len(schedule_bad)} number(s) in timings.json disagree with the "
          "film or with each other; fix timings.json - a clip that runs past the film "
          "is frames nobody sees, and one that stops short leaves the film blank at "
          "its end")
    failed = True
if length_bad:
    if render_here is not None:
        print(f"media: {len(length_bad)} plate(s) the film plays do not hold "
              "exactly the frames it shows; run ./build.sh --plates to render them")
    else:
        print(f"media: {len(length_bad)} plate(s) the film plays do not hold "
              "exactly the frames it shows; no plate round writes a set at this "
              "resolution - these are the plates a delivered film was made from, "
              "so they are restored by hand")
    failed = True
if kept_bad:
    print(f"media: {len(kept_bad)} plate(s) of a set that is here are missing, not "
          "whole, or shorter than the clip that names them; restore them by hand - "
          "nothing in this build produces a kept set - or drop the set from "
          "plate.sets in timings.json (and delete the files, which are then strays)")
    failed = True
if media_bad:
    if render_here is not None:
        print(f"media: {len(media_bad)} plate(s) or record(s) that belong to no set "
              "the schedule lists; delete them, or run ./build.sh --plates to "
              f"replace the {render_here['name']} set")
    else:
        print(f"media: {len(media_bad)} plate(s) or record(s) that belong to no set "
              "the schedule lists; delete them - no plate round writes a set at "
              "this resolution")
    failed = True
if composition_bad:
    print(f"composition: {len(composition_bad)} composition(s) do not play the set the "
          "schedule says they play at their own resolution; run ./build.sh to rebuild "
          "them")
    failed = True
if delivery_bad:
    print(f"delivery: {len(delivery_bad)} file(s) beside the delivered pair; "
          "delete them - a film render keeps only the pair it delivered")
    failed = True
if failed:
    sys.exit(1)
day, night = media.needed("day")[0], media.needed("night")[0]
others = [s for s in media.sets()
          if played is None or s.get("name") != played.get("name")]
here = [s for s in others if media._any_present(s)]
default = build_film.default_size()
# The verdict is about the film that is on disk, so it names the set the
# compositions play - and they play it at the resolution they declare. A build at
# a named resolution writes them at that resolution; naming the set the DEFAULT
# resolution would play would be answering a question nobody asked.
if played:
    print(f"media holds what the film plays: the {played['name']} set's 4 plates "
          f"holding exactly the frames it shows ({day} day, {night} night), and "
          "the sound bed")
    if played.get("size") == CHECK_SIZE:
        print(f"  a build at {CHECK_SIZE} plays the {played['name']} set")
    else:
        print(f"  a build at {CHECK_SIZE} plays the {played['name']} set: the "
              f"{CHECK_SIZE} set is not on disk yet, and ./build.sh --plates "
              "renders it and moves the compositions onto it")
    if CHECK_SIZE != default:
        print(f"  the compositions are laid out at {CHECK_SIZE}, not at the "
              f"default {default}: a default build lays them out at {default} and "
              "plays the set at that resolution")
for name, frame, tag, setname in composition_facts:
    print(f"  {name}: {frame}, playing the {setname} set")
if here:
    print("  " + ", ".join(s["name"] for s in here) + " hold at least the frames "
          "the clips that name them ask for")
EOF
}

plates() {
  mkdir -p "$OUT/plates"
  round_started=$(date +%s)
  set -- $(plate_names)
  day_l=$1
  night_l=$2
  day_p=$3
  night_p=$4
  # What the delivered files carry, counted frame by frame in each with
  # `python3 tools/sentinel_scan.py`, with the renderer's meta count and its own
  # coordinates beside it (this round, v102: the same geometry and the same seeds
  # as the face round of v101, the landscape day plate at 8 samples instead of
  # 12):
  #     landscape day (8, seed 4)    meta 1  file 0  - meta says frame 782 (680,849)
  #     landscape night (8, seed 0)  meta 0  file 0
  #     portrait day (8, seed 0)     meta 0  file 0
  #     portrait night (8, seed 0)   meta 0  file 0
  # So no mark reaches either film. Where the meta and the file disagree, the file
  # is what counts: a sample the encoder dropped is a sample no viewer gets. The
  # mark this round is at frame 782, which the film plays (26.07 s), at (680,849)
  # - left of the hero's head box (849,706)-(1040,916) and not on the face, the
  # one place a two-pixel mark would be visible at 1:1.
  # 8 samples is where the marks used to come from: every 8-sample run of this
  # plate in the earlier hunt carried at least one (seeds 0-5: 1, 1, 5, 5, 1, 3),
  # and 12 carried two. The count moves with the sample sequence, so a lower
  # sample count is not a guarantee - this run came back clean in the file, and
  # the next one may not.
  # The rule this project works by: one sample on one frame, a couple of pixels
  # wide, is a note wherever it falls; a mark that persists across frames, grows
  # or repeats is a blocker, and then the cure is geometry, not another seed. Do
  # not re-roll a plate for a one-frame pixel: no setting tried has come back
  # clean.
  # The pinned renderer is checked before anything is rendered: a plate made by
  # another binary is a different picture, and the film would carry the
  # difference for its whole length.
  ver=$("$VORK" --version 2>/dev/null | head -1) || ver=
  case "$ver" in
    "vork 0.6.3"*) ;;
    *) echo "plates: the pinned renderer is not vork 0.6.3 (\"$ver\"); the plates" >&2
       echo "that ship were made with it and with std/final v4. Nothing was" >&2
       echo "rendered." >&2
       exit 1 ;;
  esac
  # A plate is the prefix of the baked scene that the film plays: frame 0 through
  # plate.<state>.frames - 1, both ends named by the schedule and neither of them
  # derived here. --frame-start 0 is not a formality: a range that begins later
  # does not reproduce the full render's frames (measured on the night scene at
  # --frame-start 121: mean |dluma| 2.07 and 33 % of pixels over 2 codes against
  # the full render at frames 121-122).
  day_frames=$(plate_frames day)
  night_frames=$(plate_frames night)
  day_end=$((day_frames - 1))
  night_end=$((night_frames - 1))
  # ONE AT A TIME. vork locks the output folder and, more to the point, the GPU
  # is the bottleneck: two renders at once each cost 2.2x per frame, so a pair
  # that takes 302 s one after the other takes 308 s together (measured on 60
  # frames of each day plate at 8 samples). The denoiser is a CPU pass after the
  # path pass and looks like free time, but the second process steals more GPU
  # than the first one's denoise gives back. So the four renders run in sequence,
  # each timed and printed: a plate round's wall clock is the number a later
  # round is compared against, and it is only reproducible if the build writes it
  # down as it goes. The baseline this round is measured against is 7,396.5 s for
  # four plates of 1200/147/1200/147 frames.
  # The four scenes of THIS build's resolution: a 720 round renders the 720
  # scenes, which are the same acting and the same picture at 720.
  scene_ld=$(scene_of landscape day)
  scene_ln=$(scene_of landscape night)
  scene_pd=$(scene_of portrait day)
  scene_pn=$(scene_of portrait night)
  started=$(date +%s)
  "$VORK" render "$scene_ld" --out "$OUT/plates/$day_l" \
      --profile "$PROFILE" --set samples=$SAMPLES_DAY_L --set seed=4 \
      --frame-start 0 --frame-end "$day_end"
  t=$(date +%s); echo "rendered $day_l: $((t - started)) s, $day_frames frames"
  started=$(date +%s)
  "$VORK" render "$scene_ln" --out "$OUT/plates/$night_l" \
      --profile "$PROFILE" --frame-start 0 --frame-end "$night_end"
  t=$(date +%s); echo "rendered $night_l: $((t - started)) s, $night_frames frames"
  started=$(date +%s)
  "$VORK" render "$scene_pd" --out "$OUT/plates/$day_p" \
      --profile "$PROFILE" --frame-start 0 --frame-end "$day_end"
  t=$(date +%s); echo "rendered $day_p: $((t - started)) s, $day_frames frames"
  started=$(date +%s)
  "$VORK" render "$scene_pn" \
      --out "$OUT/plates/$night_p" --profile "$PROFILE" \
      --frame-start 0 --frame-end "$night_end"
  t=$(date +%s); echo "rendered $night_p: $((t - started)) s, $night_frames frames"
  echo "four plates: $(( $(date +%s) - round_started )) s"
  # All four renders must be there before anything moves: moving them one by one
  # would leave a mix of moved and stranded plates if one output were absent.
  missing=
  for p in "$day_l" "$night_l" "$day_p" "$night_p"; do
    [ -f "$OUT/plates/$p" ] || missing="$missing $p"
  done
  if [ -n "$missing" ]; then
    echo "plates missing after render:$missing" >&2
    echo "nothing was moved; the renders are in $OUT/plates" >&2
    exit 1
  fi
  # Move each plate with its three render records, not the plate alone: a record
  # embeds the output path it wrote, so place() rewrites it to the plate's new
  # home and a record never names a place its plate is not. It moves nothing
  # unless all four plates and all twelve records are present, and it creates
  # the media folder, which is not in the repository.
  python3 tools/media.py place "$OUT/plates" \
      "$day_l" "$night_l" "$day_p" "$night_p"
  # All four are in place: drop plates and records that belong to no set the
  # schedule lists. The 1080 sets are NOT that - they are in plate.sets, because
  # a delivered film and the language snapshots were cut against them - so this
  # removes nothing this round. The keep-list is explicit, the files are listed
  # before they go, and nothing is removed if a render failed above.
  python3 tools/media.py prune
  # The step is done only when the film can read every plate.
  missing=
  for p in "$day_l" "$night_l" "$day_p" "$night_p"; do
    [ -f "$FILM/assets/$p" ] || missing="$missing $p"
  done
  if [ -n "$missing" ]; then
    echo "plates did not land in $FILM/assets:$missing" >&2
    exit 1
  fi
  # THE ROUND FLIPS THE COMPOSITIONS ONTO THE NEW SET. The compositions were
  # written at the top of this build, when the set did not exist yet and they
  # played the set that did; now that it is here, they play it, and the manifest
  # records the compositions as they now stand. Without this the check would
  # fail on its own work: a composition naming the old set while the new one is
  # whole is exactly the fault the composition question names.
  python3 tools/build_film.py $film_args
  manifest
  echo "plates in $FILM/assets; the compositions now play the $(played_set_name) set"
}

lang_films() {
  tag=$1
  mkdir -p "$OUT"
  plan=$(python3 tools/delivery.py plan-lang "$tag" "$SIZE") || exit 2
  set -- $plan
  land=$1
  tmp_land=$2
  port=$3
  tmp_port=$4
  comps=$(python3 - "$tag" <<'EOF'
import sys
sys.path.insert(0, "tools")
import build_film
print(build_film.out_name("landscape", sys.argv[1]),
      build_film.out_name("portrait", sys.argv[1]))
EOF
)
  set -- $comps
  comp_l=$1
  comp_p=$2
  rm -f "$OUT/$tmp_land" "$OUT/$tmp_port"
  node "$HYPERFRAMES" render "$FILM" -c "$comp_l" -q delivery \
      -o "$OUT/$tmp_land"
  node "$HYPERFRAMES" render "$FILM" -c "$comp_p" -q delivery \
      -o "$OUT/$tmp_port"
  mv -f "$OUT/$tmp_land" "$OUT/$land"
  mv -f "$OUT/$tmp_port" "$OUT/$port"
  echo "language $tag delivered: $OUT/$land $OUT/$port"
}

films() {
  mkdir -p "$OUT"
  # The names come from the one place that defines them: the two deliveries and
  # the temporary file each render writes before it is moved onto its name.
  plan=$(python3 tools/delivery.py plan "$SIZE")
  set -- $plan
  land=$1
  tmp_land=$2
  port=$3
  tmp_port=$4
  # Render to a temporary name, then move onto the stable delivery name. A
  # render writes its output as it goes, and hyperframes overwrites a file that
  # is already there, so rendering straight onto the stable name would replace a
  # good delivery with a half-written one if the render failed. The move is what
  # makes a delivery appear whole or not at all.
  rm -f "$OUT/$tmp_land" "$OUT/$tmp_port"
  node "$HYPERFRAMES" render "$FILM" -c index.html -q delivery \
      -o "$OUT/$tmp_land"
  node "$HYPERFRAMES" render "$FILM" -c index-vertical.html -q delivery \
      -o "$OUT/$tmp_port"
  mv -f "$OUT/$tmp_land" "$OUT/$land"
  mv -f "$OUT/$tmp_port" "$OUT/$port"
  # Both are in place: drop what an earlier delivery left at the top of the
  # folder - a pair under an older name, and a temporary file an interrupted
  # render left behind. The keep-list is the pair itself, only names this build
  # writes are candidates, nothing is removed before the pair is verified, and
  # nothing unrecognised is touched. Then the pair is verified again: an old
  # file left behind is the cheap failure, a lost delivery is the expensive one.
  python3 tools/delivery.py prune "$OUT" "$SIZE"
  for name in "$land" "$port"; do
    [ -f "$OUT/$name" ] || {
      echo "delivery lost: $OUT/$name" >&2
      exit 1
    }
  done
  echo "delivered $OUT/$land and $OUT/$port"
}

# --check only compares and inspects; it builds nothing, or it could never fail.
if [ "$#" -eq 1 ] && [ "$1" = "--check" ]; then
  check
  exit $?
fi

# Read the options before building anything, so a typo costs nothing and an
# unknown option cannot leave a half-done build behind.
do_plates=0
do_films=0
langs=
while [ "$#" -gt 0 ]; do
  case "$1" in
    --plates) do_plates=1 ;;
    --films)  do_films=1 ;;
    --all)    do_plates=1; do_films=1 ;;
    --size)
      if [ "$#" -lt 2 ]; then
        echo "--size needs a resolution: ./build.sh --size 720|1080" >&2
        exit 2
      fi
      # Checked against the schedule before anything is written: a size it does
      # not define has no frame, no scene name and no delivery name.
      known=$(python3 -c "import json;print(' '.join(json.load(open('timings.json'))['frame']['sizes']))")
      case " $known " in
        *" $2 "*) SIZE=$2; size_named=1 ;;
        *) echo "no resolution $2 in timings.json (frame.sizes: $known)" >&2
           exit 2 ;;
      esac
      shift ;;
    --lang)
      if [ "$#" -lt 2 ]; then
        echo "--lang needs a tag: ./build.sh --lang en|es-ES" >&2
        exit 2
      fi
      langs="$langs $2"
      shift ;;
    --check)  echo "--check compares only; run it on its own" >&2; exit 2 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
  shift
done

# The set a plate round may write at this build's resolution, as one word (empty
# when the schedule marks none). Read here, once, because three things need it:
# the plate round, the refusal of a plate round that has nowhere to put its
# render, and the wording of a missing plate.
RENDER_SET=$(python3 - "$SIZE" <<'EOF'
import sys
sys.path.insert(0, "tools")
import media
s = media.render_set(sys.argv[1])
print(s["name"] if s else "")
EOF
)

# What a film build is told about its resolution. An empty size argument means
# "the schedule's default", which the module reads itself - and a build that
# names no size may play the plates that are on disk. A named size is passed
# through, and naming one is a request: its set has to be here whole, and
# tools/build_film.py refuses rather than falling back to another set's plates.
# --fallback is passed for a round that renders the set itself: the set it is
# about to write is not there yet, so the compositions play what is on disk until
# the round flips them at its end.
film_args=
if [ "$size_named" -eq 1 ]; then
  film_args="--size $SIZE"
fi
if [ "$size_named" -eq 0 ] || [ "$do_plates" -eq 1 ]; then
  film_args="$film_args --fallback"
fi

# A plate round writes the set the schedule marks for writing at this build's
# resolution, and only that set. The 1080 sets are marked `render: false` because
# they are the plates a delivered film was made from: a round that wrote into
# them would replace a delivery's picture with another one under the same name.
# So a 1080 plate round is refused here, before any work, rather than rendering
# four plates and then finding it has nowhere to put them.
if [ "$do_plates" -eq 1 ]; then
  if [ -z "$RENDER_SET" ]; then
    echo "plates: timings.json marks no plate set for writing at $SIZE." >&2
    echo "  The 1080 plates are the ones the delivered 1080 films were made" >&2
    echo "  from, and a round never writes over a delivered film's plates. A" >&2
    echo "  1080 film renders from them as they are; a new 1080 set is a new" >&2
    echo "  entry in plate.sets with its own names." >&2
    echo "Nothing was rendered." >&2
    exit 2
  fi
  echo "plates: this round writes the $RENDER_SET set"
fi

# A language version is a request of its own. It is built and rendered from the
# sources as they stand now, under its own names, and it is the only thing such
# a request does: no scene, no Russian composition, no Russian delivery, and no
# manifest - a later change to any of those must not re-cut what was delivered.
# It takes the default resolution unless its own request names one, and a 1080
# language version is the same kind of request as a 1080 Russian one.
if [ -n "$langs" ]; then
  if [ "$do_plates" -eq 1 ] || [ "$do_films" -eq 1 ]; then
    echo "a language version is asked for on its own: ./build.sh --lang TAG" >&2
    exit 2
  fi
  # Every tag is checked before anything is written: a tag with no copy file and
  # the film's own language are both refused here, by the module that owns the
  # names, so a bad request leaves no half-built composition behind.
  for tag in $langs; do
    python3 tools/delivery.py plan-lang "$tag" "$SIZE" >/dev/null || exit 2
  done
  require_media 1
  for tag in $langs; do
    python3 tools/build_film.py --lang "$tag" $film_args
    lang_films "$tag"
  done
  exit 0
fi

# Whatever the film render will read has to be here before any work starts: the
# plates only if this build does not render them itself, the sound bed always,
# because no step produces it. Both live in a folder that is not in the
# repository, so a fresh checkout has neither.
if [ "$do_films" -eq 1 ]; then
  if [ "$do_plates" -eq 1 ]; then
    require_media 0
  else
    require_media 1
  fi
fi

python3 tools/build_film.py $film_args
scenes
manifest

if [ "$do_plates" -eq 1 ]; then
  plates
fi
if [ "$do_films" -eq 1 ]; then
  films
fi

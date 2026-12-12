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
#                           traced back), on a kept plate that is missing, not
#                           whole or shorter than the clip that names it, on a
#                           note, report or archive of a past round, on a plate or
#                           record in the media folder that belongs neither to the
#                           current set nor to the set the schedule keeps, or on a
#                           file beside the delivered pair that is not one of the
#                           two
#   ./build.sh --plates     also render the four plates (vork)
#   ./build.sh --films      also render both films (hyperframes)
#   ./build.sh --all        everything, in order
#   ./build.sh --lang TAG   one language version: its two compositions and both
#                           of its films, under its own names. Asked for on its
#                           own, never as part of another mode; it builds no
#                           scene, rewrites no Russian composition and touches
#                           no Russian delivery. Languages: en, es-ES. Russian
#                           is not one of them - it is the film's own version,
#                           written by a plain ./build.sh - so --lang ru is
#                           refused rather than delivering a second copy of the
#                           same film under a language name.
#
# What this build verifies is that it assembles and renders: that the scenes and
# the compositions are generated, that the plates and the sound bed the film
# plays are there and whole, that each plate holds exactly the frames the film
# shows and that the schedule agrees with the film about how many that is, that
# the kept plate set is still long enough for the clips that name it, that the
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
# fresh checkout has none. plates() creates it, moves each rendered plate into
# it together with the three render records vork wrote beside it (rewriting the
# paths those records embed, so a record always names where its plate is), and
# then removes the previous plate set and its records once all four new plates
# are in place. --check asks five things about that folder and reports them
# apart, in this order, every plate question before the record scan.
#   Is what the film plays actually there? Every plate named in timings.json and
#   the sound bed must be a whole file - a plate with its container and index
#   intact, a bed with its header and data chunk - so an absent, empty or
#   truncated one is named and fails. Nothing in this build produces the plates
#   or the bed, so a machine that has not rendered them cannot pass the check:
#   that is the point, because a green check on a workspace that cannot render
#   the film is a lie. The manifest verdict is a separate fact and is printed
#   either way.
#   Do the schedule's own numbers agree with the film? plate.<state>.start and
#   .duration are the clips, film.duration is the film, and plate.<state>.frames
#   is the file's length. The clips have to lie inside the film and together
#   cover every frame of it - no clip may run past the film's end, and no frame
#   of the film may be left with no plate behind it - and every stated frame
#   count has to be its clip's length (tools/media.py schedule()). This is the
#   comparison no file can make: a plate and the schedule can agree with each
#   other and both promise frames the film never plays. A timings.json that is
#   missing a number this reads, or that holds a kept map which is not a map, is
#   named as unreadable and the media questions are skipped: the schedule is the
#   first thing every one of them reads.
#   Does each plate the film plays hold exactly the frames the film shows? The
#   file is counted (tools/media.py length()) and held to the frames the film
#   plays - 984 day, 123 night - in both directions: one frame under is a clip
#   asking for a frame that is not there, one frame over is a frame nobody ever
#   sees, which is exactly the cost the prefix render exists to avoid. A plate in
#   a container the reader cannot index (.webm) is named rather than passed
#   unverified; the plates this build renders are mp4.
#   Does the kept set still serve the clips that name it? A kept plate is not
#   played, so its length is a floor and not a fact - the set is 1200 and 147
#   frames against clips of 984 and 123, by design - and only a file that is
#   gone, not whole or shorter than its clip fails (tools/media.py
#   kept_problems()). Nothing in this build creates a kept plate, so the failure
#   names the two remedies that exist: restore the files by hand, or drop the
#   name from plate.kept - and delete the file with it, since a plate that is
#   neither played nor kept is a stray the last question names.
#   Does the folder hold anything else? --check names any plate or record the
#   current film does not play and the schedule does not keep, and fails; it
#   deletes nothing. A render record is never required: a plate set placed by
#   hand has none.
# The two length rules are re-proved by hand with `python3 tools/media.py
# selftest`, against a schedule built for the purpose in a temporary folder; no
# build mode runs it, and it renders nothing.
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
# The media folder holds the previous plate set as well as the current one, and
# that is on purpose: the delivered language compositions name the previous files,
# so a language version stays re-renderable without baking a forty-second plate
# again. The schedule keeps it in plate.kept; prune() never removes it, and the
# Russian film plays only plate.files, so nothing can pick the kept set up by
# accident. --check does not merely accept it: it fails when a kept plate is gone,
# not whole or shorter than the clip its position names - a floor, never an exact
# count, because the kept set is longer than the film plays by design. A schedule
# that names no kept set is legitimate; a name with no file behind it is not.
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

# The four plate file names the film reads, in render order: landscape day,
# landscape night, portrait day, portrait night. timings.json is the only place
# a plate name lives.
plate_names() {
  python3 - <<'EOF'
import json
files = json.load(open("timings.json"))["plate"]["files"]
for cut in ("landscape", "portrait"):
    for state in ("day", "night"):
        print(files[cut][state])
EOF
}

# The sound bed has no generator, so the name comes from the schedule too.
bed_name() {
  python3 -c "import json;print(json.load(open('timings.json'))['audio']['file'])"
}

# Fail before any long work if the film render cannot read what it needs.
# Neither the plates nor the sound bed is produced by the film step. The
# argument says whether to check the plates too: plates() renders them itself,
# so a build that runs it must not demand them beforehand. Each missing file is
# named with what puts it back.
require_media() {
  need_plates=$1
  missing_plates=
  if [ "$need_plates" -eq 1 ]; then
    for name in $(plate_names); do
      [ -f "$FILM/assets/$name" ] || missing_plates="$missing_plates $name"
    done
  fi
  bed=$(bed_name)
  missing_bed=
  [ -f "$FILM/assets/$bed" ] || missing_bed=" $bed"
  if [ -n "$missing_plates" ] || [ -n "$missing_bed" ]; then
    [ -z "$missing_plates" ] || {
      echo "missing plates in $FILM/assets:$missing_plates" >&2
      echo "  ./build.sh --plates renders and places them" >&2
    }
    [ -z "$missing_bed" ] || {
      echo "missing sound bed in $FILM/assets:$missing_bed" >&2
      echo "  no step produces it; it has to be put back by hand" >&2
    }
    exit 1
  fi
}

scenes() {
  python3 "$SCENES/build_scene.py" --layout landscape --res 1920x1080 \
      --state day   --out "$SCENES/shot1080.json"
  python3 "$SCENES/build_scene.py" --layout landscape --res 1920x1080 \
      --state night --window $night_bake --out "$SCENES/shot1080-night.json"
  python3 "$SCENES/build_scene.py" --layout portrait  --res 1080x1920 \
      --state day   --out "$SCENES/shot1080-vertical.json"
  python3 "$SCENES/build_scene.py" --layout portrait  --res 1080x1920 \
      --state night --window $night_bake --out "$SCENES/shot1080-vertical-night.json"
}

manifest() {
  python3 - "$MANIFEST" <<'EOF'
import hashlib, sys
files = ["assets/promo-bots/shot1080.json",
         "assets/promo-bots/shot1080-night.json",
         "assets/promo-bots/shot1080-vertical.json",
         "assets/promo-bots/shot1080-vertical-night.json",
         "assets/promo-film/index.html",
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
import hashlib, os, sys

# The media folder's bookkeeping lives beside this check so both agree on what
# the current film plays and what a plate's render record is; the delivery
# folder's names live there too, so the pair this check expects is the pair the
# build writes.
sys.path.insert(0, os.path.join(os.getcwd(), "tools"))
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
# What the film plays, what the schedule says about it, what the kept set still
# holds, and what the folder holds besides it are separate questions, and each is
# answered before the verdict. A plate is the fact and its render records are its
# shadow, so every plate question comes before the record scan: a plate that is
# gone is named before the records it left behind.
media_dir = os.path.relpath(media.MEDIA)
# Every question below reads timings.json, so a schedule that is not shaped like a
# schedule - a clip with no duration, a frame count that is not a number, a kept
# map that is a string - would end in a traceback instead of a name. It is caught
# once, here, and named: no answer about the media can be trusted after it.
schedule_unreadable = None
try:
    absent = media.missing()
    schedule_bad = media.schedule()
    length_bad = media.length()
    kept_bad = media.kept_problems()
    media_bad = media.strays()
except (KeyError, TypeError, AttributeError, ValueError) as e:
    schedule_unreadable = f"{type(e).__name__}: {e}"
    absent, schedule_bad, length_bad, kept_bad, media_bad = [], [], [], [], []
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
# What sits beside the delivered pair is the delivery folder's own question,
# and a separate one again. The pair is never required to be there - a fresh
# checkout has no delivery at all - but anything else at the top of the folder
# is either something the build would clear or a file it never wrote, and either
# way it does not belong next to the delivery.
delivery_bad = delivery.strays(out_dir)
for name, why in delivery_bad:
    print(f"delivery stray: {os.path.join(out_dir, name)} ({why})")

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
bed = media.bed() if not schedule_unreadable else None
absent_plates = [name for name, _ in absent if name != bed]
absent_bed = [name for name, _ in absent if name == bed]
if absent_plates:
    print(f"media: {len(absent_plates)} plate(s) the film plays are absent or "
          "incomplete; run ./build.sh --plates to render and place them")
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
    print(f"media: {len(length_bad)} plate(s) the film plays do not hold exactly the "
          "frames it shows; run ./build.sh --plates to render them")
    failed = True
if kept_bad:
    print(f"media: {len(kept_bad)} plate(s) the schedule keeps are missing, not whole, "
          "or shorter than the clip that names them; restore them by hand - nothing in "
          "this build produces a kept plate - or drop the name from plate.kept in "
          "timings.json (and delete the file, which is then a stray)")
    failed = True
if media_bad:
    print(f"media: {len(media_bad)} plate(s) or record(s) that belong neither to "
          "the current set nor to the kept one; delete them, or run "
          "./build.sh --plates to replace the set")
    failed = True
if delivery_bad:
    print(f"delivery: {len(delivery_bad)} file(s) beside the delivered pair; "
          "delete them - a film render keeps only the pair it delivered")
    failed = True
if failed:
    sys.exit(1)
day, night = media.needed("day")[0], media.needed("night")[0]
kept_n = len(media.kept())
print(f"media holds what the film plays: {len(media.played()) - 1} plates holding "
      f"exactly the frames it shows ({day} day, {night} night), the sound bed, and "
      + (f"the {kept_n} plates the schedule keeps hold at least the frames the clips "
         "that name them ask for" if kept_n
         else "the schedule keeps no previous plate set"))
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
  started=$(date +%s)
  "$VORK" render "$SCENES/shot1080.json" --out "$OUT/plates/$day_l" \
      --profile "$PROFILE" --set samples=$SAMPLES_DAY_L --set seed=4 \
      --frame-start 0 --frame-end "$day_end"
  t=$(date +%s); echo "rendered $day_l: $((t - started)) s, $day_frames frames"
  started=$(date +%s)
  "$VORK" render "$SCENES/shot1080-night.json" --out "$OUT/plates/$night_l" \
      --profile "$PROFILE" --frame-start 0 --frame-end "$night_end"
  t=$(date +%s); echo "rendered $night_l: $((t - started)) s, $night_frames frames"
  started=$(date +%s)
  "$VORK" render "$SCENES/shot1080-vertical.json" --out "$OUT/plates/$day_p" \
      --profile "$PROFILE" --frame-start 0 --frame-end "$day_end"
  t=$(date +%s); echo "rendered $day_p: $((t - started)) s, $day_frames frames"
  started=$(date +%s)
  "$VORK" render "$SCENES/shot1080-vertical-night.json" \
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
  # All four are in place: drop a plate set from an earlier round that neither the
  # film plays nor the schedule keeps. The previous set is NOT that set - it is
  # in plate.kept, because the delivered language compositions name it - so this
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
  echo "plates in $FILM/assets"
}

lang_films() {
  tag=$1
  mkdir -p "$OUT"
  plan=$(python3 tools/delivery.py plan-lang "$tag") || exit 2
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
  plan=$(python3 tools/delivery.py plan)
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
  python3 tools/delivery.py prune "$OUT"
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

# A language version is a request of its own. It is built and rendered from the
# sources as they stand now, under its own names, and it is the only thing such
# a request does: no scene, no Russian composition, no Russian delivery, and no
# manifest - a later change to any of those must not re-cut what was delivered.
if [ -n "$langs" ]; then
  if [ "$do_plates" -eq 1 ] || [ "$do_films" -eq 1 ]; then
    echo "a language version is asked for on its own: ./build.sh --lang TAG" >&2
    exit 2
  fi
  # Every tag is checked before anything is written: a tag with no copy file and
  # the film's own language are both refused here, by the module that owns the
  # names, so a bad request leaves no half-built composition behind.
  for tag in $langs; do
    python3 tools/delivery.py plan-lang "$tag" >/dev/null || exit 2
  done
  require_media 1
  for tag in $langs; do
    python3 tools/build_film.py --lang "$tag"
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

python3 tools/build_film.py
scenes
manifest

if [ "$do_plates" -eq 1 ]; then
  plates
fi
if [ "$do_films" -eq 1 ]; then
  films
fi

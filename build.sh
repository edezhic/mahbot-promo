#!/bin/sh
# Builds the whole promo: the plate scenes, the two films, the plates themselves
# and the manifest that records the generated sources.
#
#   ./build.sh              scenes, compositions, manifest (no render: seconds)
#   ./build.sh --check      fail on a generated file that differs or is absent,
#                           on a plate or the sound bed the film plays that is
#                           absent or incomplete, on a note, report or archive
#                           of a past round, or on a plate or record in the media
#                           folder that does not belong to the current set
#   ./build.sh --plates     also render the four plates (vork, ~2 h in all)
#   ./build.sh --films      also render both films (~2 min each, hyperframes)
#   ./build.sh --all        everything, in order
#
# What this build verifies is that it assembles and renders: that the scenes and
# the compositions are generated, that the plates and the sound bed the film
# plays are there and whole, that the films render, and that the workspace holds
# nothing it should not. It does not police what the picture contains - the
# presence, count, size, place or motion of anything in a scene or in an overlay.
# The probes that measure those (tools/overlap_check.py and, beside the
# generator, part_motion.py, hand_speed.py and move_profile.py) are diagnostics
# run by hand: they print and always exit zero, and no build mode runs them.
#
# Nothing is rendered unless asked: the two day plates take ~54 min each and the
# two night windows ~7 min each (~2 h for all four). The manifest records the
# md5 of every generated file; a normal build rewrites it, and comparing it
# against a saved copy is how a text-only round shows that only text moved.
# Taking it renders nothing. Deliveries have stable names, so a build never names
# an output after a version that no longer exists, and only the current pair
# stays in generated/.
#
# The media folder (assets/promo-film/assets/) is not in the repository, so a
# fresh checkout has none. plates() creates it, moves each rendered plate into
# it together with the three render records vork wrote beside it (rewriting the
# paths those records embed, so a record always names where its plate is), and
# then removes the previous plate set and its records once all four new plates
# are in place. --check asks two things about that folder and reports them
# apart. First, is what the film plays actually there? Every plate named in
# timings.json and the sound bed must be a whole file - a plate with its
# container and index intact, a bed with its header and data chunk - so an
# absent, empty or truncated one is named and fails. Nothing in this build
# produces the plates or the bed, so a machine that has not rendered them cannot
# pass the check: that is the point, because a green check on a workspace that
# cannot render the film is a lie. The manifest verdict is a separate fact and
# is printed either way. Second, does the folder hold anything else? --check
# names any plate or record the current film does not play, and fails; it
# deletes nothing. A render record is never required: a plate set placed by hand
# has none.
#
# A build that needs media it cannot produce itself (the sound bed) names it and
# stops before the long work, never in the middle of a render or inside the
# film renderer.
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

night_window=$(python3 -c "import json;print(*json.load(open('timings.json'))['plate']['night']['render_window'])")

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
      --state night --window $night_window --out "$SCENES/shot1080-night.json"
  python3 "$SCENES/build_scene.py" --layout portrait  --res 1080x1920 \
      --state day   --out "$SCENES/shot1080-vertical.json"
  python3 "$SCENES/build_scene.py" --layout portrait  --res 1080x1920 \
      --state night --window $night_window --out "$SCENES/shot1080-vertical-night.json"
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
  python3 - "$MANIFEST" <<'EOF'
import hashlib, os, sys

# The media folder's bookkeeping lives beside this check so both agree on what
# the current film plays and what a plate's render record is.
sys.path.insert(0, os.path.join(os.getcwd(), "tools"))
import media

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
# What the film plays and what the folder holds besides it are two questions.
# Neither the plates nor the sound bed is in version control, and no step of
# this build produces the bed, so the first answer is the difference between a
# workspace that can render the film and one that cannot. A plate that is gone
# is named before the records it left behind: the plate is the fact, the record
# is its shadow.
media_dir = os.path.relpath(media.MEDIA)
absent = media.missing()
for name, why in absent:
    print(f"media missing: {os.path.join(media_dir, name)} ({why})")
media_bad = media.strays()
for name, why in media_bad:
    print(f"media stray: {os.path.join(media_dir, name)} ({why})")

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
bed = media.bed()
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
if media_bad:
    print(f"media: {len(media_bad)} plate(s) or record(s) that do not belong to "
          "the current set; delete them, or run ./build.sh --plates to replace "
          "the set")
    failed = True
if failed:
    sys.exit(1)
print(f"media holds what the film plays: {len(media.played()) - 1} plates "
      "and the sound bed")
EOF
}

plates() {
  mkdir -p "$OUT/plates"
  set -- $(plate_names)
  day_l=$1
  night_l=$2
  day_p=$3
  night_p=$4
  vork render "$SCENES/shot1080.json" --out "$OUT/plates/$day_l"
  vork render "$SCENES/shot1080-night.json" --out "$OUT/plates/$night_l"
  vork render "$SCENES/shot1080-vertical.json" --out "$OUT/plates/$day_p"
  vork render "$SCENES/shot1080-vertical-night.json" --out "$OUT/plates/$night_p"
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
  # All four are in place: drop the previous plate set and its records. The
  # keep-list is explicit (the four names above plus the sound bed), the files
  # are listed before they go, and nothing is removed if a render failed above.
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

films() {
  mkdir -p "$OUT"
  # Render to temporary names, then move onto the stable delivery names:
  # hyperframes does not overwrite an existing file, and a failed render must
  # not leave a half-written delivery.
  rm -f "$OUT/.mahbot-promo-1920x1080.tmp.mp4" "$OUT/.mahbot-promo-1080x1920.tmp.mp4"
  node "$HYPERFRAMES" render "$FILM" -c index.html -q delivery \
      -o "$OUT/.mahbot-promo-1920x1080.tmp.mp4"
  node "$HYPERFRAMES" render "$FILM" -c index-vertical.html -q delivery \
      -o "$OUT/.mahbot-promo-1080x1920.tmp.mp4"
  mv -f "$OUT/.mahbot-promo-1920x1080.tmp.mp4" "$OUT/mahbot-promo-1920x1080.mp4"
  mv -f "$OUT/.mahbot-promo-1080x1920.tmp.mp4" "$OUT/mahbot-promo-1080x1920.mp4"
  # Only the current pair: drop deliveries named after an older version.
  find "$OUT" -maxdepth 1 -type f -name 'mahbot-promo-*-*x*.mp4' -delete
  echo "delivered $OUT/mahbot-promo-1920x1080.mp4 and $OUT/mahbot-promo-1080x1920.mp4"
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
for arg in "$@"; do
  case "$arg" in
    --plates) do_plates=1 ;;
    --films)  do_films=1 ;;
    --all)    do_plates=1; do_films=1 ;;
    --check)  echo "--check compares only; run it on its own" >&2; exit 2 ;;
    *) echo "unknown option: $arg" >&2; exit 2 ;;
  esac
done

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

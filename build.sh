#!/bin/sh
# Builds the whole promo: the plate scenes, the two films, the plates themselves
# and the manifest that proves the scenes reproduce.
#
#   ./build.sh              scenes, compositions, manifest (no render: seconds)
#   ./build.sh --check      fail on a generated file that differs or is absent,
#                           or on a note, report or archive of a past round
#   ./build.sh --plates     also render the four plates (vork, ~2 h in all)
#   ./build.sh --films      also render both films (~2 min each, hyperframes)
#   ./build.sh --all        everything, in order
#
# Nothing is rendered unless asked: the two day plates take ~54 min each and the
# two night windows ~7 min each (~2 h for all four), and the JSON check below
# proves the picture without it. Deliveries have stable names, so a
# build never names an output after a version that no longer exists, and only
# the current pair stays in generated/.
#
# The media folder (assets/promo-film/assets/) is not in the repository, so a
# fresh checkout has none. plates() creates it and moves the rendered plates
# into it, after checking that all four renders are there; a build that needs
# media it cannot produce itself (the sound bed) names it and stops before the
# long work, never in the middle of a render or inside the film renderer.
#
# A round's record belongs to its ticket, not to this folder: no notes, review
# reports, ledgers or archives of past rounds are kept here. --check is what
# keeps that rule alive - it names every such file it finds in the tree, one
# line each, and fails. Build outputs (the manifest, build/, generated/, the
# media folder, the renderer's own state) are not records and are left alone.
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
if missing or differ or strays:
    summary = []
    if missing:
        summary.append(f"{len(missing)} file(s) missing")
    if differ:
        summary.append(f"{len(differ)} file(s) differ")
    if strays:
        summary.append(f"{len(strays)} record(s) of a past round")
    if strays and not (missing or differ):
        action = "delete them - a round belongs to its ticket, not to this folder"
    elif strays:
        action = ("delete the records and run ./build.sh - a round belongs to "
                  "its ticket, not to this folder")
    else:
        action = "run ./build.sh to rebuild them"
    print(", ".join(summary) + "; " + action)
    sys.exit(1)
print("manifest matches")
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
  # The media folder is not in the repository, so a fresh checkout has none:
  # create it here, at the point where the plates are placed into it.
  mkdir -p "$FILM/assets"
  # Move, not copy: the film reads the plate from assets/, and a second copy
  # under generated/ would be a stale duplicate. The sidecars stay here.
  mv -f "$OUT/plates/$day_l" "$OUT/plates/$night_l" \
        "$OUT/plates/$day_p" "$OUT/plates/$night_p" "$FILM/assets/"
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

overlap() {
  python3 tools/overlap_check.py --cut landscape
  python3 tools/overlap_check.py --cut portrait
}

films() {
  overlap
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

# --check only compares what is on disk with the manifest; it builds nothing,
# or it could never fail.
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

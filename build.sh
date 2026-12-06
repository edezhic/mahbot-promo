#!/bin/sh
# Builds the whole promo: the plate scenes, the two films, the plates themselves
# and the manifest that proves the scenes reproduce.
#
#   ./build.sh              scenes, compositions, manifest (no render: seconds)
#   ./build.sh --check      fail if a generated file differs from the manifest
#   ./build.sh --plates     also render the four plates (vork, ~2 h in all)
#   ./build.sh --films      also render both films (~2 min each, hyperframes)
#   ./build.sh --all        everything, in order
#
# Nothing is rendered unless asked: the two day plates take ~54 min each and the
# two night windows ~7 min each (~2 h for all four), and the JSON check below
# proves the picture without it. Deliveries have stable names, so a
# build never names an output after a version that no longer exists, and only
# the current pair stays in generated/.
set -eu

cd "$(dirname "$0")"

SCENES="assets/promo-bots"
FILM="assets/promo-film"
OUT="generated"
MANIFEST="scene-md5.txt"
HYPERFRAMES="$HOME/.mahbot/hyperframes/node_modules/hyperframes/bin/hyperframes.mjs"

night_window=$(python3 -c "import json;print(*json.load(open('timings.json'))['plate']['night']['render_window'])")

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
import hashlib, sys
bad = 0
for line in open(sys.argv[1]):
    if line.startswith('#') or not line.strip():
        continue
    want, path = line.split()
    got = hashlib.md5(open(path, 'rb').read()).hexdigest()
    if got != want:
        print(f"{path}: {got} != {want}")
        bad += 1
print("manifest matches" if not bad else f"{bad} file(s) differ")
sys.exit(1 if bad else 0)
EOF
}

plates() {
  mkdir -p "$OUT/plates"
  day_l=$(python3 -c "import json;print(json.load(open('timings.json'))['plate']['files']['landscape']['day'])")
  night_l=$(python3 -c "import json;print(json.load(open('timings.json'))['plate']['files']['landscape']['night'])")
  day_p=$(python3 -c "import json;print(json.load(open('timings.json'))['plate']['files']['portrait']['day'])")
  night_p=$(python3 -c "import json;print(json.load(open('timings.json'))['plate']['files']['portrait']['night'])")
  vork render "$SCENES/shot1080.json" --out "$OUT/plates/$day_l"
  vork render "$SCENES/shot1080-night.json" --out "$OUT/plates/$night_l"
  vork render "$SCENES/shot1080-vertical.json" --out "$OUT/plates/$day_p"
  vork render "$SCENES/shot1080-vertical-night.json" --out "$OUT/plates/$night_p"
  # Move, not copy: the film reads the plate from assets/, and a second copy
  # under generated/ would be a stale duplicate. The sidecars stay here.
  mv -f "$OUT/plates/$day_l" "$OUT/plates/$night_l" \
        "$OUT/plates/$day_p" "$OUT/plates/$night_p" "$FILM/assets/"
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

python3 tools/build_film.py
scenes
manifest

for arg in "$@"; do
  case "$arg" in
    --plates) plates ;;
    --films)  films ;;
    --all)    plates; films ;;
    *) echo "unknown option: $arg" >&2; exit 2 ;;
  esac
done

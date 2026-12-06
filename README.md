# MahBot promo

A 32.8 s film (1920x1080 and 1080x1920) played over a 40 s rendered plate of
four bots at work. Two outputs come out of this folder: the plate (a 3D scene
built as JSON for vork) and the film (an HTML composition rendered by
hyperframes).

## Where things are

```
timings.json               the schedule: beats, plate windows, work windows,
                           the audio, the overlay boxes the overlap check watches
src/film.tmpl.html         the film: CSS, markup and timeline, written once
src/cuts/<cut>.json        what a viewport decides: frame size, object positions,
                           the ids and shadows that differ, nothing else
assets/promo-film/         index.html and index-vertical.html - GENERATED from the
                           two files above
assets/promo-film/assets/  the four live plates and bed-v53.wav
assets/promo-bots/         build_scene.py, the plate generator, its four scenes and
                           the movement probes (hand_speed.py, move_profile.py,
                           part_motion.py)
tools/                     build_film.py, dom_path.mjs, overlap_check.py
generated/                 deliveries: mahbot-promo-1920x1080.mp4 and
                           -1080x1920.mp4; generated/plates/ holds plate sidecars
scene-md5.txt              the proof that the picture did not move
README.md                  this file: the map, the build and the rules; a round's
                           record lives in its ticket, not in a file here
```

The plate files (`bots-v80.mp4`, `bots-v80n.mp4`, `bots-v80-vertical.mp4`,
`bots-v80n-vertical.mp4`) and the sound bed (`bed-v53.wav`) carry numbers that
look like versions. They are fixed identifiers, not rounds: the names are the
ones `timings.json` points at, and they are not renamed.

## Build

```
./build.sh              scenes, compositions, scene-md5.txt (no render)
./build.sh --check      fail on a generated file that differs or is absent, or
                        on a note, report or archive of a past round
./build.sh --plates     also render the four plates (vork, ~2 h in all)
./build.sh --films      overlap check, then both films (hyperframes)
./build.sh --all        everything
```

Nothing is rendered unless asked. The two day plates take ~54 min each and the
two night windows ~7 min each (~2 h for all four). `scene-md5.txt` is the proof
that the picture did not move: the md5 of every generated scene and composition.
`./build.sh` rewrites it, so compare it against a saved copy, not against itself.
`--check` reports a generated file that is absent as `missing: <path>` and one
that has changed as `differs: <path>`, and fails on either; a missing manifest
is a plain message, not a traceback. It also names, one line each, any note,
report, review, ledger or archive of a past round left in the tree (and any
empty `notes/` or `archive/` folder), and fails on it. Build outputs are not
records and are skipped: the manifest, `build/`, `generated/`, the media folder
and the renderer's own state.

A delivery has stable names, `generated/mahbot-promo-1920x1080.mp4` and
`generated/mahbot-promo-1080x1920.mp4`, and `--films` drops any delivery named
after an older version, so only the current pair stays in `generated/`. A plate
is rendered into `generated/plates/` and moved into
`assets/promo-film/assets/` (the copy the film reads); its sidecars stay behind,
and no second copy of the plate is left. All four renders are checked before any
of them moves, and the media folder - which is not in the repository - is
created by that step, so `--plates` works from a fresh checkout. The sound bed
has no generator, so a build that reaches the film render names whatever media
is missing, plates and bed alike, before it starts the long work.

The generated scenes and compositions, and the overlap-check cache in `build/`,
are build outputs: regenerable, never kept per version.

## Rules

- A round's record belongs to its ticket, not to this folder. No notes, review
  reports, ledgers or archives of past rounds live here, and a quality check
  reports its verdict and its measurements in the ticket, writing no file.
  `./build.sh --check` names any that appear in the tree, one line each, and
  fails on it.
- Edit `src/film.tmpl.html` and `src/cuts/*.json`, never the generated
  `index.html` or `index-vertical.html`.
- Media (plates, sound, renders) is not in the repository: `assets/promo-film/assets/`
  and `generated/` are ignored, and `./build.sh --plates` puts the plates back.
- A time that the film and the plate share lives in `timings.json` and nowhere
  else. A plate file name is a parameter of the cut.
- The sound is fixed: `assets/promo-film/assets/bed-v53.wav`, played as-is from
  0 to 32.8 s. There is no generator for it; it is not re-encoded at source.
- A delivery is both versions, 984 frames, 32.800 s, 30 fps, H.264 with the bed
  as AAC 48 kHz stereo, and a manifest that matches. A single version is not a
  delivery.
- Contact where bodies touch, none under anything floating.
- Movement quality, checked with `assets/promo-bots/hand_speed.py`,
  `move_profile.py` and `part_motion.py` on an emitted scene: no frame faster
  than 6x the median of its neighbours above 0.30 m/s; every move of 20 mm or
  more lasts at least 6 frames, anticipates by at least 2 mm, peaks at or after
  0.30 of the move, and does not stop dead (the last frame at most 0.6 of the
  peak speed). `part_motion.py` is the same audit for every other node - heads,
  wrists, cords, sheets - and reports the worst single-frame turn and travel of
  each.


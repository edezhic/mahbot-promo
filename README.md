# MahBot promo

A 32.8 s film (1920x1080 and 1080x1920) played over a 40 s rendered plate of
four bots at work. Two outputs come out of this folder: the plate (a 3D scene
built as JSON for vork) and the film (an HTML composition rendered by
hyperframes).

## Where things are

```
timings.json               the schedule: cuts, beats, plate windows, work windows,
                           the audio, the overlay boxes the overlap check watches
src/film.tmpl.html         the film: CSS, markup and timeline, written once
src/cuts/<cut>.json        what a viewport decides: frame size, object positions,
                           the ids and shadows that differ, nothing else
assets/promo-film/         index.html and index-vertical.html - GENERATED from the
                           two files above; the audio bed and the plate files
assets/promo-bots/         build_scene.py, the plate generator, and its scenes
tools/                     build_film.py, dom_path.mjs, overlap_check.py
notes/                     QA and review notes, one file per round
archive/                   older notes, kept out of the way
```

## Build

```
./build.sh              scenes, compositions, scene-md5.txt (no render)
./build.sh --check      fail if a generated file differs from the manifest
./build.sh --plates     also render the four plates (vork, ~50 min each)
./build.sh --films      overlap check, then both films (hyperframes)
./build.sh --all        everything
```

Nothing is rendered unless asked. `scene-md5.txt` is the proof that the picture
did not move: the md5 of every generated scene and composition.

## Rules

- Edit `src/film.tmpl.html` and `src/cuts/*.json`, never the generated
  `index.html` or `index-vertical.html`.
- A time that the film and the plate share lives in `timings.json` and nowhere
  else. A plate file name is a parameter of the cut.
- Media (plates, audio, renders) is not in the repository: `assets/promo-film/assets/`
  and `generated/` are ignored, and `./build.sh --plates` puts the plates back.
- The sound is fixed: `assets/bed-v53.wav`, played as-is (see `notes/sound.md`).

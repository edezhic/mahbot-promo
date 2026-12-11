# MahBot promo

Two artefacts come out of this folder: a 40 s 3D plate, rendered by `vork`, and a
32.8 s film in two cuts — 1920x1080 and 1080x1920 — rendered by `hyperframes`
over that plate.

## Where things are

```
timings.json               every time the plate and the film share: beats, the
                           plate's day and night windows, the work windows, the
                           audio, the plate file names
src/film.tmpl.html         the film, written once
src/cuts/<cut>.json        what a viewport decides: frame size, positions, ids
assets/promo-bots/         build_scene.py, the plate generator, and the four
                           scenes it emits (shot1080*.json)
assets/promo-film/         index.html and index-vertical.html, both GENERATED
assets/promo-film/assets/  the plates the film plays and the sound bed
tools/                     build_film.py, media.py, delivery.py, overlap_check.py,
                           dom_path.mjs, face_look.py, and the diagnostics
generated/                 the delivered films
scene-md5.txt              the md5 of every generated scene and composition
```

## Build

```
./build.sh              scenes, compositions, scene-md5.txt (no render)
./build.sh --check      fail on a generated file that differs or is absent, on
                        media the film plays that is missing, on a stray file
./build.sh --plates     also render the four plates
./build.sh --films      also render both films
./build.sh --all        everything
```

Nothing is rendered unless asked. The generated compositions (`index.html`,
`index-vertical.html`) and scenes (`shot1080*.json`) are never edited by hand:
edit `src/film.tmpl.html`, `src/cuts/*.json` or `assets/promo-bots/build_scene.py`
and run the build.

## Rendering

`vork` renders the plate — pinned by `build.sh` to the 0.6.3 install beside the
one on PATH, because that is the renderer and the `std/final` v4 profile the
shipping plates were made with; `hyperframes` renders the film; `ffmpeg` and
`node` are used by the tools. All four are expected on the machine. To look at
the hero's face without a plate render, `python3 tools/face_look.py --out DIR`
renders a 1:1 crop of the head from the shipped scene for each of the four
plates, at 4x and at mid-blink, and puts each beside the same crop as the
delivered film shows it; `--only CUT-STATE` renders one plate, and a folder that
already holds a run is refused unless `--force`. `measurements.txt` carries every
figure the mode measures — the eye's edge, lens and centre and the brows and the
mouth, signed, in both domains, the radial profile, the blink, the film model's
error by luma bin, with a `!` on every film number that does not clear that error
by a quarter. The sheet itself carries no figures and no verdict: two lines of
title and, per plate, a title and one short line saying what the face is made
of. `summary.txt` is the same run as one line per plate, so a report quoting it
cannot disagree with the file. `python3 tools/frame_diff.py --still A.png
--plate B.mp4 --frame N --box x0,y0,x1,y1` is the measurement behind that: one
rendered still against one frame of a plate, in luma, inside and outside the box,
stated as the floor a difference has to clear rather than as a verdict.

## Media

The plates and the sound bed are not in the repository. `./build.sh --plates`
restores the plates; the sound bed is supplied by hand.

This file says how to build, how to render and where things are, and nothing
about the picture belongs in it.

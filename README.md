# MahBot promo

Two artefacts come out of this folder: a 3D plate, rendered by `vork`, and a
32.8 s film in two cuts — 1920x1080 and 1080x1920 — rendered by `hyperframes`
over that plate. The acting is baked over 40 s, but a plate is rendered only to
the frames the film plays — 984 day frames and 123 night frames, taken as a
prefix of the baked scene — so no frame that never reaches the screen costs
anything.

## Where things are

```
timings.json               every time the plate and the film share: beats, how
                           long the acting is baked (plate.acting), how many
                           frames each plate holds (plate.<state>.frames), the
                           night's baking slice, the work windows, the audio, the
                           plate file names, and the previous set the schedule
                           keeps for the language versions (plate.kept)
src/film.tmpl.html         the film, written once
src/cuts/<cut>.json        what a viewport decides: frame size, positions, ids
src/lang/<tag>.json        every word a viewer reads, one file per language
                           (ru is the default; en and es-ES exist)
assets/promo-bots/         build_scene.py, the plate generator, and the four
                           scenes it emits (shot1080*.json)
assets/promo-film/         the compositions, GENERATED: index.html and
                           index-vertical.html (Russian), index-<tag>.html
                           beside them for a language version
assets/promo-film/assets/  the plates the film plays, the previous plate set the
                           schedule keeps, and the sound bed
tools/                     build_film.py, media.py, delivery.py, overlap_check.py,
                           dom_path.mjs, face_look.py, text_fit.py, and the
                           diagnostics
generated/                 the delivered films
scene-md5.txt              the md5 of every generated scene and composition
```

## Build

```
./build.sh              scenes, compositions, scene-md5.txt (no render)
./build.sh --check      fail on a generated file that differs or is absent, on
                        a plate or the bed the film plays that is missing or not
                        whole, on a plate whose frame count is not exactly what
                        the film shows (either direction), on a number in
                        timings.json that disagrees with the film, on a
                        timings.json that cannot be read as a schedule at all,
                        on a kept plate that is missing or too short for its
                        clip, on a stray file
./build.sh --plates     also render the four plates
./build.sh --films      also render both films
./build.sh --all        everything
./build.sh --lang TAG   one language version, on request (see Languages)
```

Nothing is rendered unless asked. The generated compositions (`index.html`,
`index-vertical.html`) and scenes (`shot1080*.json`) are never edited by hand:
edit `src/film.tmpl.html`, `src/cuts/*.json`, `src/lang/*.json` or
`assets/promo-bots/build_scene.py` and run the build.

## Languages

The film ships in Russian. That is the default: a plain `./build.sh` writes
`index.html` and `index-vertical.html` from `src/lang/ru.json`, and `--check`
and `--all` concern that version alone. `--all` means everything the Russian
version needs, not every language.

A language version is produced only when a request names it:

```
./build.sh --lang en       # English
./build.sh --lang es-ES    # European Spanish
```

That writes `index-<tag>.html` and `index-vertical-<tag>.html` from
`src/lang/<tag>.json` - the same template, the same cuts, the same plates, the
same beats, only the words differ - and renders both cuts to
`generated/mahbot-promo-<tag>-1920x1080.mp4` and
`generated/mahbot-promo-<tag>-1080x1920.mp4`. A language request does nothing
else: it builds no scene, rewrites no Russian composition and touches no
Russian delivery. It is never produced speculatively, and a later default build,
check or plate round neither re-cuts nor removes it: a language delivery is a
snapshot. Asking again for the same language re-renders it from the sources as
they stand at that moment and replaces the earlier delivery.

The copy file holds the seventeen strings the film says - headline, caption,
the chat window, every card label and counter, the closing line - and may hold
per-cut CSS overrides where a translation needs a different size or wrap. The
brand wordmark and the address are not translated.

Russian is not one of those tags. It is the film's own version, delivered as the
pair every build writes, so `./build.sh --lang ru` is refused (exit 2) instead of
writing a second copy of the same film under a language name; a file already
carrying such a name is a stray that `--check` names and `prune` removes. The
tags a request may name are exactly the copy files under `src/lang/` other than
the default: today `en` and `es-ES`.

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
`python3 tools/plate_diff.py --old A.mp4 --new B.mp4` is the same measurement for
two plates over the frames they share: mean |dluma|, the largest difference and
the share of pixels more than 10 codes apart, against that floor.

## Media

The plates and the sound bed are not in the repository. `./build.sh --plates`
restores the plates; the sound bed is supplied by hand.

A plate is a prefix of its baked scene: the acting is 40 s, the day plate is the
first 984 frames of it and the night plate the first 123 frames of its 21.7-26.6 s
slice. The schedule also keeps the previous plate set in the same folder, because
the delivered language compositions name those files; the Russian film never plays
it, and `--plates` does not delete it. `--check` verifies it: a played plate must
hold exactly the frames the film shows, in either direction, and a kept plate must
be there, whole, and at least as long as the clip that names it — the kept set is
1200 and 147 frames by design, so longer is not a fault and shorter is. Nothing in
the build creates a kept plate, so a missing one is restored by hand or its name
is dropped from `plate.kept` — with the file deleted too, since a plate neither
played nor kept is a stray the check names. `python3 tools/media.py selftest`
re-proves both rules (played exactly, kept at least) against a schedule built for
the purpose, so a refactor that loosens either one fails there.

This file says how to build, how to render and where things are, and nothing
about the picture belongs in it.

# MahBot promo

Two artefacts come out of this folder: a 3D plate, rendered by `vork`, and a
32.8 s film in two cuts, rendered by `hyperframes` over that plate. The acting is
baked over 40 s, but a plate is rendered only to the frames the film plays — 984
day frames and 123 night frames, taken as a prefix of the baked scene — so no
frame that never reaches the screen costs anything.

## Resolution

720 is the default in both cuts — landscape 1280x720, portrait 720x1280 — for the
plate and for the film, and the film is laid out and drawn at it: one design frame
(1920x1080, 1080x1920, `frame.design`) multiplied by one scale, so the type is
set at 720 and the words break where they broke. **1080 is produced only when a
request names it**, with `--size 1080`; no default build writes a 1080 plate or
film, and `--check` neither needs one nor minds one. A build that names no size
may lay the film out over another resolution's plates, while its own is not here;
a film render may not, at any size — it needs the set at its own size, whole, and
stops before any work when it is not here.

```
./build.sh                       # 720: scenes, compositions, manifest. No render.
./build.sh --plates --films      # the whole 720 delivery
./build.sh --size 1080 --films   # a 1080 film, from the 1080 plates already on disk
```

`python3 tools/scale_probe.py --cut landscape --a 720 --b 1080` proves the two
layouts are one layout, length by length, and renders nothing.

## Where things are

```
timings.json               every time the plate and the film share: beats, the
                           acting, frame counts, work windows, the audio, the
                           frame sizes (frame.design, frame.sizes) and every
                           plate set on disk (plate.sets)
src/film.tmpl.html         the film, written once
src/cuts/<cut>.json        what a viewport decides: positions, ids, shadows -
                           in the design frame, which the build scales
src/lang/<tag>.json        every word a viewer reads, one file per language
                           (ru is the default; en and es-ES exist)
assets/promo-bots/         build_scene.py, the plate generator, and the four
                           scenes it emits (shot720*.json; shot1080*.json on a
                           1080 request)
assets/promo-film/         the compositions, GENERATED: index.html and
                           index-vertical.html (Russian), index-<tag>.html
                           beside them for a language version
assets/promo-film/assets/  every plate set the schedule lists, and the sound bed
tools/                     build_film.py, media.py, delivery.py, overlap_check.py,
                           dom_path.mjs, face_look.py, text_fit.py, scale_probe.py,
                           and the diagnostics
generated/                 the delivered films
scene-md5.txt              the md5 of every generated scene and composition
```

## Build

```
./build.sh              scenes, compositions, scene-md5.txt (no render)
./build.sh --check      fail on a generated file that differs or is absent, on
                        a plate the film plays that is missing, not whole or not
                        exactly the frames the film shows, on a number in
                        timings.json that disagrees with the film, on a stray file
./build.sh --plates     also render the four plates
./build.sh --films      also render both films
./build.sh --all        everything
./build.sh --size 1080  the same, at 1080 instead of the default 720; 1080 is
                        never produced unless asked
./build.sh --lang TAG   one language version, on request (see Languages)
```

Nothing is rendered unless asked. The generated compositions (`index.html`,
`index-vertical.html`) and scenes (`shot720*.json`) are never edited by hand:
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
`src/lang/<tag>.json` - the same template, cuts, plates and beats, only the words
differ - and renders both cuts to `generated/mahbot-promo-<tag>-1280x720.mp4` and
`-720x1280.mp4`. It takes the default resolution unless its request names one,
and needs the plates at that size like every film render. It builds no scene,
rewrites no Russian composition and touches no Russian delivery; a later build,
check or plate round neither re-cuts nor removes it, because a language delivery
is a snapshot. Asking again re-renders it from the sources as they then stand.

The copy file holds the seventeen strings the film says and may hold per-cut CSS
overrides where a translation needs a different size or wrap. The brand wordmark
and the address are not translated.

Russian is not one of those tags: it is the film's own version, so `--lang ru` is
refused (exit 2) instead of writing a second copy of the same film. The tags a
request may name are the copy files under `src/lang/` other than the default:
today `en` and `es-ES`.

## Rendering

`vork` renders the plate, pinned by `build.sh` to the 0.6.3 install beside the one
on PATH - the renderer and the `std/final` v4 profile the shipping plates were
made with; `hyperframes` renders the film; `ffmpeg` and `node` serve the tools.
All four are expected on the machine.

A render writes the frame its input declares: `vork` reads the scene's own
resolution, `hyperframes` the composition's `data-width`/`data-height`, both
written by the build from the schedule. So no size argument is needed anywhere,
and no path writes a film at one size from a plate at another.

To look at the hero's face without a plate render, `python3 tools/face_look.py
--out DIR` renders a 1:1 crop of the head from the shipped scene for each of the
four plates, at 4x and at mid-blink, beside the same crop as the delivered film
shows it, at the schedule's resolution (`--size 1080` makes a 1080 sheet);
`--only CUT-STATE` renders one plate, and a folder that already holds a run is
refused unless `--force`. `measurements.txt` carries every figure it measures and
`summary.txt` the same run as one line per plate; the sheet itself carries no
verdict. `python3 tools/frame_diff.py --still A.png --plate B.mp4 --frame N --box
x0,y0,x1,y1` compares one rendered still with one frame of a plate, in luma,
inside and outside the box, as the floor a difference has to clear.
`python3 tools/plate_diff.py --old A.mp4 --new B.mp4` does the same for two
plates over the frames they share: mean |dluma|, the largest difference and the
share of pixels more than 10 codes apart.

## Media

The plates and the sound bed are not in the repository. `./build.sh --plates`
restores the plates; the sound bed is supplied by hand.

A plate is a prefix of its baked scene: the acting is 40 s, the day plate is its
first 984 frames and the night plate the first 123 of its 21.7-26.6 s slice.

Three plate sets live in the folder at once and none is disposable: the 720 set a
round writes, the 1080 set the delivered 1080 films were made from, and the
1080-v100 set the delivered language compositions name. All are in `plate.sets`,
no build deletes or overwrites one, and a round writes only the set marked
`render: true` - which is why `--size 1080 --plates` is refused. `--check` holds
the played set to exactly the frames the film shows, and a set that is here to
being whole and at least as long as the clip naming it; a set that is not here is
not a fault. `python3 tools/media.py selftest` re-proves both rules.

This file says how to build, how to render and where things are, and nothing
about the picture belongs in it.

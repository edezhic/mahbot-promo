# MahBot promo

A 32.8 s film (1920x1080 and 1080x1920) played over a 40 s rendered plate of
four bots at work. Two outputs come out of this folder: the plate (a 3D scene
built as JSON for vork) and the film (an HTML composition rendered by
hyperframes).

## Where things are

```
timings.json               the schedule: beats, plate windows, work windows,
                           the audio, the finale's address box, the overlay
                           boxes the overlap diagnostic measures
src/film.tmpl.html         the film: CSS, markup and timeline, written once
src/cuts/<cut>.json        what a viewport decides: frame size, object positions,
                           the ids and shadows that differ, nothing else
assets/promo-film/         index.html and index-vertical.html - GENERATED from the
                           two files above
assets/promo-film/assets/  the four plates the film plays, bed-v53.wav, the
                           renderer's lock, and the render records the build
                           places with each plate it rendered (a set placed by
                           hand has none). Not in the repository: a fresh
                           checkout has none of it
assets/promo-bots/         build_scene.py, the plate generator, its four scenes and
                           the movement probes (hand_speed.py, move_profile.py,
                           part_motion.py, row_probe.py)
tools/                     build_film.py, dom_path.mjs, overlap_check.py,
                           media.py, delivery.py, face_probe.py,
                           faces_render.py, contact_sheet.py
generated/                 the two delivered films, named in tools/delivery.py,
                           and nothing else at its top level that the build put
                           there; generated/plates/ is where vork writes a plate
                           before the build places it
scene-md5.txt              the record of the generated sources: the md5 of every
                           generated scene and composition. A normal build
                           rewrites it
README.md                  this file: the map, the build and the rules; a round's
                           record lives in its ticket, not in a file here
```

The four plate names live in `timings.json` and nowhere else, and they change
every round: a re-render writes a new set under new names. The build places each
plate with the three render records vork wrote beside it, then removes the
previous plate set and its records, so the folder holds one set and nothing
from an earlier round. A record embeds the output path it wrote, so it moves
only through the build, which rewrites that path to the plate's new home; a
record never names a place its plate is not. The sound bed (`bed-v53.wav`) is
not a plate and is never a candidate for removal.

## Build

```
./build.sh              scenes, compositions, scene-md5.txt (no render)
./build.sh --check      fail on a generated file that differs or is absent, on
                        a plate or the sound bed the film plays that is absent
                        or incomplete, on a note, report or archive of a past
                        round, on a plate or render record in the media folder
                        that does not belong to the current set, or on a file
                        beside the delivered pair that is not one of the two
./build.sh --plates     also render the four plates (vork, ~2 h in all)
./build.sh --films      also render both films (hyperframes)
./build.sh --all        everything
```

Nothing is rendered unless asked. The two day plates take ~54 min each and the
two night windows ~7 min each (~2 h for all four). `scene-md5.txt` records the
md5 of every generated scene and composition: a normal build rewrites it, so
compare it against a saved copy, not against itself.

What the build verifies is that it assembles and renders: that the scenes and
the compositions are generated, that the plates and the sound bed the film plays
are there and whole, that the films render, and that the folder holds nothing it
should not. It does not police what the picture contains - the count, size,
place or motion of anything in a scene or an overlay. The probes that measure
those (`tools/overlap_check.py`, `assets/promo-bots/part_motion.py`,
`hand_speed.py`, `move_profile.py`, `row_probe.py`) are diagnostics run by hand:
they print their readings and always exit zero, and no build mode runs them.

`--check` prints one verdict line per fact and fails if any of them fails.

The manifest verdict comes first: a generated file that is absent is reported as
`missing: <path>` and one that has changed as `differs: <path>`, and the line
reads `manifest: <n> file(s) missing`; on a match it reads `manifest matches`. A
missing manifest is a plain message, not a traceback. This verdict is printed
whether or not there is any media, because it is a fact about the sources.

Then the media. Nothing in the repository produces the plates or the sound bed,
so `--check` requires what the film plays to be there, in the folder, whole:
each plate named in `timings.json` and the bed, each named `media missing: <path>
(<why>)` when it is absent, empty or truncated (a plate without its container or
its index, a bed without its header or data chunk). It then prints `media holds
what the film plays: 4 plates and the sound bed`, or fails with the remedy:
`./build.sh --plates` for a plate; for the bed, which no step produces, by hand.
A fresh checkout therefore cannot pass `--check` until the plates are rendered and
placed, and that is deliberate: a green check on a workspace that cannot render
the film is a lie. A render record is never required - a plate set placed by hand
has none and is a valid set.

Finally the folder's contents and the tree's records. `--check` names, one line
each, any plate or render record in `assets/promo-film/assets/` that cannot stay -
a plate or record the current film does not play, a record whose plate is gone,
or a record whose embedded output path cannot be read or names a place its plate
is not - and any note, report, review, ledger or archive of a past round left in
the tree (and any empty `notes/` or `archive/` folder), and fails on any of them.
A plate that is gone is named before the records it left behind. It deletes
nothing. Build outputs are not records and are skipped by that scan: the
manifest, `build/`, `generated/`, the media folder and the renderer's own state.
The media folder and `generated/` have scans of their own.
`python3 tools/media.py stray` is the extras half of that scan on its own; it
does not ask whether the plates are there.

A delivery has stable names, and those names are defined once, in
`tools/delivery.py` - `generated/mahbot-promo-1920x1080.mp4` and
`generated/mahbot-promo-1080x1920.mp4` - so the name the build writes, the name
`--check` expects and this line cannot drift apart. `--films` renders each cut to
a temporary file and moves it onto its name, so a failed render never replaces a
good delivery with a half-written one. Both are in place before anything is
removed; then the build clears what an earlier delivery left at the top of the
folder - a pair under an older name, a temporary file an interrupted render left
behind - keeping the pair itself, touching nothing it does not recognise, and
verifying afterwards that both deliveries are still there. So the folder holds
the pair and nothing else the build put there. `--check` names any other file at
the top of that folder, one line each, as `delivery stray: <path> (<why>)`, and
fails. It never requires the pair to exist: a fresh checkout has no `generated/`
and so has nothing to report. `generated/plates/` is not a delivery, and neither
the cleanup nor the check touches it.

A plate is rendered into `generated/plates/`; the build moves the plate and its
three render records into `assets/promo-film/assets/` (the copy the film reads),
rewriting the paths the records embed so a record always names where its plate
is, and leaves no second copy. It moves nothing unless all four plates and all
twelve records are present, and it creates the media folder - which is not in
the repository - so `--plates` works from a fresh checkout. Once all four are in
place the build removes the previous plate set and its records, listed before
they go, so the folder holds one set. The sound bed has no generator, so a build
that reaches the film render names whatever media is missing, plates and bed
alike, before it starts the long work.

The generated scenes and compositions, and the overlap diagnostic's cache in
`build/`, are build outputs: regenerable, never kept per version.

The delivered plate is scanned once for the renderer's own sentinel mark - a
saturated magenta patch of a few pixels, which is what a refused sample or a
non-finite pixel is written as - on every frame the film plays, and the frame and
its coordinates are reported in the round's ticket. It is not a step in
`./build.sh` and not a gate: decoding 984 frames is not something an instant
manifest check should start doing. `python3 tools/sentinel_scan.py <file>...` is
the scan used each round. It decodes every frame and prints the frames,
coordinates and RGB it found; its mask is magenta = R >= 100, B >= 110, G <= 80,
which the film's own violet (#9b8cff, G ~ 140) and the documents station's
authored seal, the same family, cannot reach - across the delivered set it has
fired on nothing but the one mark the generator's header describes. It is a
colour threshold and not a semantic check, so a hit is read against its frame
before it is believed, and the tool exits 0 whether it finds a mark or not:
only a file it cannot read to its end makes it exit 2 - a missing path, a file
that is not a video, or a truncated one. It judges "to the end" three ways,
because a truncated stream does not always fail loudly: ffmpeg's exit status,
anything ffmpeg writes to stderr (it runs at `-v error`), and the decoded count
against the container's own where the container states one. So a truncated file
is named with what it did decode - "decoded 157 of 984 frames", or "decoded 158
frames, ffmpeg said: …" where the container states no count - and never reported
as a clean file. The renderer's own warning about samples that encode invisibly
is not the same thing and is not trusted as a substitute.

A mark that is found is judged by how long it lasts and how far it spreads: one
non-finite sample on one frame, a couple of pixels wide, is a note wherever it
falls; a mark that persists across frames, grows or repeats is a blocker. Count
what the file carries, not what the renderer reports: a sample can be present in
a still and absent from the encoded video, so a plate's `meta.json` and the file
it describes can disagree and only a frame-by-frame scan of the delivered media
says what a viewer sees. The residual is renderer-side and moves with the sample
sequence, so re-rolling a plate for a single-frame pixel has never produced a
clean one - the record of what was tried, and of the one real scene bug this hunt
found, is the generator's header, "THE NON-FINITE SAMPLE".

## Rules

- A round's record belongs to its ticket, not to this folder. No notes, review
  reports, ledgers or archives of past rounds live here, and a quality check
  reports its verdict and its measurements in the ticket, writing no file.
  `./build.sh --check` names any that appear in the tree, one line each, and
  fails on it.
- Edit `src/film.tmpl.html` and `src/cuts/*.json`, never the generated
  `index.html` or `index-vertical.html`.
- The hero's face is the owner's choice out of the round that followed the
  rejected pupils: a round lit lens sitting in a dark rim, no pupil and nothing
  small in or on the eye. The rim's INNER edge is the circle the lens is seen
  through, and it is the edge that stays put when the rim's thickness changes -
  the tube went 5.0 -> 2.5 mm, the centre radius 37.5 -> 35.0 mm, the outer edge
  42.5 -> 37.5 mm, while the visible lens moved 65.2 -> 65.3 mm across, i.e. a
  tenth of a pixel. In both DAY plates the rim is the only thing separating the
  eye: the lens sits +7.6 luma over the forehead in the landscape day (its p10
  below the skull's) and a shade below the skull in the portrait day. In both
  NIGHT plates the lens is +40 and +23 over the forehead and reads on its own,
  and the rim frames rather than separates. So thinning it is a separation risk
  in the two plates the film shows most, and is judged in the picture, never by
  going back to a thick frame. `--face reference` renders
  the old pupil face beside it; there is no other face in the generator.
- Every hand is a palm and two fingers, one size, one arrangement: no pose
  resizes a finger or hides one, and a grip slides the pair over the prop. That
  is how the rig is built and how the acting is authored, not something the
  build enforces. A hand at the back of the portrait cut is ten pixels wide, so
  it is judged in the picture, not by a check.
- Media (plates, sound, renders) is not in the repository: `assets/promo-film/assets/`
  and `generated/` are ignored, and `./build.sh --plates` puts the plates back.
  Until they are back, `./build.sh --check` fails and names them: a workspace
  that cannot render the film is not a green one.
- A time that the film and the plate share lives in `timings.json` and nowhere
  else. A plate file name is a parameter of the cut. The one rectangle the two
  share is the finale's address, `s6.addr.<cut>`: it is the ink box the glyphs
  occupy on screen, the film lays them on it and the plate aims the hero's hand
  at its centre, so moving it moves both and the hand cannot point at where the
  address used to be.
- The sound is fixed: `assets/promo-film/assets/bed-v53.wav`, played from 0 to
  32.8 s. There is no generator for it. The bed is 44.1 kHz PCM; the film
  renderer carries it into the delivery as 48 kHz AAC, so the delivered audio is
  a re-encode of the source, not the source file itself.
- A delivery is both versions, 984 frames, 32.800 s, 30 fps, H.264 with the bed
  as AAC 48 kHz stereo. `./build.sh --check` does not decode the delivery: it
  checks that the generated sources match the manifest, that the media the film
  plays is present and whole, and that the folder holds nothing it should not.
  A single version is not a delivery.
- Contact where bodies touch, none under anything floating.
- Movement quality is a target, not a gate: no frame faster than 6x the median
  of its neighbours above 0.30 m/s; every move of 20 mm or more lasts at least
  6 frames, anticipates by at least 2 mm, peaks at or after 0.30 of the move,
  and does not stop dead (the last frame at most 0.6 of the peak speed).
  `assets/promo-bots/hand_speed.py`, `move_profile.py` and `part_motion.py` are
  instruments that measure this on an emitted scene and print their readings;
  all three always exit zero, and nothing in the build runs them. `part_motion.py`
  is the same audit for every other node - heads, wrists, cords, sheets - and
  reports the worst single-frame turn and travel of each. `row_probe.py` asks
  the row's own questions over the whole forty seconds of a plate: how fast each
  head turns and whether its body turns with it on that frame, the worst palm
  step, whether every prop that moves has a hand SURFACE within 20 mm of its
  SURFACE (palm or finger, and the parts that move by design - the cutter, the
  film strip, the marker, the terminal's screen - named and set aside rather
  than counted as unheld), how long before an unheld frame the hand was last on
  the prop, and whether any station plays the same round twice. `tools/face_probe.py`
  measures the hero's face on a rendered still: the eye's visible extent and its
  node box (two different numbers, both named), the luma of the lens's INSIDE -
  four quadrant medians and the share of the area within +-5 of the median, which
  is the flatness test, since the spread over the whole lens can be all rim -
  the step across the eye's edge, with its sign, and the dark band immediately
  outside the lens, `rim`: the median of the darkest pixel on each of 360 rays
  1-8 px beyond the lens's own visible edge, and how wide that dark run is. The
  rim is the figure that matters on the shipped face, because the lens sits
  within 8 luma of the skull in the landscape day plate (its p10 below the
  skull's) and is slightly DARKER than the skull in the portrait day plate: in
  both day plates it is the ring, not the lens, that makes the eye read. At
  night the lens is +40 and +23 over the forehead and reads on its own, and the
  ring frames rather than separates. The old note here that called the eye
  simply lighter than the skull was wrong.
  `step` is read for what it samples - the luma 4 px outside the lens's box,
  which on the shipped face is the skull in the landscape cut, because the rim
  is only 2.8 px wide there; it used to be the rim, so the two figures are not
  interchangeable. It also reports how far a dark mount's outer outline is from
  an ellipse, which is how a mount cut by the skull's facets shows itself. The measurements
  are centred on the eye node's own origin, projected through the scene's camera:
  a deep lens's box centre is 9 px off the axis, and a window centred there
  measures the wrong pixels. The face's own width is measured on one basis for
  every face: the lit silhouette at the eye row, thresholded against the skull's
  luma read on the forehead, clear of every eye design. Where the hue group
  cannot isolate the lens - its lit body runs into its own lit mount, which is
  what happens on the key-lit side of the portrait day plate - the probe falls
  back to chords along the eye's own axes and says so; both eyes of a face are
  always measured the same way, so a block of figures never mixes the two bases.
  It refuses a still and a scene that are not the same scene, before it measures
  anything, and says which check failed. The identity is a digest, not a guess:
  `tools/faces_render.py` writes `<still>.scene.json` beside every still at
  render time - the md5 of the scene file vork rendered it from - and the probe
  recomputes it and refuses on any difference. Node names cannot do this job:
  the shipped face and the reference carry the same eye node names and the same
  node count, so a name comparison cannot tell which face a still shows. A still
  with no `.scene.json`, or with no vork sidecar, is
  refused rather than measured, because its frame and its scene cannot be
  established at all. Three cheaper checks give a clearer line for the common
  mistakes - the image's size against the scene's resolution, the frame's time
  against the scene's duration and the still's sidecar, and the plate the still's
  name declares against the state the scene's duration puts it in - so a crop, a
  contact sheet or a night still handed to a day scene says exactly that. A run
  with no vork on PATH gets one line too: it cannot be asked for a box at all.
  `tools/faces_render.py` renders the hero's face: four plates per face, six
  stills, a 1:1 crop of the face from each, a `<still>.scene.json` digest of the
  scene that rendered it and `measurements.txt`, from the face names alone - the
  shipped face and, beside it, the reference (the old pupil face, `--face
  reference`) - `python3 tools/faces_render.py --out generated/faces-v93`. The
  digest is
  written at render time and is the only exact tie between a still and its
  scene; `--measure-only` re-runs the probe over stills already on disk and
  writes no digest, because one rebuilt later would be an inference, not a
  record.
  `tools/contact_sheet.py` builds the round's contact sheets from those crops,
  each panel labelled with its face and the sheet with its plate and moment -
  `python3 tools/contact_sheet.py --dir generated/faces-v93`. It carries its own
  5x7 bitmap font, because no imaging library on this machine can draw text and
  an unlabelled grid says nothing about which face is which.
- A time the plate and the film share inside the finale is `settle` in
  `timings.json`: the hero's point has arrived by it, and the film's first
  pulse on the address is cued by it. Both read it; neither writes it twice.


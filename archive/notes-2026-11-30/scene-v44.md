# Scene notes — v44 (round v43, step 1)

Assignment: `assets/promo-film/notes/critique-v42.md`. Verdicts it opens with: landscape 8.6,
vertical 8.4. Its three faults, and what I did with each.

## 1. The result now comes at the viewer (critique fault 1)

The critic corrected its own v41 note: «my v41 number — release at 29.7 — is what produced the
drift». It was right, and the measurement was right: the page parked on the plate's bottom edge
was 100 px of travel in 1.8 s on an object 0.37 % of the frame, in the one patch of air left
between the plate's left end (719) and the hero's head (840).

| | v43 | v44 |
|---|---|---|
| release, landscape | 29.70 | **30.90** |
| face squared | 31.70 (end of flight) | **31.10** |
| path | palm → corridor → plate's bottom edge | **screen path + depth closing on the lens** |
| apparent size at the end | 78 × 99 px (1.0×) | **199 × 266 px (2.6×)** |
| leaves the frame | never (parked) | **fully out at 32.25–32.30** |
| portrait release / presentation | 31.00 / 31.50 | **30.70 / 31.20** |

The path is authored in screen space plus depth (`S6_FLY` / `S6_FLY_PORTRAIT`) and converted back
into the room by `screen_world()`. A 3D chord from a palm at (782, 770) to a point near the lens
slides off-centre in a direction the author cannot choose; the screen path is what the frame sees.
The first key is the palm's own projection, resolved at build time, so the page leaves the hand
exactly where the hand is — no jump on the release frame.

Landscape, measured on the emitted scene (projection probe, verified against renders):

| t | centre | box | depth | apparent |
|---|---|---|---|---|
| 30.90 | (782, 770) | 749–816 × 730–810 | 6.89 | 1.00 |
| 31.10 | (800, 815) | 763–837 × 767–864 | 6.20 | 1.11 |
| 31.40 | (820, 870) | 780–860 × 818–923 | 5.75 | 1.20 |
| 31.75 | (850, 930) | 804–896 × 870–991 | 5.00 | 1.38 |
| 32.00 | (890, 1000) | 837–944 × 930–1071 | 4.30 | 1.60 |
| 32.15 | (920, 1090) | 856–984 × 1006–1176 | 3.60 | 1.91 |
| 32.30 | (960, 1216) | 871–1050 × 1098–1336 | 2.60 | 2.65 |

The growth is **perspective only** — the node's own scale stays 1.0. A sheet that grows in its own
space is a sticker; one that grows because it is nearer is an object. It also means the depth of
field does the work on its own: sharp through the readable window (31.1–31.8, ~6 px of blur), soft
as it passes (24 px at the exit), which is what a page crossing the lens looks like.

**The hand lifts the page to the release.** Through v43 the hero's left arm was already on its way
down at 29.95 while the page was still supposed to be thrown: measured, the palm at 30.90 sat at
(766, 936) — bench height, at the bottom edge. `A_POSE` now carries the CTA ask up to 30.90, where
the palm is at (782, 770), and lets go at the top of the move. This is also the anticipation R11
asks for: the page rises 166 px before it is released.

Portrait: release 30.70, at its final presentation by 31.20 (1.2 s before the fade at 32.45), then
a slow creep to the last frame so the beat never freezes. 111 × 135 → 187 × 250 px (1.69×). It
cannot reach the landscape's 2.6×: the free air between the plate's bottom edge (893) and the
hero's head top (1200) is 307 px, and a 2.6× page is 257 px tall — it would cover his face.

## 2. The hand no longer goes through the shoulder (critique 3D item 3)

Third round named, and this time measured properly instead of blamed on the timing. `arm_solve` was
instrumented; at 25.900 the left hand's **target** sits **0.023 m** from its own shoulder. The aim
pose of every link is on the far side of the body from the rest pose — the arm points up and away
from the camera at a star, and rests up and toward it — and the straight line between the two
passes through the shoulder. The arm folds completely, the upper arm passes vertical, the euler that
aims it is singular there, and the emitted track flips **3.0 rad in one frame**.

The fix is in the path, not the solve: `arc_path()` swings the hand around the shoulder on a
constant-radius arc, sampled evenly in time. One midpoint key was tried first and produced a
4.12 → 1.84 → 3.16 m/s hitch at 24.0 — the "stops and starts" R11 forbids, moved rather than fixed.

| | v43 | v44 |
|---|---|---|
| worst net hand speed | **5.13 m/s** @ 25.90 | **3.61 m/s** @ 23.93 |
| closest the hand comes to its shoulder | 0.023 m | **0.284 m** |
| largest euler step, `arm_net_-1` | 3.006 rad | **0.44 rad** |
| release profile, 25.57–26.20 | 0 → 5.13 → 0 in 0.5 s | 0 → 2.7 → 0, smooth, plateau |

The hand's speed now equals the authored target's speed frame for frame — the solve adds nothing.
Applies to all four link reaches and both bundle moves.

## 3. The result is no longer one of the sheets (critique 3D item 1)

The critique: «ambient sheets measure 60–78 × 75–82 and the result 80×95, all with a heading bar;
the only mark is an 8-px teal bar». `brand_sheet(seal=True)` puts a **violet stamp** on both faces,
lower right, 21 % of the width — the brand's second colour, which appears nowhere else on paper in
the film. At 78 px it is a 16-px square of violet; at 2.6× it is a 42-px block.

The teal's emission drops 0.90 → 0.50 (letterhead 0.34 → 0.20, seal 0.35). At 3 m the old edge was
a lightbox — measured on the portrait still at 31.2, the page glowed like an emissive card and the
paper had no detail. The seal now carries the identification and the edge is ink again.

## 4. The page rises from this cut's own station (critique 3D item 2)

`DOCS_TRAY` came from `docs_world()`, which is nailed to the landscape slot (x −1.75, z 0.10); in
the portrait that point projects to **x −400**, 361 px outside the left edge, so the result entered
from off-frame with no origin in the shot. It now comes from `PLACED["docs"]` — the same formula the
s2 carrier uses for the paper pile — so the portrait's page rises from the documents worker on the
right at (870, 1620) and crosses the frame to the hero's palm at (157, 1464): the return leg of the
s2 request, which went the other way at 4.88.

## 5. The grain hash (critique 3D item 4)

The single sin-hash `fract(sin(dot(p, (12.9898, 78.233))) * 43758.5453)` is a 1-row dither: its row
term is a fixed phase per row, so even and odd rows do not average to the same value. Replaced with
two decorrelated hashes summed (different y-frequency, half-pixel offset).

**Honest note:** I could not reproduce the critique's 3.6-luma even/odd offset on the delivered v43
frames. Measured on the source PNG at 17.70 (frame 531) in four sky patches: 0.01–0.04 luma; on the
encoded mp4: 0.01–0.04; full-frame even/odd: −0.19. The hash is still a 1-row hash and still worth
replacing, but the figure it was measured with does not come out of this file, and I am not going to
claim a 3.6-luma fix I cannot measure.

## 6. Measurements on the delivered clips

Frame difference on a 480×270 grey reduction (mean |Δ| of adjacent frames, 0–255 luma; the
critique's scale runs about 1.39× this one, its film median 0.489 against my 0.352).

| | v43 | v44 |
|---|---|---|
| landscape mean | 0.335 | **0.347** |
| landscape median / p99 / max | 0.338 / 0.760 / 0.809 | 0.352 / 0.841 / 1.067 (frame 398) |
| portrait mean | 0.543 | **0.560** |
| portrait median / p99 / max | 0.550 / 1.269 / 1.536 | 0.572 / 1.258 / 1.536 (frame 556) |
| **landscape 30.9–32.3** (the payoff) | 0.24 | **0.37 (+54 %)** |
| landscape 28.9–30.9 (the hold) | 0.21 | 0.21 |
| **portrait 30.9–32.3** | 0.49 | **0.60 (+22 %)** |
| portrait 28.9–30.9 (the hand lift) | 0.31 | **0.43 (+39 %)** |
| longest run under 0.32 | 2.90 s (the opening) | 2.90 s (the opening) |

The longest near-still run is no longer in the payoff in either cut — it is the opening 0–2.9 s,
which is the film's establishing beat. The max in the landscape (1.067 at 13.27) is the net bot's
wire reeling in: it is in v43 too (0.802 at 13.23) and the diff images are identical in shape.

Render: 1200 frames per cut at 1920×1080 / 1080×1920, 30 fps, `std/final`, 5 invalid pixels in the
landscape (frames 321/349/399/584/657, one magenta pixel each at the bench) and 1 in the night
landscape (657); those six frames were re-rendered with `--set seed=11`, verified free of magenta
and spliced. Nothing else was touched in post.

## 7. Weak points, honestly

- **The page is over-exposed at close range.** Measured on the portrait frame at 31.2 (the page at
  3.2 m): mean RGB (232, 241, 236), max 245 — not clipped, but the teal letterhead and the lines
  lose most of their contrast and the seal goes pale. At 6 m in the landscape it reads properly.
  Fixing it means a darker paper for the s6 page alone, which changes the page in the tray for the
  whole film — a full re-render, not a last-second one. Named, not fixed.
- **The page passes in front of the code worker's jaw for ~0.2 s** (31.2–31.4) on its way out. The
  gap between his head (ends at x 820) and the hero's head (starts at 843) is 23 px; the page is
  80 px wide. No exit path from the palm clears both, and I chose the background worker over the
  subject. At 31.5 the page's left edge is 7 px from his raised hand, which reads as "the worker is
  holding it" for a moment if you look there.
- **The portrait's growth is 1.69×, not 2.6×** — the hero's head is in the way (see above).
- The page's exit is through the bottom edge in the lower centre; for the last 0.5 s it is a soft
  bright mass at the bottom of the frame, not a legible page.
- The row still repeats its module; 166 of 179 arm moves have no anticipation; DOF is still a weak
  cue over 0.75 m of stage.

## 8. What was re-rendered and why

Two passes, because two things were wrong only after the first render was watched:
1. **Frames 0–1199 of the landscape, again.** The layout-independent `DOCS_TRAY` re-slotted the
   parked page 100 px left, where it stands in the in-tray and hides the documents worker's rack for
   the first 26 s. The landscape now keeps `docs_world()`; only the portrait uses `PLACED`.
2. **Frames 900–1199 of both cuts.** The hero's arm reached REST at 31.90 while the page was still
   in the air; on the still at 31.6 the page floated beside the code worker's raised hand with
   nothing connecting it to the hero. The arm now stays up and comes down over 1.7 s.


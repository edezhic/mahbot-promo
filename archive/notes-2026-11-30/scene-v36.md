# Scene and movement — v36 (the plate the film plays on)

My part: the 3D scene in `assets/promo-bots/build_scene.py`, and the plates
re-shot from it. The critique's eight 3D items, plus one engine finding that
changes a decision made in v32. Text, montage and timing are not mine and are
untouched.

Everything below is measured on the emitted scene, on rendered frames, or on
the delivered clips — not asserted. Where a number is my arithmetic rather than
a measurement it says so.

## 1. The link is 570 px long and its top end is the panel's corner

**What was wrong.** Measured on the delivered v35 film at 6.5: the panel's
bottom edge at y 640, the bead's top at 654, and 10 px of 1–2 px line between
them. In the portrait, 47–67 px. The beat that has to explain the product had a
speck for a connection.

**The fix.** The top end is the panel's bottom-left corner: **(397, 632)** in
the landscape, **(130, 1058)** in the portrait — both on the corner's own
radius, so the line's last 1–2 px is under the panel and it emerges from the
corner rather than ending beside it. The bottom end stays on the antenna bead.
Measured lengths: **570 px** landscape at 6.5, **420 px** portrait.

**The work is not the coordinates, it is the anchoring.** The panel is DOM: it
is fixed to the frame, while the plate's camera moves 0.43 m in x across s2
(its own keys: −0.085 at 3.0, −0.519 at 6.6). It does not move rigidly — it
sways while still aiming at the same target — so the screen consequence is much
smaller than the metres suggest, and I measured it rather than assuming: a
fixed room point that sits on the corner at 6.5 projects to **(410, 629)** at
3.0 and (397, 632) at 6.5, a 13 px slide; meanwhile the panel's own corner
moves the *other* way as it scales 1.00 → 1.02, (400, 640) → (389, 651). The
relative error is ~24 px against a 28 px corner radius — the wire would leave
the corner it is supposed to come out of. So the link node's translation,
rotation and length are re-keyed **every sample**: the top end is solved from
the corner's screen position through the camera at that instant
(`screen_world()`), the bottom end is `bead_pt(t)` (the bead swings 27 px on
its mast during the nod), and the ribbon is re-aimed and re-scaled to span
them. Measured on the emitted keys: the origin projects to (397.0, 632.0) at
3.1, 4.8, 6.3, 6.56 and 6.7 — pinned to the pixel.

**The bow.** 8 mm of sag (2.8 px at 8 m) along the line's local x, which on a
line that runs across the frame is vertical. Without it a 570 px line lying
15 px under a panel's edge reads as the panel's border.

**The cost, named.** The corridor between the panel's bottom edge (640) and the
hero's crown (684) is 44 px, and the bead sits in it at 668. The line therefore
runs nearly parallel to the panel's edge and cannot sag far: 8 mm is the most
the crown allows. It reads as a taut wire under a window, not as a cable hanging
across the room. I judged that better than a 10 px speck and better than a line
through his head.

## 2. The bundle's anchors are in sky the cards do not cover

**What was wrong.** In v35 two of the three s4 cables ended on the "deck" card's
bottom edge and were hidden from 15.4 to 20.9. The stars they aimed at project
to (1782, 629), (1629, 493) and (1660, 378), while the s4 cards are DOM and
cover **x 165–1753, y 291–553** (landscape) and **x 103–910, y 290–937**
(portrait). Two of three anchors were behind a card by construction.

**The fix.** Stars 6–8 are new and are placed by **screen position**, solved
back into the room at the field's depth (`bundle_stars` in the layout):
(1770, 615), (1858, 455), (1835, 205) landscape; (950, 825), (1020, 690),
(985, 585) portrait. Measured over the beat, at 15.8 / 17.0 / 19.0 / 21.4:
**0 of 39 samples of every cable's chord lie inside the card rectangle, in both
cuts** — three cables at four instants in each cut, none hidden. Cable lengths
250–680 px.

**Why the portrait's anchors are not left of x 900.** The critique asked for
that, and it cannot be done: the portrait's own cards cover x 103–910 for the
whole beat, so the only sky a cable from that hand can reach is the column right
of 910. What I did instead is put every anchor **above y 840**, R8's action-rail
line — (825, 690, 585) against v35's (938, 1100). The cable's first 200 px are
still inside the rail because the hand is at y 1312; that part is the bot, not
the connection. The trade is named, not hidden.

**The stars the wires end on are bigger — but only the four v36 touches.** A
2–4 px star is invisible at 1080p, so v35's cables ended on nothing, the same
read as the s3 "scratch". Stars 2, 6, 7 and 8 are 0.0135 m (3–4 px with a
core) instead of 0.0055 and they light up when the wire lands. **The five older
stars are unchanged**: the wires at 3.40, 7.60, 24.20 and 30.60 still end on a
1–2 px point, and the critic did not name them this round. It is the same fault
at a smaller size and I am naming it rather than leaving it to be found.

## 3. The s3 hair ends on a star, and one star was behind the wall

Star 2 sat behind the report card, so at 12.7 the hair was cut at the card's
corner. It is moved to **(1690, 268)** landscape / **(950, 800)** portrait:
clear of the card (x 347–1575, y 474–797 landscape; 112–900, 609–1106 portrait)
in both cuts, and the wire now ends on a lit 3–4 px star, 625 px from the hand.

**Found while checking it:** star 5 stood at z −6.8 and the back wall's front
face is at −6.6, so it was **behind the wall and invisible since v32** — the
last link of the plate (30.6) ended on nothing at all. It is moved in front
(−5.9) at its own screen position, and star 2's portrait twin was checked the
same way. All nine stars were then measured in the frame: max luma in a 24 px
box around each is 169–205 for the connected ones, against 39 for a star that
is behind geometry.

## 4. The grip

The fingers travel **21 mm** instead of 17, they drop **3 mm** as they close,
and the thumb comes down **0.42 rad** onto what they have taken. On the plate at
17.4 the hand is now a closed pinch with the thumb over it, where v35 showed
three splayed prongs with a 13 px gap change.

**Still the editor's half.** The chip is DOM and its landing y is the editor's.
The plate's fingers now reach y 978 at the arrival and the chip's top edge is at
962–967, so the hand covers the chip's top 15 px — the grip reads as contact
rather than as a hand closing on air. If the editor moves the chip down more
than ~8 px, it will hang below the fingers again.

## 5. The night is darker, and two light bugs were behind it

- **`rimLeftR` was missing from `NIGHT_SCALE`.** The mirrored teal rim kept
  **365 W** at night while its twin fell to 73 — an asymmetric signature at the
  one beat that is supposed to be a single lamp, and about 15 % of the night's
  energy.
- **`world` was not in the table either**, so the environment light fell only to
  the 0.85 default.

With both fixed and every ambient term 13 % down, the landscape night is
**38.1** mean luma against the day's **60.9** — ratio **0.63**, against v35's
0.66 (measured the same way, at 24.0: 40.1 / 60.6). The bench band (y 700–1050)
goes 58.4 → **54.0**. The one lamp that stays on is untouched: it is the beat.

**What this cannot fix.** The critique's 62.1 against v33's 56.7 is measured on
the *film*, where the night also carries the beat's white type and the editor's
grade. The plate can only move the room; the last 5 luma are the editor's.

## 6. The brow moves

The band is two pieces now (a 10 mm gap at the centre), each 78 mm wide, and
`brow_raise()` lifts both **4.8 mm** and tilts their **inner** ends up 0.11 rad
with an ease in, a 0.40 s hold and an ease out — 1–2 frames after the mouth, so
the face answers twice instead of once. The hero gets four events (2.10, 3.56,
6.74, 27.34), the others two each, none inside 21.5–26.9 (the night window must
stay frame-identical to the day).

The first still of this pass had the tilt the other way round — outer ends up,
which is the shape of anger, and it read as a scowl. It is worth naming because
the critique's complaint was exactly that the brow read as a frown.

## 7. Depth of field is ON — v32's engine finding no longer holds

v32 turned DOF off because the engine refused frames on that path with this
moving camera. That is no longer true in general: the frames v32 named
(28.1, 28.2, 34.4, 34.5) render, and so do 80 sampled frames across the clip.
It is *partly* true: **f/2.0 refuses frame 315** (10.5 s) and **f/2.2 refuses
five frames — 247, 349, 646, 657, 717** — one frame each, deterministically, at
the delivery resolution, while f/2.8 renders every one of them.

So the landscape ships at **f/2.2, focus 6.6**: the hero's hands (7.1 m) are
**0.7 px** soft, the row behind him (7.85 m) **1.6 px**, the back wall (14.5 m)
about 5 px — R17's numbers, computed from the lens (CoC = f²/(N(s−f))·|d−s|/d,
53.3 px per mm on the sensor) and checked against the rendered frame: in the
same crop the docs worker's head, sheets and eyes are visibly softer than the
hero's. The portrait ships at **f/2.8, focus 4.9**: the hero is **1.0 px** soft
and the back rank, 2.3 m behind him, **3.4 px** — softer than the landscape's
far rank, which is what 2.3 m of depth at f/2.8 costs, and the back rank there
is background by design.

**The price, named.** Five frames in 1200 are rendered from the same scene at
f/2.8 and spliced into the sequence: one frame at a time, 20 % less blur, which
no eye can find — measured on the encoded file, none of the five is among the
clip's top eight frame differences. The alternative was no depth of field at
all, for the fifth round running.

## 8. The right edge's teal band

Not the compositor. Setting `rimLeftR` to 0 W drops the band at x 1880–1920,
y 850–1080 from **RGB (172,216,205) to (26,31,38)** and moves nothing else. The
cool rim is a one-sided 2.2 m rectangle standing at x +5.2, z −4.2, where the
frame's right edge is x 4.34 — its near corner sat 0.24 m inside the picture,
and its bloom is what the eye found at the border. The mirrored pair is now at
**x ±6.6, 1.45 m up, 430 W, size 1.8**: 1.3 m clear of the edge at every frame
of the drift. Measured after: the same band reads (28,40,44).

## 9. Measured on the delivered clips

**Landscape plate** `mahbot-bots-vork36.mp4` — 1920x1080, 30 fps, 1200 frames,
40.000 s, 20.4 MB. Mean luma **60.94** (v35 59.99). Adjacent-frame difference
at 480x270: median **0.428**, p99 0.806, max 0.887 (v35 median 0.502, max 1.512
— v35's spikes were its seven chunk joins, and this file is one encode).

The five frames the f/2.2 scene refuses (247, 349, 646, 657, 717) were
re-rendered at f/2.8 and spliced into the sequence. Measured on the encoded
file, their frame differences are **0.372 / 0.445 / 0.602 / 0.457 / 0.360**
against a 0.428 median and a 0.806 p99: none of them is a step, and none of the
top eight differences in the clip is one of them.

**Portrait plate** `mahbot-bots-vork36b-vertical.mp4` — 1080x1920, 1200 frames,
21.4 MB. Mean **78.43** (v35 76.89). Diff median **0.664** (v35 0.698), max
1.293. No refused frames at f/2.8.

**Nights** — `mahbot-bots-vork36n.mp4` and `-bn-vertical.mp4`, 147 frames each
(plate 21.7 → 26.6). Means **38.14** and **49.62** against days of 60.94 and
78.43: ratios **0.626** and **0.633**, against v35's 0.655 and 0.648. The bench
band (y 700–1050) goes 58.4 → **54.0** against the day's 88.5, i.e. the room is
39 % darker at night.

The window is checked, not assumed: frame 0 of the landscape night clip differs
from a still of the night scene at **21.7** by mean |d| **0.95** (encoder noise)
and from a still at **0.0** by **7.38**.

**Depth of field, checked on the frame.** The same crop of the hero and of the
docs worker at 16.5: the hero's brow edges and antenna are crisp, the docs
worker's head, sheets and eyes are visibly softer — the 1.6 px the lens
arithmetic gives. The stills at 6.5, 28.1, 28.2, 34.4 and 34.5 that v32 named
as refusals all render.

**Motion.** `hand_speed.py` on the emitted scene: the same profile as v35 — one
local jerk, `arm_media_1` at frame 2 (0.355 m/s against a 0.006 neighbourhood
median), which is the clip's first-frame transient and is present in v35 too.
`move_profile.py`: 179 moves, 166 with the R11 "no anticipation" flag — exactly
v35's count, so nothing regressed, and nothing improved either: the station
choreography's cyclic moves still blend into each other. The new brow and grip
are cosine envelopes with a hold, so they ease in and out by construction.

**Files**

| file | spec |
|---|---|
| `generated/mahbot-bots-vork36.mp4` | 1920x1080, 30 fps, 1200 fr, 40.000 s, 20.4 MB |
| `generated/mahbot-bots-vork36b-vertical.mp4` | 1080x1920, 1200 fr, 40.000 s, 21.4 MB |
| `generated/mahbot-bots-vork36n.mp4` | 1920x1080, 147 fr, 4.900 s — plate 21.7 → 26.6 |
| `generated/mahbot-bots-vork36bn-vertical.mp4` | 1080x1920, 147 fr, 4.900 s |

Posters: `assets/promo-bots/poster-v36.png`, `poster-v36b-vertical.png`,
`poster-v36-s5-night.png`, `poster-v36-s5-night-vertical.png`.

**Still wrong, and I am not going to pretend otherwise**

- The link runs 15–30 px under the panel's bottom edge because the corridor
  between the panel (640) and the hero's crown (684) is 44 px. It is a taut
  wire, not a cable across the room.
- The portrait's cables live in the column x 950–1070 because the beat's own
  cards cover x 103–910. The critic asked for anchors left of 900; that is not
  reachable with these cards.
- The night's *whole-frame* mean barely moves (38.1 against 37.3 with the lamp
  40 % down) because the frame is dominated by emissive geometry — eyes,
  screens, paper, the core — which is the product "still on" and is the beat.
  The room moves; the mean does not.
- The four workers still repeat their module four or five times in forty
  seconds; the hands are 20 px; the bench patches are a disc trick, not a
  texture; the bots' shells are three roughness values on one albedo, which
  reads flatter than a premium product render.

## 10. What the editor has to do

**1. Point all four `src`s at the new plates.** `bots-v36.mp4`,
`bots-v36-vertical.mp4`, `bots-v36-night.mp4`, `bots-v36-night-vertical.mp4`.
The room changed again (the rim pair moved out of frame, the night's light
table, two brow pieces, DOF), so the v35 nights no longer match the day.

**2. `currentTime = filmTime`** everywhere. No offsets, no mirror. Unchanged.

**3. The link's TOP end has MOVED, and it is anchored to the panel.** It now
emerges from the panel's **bottom-left corner**: screen **(397, 632)** in the
landscape at 6.5 and **(130, 1058)** in the portrait. The plate re-solves that
point against its own camera every frame, so the wire follows the panel — but
only if the panel's bottom-left corner stays within about ±20 px of those
coordinates. If the panel moves, tell me and I re-solve; do not move the panel
and leave the wire.

**4. The link's BOTTOM end is still the antenna bead** — (965, 668) landscape,
(544, 1149) portrait at 6.5. Nothing in the HTML lands there, and the digest's
flight is the panel's own object, not the plate's thread.

**5. The night window is unchanged:** plate time **21.7 → 26.6**,
`night.currentTime = filmTime − 21.7`. The night is 0.62 of the day now instead
of 0.66, so the grade step the editor removed in v35 has room to come back —
the plate will not fight it.

**6. The s4 cables are new geometry and live in the right column.** Landscape
x 1750–1890, y 205–620; portrait x 950–1070, y 585–1310. Nothing in the HTML is
there. In the portrait the cables' lower ends are inside the TikTok rail — that
is the bot's raised hand, and it cannot be moved out of it without moving the
bot.

**7. The palms at the three arrivals are unchanged.** The take still lifts the
wrist 24 px and returns it, zero at every arrival, so the chip keys stay valid.
The fingers now close 4 mm lower and 4 mm tighter: if a chip looks like it is
being taken by the top edge rather than floating under the hand, that is the
fix working.

**8. Do not re-time the CTA.** The smile at 27.30 and the brow at 27.34 are
0.1–0.2 s after the palm opens at 27.2.

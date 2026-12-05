# Scene and movement — v37 (the plate the film plays on)

My part: the 3D scene in `assets/promo-bots/build_scene.py` and the plates
re-shot from it. The critique's three faults from `critique-v36.md`, plus three
of its smaller 3D items. Text, montage and timing are not mine and are
untouched; nothing in `assets/promo-film/` was edited except this note.

Everything below is measured on the emitted scene, on rendered frames or on the
delivered clips. Where a number is arithmetic rather than measurement it says so.

## 1. The link: 70 % of the beat instead of 23 %, and it eases

**What was wrong.** The critique measured the v36 plate along the line's own
slope: all 276 samples lit only at **3.40–3.83** and **6.53–6.97**, and both
ends a single frame — 276 → 12 at 3.87, 276 → 1 at 7.00, on luma 104–131, the
brightest linear thing in the frame. The geometry was right; the line was a
switch. Two nodes with two materials, each drawn in 0.36 s, held 0.18 s and
dissolved in 0.24 s, and the scale snapped to 0.001 one sample after the hold.

**The fix — one node, one material, an envelope.** The geometry is v36's,
untouched: the panel's bottom-left corner, the bead, the 8 mm bow, the 8.5 mm
width tapering to 4.6. What changed is time:

| | v36 | v37 |
|---|---|---|
| alive | 3.04 → 3.82 and 6.26 → 6.94 | **3.07 → 8.00** (4.93 s of the 7 s beat, 70 %) |
| fully lit | 0.43 s + 0.44 s | **81 frames, 2.70 s** — two holds of 1.35 s |
| between the firings | nothing, 2.7 s | a **38 % thread**, never off |
| off | one sample | 6 frames down to the thread, 8–9 frames to nothing |
| biggest step in one frame | 100 % of the level | **0.377 of 2.10 = 18 %** |

The two firings are 3.40–4.75 and 6.36–7.55; the thread between them is 0.8
luminance against the flare's 2.1. The line is drawn out of the corner at 3.04
(eased over 0.36 s) and **pulled back into the corner from 7.72, gone by 8.00 —
0.02 s before the film's panel starts to leave at 8.02**, so the thread is never
seen hanging from a window that has moved away.

**The anchor still holds.** The origin projects to **(397.0, 632.0)** landscape
and **(130.0, 1058.0)** portrait at 3.1 / 4.0 / 5.0 / 6.0 / 6.5 / 7.0 / 7.5 /
7.9 — pinned to the pixel for the whole life of the line, not just at the two
firings.

**A spark leads each firing.** A 10 mm emissive bead travels the same arc from
the corner to the antenna bead in 0.38 s (3.04–3.42, 6.24–6.62), easing in and
out, and the bead **flares when the spark lands** (3.42, 6.62) instead of when
the line starts drawing. That is the vocabulary the integrations station already
uses — a spark leading a wire — and it gives the two events a direction again,
which the two-node version had lost.

**A correction made during the pass.** The spark was 16 mm at 2.4 on the first
still and measured **25 px across** on the frame — the v35 fault ("a dot bigger
than any star in the frame") at a new address. It is 10 mm at 1.9: a 3–4 px core
and about 8 px with bloom.

## 2. The cables: a 38° fan, and two of them in the portrait

**What was wrong.** v36's three anchors sat in **x 1770–1858** — a 167 px column
— and measured 2.3° / 13.6° / 6.5° off vertical. Three wires from one hand,
almost parallel: a tassel.

**The fix.** The column cannot widen sideways, so the anchors are separated
**vertically**, which is what the critique asked for:

| | v36 | v37 |
|---|---|---|
| landscape anchors (screen y) | 615 / 455 / 205 | **706 / 408 / 152** |
| lengths | 247 / 422 / 664 px | **194 / 471 / 721 px** |
| angle off vertical | 2.3 / 13.6 / 6.5° | **37 / 11 / 4°** |

Measured at 15.8 / 17.3 / 19.0 / 21.4: **0 of 39 chord samples of every cable
inside the s4 card rectangle** in both cuts, and the nearest approach to the
cards is 36 px against a bow of at most 10.6 px. The short cable is a 194 px hop
to a star at the hand's own height; the long one climbs 721 px. Three lengths at
three heights read as three links.

**The portrait has TWO cables, not three.** The critique offered this and it is
the only honest option there: the hand is at x 1051, **29 px from the frame's
edge**, and the s4 cards cover x 103–910, so every cable must run up-left into
the same 170 px column. Three of them can only differ by 8° — v36's measurement.
Two do not: **399 px and 976 px (2.4:1)**, ending at y 900 and y 330, and they
bow in opposite directions. The third star is still **connected** — it lights
with the others at the raise — it simply has no cable drawn to it.

**The cost, named.** The long landscape cable now tops out at **y 152** instead
of 205 — 50 px further into the band the film uses for titles. s4 has no type up
there (checked in `index.html`: the beat is three cards and three chips), but if
a title is ever added to the upper right of s4, this cable is in it.

**What is still not a fan.** The 37° cable is the short one; the other two are
11° and 4° apart, so they still leave the hand within 7° of each other and are
26 px apart at mid-height. What separates them is where they *end* — y 408 and
y 152, 256 px apart, at lengths 471 and 721 px. On the delivered frame that
reads as two connections at two distances, not as one cable: the eye follows
each to its own star. But it is a vertical spread, not a fan, and the critic
should know which of the two they are getting.

## 3. Every star a wire can end on is 6 px

The critique's last smaller item: "the wires at 3.40 / 7.60 / 24.20 / 30.60
still end on 1–2 px points". They did, because v36 enlarged only the six stars
it touched. A star's radius is now **0.00108 × its distance from the camera**, so
all nine subtend 5.5–6 px whatever their depth: 0.0097 m at 9.0 m, 0.0157 m at
14.5 m. A star is a fixed apparent size, not a fixed radius in a room — and now
no wire ends on nothing.

## 4. The brow's gap is 25 mm

v36 split the brow into two halves but left a 10 mm gap, which is **3 px at
1080p**: the critique measured the two pieces merging into one heavy bar again.
The gap is 25 mm now (each half 73 mm wide at x ±49 mm), i.e. **12–13 px** at the
head's 485 px/m, and the 4.8 mm lift reads on both halves separately.

## 5. Measured on the delivered clips

**Landscape** `mahbot-bots-vork37.mp4` — 1920x1080, 30 fps, 1200 frames, 40.000 s,
20.4 MB. Mean luma **60.97** (v36 60.94). Adjacent-frame difference at 480x270:
median **0.432** (v36 0.428), p99 0.797, max **0.900** (v36 0.887) — the
distribution did not widen; the four f/2.8 splice frames (247, 349, 646, 657)
measure **0.401 / 0.420 / 0.531 / 0.401**, none of them a step.

**Portrait** `mahbot-bots-vork37b-vertical.mp4` — 1080x1920, 1200 frames, 21.3 MB.
Mean **78.44** (v36 78.43). Diff median **0.666**, p99 1.148, max **1.277**
(v36 0.664 / 1.293). No refused frames.

**Nights** — 147 frames each, plate 21.7 → 26.6. Means **38.15** and **49.62**
against days of 60.97 and 78.44: ratios **0.626 / 0.633**, i.e. unchanged from
v36 as intended (no night work this round). Bench band 54.2 against the day's
85.3. The window is checked, not assumed: frame 0 of the night clip differs from
the night still at plate **21.7** by mean |d| **0.17** (encoder noise), while the
same instant of the day plate is **23.4** away from it — same performance, same
geometry, one lamp.

**The link, measured on the rendered plate** — not on the emitted keys. Sampling
each frame along the line's own chord, 58 columns, max within ±8 px of the
chord, between 3.00 and 8.17:

| | v36 (critique) | v37 (measured) |
|---|---|---|
| on screen | 3.40–3.83, 6.53–6.97 = 1.6 s | **3.13 → 7.93 = 4.8 s of the 7 s beat (69 %)** |
| full span | 0.87 s total | **3.37 → 7.73, one unbroken run** |
| lit luma | 104–131 | **213–214 during the firings, 190–191 between them** |
| biggest step in one frame | 276 → 12 samples, i.e. 100 % in 1/30 s | **12 of 255 levels** |

**The one thing this measurement shows and I do not like:** the 38 % thread
renders at luma **190** against the flare's **213** — 89 % of it. The emissive
saturates, so the thread is a *continuous line*, not a dim one, and the two
firings read from the **spark and the bead flare**, not from a brightness step.
The room is never unconnected, which is what the critique asked for; the two
events are carried by the moving spark and the 19 px bead lighting up at 3.42
and 6.62. A thread at 0.22 instead of 0.38 would separate them more, and it is
one line of code if the critic wants it — but it would mean re-shooting both
plates (2.5 h) and I did not spend it on a guess.

**Files**

| file | spec |
|---|---|
| `generated/mahbot-bots-vork37.mp4` | 1920x1080, 30 fps, 1200 fr, 40.000 s, 20.4 MB |
| `generated/mahbot-bots-vork37b-vertical.mp4` | 1080x1920, 1200 fr, 40.000 s, 21.3 MB |
| `generated/mahbot-bots-vork37n.mp4` | 1920x1080, 147 fr, 4.900 s — plate 21.7 → 26.6 |
| `generated/mahbot-bots-vork37bn-vertical.mp4` | 1080x1920, 147 fr, 4.900 s |

Posters (all `final`, cut from the delivered sequences):
`assets/promo-bots/poster-v37.png` (3.42, the first flare),
`poster-v37b-vertical.png` (3.42), `poster-v37-s5-night.png` (24.0),
`poster-v37-s5-night-vertical.png` (24.0).

The scene JSONs are regenerated and reproduce the clips: `shot1080.json`,
`shot1080-vertical.json`, `shot1080-night.json`, `shot1080-vertical-night.json`
(40 s, 30 fps). `python3 build_scene.py --selftest` passes (IK error 0.000 mm).

## 6. What the editor has to do

**1. Point all four `src`s at the v37 plates:** `mahbot-bots-vork37.mp4`,
`mahbot-bots-vork37b-vertical.mp4`, `mahbot-bots-vork37n.mp4`,
`mahbot-bots-vork37bn-vertical.mp4`.

**2. The link now lives 3.04 → 8.00 and the panel must be up for all of it.**
It draws out of the panel's corner at 3.04, so the panel has to be on screen by
then, and it is pulled back into the corner by 8.00, before the panel's own exit
at 8.02. If the panel's exit moves earlier than 7.72, or its entrance later than
3.04, the thread will hang from empty air — tell me and I re-solve the times.
The anchor coordinates are unchanged: **(397, 632)** landscape, **(130, 1058)**
portrait, and the panel's corner must stay within about ±20 px of them.

**3. Two new sound cues, if you want them (R20 is about hands, so this is a
choice):** the spark lands on the antenna bead at **3.42** and **6.62**, and the
bead flares on those two frames. A soft tick there would make the link audible.

**4. The s4 cables moved and there are two in the portrait.** Landscape: the
cables now occupy **x 1829–1890, y 152–709** (they reach 50 px higher than
v36's). Portrait: **x 930–1055, y 330–1300**. Nothing in the HTML is in either
region.

**5. Everything else is unchanged from v36:** `currentTime = filmTime`, no
mirror, the night window **21.7 → 26.6** with `night.currentTime = filmTime −
21.7`, the three palms at the arrivals, the chip landing heights.

## 7. Still wrong, and I am not going to pretend otherwise

- **The grip still reads as contact, not as "he took it".** The chip is 77 × 23
  px and DOM; the hand is 20 px and has one jaw that closes. A real pinch needs
  two independent fingers and a wrist roll, which is a rig, not a key. The
  fingers close 21 mm, drop 3 mm and the thumb comes down 0.42 rad — that is
  what a hand this size can say.
- **The depth-of-field cue is weak and stays weak.** It is on and measured (hero
  0.7 px, row 1.6 px, wall ~5 px at f/2.2), but the stage behind the hero is
  **0.75 m deep**, so there is nothing in the picture at a depth that would blur
  much. Making the room deeper means restaging the bench and re-tuning the rim
  lights on the far wall — that is a new scene, not a fix, and I did not do it
  this round.
- **f/2.2 still refuses four frames** (247, 349, 646, 657) at the delivery
  resolution; they are re-rendered from the same scene at f/2.8 and spliced in.
- The four workers still repeat their module four or five times in forty
  seconds; the hands are 20 px; the bench patches are a disc trick, not a
  texture; 166 of 179 arm moves still measure no anticipation on
  `move_profile.py` (unchanged — the station choreography is cyclic).

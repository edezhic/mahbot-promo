# Scene and movement — v38 (the plate the film plays on)

My part: the 3D scene in `assets/promo-bots/build_scene.py` and the plates
re-shot from it. This round the owner's third note — *"the fifth bot still
interacts very crookedly with the scenes' content, and he is the assistant the
user talks to"* — plus two 3D items from `critique-v37.md` (the portrait's two
cables; the link's thread at 89 % of the flare). Text, montage and timing are
not mine and are untouched; nothing in `assets/promo-film/` was edited except
this note.

Everything below is measured on the emitted scene, on rendered frames or on the
delivered clips. Where a number is arithmetic rather than measurement it says so.

## 1. The fifth bot: a hand that can hold what the film hands him

**What was wrong, measured.** Two things, and neither is animation taste.

1. **The wrist was identity for the whole film**, so the hand always followed
   the arm. At 17.28 the forearm is horizontal — elbow (831.7, 979.6), wrist
   (846.9, 977.5) — which puts the palm's normal at **(0, 0.94, 0.34)**: up and
   forward. The task card the film hands him is a vertical rectangle. A vertical
   card cannot be held by an upward palm; it can only be pinned across it, and
   that is what the frame showed: the card covered the hand and the fingers
   poked out under its bottom edge, so it read as a label stuck to the wrist.
2. **The hand was smaller than the card.** The palm measured **33 px wide and
   the whole hand 33 px tall** on the frame (palm's top 957, fingertips 990 at
   17.28) and the chip is **77 × 25 px** (140 × 45 CSS at 0.55). Whatever the
   fingers do, a hand two-thirds the width of what it holds cannot be seen to
   hold it — the card's silhouette eats the hand's.

**The fix — three changes to one hand, no change to the rig or the timing.**

| | v37 | v38 |
|---|---|---|
| hero's hand | 33 × 33 px | **58 × 60 px** (`HAND_K = 1.60`, the wrist node's scale) |
| palm's shape | 54 × 42 × 40 mm — a cube | **60 × 42 × 30 mm**, radius 37 % of the depth |
| wrist | identity all film | **keyed**: the palm turns to the camera at every take |
| fingers on a take | two jaws slide together | jaws **and a 0.85 rad curl** toward the camera |
| peak wrist speed | — | **355 °/s** at 27.20 (a 150° turn over 0.9 s) |

- **The scale is on the wrist node, not on the rig.** Every coordinate the film's
  DOM is aimed at — the wrist, the antenna bead, the sheet — is exactly where it
  was; only the hand grew around it. The station workers are untouched (`1.0`).
- **The roll is solved, not authored.** The palm's face is local +Z; the target
  is a world orientation (palm at the camera, fingers down) and the wrist's
  rotation is `arm⁻¹ · target`, slerped by an authored weight. That means the
  hand is vertical in every pose without the pose tables being rewritten.
- **It is keyed, with the brief's motion grammar.** The weight dips **−0.10 for
  2 frames** before each turn, arrives over **14 frames** (0.47 s) and holds;
  the s6 turn runs 0.9 s because at that pose the turn is 150°. The
  fingers-down / fingers-up flip for the last beat happens **while the weight is
  zero** (26.30–26.50), so no frame shows the hand spin. Nothing rolls during
  the night (21.8–25.8), so the night's only change is the hero's hand being
  bigger with everything else identical — its ratio to the day plate is
  unchanged to three decimals (§6).
- **Fingers up for the ask.** s4 wants a card held up to be read (fingers down,
  the card's bottom edge in the fingers' curl); s6 wants an open palm, and an
  open palm has its fingers **up** — with them down the palm was a paddle with
  two stubs under it.

Measured on the emitted keys: the fingertips peak at **1.76 m/s** (the s4
dispatch sweep) with **0 local jerks** over 1201 frames in both cuts, and the
fingers stay **89 mm above the bench** at their lowest (BENCH_TOP −0.60, lowest
tip −0.511) and 0.48 m from the body's axis, so nothing clips.

**What it looks like now.** At 17.28–18.16 the hand stands vertical behind the
card, the card sits in its middle, the thumb is at the card's right edge and the
two fingers curl under its bottom edge toward the viewer. At 11.0 the sheet
still stands in a hand that follows the arm (the forearm points up there, so the
hand is in line with it — rolling that one would fold the wrist back 110°).
At 27.2–30.6 both palms turn to the camera with the fingers up, which is the
open hand the CTA needed and never had.

**The one thing this does NOT fix.** The card is DOM and is composited *over*
the plate, so no finger can ever be drawn in front of it. The grip is therefore
built around what is visible *beside* and *below* the card — the thumb at its
right edge, the curled fingers under its bottom edge — and not around its face.

## 2. The portrait has one cable

v37's pair left the same hand 30 px apart and shared 80 % of its path: the
critique read it as "one cable with a 210 px spur". It is now **one cable**,
from the net bot's raised hand to one star at **(930, 330)** — 790 px up the
empty right column, clear of the s4 cards (x 103–910) for its whole length. The
landscape keeps its three (y 706 / 408 / 152, 194 / 471 / 721 px, 37 / 11 / 4°),
which the critique called fixed and good.

The star the cable ends on stays lit after the contact; in the portrait the other
bundle star is no longer in the bundle, so it keeps its idle glow — one
connection, one cable, nothing to mistake for a fork.

## 3. The link's thread is 0.22, not 0.38

The critique measured the v37 thread at **luma 190 against the flare's 213** —
89 %, because the emissive saturates — so the two firings did not land and the
line read as one continuous wire for 4.9 s. At 0.22, measured on the delivered
frames along the same chord (±8 px window, 59 samples):

| frame | moment | luma along the chord |
|---|---|---|
| 102 | 3.40, first firing | **214** |
| 165 | 5.50, between the firings | **179** |
| 210 | 7.00, second firing | **212** |
| 240 | 8.00, retracted | 56 |

So the step is now **35 levels instead of 23**. That is not a dramatic pulse and
I will not claim it is: I also tried 0.10 and measured **166** — the tone curve
is compressed at the top, so no thread level buys more than about 48 levels
without the line disappearing. The two firings are carried by the **spark and
the bead's flare** (which is where v37 put them); the thread's job is only that
the room is never unconnected. Nothing else about the link changed: geometry,
envelope, spark, timings.

## 4. What the editor has to do

**1. Point all four `src`s at the v38 plates:** `mahbot-bots-vork38.mp4`,
`mahbot-bots-vork38b-vertical.mp4`, `mahbot-bots-vork38n.mp4`,
`mahbot-bots-vork38bn-vertical.mp4`.

**2. The chip targets move up — this is the one DOM number the round changes.**
The chips were aimed at the **wrist**; the palm's centre is now above it, and a
card on the wrist covers the fingers instead of sitting in the hand. Measured on
the emitted scene at each arrival:

| chip | arrives | hand | aim at (was) | aim at (v38) |
|---|---|---|---|---|
| 0 | 17.28 | left | (847, 978) | **(847, 965)** |
| 1 | 18.16 | left | (847, 978) | **(845, 967)** |
| 2 | 17.72 | right | (1096, 975) | **(1096, 963)** |

Portrait: (427, 1659) → **(427, 1637)**; (427, 1659) at 18.16 → **(424, 1641)**;
(650, 1660) at 17.72 → **(649, 1640)**. In one line: **−12 px in the landscape,
−20 px in the portrait**, x unchanged. If you would rather not touch it, the
plate still reads at the old numbers — the card just sits a third of the hand
lower than it should.

**3. Everything else is unchanged.** The link still lives **3.04 → 8.00** and the
panel must be on screen for all of it (anchor (397, 632) landscape, (130, 1058)
portrait, ±20 px). `currentTime = filmTime`, no mirror, the night window
**21.7 → 26.6** with `night.currentTime = filmTime − 21.7`, the palms' arrival
times, the sheet's path, the chip heights, the mean luma.

**4. The portrait's cable region is smaller:** measured on the delivered frames
at 17.30, the single cable occupies **x 927–1054, y 326–1250** (v37's pair
reached y 1300). Nothing in the HTML is in it.

## 5. Still wrong, and I am not going to pretend otherwise

- **The palm, face-on at 58 px, is a flat rounded box and reads as a slab.** The
  card covers most of it in s4, so this shows worst in s6, where both palms are
  open to the camera for three seconds. A hand with a modelled palm (thenar,
  knuckle ridge) is a new mesh, not a parameter.
- **The grip still cannot put a finger in front of the card**, because the card
  is DOM and always composites over the plate. What sells it is the thumb at the
  card's right edge and the curled fingers under its bottom edge.
- **In the portrait the card is twice the palm's width** (104 × 33 px against a
  58 px palm; the landscape's is 77 × 25 against 58). The hand can only frame it
  from below there. If you want the hand to read in the vertical cut, the chip
  at 0.42–0.45 instead of 0.55 would make it 80 × 26 — the landscape's ratio.
- **The depth-of-field cue is still weak**: the stage behind the hero is 0.75 m
  deep, so there is nothing at a depth that would blur much.
- **f/2.2 still refuses frames** — 247, 349, 646, 657 in the landscape, 657 in
  the night — re-rendered from the same scene at f/2.8 and spliced; the portrait
  refused none.
- The four workers still repeat their module four or five times in forty
  seconds, and 166 of 179 arm moves still measure no anticipation — the station
  choreography is cyclic and untouched this round.

## 6. Files and measurements

| file | spec |
|---|---|
| `generated/mahbot-bots-vork38.mp4` | 1920x1080, 30 fps, 1200 fr, 40.000 s, 20.6 MB |
| `generated/mahbot-bots-vork38b-vertical.mp4` | 1080x1920, 1200 fr, 40.000 s, 21.6 MB |
| `generated/mahbot-bots-vork38n.mp4` | 1920x1080, 147 fr, 4.900 s — plate 21.7 → 26.6 |
| `generated/mahbot-bots-vork38bn-vertical.mp4` | 1080x1920, 147 fr, 4.900 s |

Posters (all `final`, cut from the delivered sequences):
`assets/promo-bots/poster-v38.png` (frame 102 = 3.42, the first flare),
`poster-v38b-vertical.png` (3.42), `poster-v38-s5-night.png` (24.0),
`poster-v38-s5-night-vertical.png` (24.0).

The scene JSONs are regenerated and byte-identical to what was rendered:
`shot1080.json`, `shot1080-vertical.json`, `shot1080-night.json`,
`shot1080-vertical-night.json` (40 s, 30 fps; 139 / 140 / 135 / 134 nodes).
`python3 build_scene.py --selftest` passes (IK error 0.000 mm, euler round-trip
0.00e+00).

| | landscape | portrait |
|---|---|---|
| mean luma | **61.00** (v37 60.97) | **78.55** (v37 78.44) |
| frame-diff median / p99 / max | 0.443 / 0.819 / 0.906 | 0.689 / 1.337 / 1.452 |
| night mean, ratio to day | **38.19, 0.626** | **49.78, 0.634** |

The portrait's p99 rose from 1.148 because the hands are bigger and the s4
dispatch sweeps them: frames 18.4–19.5 run a plateau of 1.1–1.45, not a spike —
it is a fast continuous move, and the hero's fingertips measure 0 local jerks
over 1201 frames in both cuts. The night's ratio is unchanged to three decimals,
which is the test that the night look was not touched.

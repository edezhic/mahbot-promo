# Scene and movement — v39 (the plate the film plays on)

My part: the 3D scene in `assets/promo-bots/build_scene.py` and the four plates
re-shot from it. This round the critique's 3D list (`critique-v38.md`) is the work
order: the hand-to-card ratio (the owner's note for the third time), the cable at
30.7 nobody could explain, the portrait's cable running 15 px off the card stack,
and the report's missing contact shadow. Text, montage, copy and the mix are the
editor's and are untouched; nothing in `assets/promo-film/` was edited except this
note.

Every number below is measured — on the emitted scene (projected through the
scene's own camera, `project_px`, which carries vork's 36 mm-on-the-long-side
sensor), or on a rendered frame.

## 1. The palm is 1.19 × the card, and it reads as a hand

**What the critique measured, and what was true.** "The chip covers the palm edge
to edge" — right, and the arithmetic is one line: palm 58 px, chip 77 px (140 CSS
× 0.55). Its portrait claim was wrong, though: "the chip is 104 px against the
same 58 px palm — 1.8×" is not what the plate does. The portrait camera is 1.5×
closer, so the portrait's palm was already **101 px** against a 104 px chip — a
ratio of 0.97, not 0.56. That matters for the fix, because the two cuts need
different chip scales for the same hand.

**The fix.**

| | v38 | v39 |
|---|---|---|
| `HAND_K` | 1.60 | **2.20** |
| palm, landscape | 58.1 px | **80.1 px** |
| palm, portrait | 100.8 px | **138.6 px** |
| chip | 77 px (0.55) | **67 px (0.48)** landscape; **104 px (0.55)** portrait |
| palm ÷ chip | 0.75 / 0.97 | **1.19 / 1.33** |
| palm's shape | one box, 60 × 42 × 30 mm | **two blocks** — 62 mm at the knuckles, 48 mm at the heel — **plus a thenar** |
| the dark pad | a 40 × 16 mm rectangle | **a flattened ellipsoid**, 40 × 29 mm, soft rim |

- `HAND_K` is a **body proportion**, so it is the same in both cuts. The chip is
  CSS-scaled per cut (140 px landscape, 190 px portrait), which is why only the
  landscape's chip had to shrink. At 0.48 in the portrait the palm would be 1.53×
  the card and 24 px of palm would show on each side — and the card, which is
  about to gain a 20-character report line, would lose 13 % of its width. 0.55
  keeps it at 1.33 and 17 px a side, which is inside the critique's rule.
- **The palm is no longer a box.** At 80 px the critique's own "flat 58-px slabs
  with three prongs" gets worse, not better, if the slab just grows. Three parts
  now: the knuckle block is wider than the heel, so the outline steps in above the
  fingers; a thenar bump on the thumb side makes it asymmetric (a hand's outline
  is never a rectangle); and the grip pad became an ellipsoid, because a
  rectangular pad at 80 px is a printed label on a slab.
- **Everything the DOM aims at is untouched.** The scale sits on the wrist node,
  so the wrist, the antenna bead and the sheet are where they were.

**Where the card goes now.** The card's centre is aimed at the palm's centre, and
its bottom edge 1 px above the finger knuckles — so the fingers sit *under* the
card's bottom edge and the knuckles + palm show above it. Measured on the emitted
scene at each arrival:

| chip | arrives | hand | v38 | **v39** |
|---|---|---|---|---|
| 0 | 17.28 | left | (847, 965) | **(847, 973)** |
| 2 | 17.72 | right | (1096, 963) | **(1096, 972)** |
| 1 | 18.16 | left | (845, 967) | **(845, 975)** |

Portrait: (427, 1637) → **(425, 1650)**; (649, 1640) at 17.72 → **(650, 1657)**;
(424, 1641) at 18.16 → **(424, 1658)**. In one line: **+8 px in the landscape,
+13…17 px in the portrait** (down), x within 2 px.

**What it looks like now.** At 17.28 the card sits inside the hand with 6.5 px of
palm visible on each side, the palm's knuckle block above it and the fingers
curling below its bottom edge. The thumb is at the card's right edge (x 889
against the card's edge at 880). That is the read the owner asked for three
times, and it is now measurable rather than asserted.

**What it still cannot do.** The card is DOM and composites over the plate, so no
finger can ever be drawn in front of it. The grip is built from what shows beside
and below the card, never on its face.

## 2. The cable at 30.7 in s6 is the last connection, and now it stays

The critique: "a cable lights up at ~30.7 … nothing in either note explains a
connection in s6. Either it is a callback — then it should be lit from 25.8 and
stay — or it is a visibility glitch."

It is neither. It is the **fifth of the five single connections** the integrations
bot makes (3.40, 7.60, 12.20, 24.20, 30.60) and it lands on the **sixth and last
star**: the moment the field is fully lit. It shipped for two rounds with no
sentence anywhere saying so — that was the fault, and it was mine.

What changed in the picture: the cable is **not reeled in any more**. The hand
keeps the aim pose and the cable stands from 30.90 to the last frame of the film
(`LINK_HOLD = {4: 2.35}`). So it is an act — wind-up, draw, spark, the star
lighting — *and* the state it leaves behind, which is the half of the critique's
"callback" that the picture needed. It is not lit from 25.8, because a permanent
bright wire in the payoff beat is exactly what v22 removed from this scene (a line
through the wordmark's counters, measured for the whole beat).

Measured on rendered frames: at 30.75 the spark is at the cable's tip and the
cable is 5-7 px wide with a 240 peak on a 46 sky; at 32.20 and 32.75 the cable
stands from the hand to the star at (1354, 534). It is the only new event in the
film after the CTA lands at 29.0, which is also what R3 asks for.

## 3. The portrait's cable is out of the stack's shadow

Star (930, 330) → **(990, 300)**, and the bow flipped to −0.060 (local +X is
screen *left* once local +Y runs up the chord, so a positive bow was pulling the
cable toward the cards). Measured on the rendered frame at 17.30: the cable
occupies **x 986–1056, y 300–1100**, i.e. **76–146 px right of the cards' right
edge (910)** instead of 15–20. Nothing in either composition is in that column.

## 4. The report's contact shadow (R15)

The paper was uniformly bright under the hand, so the fingers read as pasted on
the page. Two things had to be understood before it could be fixed:

- **The pads are not on the paper.** Measured in the sheet's own frame at 11.40:
  the pads sit at (6, −64) and (12, −64) mm but **54 mm in front of** the paper,
  and on screen they are 6 px *above* its top edge. A shadow under them would be a
  shadow in the air.
- **The palm's silhouette covers the paper's top edge** (80 px of hand against a
  66 px page), so the contact line itself is never visible: the page emerges from
  behind the hand at sheet-local −0.024.

So the shadow is where the eye can see it: a soft band on the paper's face where
it comes out of the hand, plus the thumb's own. Two flattened ellipsoids each, a
light one inside a darker one, 1.7 mm proud of the paper and clear of the printed
rules, fading in with the grip (11.05 + 2 frames, R13) and out as the sheet lifts.

Measured on the rendered frame at 11.40: **63 levels off a 205-luma paper (31 %,
R15 asks 15 %)**, with the rim held to +15 (a flattened sphere's normals fan out
toward its edge, so at base 0.245 the rim read *brighter* than the paper — the
material is 0.085/0.038 and slightly cool for that reason).

## 5. What the editor has to do

**1. Point all four `src`s at the v39 plates:** `mahbot-bots-vork39.mp4`,
`mahbot-bots-vork39b-vertical.mp4`, `mahbot-bots-vork39n.mp4`,
`mahbot-bots-vork39bn-vertical.mp4`.

**2. The s4 chip targets move down** (the table in §1) and the **landscape chips
shrink to 0.48** (67 × 22 px). The portrait's chips stay at 0.55.

**3. Everything else is unchanged.** `currentTime = filmTime`, no mirror; the
night window 21.7 → 26.6 with `night.currentTime = filmTime − 21.7`; the link
3.04 → 8.00 with the panel anchor (397, 632) / (130, 1058) ±20 px; the palms'
arrival times; the sheet's path (its top edge is still at 816, its foot at 882 —
a new s3 card whose bottom drops below ~800 would cover it).

**4. The portrait's cable region moved:** x 986–1056, y 300–1100 (was 927–1054,
326–1250). Nothing in the HTML is in it.

## 6. What the clips measure

All four are 30 fps, rendered as PNG sequences and encoded at crf 16; nothing was
re-timed.

| | v38 | v39 |
|---|---|---|
| landscape, mean luma | 61.00 | **61.04** |
| landscape, frame-diff median / p99 / max | 0.443 / 0.819 / 0.906 | **0.453 / 0.840 / 1.000** |
| portrait, mean luma | 78.55 | **78.77** |
| portrait, diff median / p99 / max | 0.689 / 1.337 / 1.452 | **0.707 / 1.582 / 1.761** |
| night, landscape / portrait | 38.19 / 49.78 | **38.27 / 50.10** |
| night ÷ day | 0.626 / 0.634 | **0.627 / 0.636** |

The portrait's p99 and max rose by 18–21 %, and it is the hand: it is 1.375×
wider, so the same sweep in s4 moves more pixels. The profile around the peak is a
hill, not a spike — frames 548-565 read 0.97 → 1.76 → 1.14, and the landscape's
worst frame (579) sits in a plateau of 0.72 → 1.00 → 0.86.

Refused frames (re-rendered at f/2.8 and spliced): landscape **349, 646, 657**;
night **657**; portrait and portrait-night **none**. Frame 247, refused in v38,
rendered this time.

## 7. Still wrong, and I am not going to pretend otherwise

- **At 80 px the hand is still a mitt.** The palm is two blocks, a bump and a
  soft hollow — not a modelled hand with a thenar crease and knuckles that move.
  It shows worst in s6, where both palms are open to the camera for three
  seconds; in the portrait they are 139 px wide and there is no hiding it.
- **The s3 grip is a bite, not an eased move.** Measured on the emitted keys: the
  fingertips at 11.07–11.13 travel 0.57–0.78 m/s against a neighbourhood median of
  0.03–0.09 — 4 frames for the close (R11's floor is 6). It reads as a pinch, and
  it is the one place in the hero's hand where I would accept the critic's
  "snapping" charge. Lengthening it moves the finger keys only; I left it because
  every chip timing in the film is built around these grips.
- **The DOF cue stays weak**: the stage is 0.75 m deep behind the hero. f/2.2
  still refuses four landscape frames (247, 349, 646, 657) and one night frame
  (657); they are re-rendered at f/2.8 and spliced.
- The four station workers still repeat their module, and 166 of 179 arm moves
  still measure no anticipation (`move_profile.py`) — unchanged from v35.

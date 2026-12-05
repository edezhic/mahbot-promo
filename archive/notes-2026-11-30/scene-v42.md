# Scene and movement — v42 (the plate the film plays on)

My part: `assets/promo-bots/build_scene.py` and the four plates re-shot from it.
The work order was the editor's two findings on the delivered `v41b` film: the
s6 page did not land on the CTA card, and the s2 exchange stopped at step 2.
Nothing else in the scene was touched — the row, the s6 lift, the media set, the
palm and the DOF are as v41 left them, and nothing in `assets/promo-film/` was
edited except this note.

Every number below is measured — on the emitted scene (projected through the
scene's own camera), on a rendered still, or with `hand_speed.py` on the
emitted tracks.

## 1. s6: the page lands on the invitation, not through it

The plate moved up and got shorter: **716–1203 × 578–650** in the landscape
(72 px tall) and **264–815 × 830–893** in the portrait (63 px). Measured on the
delivered v41b film, the page is **78.5 × 95.7 px** in the landscape and
**95.1 × 118.7 px** in the portrait, and it was centred on the plate's bottom
edge — so 45 px of it hung below the card and 26 px sat inside it, and the
card's own fill cut the sheet in half.

| | v41 | v42 |
|---|---|---|
| landscape anchor (page centre) | (775, 652) | **(775, 692)** |
| landscape page on screen | x 736–814, y 604–700 | **x 732–813, y 643–737** |
| portrait anchor | (330, 880) | **(330, 946)** |
| portrait page on screen | x 282–378, y 821–939 | **x 282–377, y 885–1004** |

The page's **top edge now sits 6–8 px behind the plate's bottom edge** (measured
643 against the plate's 650 in the landscape, 885 against 893 in the portrait):
it hangs under the invitation, tucked beneath its edge, and the plate's own fill
never crosses it.

**Why "entirely inside the card" is not possible, in numbers.** The plate is DOM
and is composited over the video, and its fill is opaque: sampled on the
delivered v41b frame at 32.6, the page's face reads **230** outside the plate
and **11** inside it — 5 % of itself, against a fill of 5. An object behind the
plate is an object nobody sees. So the editor's suggestion (raise the point to
(798, 612)) would have hidden the page behind the card instead of cutting it;
the only two visible positions are above the plate (where the wordmark is, 485
is the logo's bottom and 578 the plate's top) or below it. Below is chosen: the
page comes from the palm, which is below.

## 2. s2: the third step, as an object

The brief's step 3, and the editor's finding: through v41 the panel's request
drew at 3.04, the documents station was already working at 3.30 and the digest
arrived in the hand at 9.18 — the worker worked before anything reached it, and
the hero never sent anything anywhere. Two dispatch gestures swept through empty
air (his right hand at 5.55, his left at 6.45), because the card they used to
throw was removed in v41.

The carrier is back, and it is a **page, not a line**: a 0.128 × 0.092 m sheet
with the brand's teal edge (55 × 40 px landscape, 68 × 50 portrait).

| act | time | what is on screen |
|---|---|---|
| drop | 2.55–3.25 | out of the window above his head, into his open **left** palm |
| read | 3.25–3.98 | he lifts it 14 mm, turns it 0.20 rad, draws the arm back |
| throw | 3.98–4.88 | forward of the bench and down the row, into the documents station's paper pile |
| work | 4.90–9.90 | the documents station starts 0.02 s after the card lands |

Measured screen path (landscape): (969, 607) → (898, 733) → **(789, 924)** in
the palm → (743, 986) at the release → (533, 972) mid-flight → **(344, 1000)**
on the pile. Portrait: (547, 1040) → (447, 1217) → **(268, 1535)** → (274, 1633)
→ (493, 1608) → **(958, 1557)**.

- The drop **swings left first and falls second**: a straight line from the
  window to the palm passes (898, 733), which is the hero's forehead (his head
  is x 843–1042, y 700–830 in the landscape). The control point takes the card
  down his left side instead — the same rule the s6 release follows.
- The throw passes **in front of** the row: its waypoint is 0.30 m towards the
  lens of the higher end, so the card crosses in front of the code worker's
  tablet and, in the portrait, in front of the hero's own chest rather than
  behind it.
- **The landing is on the paper pile, not in the tray.** The tray was the first
  choice — it is the station's in-tray and the point the s6 page rises from —
  and it works in the landscape (the card stands in it, clear of the sheet), but
  in the portrait the tray sits behind the hero's own right hand: at 5.4 the
  card in the tray shows as a 20-px sliver behind a finger. The pile is clear in
  both cuts, and the story is the same one: the request is put down on the
  documents worker's paper.
- **The left hand does the dealing.** It also receives the digest at 9.18, so
  one hand carries the beat; the right hand stays at rest until its answer goes
  up at 8.16, and no hand sweeps through nothing any more.

### The motion, measured

The owner's fault 1 is snapping, so the card's own motion was measured frame by
frame (px/frame through this scene's camera, 30 fps):

| | first cut | shipped |
|---|---|---|
| drop, peak | 51 px/frame (5.6 m/s) | **28 / 46 px** (landscape / portrait) |
| release | 1.49 → **0.39** → 0.74 m/s — the card stopped and started again | **8 → 4 → 8 px**, a dip of 0.13 m/s |
| throw, peak | 27 px/frame | **28 / 48 px** |

Two faults were found and fixed by measuring, not by eye:

1. **A cusp at the release.** The card rode the hand through the "read" phase
   with a 14 mm lift written as `sin(πu)`, which comes back to zero *with a
   velocity* — so at 4.05 the card was still moving down when the throw started
   it sideways. Measured 1.49 → 0.39 → 0.74 m/s over three frames. The lift is
   now `sin²(πu)`, which has zero velocity at both ends, and the throw starts at
   3.98, where the hand is at its turn.
2. **A 51 px/frame drop.** The request fell out of the window in 0.4 s. It now
   floats down in 0.7 s, which is also what a sheet of paper does.

`hand_speed.py` on the emitted tracks: worst hand 4.32 m/s (the services bot's
link reach, pre-existing), no arm over 6× its neighbourhood except the media
arm's window edges (3 frames at 0.45–0.55 m/s, pre-existing).

## 3. The media station sits out s2

Its 5.40–10.40 window was caused by the task card the hero threw at 4.60, and
that card was removed in v41 — so from v41 the media worker started working for
no visible reason, which is exactly what the brief forbids ("no background robot
moves without a cause shown in frame"). It now works only in s4/s5
(18.20–26.20). The cost is honest: in the first ten seconds the row has **one**
working station and the hero, where v41 had two.

## 4. What the editor needs from this round

1. **Re-point the four `src`s** to `mahbot-bots-vork42.mp4`,
   `-42b-vertical.mp4`, `-42n.mp4`, `-42bn-vertical.mp4`.
2. **The s6 landing point moved; the CTA plate does not have to.** Landscape:
   the page's centre is at **(775, 692)** — its top edge tucked 6 px under the
   plate's bottom edge at 644, its body hanging to 737. Portrait: **(330, 946)**,
   top edge at 887. Both are inside the plate's own x-range (the page spans
   732–813 against the plate's 716–1203, and 282–377 against 264–815), so the
   page hangs under the card's **left end**, not off its side. Nothing about
   the plate's rect needs to change — and if it does change, these two numbers
   move with it (the rule is: the page's top edge 6 px behind the plate's bottom
   edge).
3. **The chip targets do not change** — the palm and `HAND_K` are untouched:
   (847, 986) / (1096, 984) / (845, 988) landscape, (428, 1669) / (650, 1672) /
   (425, 1673) portrait.
4. **The digest card's arrival is untouched** (9.18), and so is the s3 card's
   rect (the page still rises into (700, 600) / (510, 800)).
5. **The request card lands at 3.25**, before the answer bubble at 3.35, so the
   order in the DOM is the order on the plate: the request arrives, he answers,
   he reads it, he throws it at 3.98.
6. The night window is unchanged: **21.7 → 26.6** with
   `night.currentTime = filmTime − 21.7`; `currentTime = filmTime`; no mirror.
   The night plates were re-shot because the request card now stands on the
   documents pile for the rest of the film and is visible in that window.

## 5. The delivered plates

| file | spec | size |
|---|---|---|
| `generated/mahbot-bots-vork42.mp4` | 1920×1080, 30 fps, 1200 frames, 40.000 s | 18,732,637 B |
| `generated/mahbot-bots-vork42b-vertical.mp4` | 1080×1920, 1200 frames, 40.000 s | 19,525,462 B |
| `generated/mahbot-bots-vork42n.mp4` | 1920×1080, 147 frames, 4.900 s — the plate **21.7 → 26.6** | 2,208,522 B |
| `generated/mahbot-bots-vork42bn-vertical.mp4` | 1080×1920, 147 frames, 4.900 s | 2,449,489 B |

Posters in `assets/promo-bots/`: `poster-v42.png` (3.40 — the card in his hand),
`poster-v42-s2-throw.png` (4.40 — mid-throw, in front of the code worker),
`poster-v42-s6.png` (31.90 — the page hanging under the plate; the plate itself
is DOM and is not in the plate render, so the poster shows where it will hang),
`poster-v42b-vertical.png` (4.40), `poster-v42-s5-night.png` and
`-vertical` (24.0).

Measured on the delivered files (480×270 grey pass, frame-to-frame mean |Δ|):

| | v41 | v42 |
|---|---|---|
| landscape mean luma | 62.73 | **62.78** |
| landscape diff median / p99 / max | 0.334 / 0.887 / 1.034 | **0.333 / 0.894 / 1.016** (max at 398) |
| portrait mean | 80.62 | **80.83** |
| portrait diff median / p99 / max | 0.542 / 1.433 / 1.675 | **0.547 / 1.392 / 1.673** (max at 558) |
| night landscape / portrait | 38.27 / 50.23 | **38.26 / 50.37** |
| night ÷ day | 0.610 / 0.623 | **0.609 / 0.623** |

Per beat, landscape: s1 0.157, s2 **0.488** (v41 0.506), s3 0.526, s4 0.394,
s5 0.388, s6 0.276, tail 0.154. The row's motion is where it was: the card
that crosses s2 gives back almost exactly what the media station's removed
window took away.

## 6. Still wrong, honestly

- With the media station out of s2 the row is quieter in the first ten seconds.
- The s2 landing is on the paper pile, not in the tray, because the tray is
  behind the hero's hand in the portrait — the two cuts land the request on
  different pieces of the same station's paper.
- The s6 page still rises from `docs_world()`, which is pinned to the AUTHORED
  documents station: in the landscape it starts 0.2 m right of the real tray, and
  in the portrait that point is **361 px outside the frame**, so the page enters
  from the left edge instead of out of the tray. That is a v41 fault, not one of
  this round's two, and fixing it means re-routing the portrait's s6 path around
  the hero — a job for the next pass.
- The gating still makes the row quieter than v40; the palm is still two blocks
  and a thenar; DOF is still a weak cue over 0.75 m of stage.

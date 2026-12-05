# Scene notes — v43 (the critique of v41, round v42)

`critique-v41.md` names three faults and a list of smaller ones. All three are
answered here, and every number below was measured on a render or on the emitted
scene, not computed on paper.

## 1. The hero handles the request — one act per beat, in the hand

The brief's «Грамматика обмена», step 2 («принимает, поворачивает, читает…»),
was missing from all four beats. The critique's fix was one 0.35–0.45 s act per
beat, and that is what is there now:

| beat | time | the act | measured |
|---|---|---|---|
| s2 | 9.72–10.34 | the fingers close on the digest (4 frames after it lands at 9.66) and the wrist rolls 12° about the palm's own normal by 9.88 | the hand holds still 9.58–9.98; before, it was descending to REST and the card rode it |
| s3 | 11.35–11.85 | the report is turned over: 180° about the room's vertical axis, face → edge → back | at 11.60 the sheet is edge-on (a 3-px sliver) and widens again |
| s4 | 17.58 / 18.02 / 18.46 | the head turns to the worker each chip leaves for, 0.3 s after it leaves | 0.26 rad to the documents station, 0.10 to the code, 0.24 to the media; the antenna bead travels 26 px |
| s6 | 29.30–29.70 | the page is turned over in the palm and released at 29.70 | the hold is 0.4 s instead of 1.7 s; the beat's stillest stretch drops from 2.93 s to 0.55 s |

The s6 turn is not a wobble: the page goes 180° in the palm, then a further 51°
while it flies, and the rest of the circle in the last 0.3 s, where it squares up
to the lens. The back of the sheet carries the same lines and the same teal rule
(`sheet()` already wrote both faces), so the turn never shows a blank card.

## 2. s4's causality — the 3D half

The media station's window moves 18.20 → 18.50. The research chip leaves the
palm at 18.16 and lands on that station at 18.52; the worker used to start 0.32 s
*before* anything reached it. The card's half of this fault (the header held to
19.28, the tick moved there, the 19.58 tick deleted) is the editor's, and the
plate is theirs to change.

## 3. The last result ends on the invitation

| | v41 (measured by the critique) | v43 (measured on the render) |
|---|---|---|
| landscape, page bbox | 739–813 × 664–698 | **764–842 × 649–748** |
| its top edge | 664 — 15 px below the plate's border at 649 | **649 — on the border** |
| its face | 74 × 34, 39 % of its height | **78 × 99, full face** |
| portrait, page bbox | 772–870 × 832–960, 43 px behind the plate | **287–380 × 896–1018** |
| portrait timing | arrives 31.7, 0.7 s before the fade | **released 31.0, lands 31.5** |

Two things made the v41 landing a "paper slip": the page arrived at an angle
(foreshortened to 39 %), and it was aimed 15 px below the border. The last 0.3 s
of the flight now squares the face to the lens, and the anchor puts the top edge
exactly on the plate's bottom border (649 landscape, 896 portrait — 3 px under
the 893 border, so the plate's fill never crosses the face).

## 4. What was broken and is now visible

**The page was upside down.** `sheet()` writes its heading bar at local −Z, and
the s6 page's rotation basis had +Z on the room's up axis — so every frame since
v41 showed the heading at the bottom and the lines above it. z_hint is now DOWN
for both the s6 page and the s2 carrier.

**The "teal edge" did not exist.** `sheet()` builds its edge rule 6.2 mm thick
inside an 11 mm plate: buried. Measured on the v42 frame at 31.7, there was not
one pixel on the page where green exceeded red, and the critique's sample
(150,150,148) was the paper's own rim. `brand_sheet()` now puts a 13 mm teal rule
down the left edge and a teal letterhead bar in the title's place, on **both**
faces, 1.2 mm proud of the paper.

**The palm is not a mitt.** A second, thinner digit rides each jaw 12.5 mm
inboard: the open hand shows four fingers and a thumb. At 92 px the palm is 45 px
wide and carries 4 × 8 px of finger. Only the hero — the station workers' hands
are 20 px, where a fourth digit is a texture.

**The portrait's 10.0 cut is no longer a match cut.** The head looks down at the
digest in his hand at 9.72–9.92 and lifts toward the documents station by 10.18
(0.28 rad through the cut); the left arm leaves the palm at 9.94 and reaches for
the report at 10.20, so the arm is in motion across the frame boundary.

## 5. Measured and NOT fixed

- **The services bot's hand spikes to 5.13 m/s for one frame at 25.90** (4.32 at
  24 fps — the number the critique has now named twice). It is *not* the
  module's tempo: stretching the night window from 5 s to 8 s changed nothing,
  and the window is back as tuned. The spike is a branch flip in the link-arm
  solve: at that instant the hand pulls back to 0.216 m from the shoulder, the
  upper arm passes vertical, and its yaw is undefined. The fix belongs in
  `arm_solve` (a pole/branch hold), not in the timing, and it is a job for its
  own pass.
- **The row still repeats its 8 s module** and **166 of 179 arm moves still
  measure no anticipation** — both standing items from earlier rounds.
- **The s6 page still rises from `docs_world()`**, pinned to the AUTHORED
  documents station: 0.2 m right of the real tray in the landscape and 361 px
  outside the portrait frame, so in the portrait it enters from the left edge.
- **DOF is still a weak cue** over 0.75 m of stage; the plate's focus plane sits
  at 6.6 m and the hero is at 6.0.
- The portrait's release is a **0.5 s throw for 530 px** (35 px a frame, ~55 at
  the peak) because the critique's fix names 31.0 → 31.5 exactly. It reads as a
  send, not a carry.

## 6. Measurements on the delivered clips

| | v42 | v43 |
|---|---|---|
| landscape mean | 62.78 | 62.77 |
| landscape diff median / p99 / max | 0.333 / 0.894 / 1.016 | 0.335 / 0.884 / 0.943 (max @287) |
| portrait mean | 80.83 | 80.85 |
| portrait diff median / p99 / max | 0.547 / 1.392 / 1.673 | 0.537 / 1.427 / 1.789 (max @557) |
| night landscape / portrait | 38.26 / 50.37 | 38.28 / 50.44 |
| night ÷ day | 0.609 / 0.623 | 0.610 / 0.624 |
| cut 10.0, landscape / portrait | 0.479 / 0.693 | **0.517 / 0.932** |

The portrait's 10.0 cut was 0.693 in v42. A first v43 render with the head
swing over 0.26 s measured 0.826; the swing is now 0.30 rad in three frames and
the reach starts at 9.96, which puts 0.932 on the cut against a 0.666 step on the
frame before it. It is still under the clip's own p99 (1.43), so the beat
boundary is carried by the DOM, not by the plate - the editor's "4 px of camera"
or the card's position is still the cheaper half of this fix.

The portrait's largest single frame difference is now 1.789 at 18.57: the head
turning to the media station. It is a C1 move (no frame exceeds 6x its
neighbours), but it is the biggest change in the film.

## 7. What the editor has to do

1. Point the four `src` at `mahbot-bots-vork43.mp4`, `-43b-vertical.mp4`,
   `-43n.mp4`, `-43bn-vertical.mp4`.
2. Fault 2 is yours: hold «рынок.pdf / 24 стр.» to 19.28, put the tick on the
   same frame, delete the 19.58 tick. The media station now starts working at
   18.50, i.e. when the chip is with it.
3. The digest's landing palm is centred at **(1095, 940)** at 9.66 (measured on
   the render). The hand no longer drifts down through the landing, so if the
   card was aimed at the v41 palm, re-aim it there.
4. The s6 landing is a screen point: **(803, 698)** landscape (the page's face
   occupies 764–842 × 649–748), **(330, 961)** portrait (287–380 × 896–1018). If
   the CTA plate's rectangle moves, these two numbers move with it.
5. Chip targets unchanged: (847, 986) / (1096, 984) / (845, 988); portrait
   (428, 1669) / (650, 1672) / (425, 1673).
6. The s3 card's box is unchanged; the report still rises into (700, 600) /
   (420, 880).

# Scene and movement — v40 (the plate the film plays on)

My part: the 3D scene in `assets/promo-bots/build_scene.py` and the four plates
re-shot from it. The work order is the 3D list in `critique-v39.md`: the last
frame's line to nowhere, the s4 hand at the card's row, and the hero's antenna
behind the s3 card. The editor's items (the s2 card into the palm, `.asub`, the
copy and the row's size) are untouched; nothing in `assets/promo-film/` was
edited except this note.

Every number below is measured — on the emitted scene (projected through the
scene's own camera), on a rendered still, or on the delivered frame.

## 1. The last link lands on the invitation

**What the critique measured.** At 31.5 a stroke left the right worker's hand at
(1732, 861) and ran to a 12-px bead at (1352, 533) — empty sky above the CTA
plate — "core 4 px, luma 96 at y 600 rising to 120 at y 700, colour (81,101,112),
uniform width, no taper, no bloom", and it stood to the last frame. It was link
4's near piece: 4.2 mm wide at 8-12 m, i.e. 1.5 px, so it was sub-pixel and read
as a grey hair, and its far end was a background star that no frame explained.

**What it is now.** The free end is the CTA plate.

| | v39 | v40 |
|---|---|---|
| landscape far end | star 5 at (1352, 533) | **the plate's top edge (1160, 640)** |
| portrait far end | star 5 at (838, 1059) | **the plate's right edge (798, 890)** |
| width | 4.2 → 1.8 mm | **8.5 → 3.5 mm** |
| material | `LINK_WIRE_NEAR`, 1.80 | **`S6_FILAMENT` (the s2 filament's), 2.10 → 1.45** |
| shape | a bowed ribbon, 55 mm | **a 90 mm sag (landscape), 30 mm (portrait)** |
| measured on the render | core 4 px, peak 96-120, (81,101,112) | **core 3 px, peak 196 on a 53 base, (178,207,202)** |
| the s2 filament, same plate | 212 on 60 | 212 on 60 |

- **The far end is a screen point, re-solved every sample.** The camera sways
  0.26 m — 15 px — across the two seconds this cable stands, so a fixed room
  point would slide off the plate's edge during the beat it is anchored to. Same
  rule as the s2 filament's corner, same machinery (`screen_world` + per-sample
  keys on translation, rotation and y-scale).
- **The tip sits 20 px INSIDE the plate** (40 px in from its right end in the
  landscape, 17 px from the right edge in the portrait), so the plate's own fill
  covers it and the cable reads as plugged in rather than stopping in the air.
- **The arm aims at the plate too.** The wire and the hand share one target
  function, so the hand points at what it is connecting to; the wrist moves from
  (1688, 890) to (1660, 897).
- **Star 5 no longer flares at 30.60.** A light coming on with no cable to it is
  the fault the v38 critique named; the field still has nine stars and four of
  the five links still end on them.

**What it looks like, honestly.** In the landscape the cable is a 580-px diagonal
that leaves the hand at 16 deg to the horizontal, sags, and enters the plate's
top edge 79 px in from its right corner: a cable plugged into the invitation. In
the portrait it is steeper (62 deg) and enters the plate's right edge at
mid-height. It is a *long* line because the bot stands at the frame's edge and
the plate is at the frame's centre — that geometry is not fixable without moving
the bot or the plate. It is soft and teal and it tapers, and it is the same light
as the film's other connection.

## 2. The palm at the card's row is 92 px, not 60

The critique: "chip 66 × 20 px (0.48) inside an 84-px palm at its widest, 0.79 …
at the card's own row the palm's silhouette is 60 px (x 814-874 at 17.28) and the
card 66 px (x 814-879): flush on the left, 5 px over on the right … it reads as a
card resting on a mitt, not gripped — and the chip *shrank* 77 → 66 px".

The row sits on the **heel** block, which was the narrow one — so the ratio was
right at the palm's widest and wrong exactly where the card is.

| | v39 | v40 |
|---|---|---|
| `HAND_K` | 2.20 | **2.45** |
| the heel block | 48 mm | **56 mm** |
| palm at the card's row, landscape | 60 px | **92 px** (heel 83) |
| palm, portrait | 139 px | **159 px** |
| fingers' outer edge, landscape | 85 px | **95 px** |
| chip | 67 px (0.48) | **77 px (0.55)** — the editor's CSS |
| palm ÷ chip at the card's row | 0.91 | **1.20** landscape / **1.53** portrait |

**Where the card goes now.** Its centre is the knuckle line — not the palm's
centre — so its bottom edge sits 12 px into the fingers and the digits show
*beside* the card instead of only under it. Measured on the emitted scene at each
arrival (this is the one DOM number this round changes):

| chip | arrives | hand | v39 | **v40** |
|---|---|---|---|---|
| 0 | 17.28 | left | (847, 973) | **(847, 986)** |
| 2 | 17.72 | right | (1096, 972) | **(1096, 984)** |
| 1 | 18.16 | left | (845, 975) | **(845, 988)** |

Portrait: (425, 1650) → **(428, 1669)**; (650, 1657) → **(650, 1672)**;
(424, 1658) → **(425, 1673)**. One line: **+12…13 px down in the landscape,
+15…19 px down in the portrait**, x within 3 px.

**Still not a grip.** A DOM card is always composited over the plate, so no
finger can be drawn in front of its face. What reads now is: the palm's edges
(7 px each side), the finger's knuckle and proximal segment beside the card
(14 px), and the thumb's tip at the card's lower right corner (8 px). At 92 px
the hand is still two blocks, a thenar and two prongs.

## 3. The antenna in s3 is the card's height, not a 3D fault

Measured on the delivered v39a frame at 13.9 (landscape): the s3 card is
**x 360-1560, y 486-739**; the hero's antenna bead is at **(945, 669)** — 70 px
inside the card — and his crown at **769**, 30 px below the card's edge. The
critique's "edge y 769" is the crown, not the card; the card's edge is 30 px
higher, so the head is not cut, the *antenna* is covered.

The bead is on a 0.36 m mast. To put it outside the card, one of these has to
change, and none of them is mine to make:

- a shorter mast: at 0.13 m the bead would sit on the crown — the antenna stops
  being an antenna;
- the hero 60 px lower: that re-frames every beat and moves every chip target;
- **the card**: its bottom edge must sit at or above **655** for the bead (top at
  663) to show. At 240 px tall that means the card must **grow upward**
  (415-655) instead of down from 486 — one number in `index.html`. The `.asub`
  cut alone (274 → 240) leaves the bead 36 px inside the card.

## 4. What the editor needs from this round

1. **Repoint the four `src`s** to `mahbot-bots-vork40.mp4`,
   `-40b-vertical.mp4`, `-40n.mp4`, `-40bn-vertical.mp4`.
2. **The chip targets** (§2): (847, 986) / (1096, 984) / (845, 988) in the
   landscape, (428, 1669) / (650, 1672) / (425, 1673) in the portrait. And the
   chip back to **0.55** in the landscape — 0.48 was my number last round and it
   made the gesture 14 % smaller than the round that was meant to enlarge it.
3. **The CTA plate is now an anchor.** The landscape cable lands on its top edge
   at (1160, 640) — 40 px in from its right end, 20 px below the edge; the
   portrait's on its right edge at (798, 890). Both were measured on the
   delivered frame (`#sub2` box: 719-1200 × 620-748 landscape, 264-815 × 830-985
   portrait). If the CTA's copy or its box changes, the cable's end moves with
   it only if the plate keeps those edges — tell me the new rect and it is one
   number in the layout.
4. **The s3 card's bottom edge** (§3): at or above 655, i.e. grow it upward.

## 5. The head follows the hand now (found while checking the plates)

The critique did not ask for this and it is a consequence of item 1: the head's
look function shared the hand's target, so when the hand started aiming at the
plate the head turned with it. Measured on the emitted scene, the net bot's head
yaw during 30.5-32.5: **+0.89 rad before** (clamped at the neck's stop, looking
up-right at the star the cable no longer goes to), **-0.81 rad now** (looking up
left, along its own cable). The first pass of this round shipped the plates with
the old head — the frames were re-rendered over the affected window (landscape
914-975, portrait 901-1199) and spliced, and every frame outside those windows
is byte-identical to the first pass (checked: landscape 910/912/976/978/980,
portrait 900/901/902).

## 6. The delivered plates

| file | spec |
|---|---|
| `generated/mahbot-bots-vork40.mp4` | 1920×1080, 30 fps, 1200 frames, 40.000 s, 21.0 MB |
| `generated/mahbot-bots-vork40b-vertical.mp4` | 1080×1920, 1200 frames, 40.000 s, 22.1 MB |
| `generated/mahbot-bots-vork40n.mp4` | 1920×1080, 147 frames, 4.900 s — the plate **21.7 → 26.6**, 2.2 MB |
| `generated/mahbot-bots-vork40bn-vertical.mp4` | 1080×1920, 147 frames, 4.900 s, 2.5 MB |

Posters in `assets/promo-bots/`: `poster-v40.png` (3.40), `poster-v40b-vertical.png`
(17.30), `poster-v40-s5-night.png` and `-vertical` (24.0), `poster-v40-s6.png`
(31.80 — the last link), `poster-v40-take.png` (17.27 — the hand at the take,
with no card on it, for checking the new chip target).

Measured on the delivered files (480×270 grey pass, frame-to-frame mean |Δ|):

| | v39 | v40 |
|---|---|---|
| landscape mean luma | 61.04 | **61.09** |
| landscape diff median / p99 / max | 0.453 / 0.840 / 1.000 | **0.457 / 0.875 / 1.004** (max at 579) |
| portrait mean | 78.77 | **78.91** |
| portrait diff median / p99 / max | 0.707 / 1.582 / 1.761 | **0.695 / 1.647 / 1.885** (max at 558) |
| night landscape / portrait | 38.27 / 50.10 | **38.30 / 50.27** |
| night ÷ day | 0.627 / 0.636 | **0.627 / 0.637** |

The portrait's max rises 7 %: the hand is 14 % wider than v39's and the same
sweep in s4 moves more pixels (the peak at 558 sits in the s4 plateau, not on a
single frame). Refused frames, re-rendered at f/2.8 and spliced: landscape 349,
646, 657; night 657; portrait and portrait-night — none.

Scene files regenerated and checked byte-identical to what was rendered:
`shot1080.json` (141 nodes), `shot1080-vertical.json` (142), `shot1080-night.json`
(137), `shot1080-vertical-night.json` (136) — all 40 s, 30 fps.
`python3 build_scene.py --selftest` passes (IK 0.000 mm, euler round-trip 0.00e+00).

## 7. Still wrong

- The s6 cable is a long straight-ish diagonal in the landscape (16 deg at the
  plate). It is anchored and soft, but it is the longest line in the film's last
  image and it crosses 580 px of empty sky.
- The hand at 92 px is still a mitt; the fingers are two prongs with teal tips.
- The DOF cue stays weak (0.75 m of stage); f/2.2 still refuses a few frames;
  four workers still repeat their module; 166 of 179 arm moves measure no
  anticipation.

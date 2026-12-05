# Scene v45 — the shelf, the portrait's own light, and two measurements handed back

Round v44 of the film (critique-v43.md). Verdicts on v43: horizontal 8.7, vertical 8.4.
Three items were mine; one of them (the grain) turned out not to be.

Deliverables (scene v45):

| file | what |
|---|---|
| `generated/mahbot-bots-vork45.mp4` | 1920x1080, 30 fps, 1200 frames, 40.000 s |
| `generated/mahbot-bots-vork45b-vertical.mp4` | 1080x1920, 1200 frames, 40.000 s |
| `generated/mahbot-bots-vork45n.mp4` | 1920x1080, 147 frames, 4.900 s — night plate, 21.7 → 26.6 |
| `generated/mahbot-bots-vork45bn-vertical.mp4` | 1080x1920, 147 frames, 4.900 s |

## 1. The shelf (critique fault 1)

Through v44 the growth curve peaked where the sheet no longer existed: 1.0 → 1.6x was
all the viewer got, the 2.6x peak fell on frames with nothing in them, and the last
0.3 s was a sliver sliding out of the bottom edge.

`S6_FLY` is now: release 30.90 (palm, 1.0x) → 31.06 (1.14x) → 31.26 (1.5x) →
**31.50 (2.0x, whole, top 852, bottom 1041)** → **32.05 (the same, 3 px of drift)** →
32.30 out. Measured on the emitted scene (probe over the page's four corners, verified
against the render):

| t | box | size | depth |
|---|---|---|---|
| 30.90 | 748–815 × 728–808 | 68 × 80 | 6.85 |
| 31.26 | 802–908 × 820–960 | 106 × 140 | 4.30 |
| **31.50** | **848–992 × 853–1041** | **143 × 189** | **3.20** |
| 32.05 | 856–1001 × 855–1045 | 145 × 191 | 3.16 |
| 32.15 | 859–1006 × 916–1110 | 147 × 194 | 3.13 |
| 32.30 | 864–1017 × 1095–1298 | 153 × 203 | 3.05 |

The hold is real: 3 px of drift in 0.55 s (the monotone clamp in `kf_c1` gives the
declared hold a near-zero tangent, so the exit accelerates from rest instead of
drifting through the shelf). The whole sheet is in frame from 31.46 to 32.24 —
**0.78 s**, and 0.55 s of it at full size.

**The plateau sits under the plate, not at x 840.** The first v45 still had it centred
at 840, which put its left edge at 768 — and the hero's own left arm hangs at 740–810,
so his fingers poked out from behind the page's edge for half a second and the sheet
read as still held. Centred at 920 the arm is 95 px clear of it and the page hangs
directly under the ask (the plate's centre is 960).

## 2. The portrait's page carries its own light (critique fault 2)

The critic read the same asset as two different objects: landscape fill 131, warm
(149,134,119), 4.5 % teal; portrait fill 108, cool (100,113,113), 0.0 % teal. The cause
is not that the portrait's page is too dark in the scene — measured on my own clip at
32.0 it is **228**, brighter than the landscape's 134. It is that the page is *over-lit*
where it flies in the portrait (2.4–3.2 m, inside the bench lights' falloff: the light
there is ~2.5x what the landscape's page gets at 4.3 m), so it saturates to near-white
and AgX desaturates it to grey. The film's grade then compresses it to ~108.

So the fix is the opposite of a lift: the portrait build swaps the page's five materials
for a self-lit set and takes the *reflected* light out of the equation.

| material | what it is | measured at 32.0 |
|---|---|---|
| `S6_PAPER_P` | base 0.005 (nearly black: it stops picking up the teal bench light), emission (1.00, 0.42, 0.26) at 0.28 — warm paper that carries its own tone | fill **(137, 127, 111)** — 128 luma, warm, the landscape's own tone |
| `S6_TEXT_P` | base 0.01, roughness 0.95, specular_weight 0.05 — ink that stays dark instead of catching the light | the four rules read as dark lines, not pale bars |
| `S6_HEAD_P` | teal at 0.14 | the letterhead bar survives as teal |
| `S6_EDGE_P` | teal at 0.10 | the left rule reads |
| `S6_SEAL_P` | violet at 0.10, magenta-violet to survive AgX | pale blue-lavender square (see weak points) |

The landscape build keeps `SHEET`, `PAGE_HEAD_TEAL`, `PAGE_EDGE_TEAL`, `PAGE_SEAL` —
they measure correctly and the critique asked for them not to be touched.

The portrait's flight also lifts 28 px (30.95 → 32.80), so the page's bottom stops
merging with the hero's crown: at 32.0 it is 927–1149 and at 32.80 887–1137.

## 3. The release is visible (critique fault 3, second item)

The hero's left hand drifted from the release pose to REST over 1.7 s, so at 31.60 its
fingertips were 12 px from the page's corner. `A_POSE[-1]` now carries a key at 31.30
(`(-1.02, -0.34, -0.88)`) and reaches REST at 32.45: the hand is clear of the sheet by
31.30, and at 31.40 the fingertips sit at x 740–807 against the page's left edge at 837
— a 30 px gap on the render.

## 4. The background offset, measured and handed back

The critique's correction ("in the composite it sits ~25 px lower") is right, and it is
not the page: it is the whole background. Correlating the row and column profiles of my
clip against the delivered film at 32.0: **the film's row y is my row y−24** (best fit
over 800 rows, RMSE 13) and **its column x is my column x+10** (over 1500 columns, RMSE
9.6). A uniform translation, not a scale.

Every position the critique measures is in the film, so the s6 plateau is authored 24 px
high to land where the film needs it (my top 853 = the film's 877). **The editor's
background is 10 px left and 24 px down of the frame it was cut from** — worth fixing at
the source, because it applies to the whole film, not just to the page.

## 5. The grain, returned (critique fault 3, first item, 4th round)

I cannot reproduce it, and this time I can say where it is not. At 17.70, on the same
frame, in flat sky:

- the delivered film oscillates with a **3-row** period, not a 1-row dither: rows
  43, 41, 41, 43, 41, 41, 43, 42, 41 at x 600–1000, y 20–50, amplitude ~2 luma;
- the clip it was cut from is **flat 43, 43, 43** at the same coordinates;
- over 130 patches of sky (160x20, every 160 px across, every 20 rows down): film
  0.2–2.4 luma even/odd, my clip 0.0–0.4.

So the scanlines are added downstream of this render — a 3-row period is what a
non-integer vertical resample or an ordered dither does, not what a 1-row hash does. The
two-hash grain from v44 stays (a hash whose rows correlate is a defect waiting for a
gradient), but the artefact the critique measures is not in this scene.

## 6. Measured on the delivered clips

Frame difference on a 480x270 grey reduction (`tblend=difference`, YAVG), 30 fps:

| | landscape v44 | landscape v45 | portrait v44 | portrait v45 |
|---|---|---|---|---|
| mean | 0.309 | **0.309** | 0.498 | **0.493** |
| median | 0.307 | **0.297** | 0.489 | **0.481** |
| p99 | 0.837 | 0.837 | 1.222 | 1.222 |
| max | 1.067 (f398) | 1.067 (f398) | 1.536 (f556) | **1.537 (f556)** |
| 30.5–32.6 mean | 0.317 | **0.309** | 0.547 | **0.525** |
| 30.5–32.6 median | 0.345 | **0.251** | 0.520 | **0.476** |
| 30.5–32.6 max | 0.452 | **0.651** | 0.934 | **1.055** |

The s6 window's median falls (the sheet holds) and its max rises (the exit is 0.25 s instead
of 0.5). That is the trade the critique asked for.

Page in the delivered portrait clip at 32.0: fill **(134,124,108)**, warm, **18.3 %** of its
pixels teal (strict test: g > r+25 and g > b+8). The same test on the landscape's page in
its own clip: **4.2 %**. In the v43 film the portrait page measured 0.0 %.

## 7. Still wrong

- The violet seal desaturates to pale blue in the portrait (AgX plus the teal bench
  light); it reads as a stamp, not as the brand's violet.
- The landscape page sits over the hero's torso: fill 134 against his body 90, 44 luma
  of separation, better than the 21 the critique measured, but it is a pale sheet on a
  pale body for half a second, not a sheet in front of a dark room.
- The exit is 0.25 s, so the last two frames are a fast wipe of a 190-px sheet; it reads
  as a throw, not as a drift, and the eye still ends up at the bottom of the frame.
- The page's print is still four rules: at 143 px they are 3–4 px each and read as
  texture, not as words. That has been true for four rounds and it is the design.
- The portrait's page is now the only warm sheet in the film; at 24.0, parked on the
  tray in the night plate, it is a beige card among white ones.
- The row still repeats its module; DOF is still a weak cue; the page is soft at 3.2 m
  (focus is at 6.6 m and the engine cannot key the camera's focus distance — measured:
  `focus_distance` is not a keyable property, so a rack focus is not available to me).
- In the portrait the page is now the *darkest* pale object in the frame: 134 luma against
  the ambient sheets' 200+. It is the one warm object and the one with the brand on it,
  but it no longer reads as the brightest thing in the picture.
- The portrait page keeps darkening as it comes to the lens (32.0: 134, 32.5: 128, 32.8:
  112 at 2.35 m) because at the end it is lit almost entirely by its own emission. It
  reads as a page leaving the light, which is defensible, but it is not a choice I made
  deliberately.

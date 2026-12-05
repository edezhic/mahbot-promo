# Scene v46 — round v45 (critique-v44.md)

Three faults from the critique. Two of them are the payoff — the portrait's
result (the round's loss) and the landscape's exit — and the third is s5's
landing, which turned out to be the editor's DOM sheet, not a scene object.

## 1. The portrait's payoff, rebuilt in one pass

To the critique's clock: **release 30.90, 2.0× by 31.60, hold to 32.05, gone by
32.35**. Through v45 it was released at 30.70, grew 1.18×, was still on screen
at 32.70 and left the film 0.1 s of end card.

| t | box (measured on the render) | size |
|---|---|---|
| 30.90 | release at the palm (261, 1301) | 95 × 126 |
| 31.60 | 212–408 × 906–1165 | **197 × 260 (2.0×)** |
| 32.05 | 214–410 × 907–1166 | 197 × 260, 2 px of drift |
| 32.30 | half off the left edge | ~215 wide |
| 32.35 | fully out (centre −150) | — |

**The 2.0× is split between perspective and node scale**: 4.20 → 2.60 m plus
1.07 of the node's own scale. Perspective alone needs 2.1 m against a 6.6 m
focus, which is twice the shelf's blur — and "the payoff is the softest object
in its own frame" is the critique's standing complaint about this asset. At
2.60 m the blur is 1.45× the landscape shelf's instead of 2×.

**The exit goes left, not down.** The portrait frame is 1080 × 1920: the plate
is 13 px above the sheet's top, the hero's crown 35 px below its bottom, the
like/comment rail owns x > 900 (R8), and the bottom edge is 760 px away. The
left edge is 214 px away and empty. 467 px in 0.30 s — the same wipe the
landscape uses, in the only direction this frame has room for.

**The hero takes it.** A grip event at 30.40 closes the left hand on the page
(0.10 s rise, 0.30 hold) and lets go on the release frame. The critique: "the
hero's hands stay open at his sides the whole way" — through v45 the page rode
an open palm for 2.0 s and the only hand visibly on it was a background bot's.

## 2. The page is paper now, not a glowing panel

The critique measured the same asset at 109 in the landscape and 64 in the
portrait: "the darkest large object in its own frame", mean (65,69,65), "rust,
not paper". The portrait build was self-lit at emission 0.28 with an orange
colour, so it had no magnitude once it left the bench lights.

| | v45 | v46 |
|---|---|---|
| paper emission | 0.28, colour (1.00, 0.42, 0.26) | **1.00, colour (1.00, 0.62, 0.45)** |
| measured fill on my clip | (157, 134, 123) | **(180, 168, 157)** |
| header / edge | emissive 0.22 / 0.16 | **printed teal 0.05 / 0.04** |
| seal | emissive 0.10 | **violet 0.30** |
| ink | base 0.010 | base 0.002 |

At 0.22 the teal header rendered near-white and the ink picked up the bench's
teal, so the card read as a screen with neon rules. Both are now dark saturated
teal — printed on paper, not lit by it.

## 3. The landscape's exit is a wipe

The shelf is kept and moved 25 px right (centre 920 → 965): at 920 the sheet's
left edge was 856 and the hero's resting fingertips reach 860–870, which is the
critique's "8 px overlap at 32.05". Measured on the new still: fingertips 860,
sheet's left edge **890** — 30 px of air for the whole hold. The arm reaches
REST at 32.10 instead of 32.45.

The exit: from 31.90 the sheet closes on the lens, depth 3.16 → 1.90 m, which
is 3.4× by perspective (145 × 190 → 243 × 318), so the bottom edge cuts across
a sheet wider than the gap it leaves through, and at 1.9 m against a 6.6 m focus
the last frames are soft for free. Out by 32.30.

## 4. A fault nobody named: the release popped

The first key of `S6_FLY` carried a constant depth of 6.40 while the palm
actually sits at 5.2, so on the release frame the page jumped **0.61 m away from
the camera in one frame** (z 0.837 → 1.446 between 30.900 and 30.933 on the
emitted track) — a 10 % pop in apparent size. The key is now the palm's own
depth, and the approach to the lens is spread over three keys.

Measured world speed of the sheet, landscape, per frame:

```
30.90 0.0 → 30.93 1.4 → 30.97 1.8 → 31.00 2.9 → 31.03 3.8 → 31.07 4.6
→ 31.10 5.1 → 31.13 6.4 → 31.17 8.0 → 31.20 8.9 → 31.23 9.1 (peak)
→ 31.27 8.6 → 31.30 8.7 → 31.33 8.8 → 31.37 8.1 → 31.40 7.3 → 31.43 7.7
→ 31.47 6.3 → 31.50 2.6 → 31.53 0.1 (the shelf)
32.03 0.2 → 32.07 0.5 → 32.10 2.5 → 32.13 4.3 → 32.17 5.6 → 32.20 6.3
→ 32.23 6.6 (peak) → 32.27 6.3 → 32.30 5.6 (out of frame)
```

No step between adjacent frames is above 2.2× the smaller of the pair.

## 5. What the film does to this asset — measured, and handed back

The grade is not one curve. On frames cut from the same clip:

| region | my clip | the v44 film | factor |
|---|---|---|---|
| landscape page, 32.0 | 124.6 | 102.7 | **0.82** |
| portrait page, 32.1 | 137.5 | 66.3 | **0.48** |
| portrait hero's dome | 174.8 | 93.8 | 0.54 |
| portrait sky | 42.6 | 48.3 | 1.13 |

The portrait's grade darkens the frame's *middle* by half where the landscape's
keeps it. Reaching 115–130 in the portrait by brightness alone would need the
page clipped white in the clip (the emission is set to the strongest value that
keeps the print readable), so this is as far as the scene can carry it: **the
remaining gap is in the portrait's grade, not in the asset**.

## 6. s5's landing is the editor's sheet

The critique's item 3: "the landing box 242–310 × 890–980 sits inside the sheet
the document bot already holds". In the film the falling sheet is the editor's
DOM element — in my render at 24.60 there is no falling sheet at all, and the
bright white one in the film is not in the clip. My 3D held sheet measures
**207–267 × 895–985** and the paper pile **293–380 × 993–1067**; the DOM
landing at 242–310 overlaps the 3D sheet in 242–267 (25 px). Landing it on the
pile's top edge (y 993, x 293–380) clears my sheet without moving the bot's
hand, so no scene change is made for this item.

## 7. Measured on the delivered clips

| | v45 landscape | v46 landscape | v45 portrait | v46 portrait |
|---|---|---|---|---|
| mean | 0.309 | 0.306 | 0.493 | 0.500 |
| median | 0.297 | 0.297 | 0.481 | 0.481 |
| p99 | 0.837 | **0.759** | 1.222 | 1.337 |
| max | 1.067 (398) | **0.847 (285)** | 1.537 (556) | **2.290 (965)** |
| 30.5–32.6 mean | 0.309 | 0.309 | 0.525 | 0.702 |
| 31.9–32.4 mean | — | 0.270 | — | **1.047** |

The landscape's exit is *smoother* than v45's (p99 0.837 → 0.759, max 1.067 →
0.847). The portrait's is louder: the sheet covers 467 px in 0.30 s and the
largest frame-to-frame change in the whole clip is that exit (2.290 at 32.17,
against 1.537 at 32.55 in v45). It is a wipe, not a cut — the neighbours are
1.9 and 2.1 — but it is the fastest thing in the film and it is 4.5× the clip's
median.

Page fill on the delivered files: landscape (141, 124, 108), luma 126.5 —
unchanged from v45, as the critique asked. Portrait (180, 168, 156), luma 169.9,
against (157, 134, 123) / 138 in v45.

Night plates: the night window (21.7–26.6) is untouched by this round. Frame
700 of the night landscape from the new scene against `mahbot-bots-vork45n.mp4`
frame 49: max difference 42 on **8 pixels**, mean 0.73 — one antialiased edge on
the hero's left arm, moved by the new REST key. `vork45n` / `vork45bn-vertical`
are usable as they are.

## 8. Weak points

- The portrait's page is 5 px below the plate's bottom edge at 31.60 — the
  critique's own reference box (900–1160 against a plate at 893) is the same
  7 px. Any DOM move of the plate closes it.
- The portrait's exit is a direction reversal: the sheet rises right for 0.7 s,
  holds 0.45 s, then leaves left at 1550 px/s. The spline is monotone so it
  accelerates from rest, but it is a reversal, not a continuation.
- The landscape's wipe is a 243 × 318 card leaving through the bottom edge, not
  a frame-wide band. It is the critique's own 3.4× and it is soft, but at 1:1
  the last 0.2 s still reads as a card sliding off.
- The portrait's page is still the softest object in its own frame at 2.60 m
  (1.45× the shelf's blur) — better than 2.1 m would have been, not sharp.
- The print is still four rules and a bar.

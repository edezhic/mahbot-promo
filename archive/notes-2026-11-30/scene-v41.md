# Scene and movement — v41 (the plate the film plays on)

My part: the 3D scene in `assets/promo-bots/build_scene.py` and the four plates
re-shot from it. The work order was the chain message's 3D list: vork 0.6.3, the
owner's grammar of exchange (`brief-v41-interaction.md`), the s6 cable, the
palm, and the tail of `critique-v40.md`. The editor's items (the CTA plate, the
s4 cards, s2's timing, the copy) are untouched; nothing in `assets/promo-film/`
was edited except this note.

Every number below is measured — on the emitted scene (projected through the
scene's own camera), on a rendered still, or with `hand_speed.py` on the
emitted tracks.

## 0. vork 0.6.3 — what the migration actually was

`vork_scene info` says `vork 0.6.3 (commit 9f2c2114, API v2)`, Metal, ray
queries available. `vork help upgrade` names the schema changes; three of them
touch this scene and nothing else does:

| 0.1.0 | 0.6.3 |
|---|---|
| `render.display` | `composition.view`, and a composition must state `composition.space: "3d"` |
| `render.compositor` | `composition.compositor` |
| compositor binding `{"node": "beauty"}` | `{"step": "beauty"}` |

The bloom pyramid, the haze, the matte, the vignette and the grade are the same
authored programs and the same numbers; the picture is the same picture. Two
traps cost time and are worth writing down:

- **A rotation track's key shape follows the node.** A node whose own rotation
  is `{"euler": [...]}` must key `[t, {"euler": [x,y,z]}]`; a quaternion node
  must key `[t, [x,y,z,w]]`. A 3-list on an euler node is refused with
  `expected arrays of 4 numbers, or {"euler": [x,y,z]} on every key`.
- **`anim` holds `{"tracks": [...]}` blocks and the euler unwrap walks
  `k[1]`**, so a track whose keys are bare dicts breaks it with `KeyError: 1`.
  The unwrap also has a `k[1]` branch for `[t, {"euler": ...}]`, which is the
  shape every arm track uses.

Nothing else moved: the same 40 s, 30 fps, the same camera, the same lights.

## 1. The exchange drives the row (the owner's main note)

Through v40 every station played its 8 s module on its own wobbling clock for
the whole forty seconds. Four workers doing their pantomime in the background
whether or not anything was happening to them — the owner's "slide show with
robots behind it", and the brief's rule is blunt: no background robot moves
without a cause shown in frame.

Each station now works in **windows** and holds its module's **seam** pose
outside them. The seam is the pose the module was authored to close on (the
sheet back in the rack, both hands on it), so a stopped station is a worker
waiting with its hands on its work, not a freeze-frame of a gesture. Module
time is `8 * (t - a) / (b - a)` inside a window and `0` outside, so the module
starts and ends at the seam; every station function is C1 and the seam is a
declared hold, so the velocity is zero at both edges and the stop has no jerk.

| station | windows (plate s) | module speed |
|---|---|---|
| documents | 3.30–9.10, 10.10–15.10, 17.80–26.20 | 1.38×, 1.60×, 0.95× |
| code | 16.00–24.40 | 0.95× |
| media | 5.40–10.40, 18.20–26.20 | 1.60×, 1.00× |
| services | 16.00–21.00, 23.00–28.00 | 1.60× |

Each window starts when the thing that causes it arrives: the panel's request
draws at 3.04 and the documents station starts at 3.30; the s4 mail task lands
at 17.8; the bundle goes up at 15.62 and the services bot works while it is up.
The s4 tasks are still being worked on through the night — the night beat says
"24/7, while you sleep", and three stations working in the dark is that line.

**The windows are sized to the module, not to the beat.** The first cut of this
round gave every station a short window (1.6× the module's own speed) and the
delivered plate measured **median frame difference 0.266 against v40's 0.457**:
four statues with their hands on their props, which is the opposite of what the
owner asked for. The long windows now run at 0.95–1.0× and two or three stations
are working at almost every moment.

**The heads are not gated.** A look is life, not pantomime, and a head frozen at
one angle for thirty seconds is a statue. The three glances at the hero
(4.10 / 9.30 / 13.70) are unchanged and are causal.

Measured with `hand_speed.py` on the emitted tracks (per-frame hand speed):

| | v40 | v41 |
|---|---|---|
| worst hand speed, landscape | 4.66 m/s | **4.32 m/s** |
| worst station arm | services −1 (4.66) | services −1 (4.32) |
| documents right arm, peak | 1.24 m/s | 1.66 m/s |
| media right arm, peak | 0.53 m/s | 0.82 m/s |

**What is still wrong.** The services bot's own arm still moves at up to 4.3 m/s
at a link reach — pre-existing (v40: 4.66) and not caused by the gating. The
documents and media right arms peak higher than in v40 (1.24 → 1.66, 0.53 →
0.82 m/s) because the windows start at a different module phase, so the same
fast authored move now lands on a different sample; `hand_speed.py` finds no
frame over 6× its neighbourhood on either. The
s6 beat (26.2–32.8) has all four stations idle; the page and the hero carry it,
and the last 1.1 s of the plate (31.7–32.8) is the stillest stretch in the film.

## 2. s6: the result, not a cable

The v40 cable from the services bot's hand to the CTA plate — and the fifth
link (`S6_LINK`) that aimed its arm at it — are **gone**. The critique's fault 1
was that the cable crossed the right worker's face and its antenna bead in the
portrait and ended on his mouth in the landscape; the brief's s6 line is
"the result arrives in the hand and flies to the plate; the line into empty sky
is replaced by this gesture".

One page, three acts, all visible, both ends nameable:

| | time | where (1920×1080, measured) |
|---|---|---|
| lift | 26.70 → 28.90 | out of the documents tray at (350, 1027), forward of the row at (368, 985) → (780, 961), into the hero's open left palm at **(760, 868)** |
| hold | 28.90 → 30.60 | in the palm, tilted back 9°, riding the hand to (782, 909) |
| release | 30.60 → 31.70 | up the left of the hero's head to the plate's bottom-left corner at **(798, 644)** |

- The page is 0.16 × 0.21 m (A4 at 1.4× the palm, 67 × 88 px at 6.6 m) and its
  edge rule is the brand teal, so it is not one more sheet in the documents
  station's cloud of floating paper.
- It goes **up first, then across, then down**: a straight-ish arc at chest
  height put it behind the code worker's head for a third of a second (seen on
  the first pass's stills). The carry line runs 0.28 m above the bench and
  0.7 m towards the lens, in front of the code worker's tablet.
- Measured screen speed of the page: 15 px/frame on the way out in the
  landscape, 18 px/frame in the portrait (the portrait's palm sits 540 px below
  the card, so its rise takes 1.0 s there against 0.58 s here), and 21 / 42
  px/frame on the release to the plate.
- The release is a vertical rise on the **left** of the hero's head (his head
  is x 843–1042, the antenna bead 945): a straight line from the palm to the
  plate's right end crossed his face — the same fault, one object later.
- **The services bot turns its head to watch it go** (the only head turn in s6,
  and it has its cause in frame).
- Star 5 no longer flares at 30.60: with the cable gone, a light coming on for
  no visible reason is the fault v38 named.

## 3. Nothing vanishes

The brief forbids an object that disappears without a trace. Two did:

- **the s2 task card** flew from the hero's hand to the media station at 4.60
  and shrank to a thousandth of its size in 0.35 s ("absorbed"). The media
  station's desk is 100 px from the bottom of the frame and behind its own bot,
  so there was nowhere for it to land that a viewer would see — that is why it
  was absorbed in the first place. **It is removed.** The s2 exchange does not
  need it: the panel's request draws at 3.04, the documents station starts work
  at 3.30, the digest arrives in the hero's hand at 9.18. One carrier per beat,
  and that carrier is the editor's card.
- **the s3 report** shrank in the hero's hand at 13.0–13.6. It now **rises into
  the s3 card** at 13.0–13.58 — exactly as the row «сводка.pdf 6 стр.» lands at
  13.15 — and is hidden behind the card's own fill. The shrink happens at
  13.58–14.30 where nothing can see it, so nothing pops when the card leaves at
  15.4.

## 4. One cable, not four

The critique's count at 18.60: "the far-right worker carries four to five
filaments from one hand ... one link is the motif, four is a bunch of wires".
Three were the s4 bundle, one was the s6 cable. The bundle keeps its anchor
nearest the hand (205 px, 37° off vertical); the other two stars stay in the
field as lights, unconnected. The services bot now holds one wire.

Side effect: its right arm falls 8 mm short of the single bundle's aim (the
three-cable aim averaged to a nearer point). The wire starts at the intended
point and the palm is 3 px from it — invisible, and reported by the rig's own
reach check.

## 5. What the editor needs from this round

1. **Re-point the four `src`s** to `mahbot-bots-vork41.mp4`,
   `-41b-vertical.mp4`, `-41n.mp4`, `-41bn-vertical.mp4`.
2. **The chip targets do not change** — the palm and `HAND_K` are untouched
   this round: (847, 986) / (1096, 984) / (845, 988) landscape,
   (428, 1669) / (650, 1672) / (425, 1673) portrait.
3. **The CTA plate is now the page's landing, not the cable's.** Landscape: the
   page lands at **(798, 644)** — the plate's bottom-left area, 79 px in from
   its left end. Portrait: **(330, 880)** — the plate's left edge, 66 px in
   (the right edge was tried first and the page's last metre ran inside the
   documents station's floating paper, one sheet among six). If the plate's
   rect changes (the critique's "one line, lift it to 590"), send me the new
   rect: the landing point is one number per cut.
4. **The s3 card's rect must contain the point the page flies into**:
   landscape (700, 600) — inside both the current card (486–739) and the
   critique's moved one (415–655); portrait (510, 800) — inside #acard at
   620–1010. If the card's box changes, this is the one number that must move
   with it, or the page will shrink in the open air instead of behind the card.
5. **The s2 card's arrival is the beat's carrier.** Nothing else in the plate
   carries the request in s2, so the card's flight into the palm (9.18–9.66)
   and its eight-frame rest are the exchange's step 1 and 2. Do not shorten it
   below the 0.24 s legs the critique asked for.
6. **The s4 chips are the carriers of s4.** The plate no longer has a 3D object
   in that beat, so the chips' flights are the only ones visible: their 0.36 s
   out and 0.24 s back are the whole of "it goes to the worker and comes back".
7. The night window is unchanged: **21.7 → 26.6** with
   `night.currentTime = filmTime − 21.7`; `currentTime = filmTime`; no mirror.

## 6. The delivered plates

| file | spec | size |
|---|---|---|
| `generated/mahbot-bots-vork41.mp4` | 1920×1080, 30 fps, 1200 frames, 40.000 s | 18.9 MB |
| `generated/mahbot-bots-vork41b-vertical.mp4` | 1080×1920, 1200 frames, 40.000 s | 19.8 MB |
| `generated/mahbot-bots-vork41n.mp4` | 1920×1080, 147 frames, 4.900 s — the plate **21.7 → 26.6** | 2.2 MB |
| `generated/mahbot-bots-vork41bn-vertical.mp4` | 1080×1920, 147 frames, 4.900 s | 2.4 MB |

Posters in `assets/promo-bots/`: `poster-v41.png` (3.40), `poster-v41-s6.png`
(31.40 — the page on its way to the plate), `poster-v41b-vertical.png` (17.30),
`poster-v41-s5-night.png` and `-vertical` (24.0).

Measured on the delivered files (480×270 grey pass, frame-to-frame mean |Δ|):

| | v40 | v41 |
|---|---|---|
| landscape mean luma | 61.09 | **62.73** |
| landscape diff median / p99 / max | 0.457 / 0.875 / 1.004 | **0.334 / 0.887 / 1.034** (max at 260) |
| portrait mean | 78.91 | **80.62** |
| portrait diff median / p99 / max | 0.695 / 1.647 / 1.885 | **0.542 / 1.433 / 1.675** (max at 558) |
| night landscape / portrait | 38.30 / 50.27 | **38.27 / 50.23** |
| night ÷ day | 0.627 / 0.637 | **0.610 / 0.623** |

The mean is 2 % up on both cuts: vork 0.6.3's `std/final` picks lights per
sample when a scene has more than eight analytic lights, and this one has
eighteen — the same picture, a different estimator. The night ratio moved
0.627 → 0.610 because the night plate has three stations working through it
now and the day plate's brightness is unchanged.

**The median difference is the round's honest cost.** 0.457 → 0.334: the row is
quieter than v40 because four workers no longer perform continuously. The
windows are sized to keep two or three of them working at almost every moment,
but a worker holding its hands still between tasks moves less than a worker
running a pantomime. The longest stretch under |Δ| 0.45 inside the film is
**3.83 s, ending at 31.17** — the s6 hold, where the hero stands with the page
in his hand under the CTA. In v40 it was 2.13 s in the night.

## 7. Still wrong, honestly

- The gating makes the row *quieter*: media and code work once each, and
  between windows four bots stand with their hands on their props. It reads as
  a workshop at rest, not a workshop in motion — the owner asked for more life,
  and this trades life for causation.
- The s6 page crosses the documents station's floating sheets at 27.5–27.9 and
  the code worker's tablet at 28.3–28.5. It is in front of both, but it is a
  busy path.
- The media station's whole set (canvas, gate, console) sits in the bottom
  100 px of the frame, which is why the s2 card had no home and why a task
  "delivered to media" can never be shown landing.
- The palm is still two blocks and a thenar; at 92 px it reads as a mitt.
- Depth of field is still a weak cue (0.75 m of stage behind the hero), and
  f/2.2 still refuses a few frames, which are re-rendered at f/2.8 and spliced.

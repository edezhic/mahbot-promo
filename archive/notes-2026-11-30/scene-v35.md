# Scene and movement — v35 (the plate the film plays on)

My part: the 3D scene in `assets/promo-bots/build_scene.py`, and the two plates
re-shot from it. The critique's three faults, plus the four smaller 3D items it
put on me. Text, montage and timing are not mine and are untouched.

Everything below is measured on the emitted scene or on the delivered files, not
asserted.

## 1. The link ends on the antenna bead — in both cuts, both events

**What was wrong.** Measured on the delivered v33 film at 6.5: the down leg ran
from the window (975, 607) to his right palm and crossed the media worker's face
at x 1138 for y 883. His eyes are at 1158 and 1190, so the line passed 20 px from
the left eye's centre and 12 px from its edge, with the bloom of a 6 mm hairline
on his cheek. v34 moved only the portrait and named the asymmetry as a cost.

**Why the bead is the only answer.** There is no long clean leg in the landscape.
The window point sits 100 px above the hero's crown; his head is 180 px across
and 180 tall. Every line from the window to a point on him either crosses his own
face or has to pass x 1100 at eye height — which is the media worker's head
(1151-1267). The bead is the one point under the window with clear air in both
cuts.

**The fix.** One anchor, one grammar, in both cuts and for both events:
`link_pt()` returns the bead. Two consequences that had to be handled:

- **The bead is a moving target.** It is on a 0.25 m mast, and the head pitches
  0.20 rad during the nod, which swings the bead 0.07 m = 27 px. The first still
  of this pass showed the thread hanging in the air with a 27 px gap to the bead
  it was supposed to be plugged into. So the head's key tables and their sampler
  moved above the link block, and `bead_pt(t)` asks the same function that emits
  the head track.
- **26 px of visible hairline is not an event.** The bead now has its own
  material (`ASSIST_TIP`, identical to `ANTENNA` until driven) and flares +2.55
  luminance at 3.42 and 6.56, so each link has a light on his body even when the
  thread is short.

**The cost, named.** The landscape's 600 px line is gone. The film no longer
draws "his answer leaves his hand"; it draws "the window is wired to the part of
him that receives", which is what the portrait has said since v34. The hand
traffic is carried by the two packets (`reqDown` lands in his hand at 2.98,
`ansUp` leaves it at 8.16), and that is a weaker picture than the long thread
was. I judged the eye more important than the line.

## 2. The take

**What was wrong.** In the v34 scene `arm_assist_-1` rotation is byte-identical
from 16.40 to 18.30 — 57 frames, one value — straight across all three arrivals.
The palm hold v31 built to catch the chips was a static pose; the fingers closed
20 px and nothing else moved until 18.33, after the third chip was home.

**The fix.** The hold stays (the chips need a still palm) and a take is layered
on top of it, once per arrival, on the receiving hand:

| offset | what |
|---|---|
| +0 frames | forearm rotates up 0.10 rad over 4 frames |
| +2 frames | fingers close over 3 (GRIP_EVENTS moves from +1 to +2 so the close starts after the chip has stopped) |
| +3 frames | upper arm follows, 0.045 rad, so the lift is a chain and not a hinge |
| +2 frames | head tips 0.075 rad toward the hand, summed so two overlapping takes cancel through the middle instead of flipping the sign in one frame |
| +8 frames | everything eases back over 8 |

The hand rises **24 px** and returns; the wrist comes 7 px toward camera. The
layer is **zero at every arrival**, so the three protected palm coordinates do
not move by a pixel — what moves is the hand *after* the chip has landed, which
is what "he took it" means. Measured on the emitted keys, no single frame
changes the hand's speed by more than 0.26 m/s and the move starts and ends at
rest.

## 3. The bundle — connections as a condition, not an event

**What was wrong.** One bright wire from the hand to a bead, on screen 0.6 s of a
6.4 s beat: at 18.75 a 265 px rod, at 17.0 and 19.5 nothing at all.

**The fix.** s4 is now the beat where the integrations bot is *plugged in*. Three
cables from a raised right hand to three stars, standing for the whole beat
(15.62 → 21.58), each ending on a star that is already in the plate, each bowed
12-20 px (`grow_arc`, new: a quadratic bow along the ribbon's own width axis), and
each twitching for 3 frames when he clamps it (17.30 / 18.05 / 18.80). The hand
is raised at 15.6 and held; the cables are anchored to it by a translation track
that follows the hand's own bob, because a wire whose near end is a fixed point in
the room is a wire the bot is not holding.

The five single connections in the other beats are bowed too — the rigid rod was
a property of the primitive, not of the beat.

**The stars.** 0.022-0.030 m → 0.0055-0.0079 m, i.e. 2-4 px at 9-15 m, and the
contact flash is a third of what it was. The critique's "a dot bigger than any
star in the frame" was a 12 px sphere going from 0.75 to 3.10 plus a 3.20 flash.

## 4. The four smaller 3D items

- **The smile bends.** The mouth is three pieces; the two ends roll up 0.60 rad
  about their inner ends, which lifts each corner 2 px — the critique's number.
  Five faces, each with its own two moments, none inside 21.5-26.9 (the night
  window has to stay frame-identical to the day).
- **Brows.** One static tilt per worker, 1.7-3.2°, so five identical faces stop
  being five copies of one machine. No track, no cost.
- **Roughness.** Three shells — head 0.30 / 0.42 metal, torso 0.44 / 0.20, arm
  0.34 / 0.34 — where v34 had one on everything. Same base colour to the last
  decimal, so the design does not change.
- **The floor.** Eight rough patches on the bench, four stepped sizes each, so
  the mirror breaks up where a light's reflection crosses them. First attempt
  used three steps from 0.52 and read as three hard-edged OVALS on the floor;
  this one starts at 0.245 (the bench is 0.22) and the edge is a gradient.
- **The light leak.** Not the compositor: setting `rimLeft` to 0 W drops the
  bottom-left corner from RGB (79,153,138) to (32,34,46) and moves nothing else.
  The cool rim is now a mirrored pair (the plate is flipped at every cut, so an
  asymmetric corner teleports) and sits 3.2 m up with a 3.2 m source. Measured
  corners: **(34,61,61) left, (31,69,64) right**, against (79,153,138) / (26,30,38).

## 5. Measured on the delivered files

**Landscape plate** (`mahbot-bots-vork35.mp4`, 1920x1080, 1200 frames, 40.000 s):
mean luma **59.99** against v34's 57.68 (+4 %: the cool rim is now a pair at
760 W instead of one at 620, and the bench carries eight rough patches). Beat
means **59.83 / 60.47 / 59.84 / 60.06 / 60.14 / 59.61 / 60.10 / 59.87** — the
frame is even, which is what the critique asked of the light.

**Frame difference** at 480x270: median **0.502** (v34 0.473), p99 1.100, max
1.512. The max is the chunk join, not a content step: the seven joins read
1.42-1.51 because each 5 s chunk is encoded independently and its first frame is
an I-frame. v34's file has the same signature at its own joins (0.84 against a
0.47 median); mine is larger because the chunks are half as long, so there are
seven of them instead of three. The per-frame MEANS are continuous across every
join — no join appears in the top eight mean steps.

**The link at 6.5.** The only bright thin runs between y 640 and 900 are at
**(969, 650)** and **(962, 680)** — above his crown, going to the bead. The media
worker's eyes are at 1158 and 1190, y 883, so the nearest point of the hairline
is **230 px** from the nearest eye. In v33 it was 12 px, and the line crossed his
cheek.

**The bead flare is weak and I am not going to pretend otherwise.** Measured in a
34x27 box round the bead, mean over pixels above 120: **209.2 at 6.00 → 215.7 at
6.55 → 218.4 at 6.70 → 213.3 at 7.20**. That is +6 to +9 on an already bright
ball; it reads as a pulse at 1:1 but it is not the event the long thread was.

**The take.** On the emitted keys the wrist rises **24 px** and returns (side -1:
977 at 17.28, 954 at 17.51, 977 at 17.85). On the delivered frame the visible
fingertip lifts **11 px** (994 at 17.72 → 983 at 18.00 for the right hand), because
the forearm rotates about the elbow and the hand is 20 px against the torso. The
fingers close on the same frames. No single frame changes the hand's speed by
more than 0.26 m/s, and the move starts and ends at rest.

**The bundle.** Bright pixels in the net-bot's box (1600-1900 x 340-900, threshold
110): **8298 at 14.0** (no cables) → 12952 at 16.5 → **13037 at 17.0** → 12766 at
17.5 → **12781 at 18.0** → 12393 at 18.9 → **12040 at 19.5** → 11801 at 20.5 →
11879 at 21.2 → 9129 at 21.9. Three cables stand for the whole beat; v34 had
nothing at 17.0 and 19.5.

**The smile.** Pulled from the delivered file: the mouth is a flat slot at 2.60
and a slot with both corners up at 3.95. It reads at 1:1.

**The corners.** (34,61,61) left and (31,69,64) right at the bottom edge, against
(79,153,138) / (26,30,38) before — a 2.4x reduction and symmetric.


**Portrait plate** (`mahbot-bots-vork35b-vertical.mp4`, 1080x1920, 1200 frames,
40.000 s): mean luma **76.89** against v34's 76.98 — the portrait's level is
unchanged, because its rim energy is set by a layout override and the bench
patches sit mostly outside its tighter frame. Beat means 77.09 / 77.24 / 76.85 /
76.84 / 77.14 / 76.26 / 76.87 / 76.87. Adjacent diff median 0.698 (v34 0.692),
max 1.805 at a chunk join.

**Nights.** Landscape 39.29 (day 59.99, ratio 0.655), portrait 49.85 (day 76.89,
ratio 0.648) — the same ratio the day/night pair had in v33 and v34, so the s5
beat is exactly as dark as it was. Both night clips start at plate time 21.7:
frame 0 of `bots-v35-night.mp4` differs from a still of the night scene at 21.7
by **250/65536** and from a still at 0.0 by **1556**; the portrait's by 411
against a 21.7 still. (I rendered the first attempt at frames 0-146 and caught
it with this test — it would have cut into the wrong four seconds of the film.)

**Files**

| file | spec |
|---|---|
| `generated/mahbot-bots-vork35.mp4` | 1920x1080, 30 fps, 1200 fr, 40.000 s, 42.9 MB |
| `generated/mahbot-bots-vork35n.mp4` | 1920x1080, 147 fr, 4.900 s — plate 21.7 → 26.6 |
| `generated/mahbot-bots-vork35b-vertical.mp4` | 1080x1920, 1200 fr, 40.000 s, 46.7 MB |
| `generated/mahbot-bots-vork35bn-vertical.mp4` | 1080x1920, 147 fr, 4.900 s |

Copied into the film's assets as `bots-v35.mp4`, `bots-v35-vertical.mp4`,
`bots-v35-night.mp4`, `bots-v35-night-vertical.mp4`. Posters:
`assets/promo-bots/poster-v35.png` and `poster-v35b-vertical.png`, both at 3.42.

**Still wrong**

- The landscape has lost its one long connection line (see 1). What is left is a
  26 px plug and two packets. I judged an eye more important than a line, but it
  is a loss and the critic may weigh it differently.
- The bead's flare is +6..+9 luma on an already bright ball. It reads, barely.
- The four workers still repeat their 8 s module four or five times.
- The hands are 20 px and a grip is a 13 px change; the take moves the wrist
  24 px, of which only ~11 px is visible as the hand.
- Depth of field is still off — the engine refuses frames on the DOF path with
  this camera drift (named since v32, unchanged).
- The bench patches are a flat-disc trick, not a texture. Under a harder light
  they would read as rings; under this one they read as wear.
- The cool rim pair is a compromise: the corner leak is 2.4x dimmer and
  symmetric, but the corners are still the brightest thing at the bottom edge.

## 6. What the editor has to do

**1. Point ALL FOUR `src`s at the new plates** — `bots-v35.mp4`,
`bots-v35-vertical.mp4`, `bots-v35-night.mp4`, `bots-v35-night-vertical.mp4`.
Including both nights: the room changed (bench patches, the cool rim pair, three
shell roughnesses, five smiling mouths), so the v33 night clips no longer match
the day and the cut at 21.8 would jump. The night window is unchanged:
`night.currentTime = filmTime − 21.7`, plate time 21.7 → 26.6.

**2. `currentTime = filmTime`.** No offsets, no rotation, no mirror. Unchanged.

**3. The link's TOP end has not moved.** It is still the window point — (970, 607)
landscape, (572, 1038) portrait — so the panel must still cover it (bottom edge
642 landscape, 1062-1082 portrait). If the panel moves again, tell me.

**4. The link's BOTTOM end HAS moved.** It is now the antenna bead — (965, 668)
landscape, (546, 1129) portrait — and not a palm. Nothing in the HTML lands
there, so do not retime the digest's flight for it: the digest is the panel's own
object and the plate's thread is the connection, not the carrier.

**5. The palms at the three arrivals are unchanged, but the hand now LIFTS after
each one.** The take is zero at the arrival and peaks 8 frames later, so a chip
that holds in the palm for 15 frames has to ride it or be released. Measured on
the plate (screen px, landscape):

| | +0 | +4 | +8 | +12 | +16 |
|---|---|---|---|---|---|
| 17.28, the palm at x 846 | (846,977) | (846,961) | (845,953) | (845,962) | (845,975) |
| 17.72, the palm at x 1096 | (1096,975) | (1095,959) | (1095,951) | (1094,959) | (1094,974) |
| 18.16, the palm at x 844 | (844,979) | (843,963) | (842,954) | (839,959) | (834,971) |

Portrait: the same shape, 2x the amplitude — (427,1658) → (426,1616) → (426,1655)
for 17.28, (649,1660) → (649,1622) → (650,1659) for 17.72, (424,1662) →
(416,1618) → (367,1644) for 18.16.

**6. The finger close moved one frame later:** 17.347 / 17.787 / 18.227, was
17.32 / 17.76 / 18.20. The badge pulses with it.

**7. New in frame: the integrations bot holds three cables in s4.** His right
hand is up at (1741, 851) landscape from 15.6 to 21.6, with three bowed cables
running to the top right of the frame. Nothing in the HTML was there before; if
something is now, check it. In the portrait the hand is at (1054, 1309) and the
cables run up the right edge, x 991-1073 — inside the film's thumb zone.

**8. The stars are now 2-4 px, not 12.** If anything assumed a star's size or
drew a bead at the end of a wire, it is now wrong.

**9. Do not re-time the CTA.** The smile at 27.30 is 0.2 s after the palm opens at
27.2; the head lift peaks 30.04.




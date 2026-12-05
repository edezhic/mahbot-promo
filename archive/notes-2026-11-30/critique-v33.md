# Critique — v33 (32.8 s, six beats, five cuts)

Watched `generated/mahbot-promo-v33-1920x1080.mp4` and `-1080x1920.mp4` (984 frames, 30 fps, 32.800 s). Per-frame luma and frame-difference at 480×270 / 270×480; head crops at 2–4× and 6× through every beat; hand crops at 17.24–17.94; the panel↔hero filament at 6.5 in both cuts at 3×; eye-centroid tracking at 3.2–3.7 and 6.1–6.9; audio envelope at 10 ms; the source tracks in `shot1080.json` (244 tracks) read directly for what the picture cannot show. Judged against `ad-brief.md`, `copy-v32.md`, `critique-v31.md` (its «не трогать» carried) and the owner's six points.

**The pair is one plate behind the round.** `index.html` points at `bots-v33*.mp4`; the designer's `bots-v34*.mp4` (17:07) carries the 44 blinks, the smile and the portrait link that ends on the bead — none of it is in these renders. Verified, not assumed: the v34 JSON keys a blink at 4.62, and in the delivered frame the eye's bright-pixel count across 4.50→4.80 is flat (763 → 776, no dip). So the owner will watch a film without the round's own liveliness work, and with the portrait filament still crossing a worker's visor. Repointing four `src`s is not a fix to any fault below — it is the price of being allowed to judge them.

## The three faults that must be fixed next

### 1. The film's only connection line is drawn across a background robot's eyes — in both cuts

The panel↔hero filament is the whole new grammar of the round: with the top node gone it is the only thing that says the answer comes *through* him. At **6.5 in the horizontal** it runs from the panel's bottom (≈975, 607) to his right palm (≈1219, 947) and passes **between the media worker's eyes** — his left eye is at (1158, 867), his right at (1190, 873), and the line crosses x ≈ 1176 at that height: 18 px from one centre, 14 px from the other, inside one eye-radius of each. At **6.5 in the portrait** the same line crosses the same worker's head at ≈(720, 1340), over his temple and visor edge. The designer's note records the landscape as clean ("crosses nothing"); it does not, and that is why v34 fixed only the portrait. A 1 px bright line through a face is the loudest thing in a dark frame, and it lands in the beat that is supposed to explain the product. R9's principle (nothing on a face), and the class of error the chain closed twice on the hero himself.

**Fix:** end the link on the antenna bead in **both** cuts, as v34 already does in the portrait (the bead is the one point under the window with clear air), or route it behind the hero's near shoulder so the palm connection is implied rather than drawn. Do not simply dim it — a dimmer scratch is still a scratch.

### 2. The hero's body is dead exactly when three files land in it — the arm is frozen 1.9 s, the fingers close 20 px

In the source, `arm_assist_-1` rotation is **byte-identical from 16.40 to 18.30** — 57 frames, one value, `[-0.57, 0.16]` — straight across all three takes (17.28 / 17.72 / 18.16). The only motion in the hand over that window is the body's own 2 mm rise and 1.1° lean: R12's floor, not a reaction. The fingers do close, at 17.50, by **0.017 scene units (≈20 px)** — a grip a viewer cannot see, and the same gesture the last two critiques could not find. The beat's one arm move starts at **18.33**, 0.17 s *after* the third file is already home, and runs to 19.00: the reaction arrives after the event it belongs to. Over the whole film the hero's arm accumulates **7.69** of total rotation against **49.6 / 66.7 / 98.5 / 105.7** for the four workers behind him — the protagonist is the least animated body in his own film. R12, R13 (fingers 2 frames after contact, head lags 3–4), and the owner's points 2 and 5 verbatim: he is the contact point and nothing about the contact reaches his body.

**Fix:** un-freeze 16.40–18.30. On each arrival: forearm lifts 0.10 rad over 4 frames, hand closes over 3 frames starting 2 frames after the chip stops, elbow follows 3 frames later, head tips 8 px toward the hand, and the shoulder eases back over 8. One take, repeated three times with the plate's own offsets — that is what makes "he took it" a fact instead of a caption.

### 3. The integrator's connection to the stars is a single rigid rod, on screen for 0.6 s of a 6.4 s beat

At **18.75** there is one bright wire from his hand (≈1713, 870) to a bead at (≈1814, 627): straight, 265 px, ending in a dot bigger than any star in the frame. At **17.0 and 19.5** — the same crop — there is nothing at all. So the owner's point 6 is delivered as a 0.6 s fishing rod rather than as a robot wired to the sky: it reads as a pointer he is holding, the bead reads as a lure, and for 90 % of the beat that is about connections the frame shows no connection. The six wires exist in the scene; they are not held long enough or dim enough to read as a state.

**Fix:** three wires, up for the whole beat, each ending on a star already in the plate (2–3 px, no bead of its own), a 12–20 px bow so they are not ruler-straight, and a 3-frame twitch when he grips. Connections should be a condition of the room, not an event.

## Smaller faults

**Copy**
- s4 opens on three empty boxes: "inbox / quote / deck" with an icon, and nothing else for 2.4 s (15.4–17.8); "12 replies" and "8 slides" only land at 19.58 and 19.14. Two of the beat's three cards are category nouns for two thirds of their life. R7: a count with no comparison.
- The HUD "MAHBOT" (top-left) and the panel bar "MahBot" are on screen together for the whole of s2 (3.0–10.0) — two wordmarks, one frame. R10.
- "And the report?" asks at 6.60 and s3 answers *when* (08:00), never *what* — the loop's second turn is a schedule, not a report. The document row at 13.15 is the only thing that pays it.
- s4 still 89 characters / 15 blocks against R6's 60 / 2; s6's tagline is 6 words against R5's 5 — both already named by the copy owner, neither re-litigated here.

**3D**
- Faces read neutral, not livelier: the brow is a straight dark bar and the mouth a flat 3 px capsule. v34's smile widens the slot by 24 % in x — that will not read as a smile; the ends have to lift (bend the slot, 2 px at each corner).
- One roughness on every part of every bot (head, torso, arm all the same shell) — R16's "no two adjacent parts on the same roughness" fails; nothing catches a highlight except the visor glass.
- The chip at 0.55 is 77×25 px (43×14 at 1080 delivery) and its two content lines are 2 px; the three chips differ only by a 12 px icon, so "the file" is a dark lozenge. In the palm it lies across the forearm and the fingers stay behind it.
- In the portrait the chip **teleports**: it fades out at the antenna bead at 17.06 and is set into the palm at 17.14 at 0.40 scale — 530 px with nothing on screen between.
- The avatar slot above "Still warm." is an empty teal-outlined square. Leaving it blank was the copy owner's call; on screen it reads as a failed image load, not as a design.
- s1 has a teal vertical band on the left edge (x 0–8, y 400–1080 at 0.0) that no other edge has — a glow layer's cut, reads as a light leak.
- The floor is a mirror with no roughness breakup under the bots; the two dark pools are the only texture in the lower third.

**Montage**
- The film fades to black over 1.2 s from 31.49 (`#black`, power2.in): the CTA is at ~40 % for its last second and the final frame is luma **16**. The loop point is black, and the one instruction the film ends on is the dimmest text in it.
- 25.8 is a single-frame **+12.0 (h) / +19.4 (v)** luma step — the largest one-frame change in the film, at a cut, with no impact sound on the light itself (the impact is there, the picture jumps under it).
- 21.8's night ramp is 4 frames in the horizontal but 3 in the vertical with a −7.4 jump in the middle: the same effect, twice as violent in the cut that matters.
- 19.6–21.1 (1.5 s) has nothing new after the last tick, then the cards leave — inside R3, but it is the beat's longest still.
- The vertical's card stack ends at exactly x 900 (120 + 780), the rail line, with zero margin.

## What is good and must not be touched

The top node is gone and the sky is clean; the light held (beat means 58.7 / 61.1 / 59.8 / 61.3 / 52.5 / 61.1 — the scene did not go dark). The seam, the measured palms, the panel lifted 30 px in the portrait (77 px of air above the bead), the chip's **15-frame hold at 0.55** and the **0.36 s** hand-off, the three staggered takes 17.28 / 17.72 / 18.16 and the returns 18.26 / 18.70 / 19.14, the 0.12 s absorption, `#pulse`, the 55 px return bow, the composer's focus ring with "And the report?" at 6.60 — the best new idea in the round, because it makes the cut at 10.0 a question and an answer. "Still warm." kills the old echo and gives him a voice; keep it. The five hard cuts with no device, and the sound: impacts at +0.00 on 3.0 / 10.0 / 15.4 / 21.8 / 25.8, foley at all three hand-offs. The vertical's stack inside x 120–900, y 310–950.

## Verdict

**Horizontal — 8.9/10** (v31 8.8). The cleanest plate of the series: no lamp, no fan, no seam, and the chip finally rests in a palm for half a second. It is held back by one thing — the protagonist's body is frozen for the 1.9 s in which his three files arrive, and the film's only connection line is drawn across another robot's eyes. **Single change: give him the take** (fault 2). It fixes the beat the owner named twice and costs one track.

**Vertical — 8.5/10** (v31 8.5). The panel now clears the bead, the stack clears the rail, and the composer reads better here than in the horizontal. It is held back by the file's journey: into the antenna, gone for four frames, popping into a palm — and by the same filament cutting a worker's face. **Single change: one continuous leg from the stack to the palm, ending on the bead, with the chip carried rather than re-set** (v34's plate already moves the link; carry the chip the same way).

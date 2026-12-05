# Critique — v35 (32.8 s, six beats, five cuts)

Watched `generated/mahbot-promo-v35-1920x1080.mp4` and `-1080x1920.mp4` (984 frames, 30 fps). Per-frame luma and frame difference at 480×270 / 270×480; the link at 6.5 measured pixel by pixel in both cuts; a 110×80 box on the hero's receiving hand at 16.2–18.6 for the take, in v33 and v35 side by side; the chip's top edge tracked frame by frame at x 795–905; the net-bot box at 16.0/17.3/18.8/20.0/21.0/21.6; faces at 2.60 and 3.95; audio at 10 ms; the card stack at 17.0–17.8; `index.html` / `index-vertical.html` read for what the picture cannot show. Judged against `ad-brief.md`, `scene-v35.md`, `critique-v33.md`.

**The plate is v35 in both compositions** — four `src`s repointed, both nights included, `currentTime = filmTime`. Verified, not assumed: the room changed (three roughnesses, the rim pair, the bench patches) and the s5 beat is the v35 night render.

## The three faults that must be fixed next

### 1. s4 opens on three empty boxes and stays empty for 3.2 s — the beat's largest objects say one word each

At **15.4** the horizontal shows three **270 × 145 px** boxes carrying "inbox", "quote", "deck" and ~110 px of dark below each label. The quote table starts at **17.3**, the first number ("12 replies") lands at **18.6**, "8 slides" at **~19.1** — so for **3.2 s of the beat's 5.5** the biggest thing in the frame is three empty trays, and the card that carries the beat's claim is a bare label for 4.2 s. v33 had the same fault (its count landed at 19.0); this round moved it **0.4 s**, not the 1.4 s the beat needs. The editor's note says the cards cannot carry a result before the work is done — true, and beside the point: the quote card already solves this with *geometry* (a cell pops in on one frame, the fill is always full), and the same skeleton on the other two would mean no empty state ever exists. R7 (a number gets a comparison, not a label — here there is no number at all) and R2 (the beat's one idea is invisible for most of it).

**Fix:** give all three cards the quote table's own trick at 15.4 — the label plus 2–3 filled cell bars that are replaced by the figure when it lands — or start the cards at 16.4 so the empty state is 1.0 s. Do not move the counts later.

### 2. The film's connection line is now a 10 px speck, and the new cables end behind a card

Measured on the delivered horizontal at **6.5**, pixel by pixel in the column x 940–1010: the panel's bottom edge is at **y 640**, the antenna bead's top at **y 654**, and the only thread between them is **10 px of 1–2 px line at luma 71–78** (y 644–652) against a 20-luma shadow. The 600 px line v33 had is gone; at 1080p delivery that is a speck you cannot read as "the answer comes through him", in the beat that has to explain the product. The portrait is the designer's own 47–67 px — also a stub. The same system fails at its far end: in s3 at **12.7** a single hair runs 142 px from a bead in the sky down to the report card's rounded corner and is cut off there (it reads as a scratch on the lens), and in s4 **two of the three new cables** end on the "deck" card's bottom edge, hidden from 15.4 to 20.9 — only when the cards leave at 20.92 do their ends appear. R2: the beat's idea is "connected", and the picture shows three strings tied to a floating card.

**Fix:** anchor the link's top end at the panel's **bottom-left corner** (x ≈ 300, y 640) instead of the window point and run it to the bead — 665 px at y ≈ 655, above the media worker's head (which starts at y 740), clear of every face. And move the s4 cable anchors to stars that are not behind the stack (sky above y 300, left of the deck card).

### 3. The HUD wordmark is back in s1, beside the 190 px title — two names, 2.26 s

The top-left box reads **YMAX 86 at 1.5, 88 at 2.5** (the "MAHBOT" label) while the title "MahBot" is on screen: two wordmarks from 0.60 to 2.86. v33's s1 was clean at the same frames (empty box) — this is a regression created by the s2 fix, and the comment above the tween says the opposite of what the tween does: *"R10: in scenes 1 and 6 a large wordmark is in frame — the service label leaves"*, then `tl.to("#hud .l", { opacity: 1 }, 0.60)`. R10, which the brief calls unshippable. The s2 fix itself works: **3.2 / 6.0 / 8.0 read 60 / 59 / 60** — plate, not label.

**Fix:** leave `#hud .l` at opacity 0 until **10.06** and delete the 0.60 tween and the 2.86 stand-down. The label belongs to s3–s5 only: in s1 the title carries the name, in s2 the panel does.

## Smaller faults

**Copy**
- s4 is still 89 characters / 15 blocks against R6's 60 / 2; the quote table is four rows of figures with no unit and no comparison ("128 4xx" against what?) — R7. The copy owner's, named, not re-litigated.
- "And the report?" at 6.60 still gets a schedule (08:00) as its answer in s3, not a report; the loop's second turn is a *when*. Copy owner's; the editor's refusal to invent text is right, the fault stands.
- The avatar slot above "Still warm." is still an empty teal-outlined square at 6.5 — on screen it reads as a failed image load. Assigned to the scene this round and fixed by nobody; it is a DOM element, so it is the editor's.
- s6's tagline is 6 words against R5's 5 ("say the word — he's on it").

**3D**
- The chip is 77 × 23 px at 0.55 against a ~20 px hand, and at 17.28–17.42 its top sits at **y 967** while the fingers are at **919–975** — it hangs *below* the palm. The hand now closes; it closes on air beside a card. This is the last thing between the take and "he took it".
- The take is 24 px at the wrist, of which ~11 px is visible at the fingertips, and the grip is 13 px. Real (see below) but at the floor of perception — the strongest evidence is the chip's ride, not the hand.
- The s3 hair has a bead at its top and nothing at its bottom; one of the five single connections reads as a scratch.
- Two of the three s4 cables cross in an X within 40 px of the hand; three lines from one point read as a tassel, not as wiring.
- The smile reads (flat slot at 2.60, corners up at 3.95), but the brow is unchanged on every face — a straight dark bar with a kink at the centre that reads as a frown, most of all on the hero. The owner's "livelier" is carried by the brow, not the mouth.
- Depth of field is still off: the far rank is as sharp as the hero. R17, named since v32, unchanged.
- The right edge carries a bright teal glow at mid-height (x 1880–1920, y 850–1080 at 6.5; the same at 23.8) — brighter than the left edge and the loudest thing at the frame's border. The left leak was fixed; the right one is now the one that pulls the eye.

**Montage**
- The take has no sound. The grip peaks at **17.47 / 17.80 / 18.33** and the bed's 10 ms envelope there is **2954 / 1765 / 6419** against **8402 / 6959 / 6789** at the arrivals: the new visible hand action lands in the beat's quietest windows, 6 frames after the foley. R20 wants one within ±2.
- The 21.8 cut has no step left because the night starts **at 21.70, three frames before it**: the last frames of s4 darken 66.2 → 64.4 → 59.6 before the cut (portrait 77.4 → 75.0 → 68.7), and the cut itself lands mid-fade with no diff at 21.80. It reads as "the lights go down, then the picture changes".
- The portrait's s5 is **5.4 luma lighter** than v33 (62.1 against 56.7): the grade step was removed to soften the cut, and "while you sleep" now sits on a room only 15 % darker than the day.
- 25.8 is the weakest cut in the film (diff **8.0 h / 12.1 v** against 15.5 at 2.93) because the light ramps across it, and the portrait dips **−2.6** first, so s6 opens darker than s5's last frame.
- 10.0 in the portrait is still the softest cut (diff **3.00**): dark card on dark sky, both sides.
- s4's longest still is 1.34 s (19.58–20.92); the extra breath at 19.80 is a 0.93 event against a 0.53 median — it marks the end, it does not fill it.
- The cards leave over 0.72 s from 20.92, so the beat's last 1.5 s is three ghosts fading, and the last one reaches opacity 0 exactly on the cut frame.

## What is good and must not be touched

**The round's three fixes are real and measured.** The eye crossing is gone — at 6.5 the thread ends on the bead and no line touches the media worker's face in either cut. The take exists: in the same 110×80 box on the receiving hand the frame difference now peaks **11.36 / 11.40 / 10.30** at 17.47 / 17.80 / 18.33 where v33 read **0.47 / 0.45 / 2.22** — 5–25× the old motion, peaking eight frames after each arrival and starting and ending at rest (R11 holds). The chip rides it: its top goes **967 → 943 → 967**, a 24 px lift and return. The cables stand the whole beat (bright pixels in the net-bot box 12 952 at 16.5 → 13 037 at 17.0 → 11 879 at 21.2, against 8 298 at 14.0). The smile reads. The floor now has wear instead of a mirror.

**Also keep:** the s2 single-wordmark fix (3.0–10.0 clean); the fade — CTA at full strength 1.6 s, last frame effectively black (YMAX 35, RGB ~5) instead of v33's luma 16; the vertical's 21.8 grade step removed; all five impacts on their cut frames (5774 / 6912 / 16452 / 9777 / 5918) and the three arrival foleys; the plate's light (beat means 59.6 / 63.2 / 61.0 / 63.1 / 54.0 / 63.8, within 3 of v33); the seam; the measured palms; the 15-frame hold at 0.55; the 0.36 s hand-off; the three staggered arrivals and their returns; the composer's focus ring with "And the report?" at 6.60; "Still warm."; the vertical's stack inside x 120–900; the portrait's chip path (bead → behind the head → chest → hand, one fall, no re-set); everything v33 listed as untouchable that still stands.

## Verdict

**Horizontal — 9.0/10** (v33 8.9). The best plate of the series and the first time the hero's body answers a file: the arm moves, the chip rides it, the eye is clear, the room has three surfaces and wear. It is held back by the two things the round did not finish — the beat's three cards are empty for 3.2 s, and the connection it was meant to draw is now a 10 px speck, with two of its three new cables hidden behind a card. **Single change: fill the three cards from the first frame with the quote table's own cell geometry**, so s4 never shows an empty box.

**Vertical — 8.5/10** (v33 8.5). The chip's fall is continuous, the panel clears the bead, the stack is inside the rail, and the composer reads better here than in the horizontal. It is held back by where the new work landed: the three cables run up **x ≈ 940–1070** (the designer measures 991–1073) — inside the TikTok action rail — so the beat's new content is under a thumb, and the night is 5.4 luma lighter than it was. **Single change: move the cable anchors left of x 900** (stars in the sky above the stack), so the portrait's connection is not the one thing the platform covers.

# Critique — v39a (2026-11-29)

Watched `generated/mahbot-promo-v39a-1920x1080.mp4` and `-1080x1920.mp4` (32.800 s, 984 frames, 30 fps, both), read both compositions, and measured on the delivered frames: cut diffs and luma steps on a 480×270 grey pass, the s3 card's bottom edge frame by frame, the s2 chip's bbox frame by frame, the s6 cable's cross-section and both endpoints, and per-frame peaks of the 48 kHz stream. Both files are the v39 plate (`bots-v39*`, night 21.7–26.6, `currentTime = filmTime`) — checked against the frames, not the note.

## 1. The three faults that must be fixed next

**1. The last image of the film carries a line to nowhere — 31.5 → 32.8, both cuts.** At 31.5 a stroke leaves the right worker's hand at (1732, 861) and runs up-left to a 12-px bead at **(1352, 533)** — empty sky, above and right of the CTA plate. Measured: core 4 px, luma 96 at y 600 rising to 120 at y 700 on a 52 sky, colour **(81, 101, 112)** — blue-grey, not the film's teal; uniform width along its whole length, 2 px of falloff, no taper, no bloom; the bead is a flat soft-edged grey disc at peak luma 134, unlit. Absent at 30.5, first segment at 30.8, full length by ~31.1, and it stands to the last frame (present at 32.3, gone only with the fade). The portrait has the same object: bead at ~(855, 1069), stroke to (941, 1270) — its free end sits in the sky beside the paper cards. This is not a taste call: a hard uniform stroke ending on a dull dot in nothing reads as a wireframe leak, and it is now the *last thing on screen*, in front of the only call to action. R2 (s6 carries one idea — "just say the word"; this adds a second, unreadable one) and the look rules — it is the one line in the film with no anchor, no bloom and no material. **Fix:** put the free end on something nameable — the CTA plate's top edge, or the hero's antenna ball, which is already the film's motif — and give it the s2 filament's softness; or cut it. A bead hanging in the sky is not a connection.

**2. The hand-off in s2 never happens — the card ends 280 px above the palm. 9.90, landscape.** At 9.90 the digest is a 146 × 22 px card at x 1040–1200, **y 613–640**. The hero's right hand is at x 1047–1100, **y 920–973**: 313 px centre to centre, 280 px vertically. The move at 9.52 is `y: "-=70"` (up) although the palm is 185 px *below* the card's 9.18 position, so the CSS comment's "dips to the bench first and rises into the palm" describes a geometry that cannot occur; the card then fades out over 0.11 s in mid-air. Unchanged from v38c (card at y 634 there) — not a regression, just never measured, and the editor's note 8 reports it as "lands in s2's hand". The portrait does land it: at 9.90 the card is at (684–825, 1541–1560) and the hand at (700–800, 1535–1600), overlapping. R2 — the beat's claim is "he already did it", and the object that proves it leaves the frame in the sky. **Fix:** `y: "+=115"` at 9.52 (card centre 633 → 748 → 818) and start the fade at 9.95, not 9.89.

**3. s3 gained a text block where it should have lost one — the row repeats the sub. 13.0–14.8.** The card now carries four text nodes — «Каждое утро», «08:00», «отчёт уже лежит», «сводка.pdf · 6 стр.» — plus the beat's caption «Без вас.»: **5 blocks, 57 characters**, against R6's two blocks (it was 4 / 41). «отчёт уже лежит» and «сводка.pdf ✓» say the same thing; the row *is* the evidence the sub claims, and the check at 14.05 is the receipt. The row was the right answer to v38's fault 3 and it should have retired the line above it. R6 and R7. **Fix:** delete `.asub` and its tween at 12.48 — s3 goes to 4 blocks / 42 characters and the card can drop 274 → 240, which also buys back the portrait's crowding (see 3D list).

## 2. Smaller faults

**Copy**
- «12 писем» / «8 слайдов» are still counters with no baseline (R7). The editor's defence — a state would repeat the check — is half right: *«почта разобрана»* is a claim, and a claim needs no baseline. Third round.
- The CTA still says one thing twice: «скажите слово — он уже делает» above, «НАПИШИТЕ ЕМУ» below (28.0–32.3). The placeholder now reads as a slot, as ordered; the redundancy is untouched from v38.
- The landscape's row is 34 / 32 px — exactly on R5's floor, and 32 px is the body size everywhere else, so the row does not read as subordinate to the title. 36 / 34 costs nothing out of the 98 px of growth.

**3D**
- s4 hand: the ratio is fixed — chip **66 × 20 px** (0.48) inside an **84-px** palm at its widest, 0.79, was 1.33. But at the card's own row the palm's silhouette is **60 px** (x 814–874 at 17.28) and the card 66 px (x 814–879): flush on the left, 5 px over on the right, and no finger crosses the card's face. It reads as a card resting on a mitt, not gripped — and the chip *shrank* 77 → 66 px, so the gesture is 14 % smaller than in the round meant to make it legible. I was wrong in v38 about the portrait's 58-px palm: at 17.8 the portrait's chip is 105 px and the hand behind it ~250 px.
- The palm is still a two-block mitt: 80 px in the landscape, no thumb, no knuckle line; the fingers are three tubes with teal tips (worst in s6, where both hands face camera for three seconds).
- s3's card, 98 px taller, cuts the hero's head at the forehead — edge y 769, his eyes at 853 — and hides the antenna ball at (939, 677) from 13.65 to 14.78.
- The row's box is sliced by the card's growing edge for 3–4 frames (13.23–13.35, both cuts): the text is whole, the bottom border and both rounded corners are cut. Fade the row's border with the edge, or give the row full height and fade only opacity.
- Portrait: the card reaches y 1084, **28 px** above the hero's antenna ball at 1112 — R9 holds by 28 px, the tightest text-to-bot gap in the film.
- The sheet's contact shadow is there: 63 levels off a 205 paper (31 %) — R15 met, do not touch.
- The s6 cable has no sound and should not get one: the other four connections (3.40, 7.60, 12.20, 24.20) are silent, and sonifying only the fifth would make the last gesture the loudest. Editor is right.

**Montage**
- The 21.8 cut lands at luma **49.1** and settles to **36.7 by 21.93** — 12 levels over 4 frames, the largest post-cut change in the film (frame diff 3.30 at 21.90). It is the night plate at 0.50 fading over 0.14 s, documented and deliberate, but it reads as a settle after a hard cut. 0.70 → 1.0 would halve it.
- R3: the longest run under 0.6 frame-diff is **3.33 s** (22.03–25.33), unchanged. The "longest near-still 0.00 s" in the editor's table measures identical frames, not stillness; the figure is wrong, the beat is not.
- Mix: cuts **0.453 / 0.539 / 0.574 / 0.586 / 0.484** against objects 0.298–0.382. The hierarchy holds; the margin between the quietest cut (3.0, 0.453) and the loudest object (19.14, 0.382) is **1.5 dB** — thin, but a hierarchy, not a tie. One more −1 dB on the two ticks and it is safe.
- The 10.0 cut is 0.539, not the 0.455 the order named. The refusal of the literal +2 dB is correct — it would make the calmest cut the loudest moment in the film. Accepted.
- The s2 card's fade is 0.11 s (3 frames) on an object still travelling — a pop in the portrait, where it vanishes in the hand.

## 3. Good, and must not be touched

- **The s3 growth.** 104 px over 0.50 s, peak **19 px/frame (570 px/s)** at 13.20, against v38's 125 px in two frames (1870 px/s). The best fix of the round: the beat's calmest moment is now its calmest.
- **The row is a file row** — icon, name, size, check — borrowing s4's grammar, so the film's two proofs rhyme. The card at 176 px holding 125 px of type has no slack left.
- **The hand** 33 → 58 → 80 px over three rounds; the palms turn to camera at every take; the chip rides inside the fingers through the 24-px lift at 17.41–17.68.
- The portrait's row at **46 / 44 px** clears R5; its digest stays at 44 px (editor's call, right).
- **The mix is no longer inverted**: chip 0.563 → 0.371, comparison cell 0.556 → 0.333.
- **The CTA placeholder** — lowercase, weight 300, tracking 0.06em: a slot, not an unfilled build.
- All five cuts in both layouts — 18.21 / 6.07 / 8.49 / 12.75 / 9.92 and 18.02 / 2.86 / 12.25 / 14.67 / 12.78 — with their luma steps and impacts on the cut frame ±1. R10 holds (25.80 is particles, not the label). Last frame 2.9 / 3.8. The night. The sheet's shadow.

## 4. Verdicts

**Horizontal — 8.8/10** (v38 9.0). All three ordered fixes landed and s3 is now the cleanest beat in the film. It loses ground for two things this round did not measure: the hand-off in s2 never reaches the hand (280 px), and the s6 cable now *stands* to the last frame instead of flashing, so the final image is a line to nowhere. Single change: **land the s2 card in the palm** — `y: "+=115"` at 9.52. One number repairs the film's only hand-off.

**Vertical — 8.5/10** (v38 8.6). On its own terms it is the better-built of the two this round: the row is 46 / 44 px and 18 % empty instead of 82 %, the growth is the same fix, and the s2 hand-off works here. What holds it back is that its card is now the tallest object in the frame and reaches within 28 px of the hero's antenna, and that its cable's free end hangs beside the paper cards. Single change: **delete «отчёт уже лежит»** — 15 characters and ~60 px of card gone, which fixes the redundancy and the crowding in one line.

**Still true from v37/v38, deliberately not re-litigated:** 10.0 in the portrait is a match cut (|d| 2.86); the 17.76 value deviation is correct; the s4 middle chip crossing the open card for ~0.2 s is invisible in motion; the two music dips do not pump (the bed's own envelope swings 14 dB around them); R3's 3.33 s is accepted; s4's 3 cards / 7 nodes against R6's 2 cannot be fixed without deleting a card.

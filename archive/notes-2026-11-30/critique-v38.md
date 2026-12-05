# Critique — v38 (`mahbot-promo-v38c`, both cuts)

Watched both files whole, then pulled every scene's first/middle/last frame, both sides of all five cuts, the dense-text frame of each version, and 8× crops of every hand-to-content contact; diffed and luma-profiled both cuts (480×270 / 270×480 grey, per frame); measured the audio at 48 kHz per frame; read both compositions for what a viewer cannot see. **The plate is v38**: four `src`s on `bots-v38*.mp4`, both nights, `currentTime = filmTime`, night window 21.7 → 26.6 — verified on frames (the 58 px hand, the keyed wrist, the single portrait cable), not on the note. 32.800 s, 984 frames, 30 fps, both files.

## 1. The three faults to fix next

**1. The hero still cannot be seen holding anything: the card is wider than the hand, so the hand is not in the picture at the moment of the take.** At 17.28 the chip measures **x 809–886, y 952–977 (77 × 25 px)** by threshold; the palm is 58 px (designer, §1). The chip therefore covers the palm edge to edge, and the only hand pixels outside it are the four finger stubs under the card's bottom edge (bright at y 978+ at x 820 / 865 / 880, dark at x 835–850). At 17.70 the chip rides up 23 px (952–977 → 931–954) and the fingers curl to 955–975: they *touch* the card's bottom edge with a 1–2 px contact shadow — correct contact, but the card rests **on** the fingertips, not in them. In the portrait it is worse: the chip is **104 px** (x 374–478 at 17.8, measured) against the same 58 px palm — 1.8×. At 1:1 the gesture reads as a dark tag pinned above a pale mass, which is the v37 wording and still true; at 5× the portrait's hand is a featureless blob. The v38 fix (hand 33 → 58 px, wrist keyed) made the fingers visible and the contact correct, and still cannot make a *hold* visible while the card is bigger than the hand. Rule: **R2** — this is the beat's one claim ("he takes the work"), it happens three times, and the whole gesture is 5 % of the frame. **Fix:** the palm must be ≥ 1.15 × the chip — `HAND_K` 1.60 → **2.2** (58 → 80 px) and the s4 chips at **0.48** (67 px, both cuts) — then 10 px of palm shows on each side and the fingers curl in front of the palm's heel, the only place they can be drawn.

**2. s3's card grows 125 px in two frames — the fastest large-object motion in the film, in its calmest beat.** The card's bottom edge at x 300: 613 (13.067) → 617 (13.133–13.20) → **679 (13.233)** → **742 (13.267)** → 752 (13.40). That is 125 px in 0.067 s = **1870 px/s**, and `power3.out` over 0.30 s puts 87 % of the move in the first three frames. The row is revealed by a clipping wrapper, so during those two frames a 68-px row is wiped in from a 2-px slit: the icon and the check appear as slivers, then jump to full height. Nothing else in either cut moves this fast (the chips fly at 627 px over 0.36 s). Rule: R11's grammar (no move without an ease, peak mid-move) does not bind a card literally, but the brief's own source does — M3: 200–300 ms, decelerate on entry, and this is a decelerate curve with no ramp. **Fix:** `duration: 0.50, ease: "power2.out"` (peak at 40 %, 8 px/frame), and fade `#arow` in over the same 0.5 s instead of clipping it.

**3. The row the card grows into is 82 % empty and shows a blank document under the words «отчёт уже лежит».** Landscape: the row is 1096 px wide, 68 px tall; its content is a 34-px icon, a **186-px bar** (20 % of the 928-px flex area, 9 px tall at 42 % white), two 1-px rules at 16 % white, and a 34-px check at the far right — 740 px of nothing through the middle. Portrait at 14.6: row x 142–892 (750 px), the bar 135 px (18 %), the check at the right edge, 500 px between them. A blank document says *pending*; the sub above says *already there*. Rule: **R7** — the picture repeats the words and adds no fact, the same judgement that removed «Новые модели»; and it is the v37 fault (an empty surface inside the card) moved one level down. **Fix:** put the report's own name and size where the bar is — «сводка.pdf · 6 стр.» (20 chars; the card goes 33 → 53, still under R6's 60) — or drop the row and keep the card at 176.

## 2. Smaller faults, by owner

**Copy**
- «[КАНАЛ]» is delivered as ordered, but in caps inside a button it reads as an unfilled build, not a slot: the film's only CTA says "write to him / channel". Keep it, set it lowercase at 55 % weight, and name the replacing string in a comment — as shipped it is the last thing on screen.
- «12 писем» / «8 слайдов» remain counters without a baseline (R7); the editor's argument holds only for the *state* — a state would be the third thing on the card.
- s4 is still 3 blocks / 7 nodes against R6's 2; unfixable without deleting a card, and the middle card's 1.6 s bare label (15.4 → 17.0) is the beat's open question — accepted, not a fault.
- The s2 digest «12 моделей → 3 новые» is ~28 px at 8.02 and shrinks to 0.30 in flight (~19 px at 9.9) — under R5's 32 px for its whole life. Unchanged for four rounds.

**3D**
- s6 landscape: a cable **lights up at ~30.7** (3–4 px, luma 90–110 on a 55 sky, x 1348–1593, y 528–799) and is dark again by 31.8; it is not there at 29.0, and the portrait has nothing in that column at 31.5. Nothing in either note explains a connection in s6. Either it is a callback — then it should be lit from 25.8 and stay — or it is a visibility glitch. Same in v37d, so it has shipped for two rounds.
- The portrait's single cable runs **15–20 px** off the cards' right edge at its top (star at 930,330; cards end at 910): it reads as a stroke alongside the stack, not a line in the sky. Moving the star to x ~990 separates them.
- s3's sheet is pinched at its top-left corner by two fingers with **no contact shadow on the paper** — they read as pasted on the page. R15 asks for ≥ 15 % darkening within 8 px of any contact; the paper is the bench here.
- s6's palms are flat 58-px slabs with three prongs (the designer's own admission); the four station workers still repeat their module.

**Montage**
- The hierarchy is no longer inverted — chip 0.563 → **0.369**, comparison cell 0.556 → **0.331**, cut 3.0 0.191 → **0.455**, cut 21.8 0.349 → **0.591** — but it now *ties at the bottom*: the tick at 19.13 is **0.484** and the chip at 18.13 is **0.473**, against cut 3.0 at 0.455. One pass: +2 dB on 10.0 (0.455, the weakest) and −2 dB on those two ticks.
- R3: the longest stretch under 0.6 frame-diff is still **3.33 s** (22.03–25.33; 3.30 s in the portrait). Carried by the camera and the 24.2 cable — unchanged and accepted, but the editor's "longest near-still 0.00 s" measures identical frames, not stillness.
- 25.8's loudest sample is at 25.90 (0.512), three frames after the cut: a follow-through, not an error. R19 holds — all five impacts are within ±1 frame.

## 3. Good, and must not be touched

- **«Уже отобрал.»** — the round's best change: it answers the question and names the act the digest then shows.
- The card at 13.0: **176 px** with 125 px of type, no slack; «Каждое утро / 08:00 / отчёт уже лежит» is recurrence, hour, result, and «Новые модели» is gone for good.
- The plate is **whole from 27.24** (both lines land with it); 29.0 is a border light, not a second line.
- s4 opens with two results **on the cut frame**; the middle card is the open question.
- Cut diffs 18.24 / 6.10 / 8.49 / 12.75 / 9.93 and 18.01 / 2.71 / 12.21 / 14.61 / 12.75; the luma steps; the five impacts on their frames; the night (0.63 of day, 47.4 mean); R10 (the label band is 3 px over 90 at 25.80, the wordmark's first frame); the last frame at 2.9 / 3.7; the portrait stack gaps at 19–22 px.
- **The two music dips do not pump.** The bed's own envelope swings 14 dB in 0.4 s around them (6.0–7.0: −18.8 → −32.4 → −24.6), so a −3 dB dip cannot be heard as a dip.

## 4. Verdicts

**Horizontal — 9.0/10** (v37 9.1). The copy and the plate are better, the card is finally tight, and the mix came up where it mattered; it goes down 0.1 because the beat the owner sent back now has two new defects of its own — a card that snaps and a row that is a placeholder — and the hand's ratio is still wrong. *Single change:* the palm to ≥ 1.15 × the chip (`HAND_K` 2.2, chips 0.48).

**Vertical — 8.6/10** (v37 8.7). One cable instead of two is a real gain and the star endpoint is clean, but it now runs 15 px off the card stack, the card goes 140 → 318 → 448 with an 18 %-filled row at its foot, and the hand is at its worst here (104 px card, 58 px palm). *Single change:* the row — real text in the bar's place.

## 5. Still true from v37, deliberately not re-litigated

10.0 in the portrait (|d| 2.71) is a match cut, not a fault. 21.8 has no ghost. 25.8 has no flash. The s4 hole at 17.76–19.05 is invisible in motion. The 17.76 deviation from my old 18.65 was correct and should stay.

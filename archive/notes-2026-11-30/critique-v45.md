# Critique — v45 (both cuts)

Watched `mahbot-promo-v45-1920x1080.mp4` and `-1080x1920.mp4` (32.800 s, 984 frames, 30 fps): every beat's first, middle and last frames, both frames either side of all five cuts, consecutive frames through the release, the hold and the exit in both versions, 2×–4× crops on both result sheets, and the s4 row's landing frame by frame. Differences on a 480×270 / 270×480 grey reduction; boxes, colours and column profiles on the delivered files. My table reproduces the editor's (landscape 0.35 / 0.87 / 0.68 / 0.68 / 1.15 / 0.76; portrait 0.55 / 1.13 / 0.88 / 1.06 / 0.99 / 1.05). **The portrait's sheet is paper now — the round's real win, and it was found by removing a scrim, not by lighting the asset. The landscape's exit is still a downward slide, and the new closing line does not survive arithmetic.**

## 1. The three faults to fix next

**1. The landscape's exit still goes down, and it registers less than a median frame of the film.**
32.05 the card is whole at 890–1040 × 870–1071. 32.12 it has begun to drop; 32.15 it is a soft band at the frame's bottom; gone by 32.30 — out of the bottom edge, the same direction as v44. It never grows: in its own box mean luma falls 105.5 → 92.3 → 88.4 from 32.05 to 32.20, and pixels above 120 luma drop 1283 → 595 by 32.08 — a 3.4× scale would raise both. At 32.15 that count rebounds to 1892 because the blur smears the same energy wider: area, not size. Mean |Δ| 31.90–32.40 is **0.316, max 0.46**, against the film's median 0.536 — the last gesture moves less of the frame than a typical one. The hold got flatter too: 31.50–32.05 mean **0.310** (v44 0.354), because the camera push now ends at 31.2 and the card holds alone. Rules: step 6 ("not out of the frame's least significant edge"), R11.
**Fix:** pin the card's top edge and change its *size*, not its position — hold 2.0× to 32.05, then 2.0 → 3.4× between 32.05 and 32.30 with the top fixed at 870, so the bottom crosses 1080 and every edge travels ~140 px. That is |Δ| ≈ 1.2, three times what ships, and the card never travels downward.

**2. The portrait's result rides a background bot's hand and floats in the dead band between the plate and the hero.**
30.60 and 30.90 the card is between the fingers of the small bot standing behind the hero's left shoulder; the front character — antenna, chest plate, the one the camera faces — has both arms down at his sides from 29.60 to 32.40. The v46 note claims "a grip event at 30.40 closes the left hand on the page"; on the film the hand that closes is not his. And the landing is undesigned: 31.60 the card is 198–430 × 924–1186, its top edge **12 px** under the plate's bottom border (912) and its centre **226 px** left of the plate's (314 against 540) — so the result hangs off the button's left corner like a tab, in the empty sky between two objects, related to neither. That is why it still reads as one more floating sheet. Rules: step 6, R3.
**Fix:** put the card in the front character's own hand and bring it down over his chest, where the landscape puts it — if the portrait camera leaves that hand out of frame, move the camera or the pose, not the rig's label. The plate then keeps its air and the 12-px abutment disappears with the placement.

**3. «41 дело к утру» is three rates added together, and the film's last line is the only number in it that fails arithmetic.**
The cards say 12 emails an hour, 5 meetings an hour, 24 pages an hour; the line sums them to 41 "deeds" and calls the sum a night's work. Forty-one is what the film does in *one hour*; over the night its own rates give 96 emails, 40 meetings, 192 pages. So the closing claim is smaller than the night output of any one of its own inputs — a viewer who adds finds a number that means nothing, and it is the last thing on screen. Rule: R7.
**Fix:** keep the count and change the unit — «41 дело в час» is the film's own arithmetic, true, and bigger-sounding than any single card. If a night total is wanted, derive it from one rate («96 писем к утру») and drop "к утру" from the count so it stops restating s3.

## 2. The smaller faults

**Copy.**
- s5's count still restates s3: «каждое утро, 08:00 — отчёт уже лежит» and «41 дело к утру» both say the work is finished by morning. The count would add more with the morning removed.
- s3's three 490 × 252 panels hold one word each, ~75 % empty — the emptiest surface in the film. Standing; the row is the proof and I accept the trade.
- s2's carrier (127 × 25 px, ~10-px type) — **closed.** The editor's reason is sound: at 0.30 scale a 166-px card would lie on the hand, not in it, and the line is readable on the bubble at 5.2.
- s2's window as delivered: request right, answer left — the generic chat convention, not the product's; the result is a third row of another species; and the empty input bar under it is s2's largest dead surface, a blank field that reads as a disabled search. v46's rebuild covers the first two; the field is the one thing its spec leaves open — a placeholder or nothing, not blank.
- s4's row now compares: three equal cards, three rates, three ticks. Fixed, and the third card no longer grows.

**3D.**
- The landscape's card covers the hero's chest plate for the whole hold (32.05: 890–1040 × 870–1071 over the plate at 900–1010 × 900–975) — the character's identifying mark is hidden by his own result.
- The hero's right hand is ~7 px from the card's left edge at 32.05 (fingertips ~880, edge ~887), not the 30 px the v46 note claims. Tight enough to read as a near-grip.
- The portrait's card is neutral, mean (125,127,123), while the landscape's is warm (114,106,98): the two versions' paper are different colours, and at 134 against 109 the portrait's is brighter and cooler.
- The print is four rules, a teal bar and a violet seal, 3–4 px each at 232 px wide: texture, not words. Standing, by design.
- The portrait's card is the softest object in its own frame (2.60 m against a 6.6 m focus); the 3D halved the blur deliberately and the rules are still soft at 31.6. Standing.
- The portrait's card grows 95 × 126 → 232 × 262 in 0.7 s, ~340 px/s of edge travel on the smallest object in the film: it inflates rather than arrives. Acceptable at this length; watch it if the hold shortens.

**Montage.**
- The portrait's s5 event got weaker: mean 1.134 → 0.687, longest run in the beat 0.33 → 0.67 s. The sheets enter already cropped at the left edge (23.60: x 20–170 of 1080), so the arrival reads as a wipe-in, not a landing.
- The exit's sound peaks 0.0703 at 32.20, ~0.05–0.08 s after the picture's exit; v44 was 0.15 s early, now slightly late. Closed, but the swell rises *through* the exit instead of hitting it.
- 15.40–16.70: 0.47 s (was 1.23) — fixed. The 40-px settle with a 0.09 stagger and no opacity or scale reads as a settle, not the v37 pop.
- 28.30–29.60: 0.73 s (was 1.27) — fixed by the retimed push.
- The opening is still 2.27 s under 0.45 (0.73–3.00), the film's longest dead stretch.
- Wordmark 25.9 and plate 27.24 stand 3.7 s before the result moves, and with the camera now ending at 31.2 nothing else moves in the last second either.
- The portrait's 25.8 cut is +8.37 luma (was +6.48); no flash at 25.9. Closed.
- End cards: landscape 32.15–32.80 (0.65 s), portrait 32.30–32.80 (0.50 s). Both fine.
- Mix: peak 0.685 (L 0.672 / R 0.702), rms 0.063, no clips, bed unchanged outside the tail. Healthy.

## 3. Good, and must not be touched
- **The portrait's fill: 66 → 134**, mean (65,69,65) → (125,127,123). The object is paper and the brightest large thing in its own frame. Found by deleting `#scrim6` and moving `#wordscrim6` — keep the scrims off s6.
- **The portrait's growth**, 95 × 126 → 232 × 262 with 320 px of travel — the first time the vertical's result moves like the landscape's.
- **The portrait's exit**, 32.05–32.35, mean |Δ| 1.018 / max 2.17 — the vertical's fastest passage, out through a significant edge. The first real exit the vertical has had.
- **The portrait's end card**, 0.1 → 0.50 s.
- **s4's landing** (40 px in 0.40 s, 0.09 stagger, full opacity) and **the third card as a pure rate** — the row compares for the first time.
- **s5's landscape landing** on the pile's top edge, clear of the held sheet.
- **The shelf moved 25 px right**: the hand is clear of the card's edge (7 px, was −8) — better, though 7 px still reads as a near-grip (see 3D).
- The s5 line's size (144 / 116 px, one line, R8-clear), the retimed push, the 15.4 and 28.3 fixes, the mix.

## 4. Verdicts
**Horizontal — 8.7/10** (v44: 8.8). Three real montage gains — the row's landing, the third card's rate, the s5 landing — and a fixed idle at 15.4. It loses the tenth it had because the payoff, which is what the film exists for, is *flatter* than in v44 (hold 0.310 against 0.354), its exit still leaves through the bottom and now measures 0.44 against a median of 0.536, the 3.4× never happened — and the new closing line is the one number in the film that does not survive arithmetic. **Single change:** scale the exit instead of moving it — top pinned at 870, 2.0 → 3.4× from 32.05 to 32.30.
**Vertical — 8.4/10** (v44: 8.2). The fill, the growth, the exit and the end card are four real gains in one round, and the object went from the darkest thing in its frame to paper. It does not take more because the staging is still unbuilt: the card rides a bot standing behind the hero, and it hangs 12 px under the CTA and 226 px off its axis, in the dead band between the plate and the head — an object in the sky, not the hero's. **Single change:** the card in the front character's hand, brought down over his chest.

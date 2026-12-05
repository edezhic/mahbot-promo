# Critique — v44 (both cuts)

Watched `mahbot-promo-v44-1920x1080.mp4` and `-1080x1920.mp4` (32.800 s, 984 frames, 30 fps): every beat's first, middle and last frame, both frames either side of all five cuts, consecutive frames through the release, the hold and the exit, 2×–4× crops on both result sheets, and the sky at 17.70. Differences on a 480×270 / 270×480 grey reduction; boxes and colours on the delivered files. My table reproduces the editor's (landscape 0.499 / 0.354 / 0.502; portrait 0.682 / 0.587). **The shelf is real and s5 is a claim now.** The portrait's sheet is the round's loss.

**Correction, and it is mine.** The v43 "1-row dither, 3.6 luma even/odd" was wrong. At 17.70 the v43b sky has a **3-row period** — row-phase means 43.71 / 41.96 / 41.99, even/odd only −0.08 — which is the editor's `#scan` layer, exactly as the 3D said. In v44 the phases are 41.87 / 41.92 / 41.96. Closed, and the measurement the 3D handed back was the right one.

## 1. The three faults to fix next

**1. The portrait's result is a brown card, and nobody lets go of it.**
30.90 it is 103 luma in the document bot's mitten; 31.10 it is **57**; 32.10 **64**; 32.55 **50**. Against it: the hero's chest 124, the ambient sheets 121 (x 835–930, y 905–1045) and 150 (x 1010–1075, y 1195–1340). The film's final artifact is the **darkest large object in its own frame**, and its mean (65,69,65) is a 3–7-level warm tint on a cool sky — it reads rust, not paper. The landscape's same asset is 109, mean (114,106,98), 30–45 luma above the torso it crosses. Cause: the portrait build is self-lit (base 0.005, emission (1.00,0.42,0.26) at 0.28), so it has no value once it leaves the bench lights — it loses 46 luma in 0.2 s and keeps fading. The 3D measured 134 at 32.0 on its own clip; the film delivers 64.
Second half, same object: 29.60 the page lies in the doc bot's hands (x 56–216); 30.30 in that bot's raised mitten (178–253 × 1313–1425); 30.90 its bottom edge is 26 px above the hero's own left shoulder and the mitten holding it is at x 300–347, beside him; by 31.30 the mitten is splayed and empty and the page is 350 px above him at 215–395 × 919–1153; 32.55 still at 215–415 × 900–1160. The hero's hands stay open at his sides the whole way, growth is **1.18×** (159 → 187 px against the landscape's 2.2×), travel in the last second ~20 px, and the sheet is still on screen at 32.70 — so the portrait's end card is **0.1 s** against the landscape's 0.5 s.
Rules: step 6 of the exchange grammar (the result leaves **his** hands toward the camera or the CTA), R7, R16, R3.
**Fix:** rebuild the portrait's payoff in one pass — the page enters the hero's left hand at 30.5, is released at 30.90, reaches 2.0× by 31.6, holds to 32.05, exits by 32.35; and its fill lands at **115–130 in the delivered grade** (a local light that travels with it, or emission near 0.6), verified at 31.1, 32.1 and 32.5 in the film, not in the clip.

**2. The landscape's plateau ends 9 px above the frame's bottom edge, and the exit throws the sheet out of it.**
840–990 × 870–1071: 150 × 200, whole from 31.46 to 32.24, held 31.50–32.05 with 3 px of drift — the best the payoff has been. But 9 px at 1:1 reads as **standing on the edge**, not as air: the eye's last stop is the bottom of the frame. Exit 32.05–32.30: top 855 → 1095, bottom 1045 → 1298 — 240 px down in 0.25 s, out of the bottom, **223 px below the plate** (581–647). And the release decays: 44 px clear at 31.50, fingertips overlapping the left rule by ~8 px at 32.05 (the arm reaches REST at 32.45 and passes through the sheet), so the last 0.35 s of the hold reads as held again.
Rules: step 6 ("not out of the frame's least significant edge"), R11.
**Fix:** keep the hold, change the exit — from 31.9 grow 2.0 → 3.4× so the sheet crosses the frame edge as a wipe by 32.30 and goes soft as it nears the lens (focus is at 6.6 m, so the blur is free), and keep the arm out of the sheet's box until 32.30.

**3. s5's new event lands where nobody can see it.**
The fall itself is right (a bright sheet, 632 → 890 in 0.32 s, ~800 px/s). Two placement errors: in the **portrait** the sheets fall at x 919–1046, y 1013–1219 — right of x 900 below y 840, the zone R8 reserves for the like/comment rail, so the beat's only new event sits under the UI; in the **landscape** the landing box (242–310 × 890–980) sits inside the sheet the document bot already holds (240–285 × 895–985), so at 24.52–25.0 the two merge into one pale blob and the pile at 262–375 × 975–1069 is never touched.
Rule: R3 (a new event must land), R8 for the vertical.
**Fix:** move the landing out of both conflicts — portrait: x 300–420 (left of the rail, under the line); landscape: land it on the pile's top edge at 975–1069 with the held sheet's own key nudged 40 px left so the arrival is the only bright thing in that corner.

## 2. The smaller faults

**Copy.**
- s4's third card compares in form but not in kind: «рынок.pdf / 24 стр. за час» is a named file with a throughput under it while its neighbours are pure rates — a file cannot be 24 pages an hour. Drop the filename, keep «24 стр. за час» (R7).
- s5's «к 08:00 готово» is the right kind of line, but it is the film's second «08:00» — v14 removed a «08:00» watermark because the time was already said once. A count of what was done overnight would have added instead of repeating.
- s3 still carries three 490 × 252 panels holding one word each: 80 % of each card empty. The row is the proof and I accept the trade, but it is now the emptiest surface in the film.
- s2's carrier is 127 × 25 px with ~10-px type (unchanged, four rounds).

**3D.**
- The portrait's sheet is a different object from the landscape's: (65,69,65) against (114,106,98); the seal reads blue-grey in the portrait, violet in the landscape. The header is fixed — 12.8 % teal in the strip against 0.0 % in v43.
- The print is four rules and a bar, 3–4 px each at 150 px wide: texture, not words. Standing, by design.
- The portrait's sheet is soft at 3.2 m and focus distance cannot be keyed (the 3D's own note), so the payoff is the softest object in its own frame at 31.5–32.3.
- The camera push still reads as a camera, not a zoom — the overlays hold. Keep.

**Montage.**
- The portrait's end card is 0.1 s: the page is visible at 32.70, the film ends at 32.80.
- The exit's sound peaks 0.15 s before the picture's fastest frame: rms 0.047 at 32.1 → 0.036 at 32.2 → 0.017 at 32.3, while the sheet covers 240 px in the last 0.25 s. Better than v43 (nothing at all), still inverted.
- 15.43–16.67 is still **1.23 s** under |Δ| 0.45 (from 1.80): the icons at 15.62/15.74/15.86 and the chip at 16.30 do not move the mean.
- 28.33–29.60 is **1.27 s** under 0.45 — the page in the hand before the release.
- Wordmark 25.9 and plate 27.24 stand 3.7 s before the result moves. Unchanged.
- Cuts +13.6 / +7.2 / +13.7 / +13.2 / +7.1 dB; peak 0.687, rms 0.063, no clips. Healthy.

## 3. Good, and must not be touched
- **The landscape's plateau**: whole 31.46–32.24, 0.55 s of hold, 3 px of drift, 150 × 200 at 2.0×. First time in five rounds the result is whole at the payoff.
- **The scanline is gone**, and the 3D handed the measurement back correctly.
- **s5's copy**: a deadline, 12 characters, 144 / 120 px, one idea; the beat's longest dead run 3.5 s → 0.73 s.
- **The teal header** surviving the portrait's grade.
- **The portrait's plate and crown clearance** — 50 px, was 4.
- **s4's landscape recentring** (24 px each way, was 49 below) and the header that does not move while the card grows.
- The camera push, the plate, s2's hand-off, s3's turn, the 21.8 cut (−9.96 / −14.46), the landscape's end card at 32.50.

## 4. Verdicts
**Horizontal — 8.8/10** (v43: 8.7). The payoff is whole and holds, which is the largest single improvement in five rounds, s5 now says something the picture cannot, and the row compares. It does not take the second tenth because the hold ends 9 px from the frame edge and the film's last gesture is a throw out of the bottom, with the hand closing back on the sheet. **Single change:** the exit to the lens — 2.0 → 3.4× from 31.9, out by 32.30.
**Vertical — 8.2/10** (v43: 8.4). The geometry earned its points and kept them — no plate abutment, 50 px of crown clearance, a teal header that survives — but the object lost what it had: 108 → 64 luma, the darkest large thing in its frame, lifted by a background bot, grown 1.18×, never released to the viewer and never gone, with 0.1 s of end card. The vertical now ends on a dull card in the sky. **Single change:** the hero's hand — the page in it at 30.5, released at 30.90, 2.0× by 31.6, gone by 32.35 — and a fill of 115–130 in the delivered grade.

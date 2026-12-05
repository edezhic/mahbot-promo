# Critique — v42 (v42b, both cuts)

Watched `mahbot-promo-v42b-1920x1080.mp4` and `-1080x1920.mp4` (32.800 s, 984 frames, 30 fps) frame by frame: every beat's first, middle and last frame, both frames either side of each cut, consecutive frames through every hand act, and 2×–4× crops on the hand, the page and the plate. Differences on a 480×270 / 270×480 grey reduction; all boxes and colours measured on the delivered files. Plate is v43. **v41's fault 2 is closed**, the acts of fault 1 are in all four beats, and fault 3's geometry is in both cuts. What is left is one beat, and it is the last one.

**Correction to the editor's report.** There is no 17 px occlusion in the portrait. At x 330 the page's top edge is the teal row **912**, the same row as the plate's bottom border at x 540 — the page abuts the plate, it is not behind it. The fault is the abutment itself, not an overlap (fault 1).

## 1. The three faults to fix next

**1. The result never comes toward the viewer: it stops in the only free hole in the frame, and the beat has no motion left.**
Landscape: the page lands at **764–842 × 649–748** (78×99 px) in the one patch left free between the plate's left end (719) and the hero's head (840), its top edge on the plate's border at 649–650 — **no overlap, no shadow, no contact** — a 3D sheet aligned to a DOM pill. It leaves the palm at 29.70 and lands at 31.50: **100 px in 1.8 s, ~55 px/s, on an object that is 0.37 % of the frame.** The consequence is measurable and it went the wrong way: the longest run under |Δ| 0.45 is **3.27 s, 28.27–31.50**, against **2.93 s** in v41 — the payoff's stillest stretch grew by 0.34 s — and the last two 2-s windows are 0.28 / 0.33 against a film median of 0.489. The turn is real (visible at 2× between 29.40 and 29.70, edge-on at 31.10), but it is 0.35 s on a 60-px hand, and the landscape page stays edge-on until 31.70, so the viewer gets **0.7 s of a readable face** before the fade. My v41 number — «release at 29.7» — is what produced the drift; this is the correction. Brief step 6 («результат улетает… в сторону камеры»), R3.
**Fix:** release at **30.90** and send it at the lens — scale 1 → 2.6, face squared from 31.10, out of frame by 32.30. A page that crosses the lens needs no hole, gives the beat its only large motion, and leaves the plate's glow something visible to answer.

**2. The third card opens into a 500×320 panel that holds one word for 1.56 s.**
At 18.00 and at 18.67 the card is identical: «исследование» 45 px tall at the left, an icon at the top-right, **86 % of the panel empty**, 1244–1745 × 285–604. The name now leaves at 19.14 and the header arrives at 19.28 — the order is right — but the card's *height* was built for two lines and shows one, so for 1.56 s it reads as a card that failed to load, not as an open drawer. R3 in spirit (nothing new lands for 1.56 s) and R2 (the shape promises a claim the frame does not make). This window is the price of the fix I ordered in v41: the diagnosis was right, the shape was not mine to see.
**Fix:** grow the height with the header, not before it — 17.72–19.28 the card is a 500×150 strip with the name and the icon, then it opens to 320 as «рынок.pdf / 24 стр.» lands at 19.28. One keyframe pair in the CSS; the chip's timing does not move.

**3. s5 now says what the picture already says.**
«ПОКА ВЫ СПИТЕ» (23.0–25.8) explains the room it sits in: the empty night, three stations working, the hero lit alone. That is R7's exact case — text repeating what the picture says. It is also the smallest type in the film: **32 px landscape / 44 px portrait**, cap heights 18 / 34 px — exactly R5's body floor and 43 % under its caption floor. Replacing «24/7» fixed the label problem and created a redundancy: the night is visible, «пока вы спите» is not information.
**Fix:** keep «Он работает», cut the second tier, or replace it with something the picture cannot say (a time, a count). If it stays it must be 56 / 64 px, tracking 0.22em → 0.10em.

## 2. The smaller faults

**Copy.**
- s4 is still the only beat with no sentence (declined twice — noted, not re-argued).
- s3 still carries 4 blocks / ~40 characters against R6's 2; the row is the proof and I accept the trade, but it is the film's one standing rule break by design.
- s2's carrier is 127×25 px with ~10-px type in the landscape (portrait ~150×38). The same string is legible on the bubble at 5.2, so nothing is lost — but the film's first carrier is a speck.

**3D.**
- The result is still one of the sheets: ambient sheets measure 60–78 × 75–82 and the result 80×95, all with a heading bar; the only mark is an 8-px teal bar ((88,154,141) at y 912 portrait) on a body that samples (100–120, 110–130, 108–130) — no teal anywhere else on the page.
- The s6 page still rises from `docs_world()`, 361 px outside the portrait frame, so in the portrait it enters from the left edge with no origin in the shot.
- The services bot's hand spikes to 5.13 m/s at 25.90 (`arm_solve` branch flip) — third round named, still open; it is the only limb in the film that breaks R11.
- The sky's grain is a 1-row dither: even rows average 3.6 luma darker than odd rows across a 20-row patch at 17.70 — invisible on a phone, visible as scanlines at 1080p on a monitor.
- The fourth digit on the palm is right in construction and unreadable at 92 px (8 px per finger) — taste, not a fault.

**Montage.**
- The bed peaks at 0.72 while the loudest foley is 0.392 (chip at 18.70) and the cut impacts are 0.460 / 0.565 / 0.581 / 0.612 / 0.499 — at 3.0 the impact is 0.1 dB above the music. Thin in v41, thinner now.
- The 14-px vertical offset on the name→receipt swap reads as a crossfade at 18.67, not a smear. Accepted.
- The 21.8 cut steps −10.97 landscape / −14.46 portrait; the landscape lost 1.7 luma because «Он работает» is 11 characters where «24/7» was 4 — the cut is now carried by the copy.
- The end-card lockup is up from 25.9, on the cut frame, while the page is still in the tray at 26.7: 6.9 of the film's last 7 s play under a static wordmark. Not new, and it is the mechanical reason the beat's mean cannot move — if the page goes to the lens (fault 1) it stops mattering; if not, move the wordmark to 29.0.
- The portrait gives the landed page 0.95 s before the fade (31.50 → 32.45); the landscape gives 0.7 s of a face.

## 3. Good, and must not be touched
- **s4's causality, closed.** Header and tick on one frame at 19.28, the chip back at 18.94, «исследование» gone at 19.28, the 19.58 tick deleted. Verified at 19.30 and 19.60: request → work → return → result, once.
- **The s2 hand-off.** The card's centre (1092, 927) against the palm's (1095, 940); the fingers close four frames after the landing; eight frames of rest before the fade. The best hand work in the film.
- The s3 turn: edge-on at 11.60, the back face identical, no blank card, a foley on it.
- The s4 head turn: 0.26 rad, visible between 17.70 and 18.10 (features shift ~12 px on a 120-px head).
- The plate: one line, no `[канал]`, the bead 14 px clear, nothing printed on the head.
- «12 писем за час» / «5 встреч за час» — one unit, and the two numbers finally compare.
- The station windows, the night, the 21.8 cut at −11 / −14.5, the portrait's s4 stack and end card.
- The portrait's 10.0 cut: 5.20 |Δ|, +3.61 luma, against 2.59 / +0.74 — it is a cut now.

## 4. Verdicts
**Horizontal — 8.6/10** (v41: 8.6). The round closed fault 2 completely and put an act in all four beats; the plate is untouched and the s2 hand-off is the film's best hand. It earns nothing back because the payoff still has no room and no time: 3.27 s of near-still, the longest in the film and 0.34 s longer than before, ending in a page the size of a stamp with 0.7 s of a readable face. **Single change:** send the page to the lens — release 30.90, scale 1 → 2.6, out of frame by 32.30.
**Vertical — 8.4/10** (v41: 8.3). The portrait gained the most this round: the 10.0 cut is a cut, the page lands in frame beside the plate at 31.5 instead of behind a corner at 31.7, and «Он работает» at 128 px holds one line. It loses on the last second — the page abuts the plate's border and the fade starts 0.95 s after it lands. **Single change:** release at 30.70 so the result lands at 31.20 and has 1.2 s before the fade.

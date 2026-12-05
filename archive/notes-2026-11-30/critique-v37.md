# Critique — v37d (32.8 s, six beats, five cuts)

Watched `generated/mahbot-promo-v37d-1920x1080.mp4` and `-1080x1920.mp4` (984 frames, 30 fps); v37/b/c only to confirm they are superseded. Per-frame luma and frame difference at 480×270 / 270×480; the link sampled along its own chord frame by frame; the s4 cables traced row by row at 17.3 in both cuts; the s3 card, the s4 stack, the HUD box and the 21.8 blend measured on pixels; audio peak and 5 ms envelope on the bed WAV and on the delivered films; both HTML files read for what the picture cannot show. Judged against `ad-brief.md` (R1–R20), `scene-v37.md`, `critique-v36.md`.

**The plate is v37 in both compositions** — four `src`s, both nights, `currentTime = filmTime`. Verified on frames, not on the note: the 25 mm brow gap, the 6 px stars, the link's new envelope and the 38° cable fan are all in the delivered film.

## The three faults that must be fixed next

### 1. s3's card says "new models" for the third time, and half of it is empty for the whole beat

At **13.0** the card is **1237 × 308** (x 347–1584, y 485–792) and its type sits in the top **120 px**: the bottom **152 px — half the card — is empty dark**, and it is empty from **10.6**, because the card's height never changes while its content arrives in three steps. The portrait is the same card at 497 tall with 225 px empty (45%). A card twice as tall as its text reads as one that is still loading, which is the fault this round was sent to kill in s4. And the title the round installed, «Новые модели», is the third statement of the same fact: s2 asks «Есть новые модели?» at 3.35, answers «12 моделей → 3 новые» at 4.80, and s3 now titles its card with the same two words at 10.6. What the change removed is the only frequency claim in the film: with «каждое утро» gone, the ad promises one delivery at 08:00, not a habit — and «каждое утро» was never redundant with «08:00» (frequency against time is exactly the pair that makes a routine). R7 (text repeats what the picture already said) and R2 (the beat's claim is «Без вас.», and the card does not carry it).

**Fix:** retitle to the recurrence, not the content — «Каждое утро» back, or «Утренняя сводка» — and set the card to its content: 308 → ~190 px in the horizontal, 497 → ~330 in the portrait. One CSS number and one string; the beat's three events (10.6, 10.6+0.4, 13.0) are untouched.

### 2. The last frame says the same thing twice and asks for nothing

At **31.5** (and at 32.7, under the fade) the frame carries «скажите слово — он уже делает» and «НАПИШИТЕ ЕМУ / ОН ОТВЕТИТ». Both are the same sentence with the nouns swapped: *you speak, it acts*. The round spent the film's only piece of new information — «с любого устройства» — to buy that restatement, and «он ответит» is a weaker promise than the «он уже делает» eight pixels above it. The plate is still not an address: no handle, no domain, no arrow, nothing a viewer can act on, for the film's last **5.1 s** and its only ask. R7, and the ad ends on an instruction with no destination. (The editor is right that inventing a channel breaks the brief's no-invented-facts rule — but a button that cannot be pressed is not the alternative.)

**Fix:** one line, one new fact. If the owner has a channel, the plate's second line is that channel («@mahbot» / the domain) and the first line goes, because «напишите ему» is already implied by a handle. If there is no channel, cut the plate: end on the wordmark and the tagline — a complete brand ending — rather than a button that leads nowhere.

### 3. The film's two loudest moments after the 15.4 cut are a chat chip and a text cell, not the cuts

Measured peak sample on the bed and on both delivered films: **4.80 — the chip «12 моделей → 3 новые» fading in — 0.563**; **19.05 — the «−12% к плану» cell arriving — 0.556**. The five cuts: **0.191 / 0.289 / 0.572 / 0.349 / 0.342**. So four of the five cuts are quieter than a chip in a chat window, and the s2→s3 cut at 10.0 (0.289) is **half** the level of the chip that follows it. R19 is built on the impact carrying the cut; here the hierarchy is inverted — objects outgun edits, and the two cells, which are the *same* event, are **7.3 dB apart** (value 0.240 at 17.76, comparison 0.556 at 19.05).

**Fix:** one pass on the mix's dynamics, not its content. Bring the chip to ~0.30 and the comparison cell to ~0.30 (matching the value), or lift the four quiet cuts to 0.45–0.50. Either way the order must be cuts > objects > cells.

## Smaller faults

**Copy**
- s4 is 3 cards / 7 nodes against R6's 2 blocks; 54 characters. Named, not re-litigated — it cannot be fixed without deleting a card.
- «12 писем» and «8 слайдов» are still counts without a comparison (R7). The editor's defence is right about baselines and wrong about the fix: a *state* («почта разобрана», «слайды готовы») is a claim and needs no baseline — it only costs the numbers.
- After the window leaves at 8.02 the beat's only text is the chip, and it shrinks with the card: **337 × 67**, text ~**28 px**, for 1.98 s — under R5's 32 px at 1920×1080, and the beat's payoff is its smallest type. In the portrait the same chip is ~26 px against R5's 44.
- The CTA's second line arrives at 29.0, so the plate is a one-line button for **1.76 s** (27.24–29.0) with a reserved empty second row.
- s1 and s6 both end on «делает» — bookend, taste, keep. s3/s5 «сплю»/«спите» is now a question and its answer 10 s apart; with s3 retitled it stops being a repetition — leave it.

**3D**
- The link's two firings are invisible: the thread renders at **89 %** of the flare (190 against 213), and on the delivered film the chord's mean runs **108.8 → 93.5 → 100.7** while the bead's peak only goes **124 → 137**. What is on screen is one continuous line for 4.9 s — which is what I asked for, but the two pulses and the spark cost work and do not land. Either accept the continuous line or take the thread to 0.22 as the designer offered.
- The portrait's two cables converge to **30 px** at the hand and read as one cable with a 210 px spur: (930,340)→(1021,1100) and (1042,910)→(1052,1120). The landscape's 38° fan is fixed; the vertical's replacement is not a fan.
- The chip is still ~106 × 28 px against a ~20 px palm.
- DOF is on and measurable but the stage is 0.75 m deep; the room still reads flat.

**Montage**
- 10.0 in the portrait is **|d| 2.81**, and that is **not** a fault: it is a match cut on the same room, same camera, same hero, and the text carries it (a 4.5× step over the 0.616 median). Removing the exposure bloom was right; do not put it back.
- 21.8 carries **−8.58 / −9.12** on the cut frame and finishes in 4 frames (57.3 → 36.7 by 21.93). No ghost: frames 21.80 and 21.83 align to the pixel.
- 25.8 in the portrait is now **+7.70** against the horizontal's +6.98; no flash at 25.9, the 0.26 s settle is invisible.
- The chip is drawn inside the open card for ~0.2 s (17.58–17.80) before it goes; it reads as the task being absorbed, not as a foreign object — leave it.
- s5 has a 3.2 s near-still (22.07–25.30) against R3's 2.0; the camera and the 24.2 cable draw carry it — leave it.

## What is good and must not be touched

The link's geometry and its new life: **3.10 → 7.97**, 4.9 s of the 7 s beat, drawn over 8 frames and retracted over 8, biggest step **12.5 of 255** in a frame against v36's 100 %; the anchor still on the panel's corner (397, 632), the bead at the far end, no face crossed. **s4's figures on the cut frame** — at 15.4 the two side cards read «12 писем» and «8 слайдов» and the middle is the open question; the loading screen is gone, and the open card's value at 17.77 (frame 533, a 7.62 pop that settles 5 px over 4 frames) is right: the card opens onto its total. The landscape cables: y 706 / 408 / 152, 194 / 471 / 721 px, 37 / 11 / 4° — three connections at three distances. The portrait stack's 19–22 px gaps. R10: the HUD label is off at **25.80** (0 px over 80 in the label band) before the wordmark arrives — one logo per frame. The brow's 25 mm gap, the 6 px stars, the night (0.63), the smile, the right edge. All five cut impacts within ±1 frame (3.00 / 10.01 / 15.43 / 21.81 / 25.82). The copy: «Ещё тёплые.», «А если я сплю?», «128 400 ₽ −12% к плану», the 5-word tagline, the fade (last frame 2.92).

## Verdict

**Horizontal — 9.1/10** (v36 9.0). The beat that held it at 9.0 is fixed: s4 now opens with two results and one open question and the middle card opens onto its total, and the link is present for 70 % of its beat with eased ends. What costs it now is copy, not picture — s3's card and the final plate. **Single change: the last frame — one line that says where to write, or no button at all.**

**Vertical — 8.7/10** (v36 8.6). The exposure settle at 10.0 is gone without breaking the cut, the last cut steps +7.70 instead of +1.08, and the stack has real gaps; the s4 beat reads better here than in the horizontal. It is held by the two cables that converge into one and by s3's card, which is emptier here (45 %) than in the horizontal. **Single change: one cable in the portrait, ending on a star in the left sky, instead of two that share 80 % of their path.**

# Critique — v31 (32.8 s, six beats, five cuts)

Watched `generated/mahbot-promo-v31-1920x1080.mp4` and `-1080x1920.mp4` (984 frames, 30 fps, one AAC stream, both 32.800 s). Per-frame luma and difference at 480×270; teal-glyph tracking inside the head box (x 830–1090, y 680–940) and across the portrait's lower half; eye-centroid tracking for the head; frame-by-frame dumps of every chip leg in both cuts; hand crops of the v30 and v31 plates at the same timestamps; loop-identity test of the plate; column profiles for the seam and the antenna bead; decoded audio compared sample by sample with v30; both HTML files. Judged against `ad-brief.md`, `critique-v30.md` (its «не трогать» carried verbatim) and the owner's two focus points.

**Two of the three named faults are closed, the third is half closed.** The face-crossing is gone: in the same box that read **136 teal px at 18.00** in v30, v31 reads **0**, and the maximum across the beat is **52**, all in y 808–885 — his own eyes. The palms are correctly measured: at 17.28 in both cuts the chip sits on the hand, and the descent starts below the chin. The portrait's antenna is clear: the third card ends at **1062–1068**, the bead's bright top is at **1124–1132** — 56–62 px of air where there was none, and the bead now peaks **87–90 luma** instead of 108 under the card. The portrait's task has an origin again: at 16.90 the chip is at (731, 1153), falling out of the stack. The seam is still closed (trunk profile flat, 135–141 across 26 px at y 150). Copy is byte-identical between the two files (43 nodes / 308 characters by my parse); the audio is bit-identical to v30 (md5 `bda890a1…`, max sample difference 0.000000).

**The third fault is half closed because the gesture is there and cannot be seen.** The hand does close — the v31 plate differs from v30's exactly in the hand crop, up to 13.4 mean in a 180×110 box — but that box is **0.95 %** of the frame, the chip that covers it is 4 032 px (0.19 %), and the head dip measures **5 px**, not 8: the eye centroid at 17.60 is 87.3 against 81.3 in v30, 2.5 % of the head's height. The editor's headline evidence — "the median rose by a third, 0.557 → 0.733" — is a change of metric, not of motion: measured like-for-like, v30 is **0.729 → 0.733** (h) and **0.984 → 0.985** (v), and the hero's own region moves **less** than in v30 in every beat (0.82–1.00 of v30's mean, s4 at 0.82). The round added a gesture that the film's own motion floor cannot register.

## The three faults that must be fixed next

### 1. The palm is where a worker's chest already is, so "he takes the file" and "the file is pinned to a worker" are the same image — and it is gone in five frames

In the horizontal the two palms and two of the three stations are the same point: **CH_PALM[0] (712, 977) against CH_ST media (715, 975) — 3.6 px apart; CH_PALM[2] (1210, 975) against CH_ST code (1185, 990) — 29 px.** The chip is 140×45 with `margin: -22px 0 0 -70px`, so those coordinates are its centre: the rectangle "in his hand" and the rectangle "on the media worker's chest" are the same rectangle in the same place. At 17.28 the crop shows the chip centred on the hero's palm — which stands directly in front of the media worker's torso — with the hand behind the card and only its fingertips at the edge; nothing in the frame says whose the file is. The hero's hands were parked on two delivery points and nobody noticed, because until this round nothing landed in them.

What follows is a **979 px hand-off in 0.16 s — 204 px per frame** (17.48 → 17.64, chip 0 from (712, 977) to (1690, 1025)); the return is the same 979 px in 0.20 s. So the sequence is: six frames in the palm, then the fastest object motion in the film, and the chip's two states are 3 px apart on the way in and 979 px apart on the way out. R11 in spirit (no move shorter than six frames), and the round's own image destroyed by its own exit.

**Fix:** hold the chip **15 frames** in the palm at **scale 0.55** (77×25, small enough for the fingers to read), give the hand-off **0.36 s**, and separate the two meanings by motion rather than position: the forearm lifts 8–10 px as the chip leaves, so "he hands it on" is a movement and not a jump between two chests. If the plate is re-rendered anyway, move the palms 120 px inward and the ambiguity goes away.

### 2. The gesture is a loop tic: it fires three times per eight seconds in every beat, and answers nothing in five beats of six

The plate is five identical 8 s loops — the frame at t against t+8 differs by **0.24–0.33**, which is grain, at 0.5, 3.0, 5.0, 7.07, 7.47 and 7.95 — so every closure in it recurs every eight seconds, and each beat's offset drops the same pantomime at a different moment. The editor's own table says it: s2 closes at 7.47 / 7.91 / 8.35, s5 at 23.07 / 23.51 / 23.95, s6 at 29.05, and **nothing happens there**. The film therefore shows about a dozen hand closures and three of them mean anything; a body that clenches every few seconds reads as a tic, not as an answer, and the owner asked for the opposite. R14 forbids the camera carrying the loop's period; the body now carries it.

Worse, in s2 — the one beat where a message genuinely arrives, i.e. the owner's ask at its most literal — the chat window's bottom edge is at **y 768** and the hero's crown at **705**: the window sits on his head at 8.0, so even a head answer would be half hidden. The editor asks whether this matters. It does: it is the beat where the answer should be visible.

**Fix:** six plate segments, or cut the closures out of the loop and drive them per beat in CSS on the three arrivals, the card's growth at 12.4 and the CTA at 29.0 — and lift the s2 window 100 px so the head is not under it.

### 3. In the portrait the chip goes through a worker's face on the way in and lands under the TikTok rail

Teal-tracked at 17.05 (720, 1260), **17.10 (780, 1320)**, 17.15 (840, 1500). The media worker's head is **750–893 × 1303–1410**; the chip is 190×61, so at 17.10 it occupies **685–875 × 1290–1350** and covers the top-left half of that head for about six frames. This is the same class of fault the chain closed for the background workers twice, reintroduced by the lane at x 800.

And the landing: the right palm is **(966, 1639)** with the chip 152 px wide, so it spans **890–1042** — entirely inside R8's "nothing right of x 900 below y 840". The portrait's centrepiece lands under the like button. The same leg is **726 px in 0.16 s** (145 px per frame).

**Fix:** in the portrait, deliver to the chest at **(544, 1645)** as in v30 and let the hand close there — one move that clears the rail, the worker's head and the 726-px leg. Chip 1 already proves the principle: palm (955, 1605) to station (952, 1448) is 157 px straight up and is the only hand-off in the film that reads as handing something over.

## Smaller faults

**Copy.** s4 still carries **101 visible characters in 15 blocks** (R6: 60 and two) — unchanged, because no word was written. The chips, which are now the round's carriers, carry **two grey bars** (52 and 30 px at 112 px wide): a viewer cannot tell письма from смета from презентация except by the icon. «12 моделей → 3 новых» appears once, for 3.8 s. The caret still blinks for 5 s in an empty field under an answer that needed no typing. The worked example is still смета.

**3D.** The dip is 5 px, not 8, and nothing else in the body moves: shoulders, elbows and trunk hold one pose for 33 s (R11, R12) — the hands are the only animated part, in their eighteenth pass. Each closure is the same curl at the same speed every eight seconds — the same grip about a dozen times in the film. The chip is a flat DOM card in a 3D frame, and it is the same dark slab with a teal glyph as the workers' screens: at 17.40 it lies on the code worker's screen and reads as part of its UI. No contact shadow under the chip on the hand (R15); its shadow is a CSS `box-shadow` with no AO to answer it. The far rank is still 55–60 % of the hero's head height; the antenna still passes behind the CTA plate in the last 2 s.

**Montage.** The cut at 10.0 is still the softest (**12.77**) and s3 still the flattest beat (**0.550 / 0.564** at 12.97 / 13.00). 25.8 is still a one-frame night→day (**+14.00 h / +22.83 v**). The portrait's 21.8 still steps **−5.96 luma** — better than −7.56, still a grade carried by the cut. The portrait's night is **4.8 luma brighter** than the horizontal's (45.6 against 40.8). The opened card is still empty **17.00–17.30**. The mix is bit-identical to v30, so no foley was written for the three closures that did not exist last round (R20).

**Vertical.** The left palm at (141, 1629) puts the chip's left edge at 65 px — inside the frame, but with 65 px of margin on one side and the rail on the other, the portrait's two hands are not a pair. Everything else about the portrait's staging is better than the horizontal's.

**Reporting.** Peak −2.86 dBFS and RMS −23.06 reproduce. My inventory gives 43 nodes / 308 characters against the editor's 44 / 309 (the wordmark splits into letters); what matters is that the copy is identical in both files, and it is.

## What is good and must not be touched

The face-crossing fix and the box it was measured in; the palms' measured positions and the descent that starts below the chin; the portrait's origin restored (the chip falls out of the stack); the stack lift — 56–62 px of air and a bead at 87–90 luma; chip 1's vertical hand-off, palm to chest, 157 px straight up; the seam still closed; the chest at 1645; the return bow of 55 px; `#pulse` above the chips; the three staggered arrivals 17.28 / 17.72 / 18.16; the 0.12 s absorption; the returns at 17.90 / 18.48 / 18.92; the copy, untouched for a second round; the sound, untouched and correctly so; the six offsets, the six clips and all five cuts; and everything standing from v26–v30.

## Verdicts

**Horizontal — 8.8/10** (v30 8.9). It closed the fault that mattered most — no file crosses his eyes any more, and the file now stops in his hand — but the hand it stops in is standing on a delivery point, the card is bigger than the palm, and five frames later the file is at the other end of the frame. The mechanism exists; the image does not. Single biggest change: **hold the chip 15 frames at 0.55 and give the hand-off 0.36 s** — that alone turns a teleport into a gesture.

**Vertical — 8.5/10** (v30 8.4). It closed all three of last round's faults — no face, no seam, no antenna — and restored the origin of the task, which was the beat's biggest hole. What holds it back is that the new route crosses a worker's face on the way in and lands the centrepiece under the platform's own buttons. Single biggest change: **deliver to the chest at (544, 1645) and close the hand there** — one move that fixes the rail, the head and the 726-px leg at once.

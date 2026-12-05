# MahBot promo — the brief (living standard)

Living standard, not a snapshot: every pass is judged against these rules. Updated 2026-11-28 — the v12
diagnosis and the v13 work lists were removed because they were done or no longer true. The current
work order is the newest `critique-*.md`, and the current state of the film is what the compositions
(`index.html`, `index-vertical.html`) actually contain.

## 1. Rules (checkable — a scene that breaks one is not shippable)

**Structure**
R1. The promise is legible by 1.5 s; the first product-UI pixel is on screen by 4.0 s. No logo-only opening longer than 3.0 s.
R2. Each beat carries one idea and one claim — a beat may not carry two claims. Where the beats begin and end lives in the compositions and is the editor's to set.
R3. Inside a beat a new visual event (message, card, number, tick) lands every ≤ 2.0 s. No frame stays unchanged longer than 2.0 s.

**Text**
R4. A text block stays on screen ≥ chars ÷ 10 seconds — reading it twice at Netflix's 20 characters/second. 30 characters → 3.0 s.
R5. No card exceeds 2 lines × 30 characters; no headline exceeds 5 words. Body ≥ 44 px at 1080×1920 and ≥ 32 px at 1920×1080; captions ≥ 64 px and ≥ 56 px respectively.
R6. Never more than 60 characters visible at once in a beat, and never more than 2 text blocks (headline + one support).
R7. Text never repeats what the picture already says. A number gets a comparison, not a label: "1 083 073 строк" is noise, "в 4 раза быстрее" is a claim.

**Vertical**
R8. All text inside x 120–960, y 250–1300 of 1080×1920. Nothing readable below y 1300, nothing right of x 900 below y 840 (TikTok action rail).
R9. The 3D stage's top edge sits at y 1300 in portrait; no text pixel lands on a bot.
R10. One logo per frame. The plate's baked "mb" and the HTML wordmark never appear together.

**Motion**
R11. No limb starts or stops without an ease. Every hand move ≥ 6 frames (0.2 s at 30 fps), 2–3 frames of anticipation in the opposite direction, speed peaking mid-move.
R12. No pose is held dead. Holds are moving holds: 0.5–2 mm drift, ≥ 3 frames.
R13. Follow-through after contact: fingers close 2 frames after the hand lands, head lags the trunk 3–4 frames, antenna 5–6, shoulder pad 2.
R14. Camera motion is noise, not a sine: two layers (0.1–0.2 Hz drift ±3 cm, 1–2 Hz jitter ±2 mm) plus 0.3° roll; no component with the period of the 8 s loop.

**Look**
R15. Every object that touches the bench darkens it by ≥ 15% within 8 px of the contact line (contact shadow or AO).
R16. ≥ 3 material families (roughness 0.05 glass / 0.40 brushed shell / 0.75 rubber); no two adjacent parts on the same roughness; roughness breakup 0.05–0.1.
R17. Hero hands in focus, far rank ≥ 1.5 px soft at 1080p (f/2.0–2.8, not f/4).
R18. Grain 3–4% at 1080p inside the 3D render (it hides banding in dark gradients after platform recompression); one warm key against the cool fill, ≥ 4:1.

**Sound**
R19. Every cut has an impact whose peak is on the cut frame ±1; the whoosh ends where the impact starts.
R20. Every visible hand action gets a foley event (servo, paper, key) within ±2 frames.

## 2. Sources, and where the brief picks a side

- Netflix Timed Text Style Guide — 20 CPS adult / 17 children, 42 chars per line, 2 lines, max 7 s. Used for R4/R5.
- UK CAP/ASA guidance on supers — 5 words/s hold, +3 s recognition for 10+ words. Used for R4's read-twice margin.
- TikTok in-feed template 240/660/120 px at 1080×1920 (manypixels, primores, starti); Meta Reels 269/672/65. Used for R8.
- Walter Murch, *In the Blink of an Eye* — Rule of Six: emotion 51, story 23, rhythm 10, eye-trace 7, 2D 5, 3D 4. Why R3 protects rhythm but R2 protects story.
- Thomas & Johnston, *The Illusion of Life*; Richard Williams, *The Animator's Survival Kit* (the moving hold). R11–R13.
- Material Design 3 easing/duration — decelerate on entry, accelerate on exit, 200–300 ms. The ease logic behind R11.
- mediascaleup, "How to get camera shake right" — noise, not regular oscillation; slow drift + fast jitter + roll. R14.
- Mimetry, "3D packaging rendering: the details that define perceived quality" — roughness variation, contact shadows/AO, moderate DOF. R15–R17.
- thecascadehub / sonilo whoosh guides — loudest point on the cut frame, whoosh as long as the move. R19.
- refs.video shot teardown of Apple's iPhone 17 film (51 s, 16 shots, median 2.52 s) and segwise's five-act ad anatomy — the 3 s hook and the beat cadence.

Disagreements, and the brief's side:
- **Text speed.** TikTok creative guidance says 5–10 words/s (30–60 CPS). The brief takes Netflix's 20 CPS: Russian words run ~1.3× longer than English, and 30+ CPS is a caption for people already watching, not a hook for people still deciding.
- **Safe zone.** TikTok's ad template keeps 660 px at the bottom, organic creators use 420. The brief takes 620 (text stops at 1300): within 50 px of both ad templates and still leaves 1050 px of height, the minimum for a headline plus a stage.
- **Grain.** Clean-CG product films often ship grain-free. The brief takes 3–4%: this film is dark teal gradients at 1080p going through platform recompression, and grain is the cheapest defence against banding.
- **Voiceover.** Most 40 s product films narrate and keep cards to 2–3 words. This one stays wordless: a synthesised Russian voice would cheapen a piece whose whole argument is craft, and a real one is not in today's budget. The cost is that every word must be earned on screen at 20 CPS — which is why R4–R6 are strict.



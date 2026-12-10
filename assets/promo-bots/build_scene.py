#!/usr/bin/env python3
"""Builds the vork scene for the MahBot promo: a row of small bots at work.

One generator, two cuts. `--layout landscape` emits the horizontal cut and
`--layout portrait` the vertical one; the acting, the props and the mark are
common to both, and only the staging, the camera, the mark's height and a few
light levels differ.

The row sits in the lower third of the frame and the upper half stays empty and
dark, because this clip is a background: titles and graphics are laid over it.
Four stations stand on a dark, faintly reflective bench, and a fifth worker -
the hero - stands in front of them, facing the lens. Each station must read as
*a specific job* at 1080p: if the motion is too small to read as "drawing" or
"cutting" it has to be made bigger, not explained.

  documents  a rack holds the sheet being worked and a real stack of paper sits
             beside the bot. The station plays FOUR ROUNDS, one per pass through
             the module, and they are four different jobs in the same props:
             (0) lift the rack page, turn it and tap it twice with the right hand
             while the left holds it; (1) take the loose sheet out of the rack,
             hold it up to be read, and set it back CROOKED - it stays crooked
             for the rest of the plate; (2) carry the pile's top page off the
             stack and lay it flat on the bench, so the pile is one page short
             from then on; (3) hold the rack page up with both hands, turned and
             high, for the finale. A page moves only while a hand is on it, and
             that is now true of the rack page too: it used to follow round 0's
             path in every round, so in the three rounds that work on other
             props it rose 0.25 m out of the tray on its own and stood there
             unheld (157 mm from the nearest finger at 24.2 s, 55 px at 1080p).
             Each round now authors the page it actually works, and the rounds
             that do not lift it leave it in the tray, where the left hand rests
             on its corner - or on the rack's rail, tapping, while the right hand
             reads. The loose sheet used to rise 0.20 m out of the tray on its
             own at the start of every module, four times, while both hands were
             elsewhere; its grip is now on the paper's edge instead of 42 mm above
             it, so the fingers close on the sheet (1 mm median, 16 mm worst)
             rather than on air.
  code       a terminal: a display on a foot and, in front of it, a key deck.
             The screen carries a ruled grid - a header row and three rows of
             four cells - and under it an entry row the bot types into. A ruled
             grid reads as a table at any distance, and the bar's length is the
             number's width. The typing happens on the deck, not on the glass: a
             hand cannot touch a vertical panel in front of its own chest without
             the forearm passing through it. The right hand rides the keys and
             each press leaves a lit cap and a character on the row above; the
             LEFT hand commits each line on a send key at the deck's end, which
             is also when the line clears. Four rounds, four different rows: a
             different number of characters, a different width for each, a
             different rhythm and a different start. And the table fills up: each
             committed line lights one cell of the twelve, in order, for good, so
             the terminal carries a result that is different at every point in
             the film.
  media      an editing desk split into two jobs, one on each side of the bot,
             because both in front of it reads as three arms. On its LEFT, a
             canvas the bot draws on with the left hand, one stroke at a time,
             each stroke appearing behind the fingertip: a slide (title, four
             lines, a chart), a page of copy only, a chart first, or three lines
             and one long bar - a different drawing every round. The wipe is a
             CONTACT: the hand sweeps the canvas in five passes and a stroke
             goes on the first frame the PALM OF ITS OWN ROUND is within 25 mm of
             it - the times are read off the solved arm of that round, not off
             the authored path and not off another round's hand, because the
             eased arm lags the path by up to 200 mm on a sweep and each round
             reaches the canvas on a different path (one table for all four
             rounds put the third round's strokes up to 154 mm from the palm;
             the worst erasure in a round is 18/13/19/12 mm now, hand surface to
             stroke surface, and the pen marker rides the palm). On its RIGHT, a film
             gate with a cutter over it, worked by the right hand, which rides
             the handle, tests the blade and brings it down: the strip parts, the
             far piece slides away, then the blade lifts and the pieces are
             pulled back together. The cut moves round to round. The two hands
             never cross and never share a prop.
  services   a patch bay, and the cords are in the bot's hands. A console
             stands in front of it with four sockets and a post at each end
             carrying two cords; each hand takes a cord, carries it across the
             console and seats it, and each seating lights its socket for good
             and brings up one of the four stars on the far wall. By the end of
             the plate four cords hang across the panel: the picture of a system
             that is patched in. Nothing is drawn across the sky: every
             millimetre of cable is inside the station's own 0.4 m.
             Before the first plug is pulled it works the board in SERVICE ROUNDS
             (NET_SERVICE): a hand lifts, crosses to a socket, presses it once,
             twice or holds it, or slides across two sockets, and comes back - a
             different gesture on a different socket at its own interval, never
             the same 1.75 s round at a fixed 1.8 s beat. Once every cord is home
             (the last seating is inside the night window, at 24.20 s) the worker
             CHECKS the connections it made (NET_CHECK) and then rests, instead
             of going on pressing sockets that have nothing left to give.
             The station's readable trace is the four lit sockets on the panel
             and the four stars on the wall; both are sized and levelled to read
             at 1080p in both cuts and in the night window, where the film's own
             grade and text bands would otherwise swallow them.

MOTION IS CONTINUOUS, and that is a property of the rig, not of each beat. Every
joint is sampled at the film's 30 fps, and no key may differ from its neighbour
by more than the move itself allows. What that costs, in the order it was
learned:

  - the two-bone solve used to aim a limb with a (pitch, swing, 0) euler, which
    cannot point a limb along a direction whose y component is larger than the
    limb's own yz radius - and an elbow hanging straight down is exactly such a
    direction. The aim then silently missed by up to 39 cm and the hand lurched
    as the target moved. It is a shortest-arc rotation now (quat_aim), all three
    euler components are emitted, and the worst hand-to-target error in the
    whole scene is 3.8 mm (the generator prints it as `aim:` when it is worse
    than 1.5 mm; --selftest proves the solve on reachable targets).
  - the euler that comes out of that aim carries a roll, and near a straight arm
    the roll is ill-conditioned: it flipped 150 deg between two frames while the
    palm moved 9 mm. The swing is rate-limited to MAX_SWING_STEP, and the elbow
    keeps its side by continuity with the previous elbow.
  - a head is not a servo. It follows its look target through a lag and neither
    its speed nor its CHANGE of speed is free (see `follow_rate`): a head that
    accelerates into a glance and settles out of it. A rate clamp alone gives a
    trapezoid - full speed on the second frame of a turn and zero on the last -
    which is a snap at both ends, and that is what the integrations worker's 27
    deg in a tenth of a second at 21.2 s and the hero's 24 deg in three frames
    at 18.70 s were. The look target itself is a weighted blend of every gesture
    in flight, not the first match, and the body's lean follows the weighted
    mean of the sides: an argmax flipped the sign inside one frame. The hero's
    head runs through the same follower as the stations', off a table, so
    bead_pt() and the emitted track agree frame for frame.
  - THE BODY FOLLOWS THE HEAD, and it follows all of it. A station's trunk takes
    a share (0.42) of the head's relative turn, two frames behind it, and its
    arms are then solved against the turned trunk, so the shoulder socket turns
    with the body instead of hanging off it by up to 55 mm. What it must not do
    is follow only part of the head's motion: the glance at the core used to be
    composed onto the look AFTER the follow, so the trunk never saw it and the
    head did the whole 24-45 deg alone; and where an authored body turn ran the
    other way the trunk counter-swung - the documents station took 0.25 of the
    head's angle, in the wrong direction for the first third of a second. The
    glance is composed before the follow now, the follow measures against the
    trunk's own yaw, and its lag is two frames: measured on the emitted scene,
    every station's body turns the same way as its head on 97-100 % of the
    frames where the head turns faster than 2 deg/frame, by 0.34-0.54 of the
    angle, and no body turns faster than 2.7 deg/frame doing it.
  - a BODY is sampled at 30 fps and is periodic in MOD. Both were wrong: at
    15 Hz a turn that took two frames became a two-frame linear ramp with a
    corner at each end (a 16 mm step of the integrations worker's head and both
    shoulders at 21.8 s), and `idle()`'s periods did not divide MOD, so every
    wrap of the acting clock stepped the media worker's body 12 mm - the largest
    single-frame body step in the plate. limit_rot() applies the same rate guard
    to any track that is emitted straight from a keyed pose - the hero's head, a
    prop's turn.
  - the WRIST's local track is not the wrist. Its local rotation is the inverse
    of the arm chain, so it turns exactly as fast as the shoulder and the elbow
    do together, while the palm - which is what the eye reads - is authored to
    hold one orientation in the world. Clamping the local track bounded a number
    and broke the picture: the clamp saturated for half a second while the arm
    swung, dragged the palm round with it, and let it snap back, so the sheet in
    the docs worker's hand wobbled by up to 14 deg inside one frame at 27.70 s
    in the portrait cut. The world orientation is authored now and the local
    track is whatever compensation it takes; every station palm turns slower
    than 6.2 deg a frame (was 14), and the joint that holds it still - the
    forearm-to-palm angle - swings with the arm, which is what a wrist does (up
    to 16.7 deg a frame at the arm's fastest swing, ramped, and the palm does
    not move while it does).
  - A MOVE EASES IN AND OUT, and that is a property of its timing, not of its
    path (see `ease_moves`). A keyed target travels at a constant speed between
    two keys, so a move that leaves a dwell leaves at full speed and stops dead
    at the far end. Every move - a hump of travel between two dips, not a whole
    run of them - is re-sampled through a raised cosine blended with the
    authored timing, which keeps both endpoints exactly (no contact moves, no
    arrival time changes) and puts the speed in the middle of the move.
  - the arm never works at full stretch (REACH_MARGIN, 96.5 % of its reach):
    near the end of a two-bone arm the elbow angle is hypersensitive, and a
    millimetre of hand travel turns the joint several degrees.
  - a free hand winds up and never quite stops (see `enliven`): a few frames of
    travel against the coming move, a millimetre of drift while it waits, a hair
    of overshoot as it arrives. A hand that is holding something winds up too,
    by less: a pen or a blade hops before it starts a stroke. The wind-up is
    deliberately small - a pull-back big enough to stay above the rest floor
    before every keystroke measured as six new hand-speed jerks in the row.
  - a hand with NO move at all still has to be alive. The wind-up only fires at
    the start of a move, so the coder's left hand - which never travelled at all
    - and the media worker's right stayed statues. Where a hand's path is still
    for longer than 1.8 s it re-grips: it lifts a centimetre, shifts and settles
    back onto the same point, so nothing it rests on is slid along and no
    contact moves. A gripping hand gets a smaller one after a longer stillness,
    so a stroke is never interrupted.
  - the HERO's hands are keyed poses, not solved targets, so they never went
    through enliven(): his right hand held one pose for 7.4 s at the start of
    the plate and for another 5.5 s from 10.1. hero_life() puts the same
    re-grips on his pose, inside a_pose(), so the palm and everything it carries
    (the report, the page) move with it and no grip contact is broken.
  - the hero's two hands receive three cards in 1.8 s, and two of them arrive
    0.5 s apart. Keyed event by event, a "back to the waiting pose" key landed
    0.01 s before the next card's catch key and the hand covered 26 cm in one
    frame. The s4 keys are one monotone schedule with a minimum gap now, and a
    card that arrives while the hand is still holding the previous one makes the
    hand dip and come back. The head's s4 keys are grouped the same way: two
    cards half a second apart are one look.
  - a prop is never pushed by the clearance test while it is in the air. The
    push that keeps a held prop in front of the hero's hand ramps in over 0.12 m
    of approach, which a sheet crossing the frame at 2 m/s covers in two frames:
    the s6 page lurched 86 mm sideways mid-flight and the s2 slip 0.36 m. Both
    are gated off until the prop has landed.
  - the code worker's hand moves between keys through floor + smoothstep,
    dwelling on a key and stepping quickly between: round() with a clamp flips
    at every half-cell and half a cell of travel happens in one frame, eight
    visible 15 px snaps over the typing beat, where the eased move reads as
    4 px, 4 px, 3 px.

THE HERO'S FACE is the one place where the rig is forked, and the fork is a set
of VALUES (FACE_HERO beside FACE_STATION), not a second rig: the stations keep
the face they had, frame for frame (their nodes and their smile/brow/blink
tracks are byte-identical), and only the hero's head is built from the other
dict.

THE EYE is a DRAWN lens inside a hairline ring - the design the owner chose out
of the round that followed the pupils' rejection, and then tuned twice with his
own words: the eyes a little larger, the ring round them about half as thin
again, and the face charming rather than prim ("все еще выглядит немного
чопорно").

  - no pupil and no catchlight body. Nothing sits in the middle of the eye and
    nothing small stands in front of it: the bead that read as a glass eyeball is
    gone rather than darkened or shrunk. What the eye shows is a DRAWING carried
    by the lens's own vertices (THE LENS AS A PAINTED DOME, below): a slight
    vertical falloff, a large soft highlight in the upper right of each lens and
    a smaller one low and left. The drawing is authored once and NOT mirrored,
    and it does not need to be: there is one key light in the shot, so the same
    side of both lenses catches it - measured on the still at 5.0 s, the bright
    core sits at (942,803) in the left eye's box (917,790)-(954,829) and at
    (1008,801) in the right eye's (983,789)-(1016,827), i.e. upper right of both,
    which is upper-inner on the left eye. A highlight is a patch of the lens's
    surface, not a second body standing on it.
  - the LENS is the sphere the plain eye was cut from (rho 36.2 mm, 9 mm proud),
    so its silhouette is the skull intersection - 39.5 px across in the landscape
    cut - and the ring's band passes BEHIND it. That is why the eye reads larger
    than the aperture it is seen through (35.0 mm, 38.2 px).
  - the RING is a torus standing proud of the skull, 1.25 mm tube, inner edge
    35.0 mm, outer 37.5 mm. Its tube has halved twice - 5.0 -> 2.5 -> 1.25 mm -
    while the inner edge is the circle that stayed put and the dark footprint's
    outer edge never moved: the eye grew into the ring, the ring did not grow.
    At 1.25 mm its cross-section is sub-pixel, so its tessellation is 96x20 - its
    outline is all the eye has to read the frame by. A trial 128-segment ring
    bought nothing and was reverted; what can bite the outline is the SKULL's own
    faceting cutting it, which is why the ring has to stand clear of the skull -
    and it did not. At the head's radius (165 mm) the skull is already 3.8-4.3 mm
    behind the tangent plane at the ring's own radii, so a ring whose centre
    plane sat 3 mm behind that tangent had its BACK 0.5 mm inside the skull at
    the inner edge and grazing it at the outer: the band was a torus half-sunk
    into the head, and what the camera saw of it depended on which side of the
    eye the skull's facets fell. EYE_RING_Z is now 0.0, the tangent point
    itself, so the whole tube stands 2.5-3.1 mm clear - 1.7 mm even allowing the
    skull's 0.8 mm facet error - and its silhouette is its own all the way round.
  - the ring is LOAD-BEARING IN THE TWO DAY PLATES, a frame at night. In the day
    plates the lens sits close to the skull's own luma - a few luma over the
    forehead in the landscape day, and slightly UNDER it in the portrait day, so
    there the dark band is the only thing that makes the eye read as an eye
    rather than a shadow. In the two night plates it is not what makes the eye
    visible: the lens is 40 and 23 luma over the forehead and 80-110 over the
    skull beside it, so it reads on its own, and the ring only frames it and
    stops it blooming into the dark.
  - the lens's own edge goes DARK where the band begins: the drawing fades to 2 %
    of its value over its last 6 % of radius, so the band is never lit by the
    lens standing behind it. Without that fade the band stopped reading as a line
    over a 66 deg arc of the left eye at 4.0 s, because the lens's rim was
    lighting the band's inner wall - the measurement is in lens_drawn's docstring.
  - the ring AT 1.25 mm is 1.4 px in the landscape cut and 2.3 in the portrait.
    The face probe's `rim` width reads 0 px at that thickness - the same reading
    it gives a face with no ring at all - so tools/ring_probe.py reports the
    geometric band width and the rendered equivalent width instead, and both stay
    readable at a hairline. It measures BOTH eyes, because they are not the same
    frame: the head is lit from one side, and the eye facing away from the key
    sits against a skull of ~107 luma where the other's is ~148. That eye is
    where the half-sunk ring gave out first - it separated on 68 % of its
    circumference in the landscape day plate, with its weakest 30 deg arc at 19
    luma, and on 64 % at night - and it is the reason the ring now stands clear
    of the skull and its seat is matte. A table holding one eye said "100 %"
    about a face that did not hold it.

THE BROW AND THE MOUTH were reworked with the eye, because the owner's "чопорно"
was not the eye alone: the two straight level bars were the sternest thing on
the face. The brow is shorter (0.062 -> 0.042 wide) and thinner, matte instead of
glossy, YAWED by 0.34 rad so it follows the skull, and CANTED - `brow_cant` is a
MIRRORED roll that raises the outer end of both brows, while the stations'
`brow_tilt` is the asymmetric lean and is untouched. 0.14 rad at a 5.8 mm radius
lifts an outer end about 1 mm, a few pixels at delivery size. The mouth is wider
(side pieces 0.030 -> 0.034) and its side pieces turn up 0.30 rad at rest. The
yaw has to be carried in brow_raise, because the brow's rotation track replaces
the rig's.

WHAT THE FACE KEEPS from the face it replaces, because the owner's complaints
were about the eye and the expression, not the rig:

  - the brow's material is darker and matte (base 0.030 -> 0.013, roughness
    0.55 -> 0.88, specular_weight 0.10). Under the day key it read 124 against a
    145 skull; at night, where one lamp lights one side of his face, the
    shadowed brow sat at 62-80 against an 85-90 skull and the face carried ONE
    eyebrow for the whole night window. A darker, matte brow reads on both: 125
    against 169 by day and 76 against 96 at night (medians 90 against 96, 68
    against 96), and the night face fill keeps its day energy instead of being
    halved, which is what put light on the shadowed side.
  - the mouth is curved at rest: the side pieces are turned up by 0.30 rad at
    rest and 0.62 at the top of a smile, and they turn about their INNER ends
    (hinge=True), which keeps the joint closed. The rest angle is the LAST field
    of FACE_*["mouth_side"] and it was read from index 3 (the corner radius) for
    a whole round, which is why the delivered mouth was a flat 34x6 px bar and
    the smile rose 6 px; with the rest angle in place the corners stand 8.9 mm
    above the vertex at rest and the smile lifts them a further 8 px. The centre
    piece is a nub AND it rides the smile's own envelope (smile_bend `centre`):
    left where it was placed, the arms' hinged inner ends rose 6 mm at the top of
    a smile and the nub stayed behind, which is the dark tick that hung under the
    vertex.
  - the smile, the brow raise and the mouth all re-solve their z from the skull
    (face_z). A part that only moves up the sphere slides into it: the mouth's
    tips vanished into the head as the smile opened, and a 4.8 mm brow lift spent
    itself sinking rather than lifting.
  - the blink is longer (0.11 -> 0.18 s, closed for 0.10) so it reads as a blink
    at 30 fps rather than a two-frame flicker. With no pupil and no spark there
    is nothing left on the shut lid: the blink squashes the one eye node - the
    whole assembly, ring and lens - and the lid is clean.
  - a soft neutral fill 0.95 m in front of his head (landscape only, 14.0 day
    and night; nothing in the portrait, which is already lit close and bright)
    lifts the face out of the shadow the key leaves on it. It moves the frame's
    mean exposure by nothing (0.24 before and after) and the stations' heads by
    0.5-1.1 luma, which is denoiser noise.

Nothing else about him moves: the head's radius, its screen size and place, the
antenna bead (its box is pixel-identical at 1.32, 3.52, 23.0 and 28.42 s), and
the two palms the film's request and its point are solved from. The four
stations keep FACE_STATION, so they keep their bright pupils and the hero
becomes the only bot in the row without one - a row-level change that follows
from the design he chose and is visible in the frames.

THE TOP OF THE FRAME IS EMPTY. The upper half is where the film puts its
titles. What is left up there is the back wall, the stars the integrations bot
connects to, and nothing else. The junction is the hero: every packet in the
scene starts or ends at him. His antenna is the one asymmetric thing in the
row - its bead is raked to his right so the film's request card can cross over
his head without covering it (see ANT_ASSIST below for the measurement).

What crosses the frame is of three kinds, and all of it is transient:

  - packets, from the four stations to the hero: a bright head with a short
    tapering tail, thrown along the bench and caught, 0.5 s each, five a clip.
    The agents send to him, not the reverse. They never leave the row's own
    band, so the upper half stays empty.
  - the three OBJECTS of the list beat: a document, a code window and a
    findings sheet, each from the station that does that work, each taken in
    the hero's hand and sent up. This is the one thing in the plate that rises
    out of the row's band, and it rises only under the film's own task cards.
    The first two go to different hands and never meet; the code window and the
    findings sheet are both delivered to the hero's left hand, and their two
    windows are kept apart by time (S4_PLAN below), because two panels cannot
    share a palm. Each of them leaves its station on its own arc (S4_ARC): the
    document swings past the documents worker's shoulder rather than through
    the sheet that worker is holding up.
    The SIXTH beat's sheet is the one object that does NOT leave its station: it
    is the top sheet of the documents pile from the first frame to the last and
    is never gripped, never thrown, never in a hand. That finale is a gesture
    instead - the hero points at the site address the film prints above him -
    and a sheet held up in front of him only competed with the words.
  - no panel link: nothing is emitted from the hero's bead to the film's chat
    window - no thread, line or beam runs from his antenna to the interface.
    `panel_link` below is unused.
  - the stars, for the integrations bot only: four on the far wall, one for each
    cord it seats, each lit at the moment its cord goes home and lit for good.
    They are screen-anchored in both cuts (LAYOUTS star_px) to points the film's
    copy never covers, sized at 1.7 mm of radius per metre of distance (about
    19 px at the wall) and coloured warm, so a lit star reads as a lamp and not
    as one more speck of dust. There is no drawn wire: an earlier version grew a
    thread from the hand to a star and it read as a laser, not as a connection.

THE PLATE'S CLOCK. The plate is ONE continuous performance of `duration`
seconds and the film plays it straight through, so a cut changes the graphics
and nothing else.

  - the ACTING clock, per station, is continuous: the station's 8 s module
    always advances. Inside a work window (`timings.json` -> `work`) it advances
    at the module's own rate, so the authored moves play at the speed they were
    authored at; between windows it advances at HANDLING_RATE (0.62), which is
    what keeps the row alive - the bot keeps handling its props, slowly, instead
    of turning to stone. The rate changes over RATE_RAMP seconds, so no move is
    played at two speeds in two adjacent frames.
    It used to be gated instead: the module ran only inside a window and stood
    still outside it, and because a window is shorter than the module it also
    ran faster inside one (1.6x for the 5 s windows). That is where the frozen
    arms and the replayed-at-the-wrong-speed moves came from. Measured on the
    emitted scenes, the longest stretch in which no part of a station moves a
    pixel in a frame is 1.7 s (the integrations worker between two plugs, where
    it waits for the next cord); before, code was frozen 15.6 s, docs 12.9 s,
    media 12.0 s of the 40. The hero's own still stretch - 6.2 s in the middle
    of the film, under the whole s5 beat - is 0.8 s now: he re-grips, comes up
    off the pose and glances at the core and across the row.
  - the work windows now say WHEN a station's task is under way; they no longer
    gate the motion. One phase anchor per station (PHASE_AT) pins the module
    phase at one plate time - docs at 26.20 s, where the hand-over used to be
    (the reach went with the sheet; the anchor stayed, so nothing before it
    moved), the others at their first window.
  - the HEAD clock, per station, is ungated and has always been: a worker whose
    hands are waiting still looks around.

`MOD` is the length of one module (8 s). `PERIOD`, `PHASE` and `WOBBLE` give
each station a different tempo and phase so the four never beat in unison.

TWO CUTS, ONE GENERATOR.
`--layout landscape` is the horizontal cut: four stations in one row on one
bench, camera 7.9 m back at 52 mm, the row across the lower third. `--layout
portrait` is the vertical cut: 1080x1920, same final profile, four stations in
two ranks on the same bench - media and documents in front, code and services
2.3 m behind, not raised. The camera looks *down* at the scene, so at 2.3 m of
depth the front rank's heads project below the back rank's feet and nothing of
the back rank hides behind the front one.

The lens is why the portrait cut works: vork maps the 36 mm sensor to the
frame's LONGER side, so 52 mm in a 1080x1920 frame is a 22-degree horizontal
field, not the 38 degrees the landscape cut gets. The portrait cut is shot at
52 mm from 5.0 m, which puts the same pixels-per-metre on the workers.

A re-frame is not a crop. `place()` moves a station's whole block - its nodes
and their world translation tracks - onto its slot, so the acting, the hands and
the grips are authored once and are exact in both cuts: a pure translation
cannot change a pose. Child nodes are deliberately not shifted, because their
local offsets already ride on their parent.

The portrait cut re-balances light rather than re-authoring it: the bench is
seen from above instead of along, so a closer fill, one wash over the near
bench, a light close to the camera at the front rank's height and a soft pool on
the far wall put the depth back without lighting the air the titles go in.

TWO STATES. `--state day` is the plate as the film uses it everywhere;
`--state night` is the same performance with one lamp lit and 15 % less
ambient, for the night beat only. The night is a separate render windowed to the
film's night beat (`plate.night` in `timings.json`), never a grade.

INVARIANTS, in order of how easily they break:
  1. No prop is ever in the air unheld, and no hand is ever inside a prop or a
     body. A grip is a contact point authored in world space, not a look. The
     designed flights are the only exception: the packets between stations and
     the hero, the three objects of the jobs beat, and the film strip parting at
     the media station's cut.
  2. The two hands of a station never cross and never share a prop.
  3. Nothing is drawn outside the row's band except the three objects of the
     list beat and the wires that belong to the far wall.
  4. The plate is continuous: no loop, no mirror, no offset per beat. A cut is
     a graphics change and nothing else.
  5. Night appears only inside its window; the day render is the same
     performance at the same frame times.
  6. Screen-space anchors (the panel link, the s4 hand poses, the mark, the
     point's hand path) are solved against the camera path of their own cut,
     because a screen point moves in the room as the camera drifts.
  7. NO STATION REPEATS A ROUND. The module is 8 s and the film is 32.8, so each
     station plays it three or four times; the rounds must not be the same round
     again. `ROUND[kind]` is the pass index, and every station's acting is a
     function of it (docs 0/1/2/3, code 0/1/2/3, media 0/1/2/3, services by its
     own authored list): what is worked on, the target, the order and the rhythm
     all change, and docs and media leave their props in a different place. A
     keystroke or a pen stroke may of course repeat - a round may not.
  8. Every station's work leaves a trace the viewer can see at 1080p: the code
     table fills cell by cell, the sockets stay lit and the cords hang, the
     media canvas carries a different drawing, the documents leave a page
     crooked and a page on the bench. A station that has nothing left to do
     rests and stays alive; it does not keep working with nothing changing.

THE FINALE. The hero points at the site address the film prints above him, and
that gesture is the only thing in the plate aimed at the DOM. Five rules hold it
together, and they are all measured, not eyeballed:

  - TWO FINGERS, ALWAYS. Every hand in this film is a palm and two fingers, one
    size, one arrangement, and no pose resizes a finger or hides one - the jaws
    only slide along the palm and close over what the hand holds. The point is
    therefore made with a finger the film has had all along, not with a digit
    that appears for the finale. This is how the rig is built and how the acting
    is authored, not a rule the build enforces: a hand at the back of the
    portrait cut is ten pixels wide, so the pair is judged in the picture.
  - the arm cannot reach the address: 0.40 m of arm from a shoulder 0.47 m above
    the bench tops out well under the address's ink box in both cuts. So the hand
    does not arrive at the address - the LINE of the index does. That line is not
    authored: `point_aim_deg` is derived at build time from the address's ink box
    in timings.json (`s6.addr`), seen from where the hand settles, so the hand
    follows the box and can never point at where the address used to be.
  - the hand reads as a point, not as a raised open hand: the pair's UPPER finger
    is the index and the aim is solved from that jaw's base, so the finger a
    viewer reads as pointing is the one on the line. Aimed from the palm's centre
    instead, the index's own line would pass 18 px clear of the ink box in the
    landscape cut and 29 in the portrait - a hand held up near the address. The
    palm rolls up and a little toward the lens (POINT_ROLL) so the pair stands
    35 px apart across that line at the settle (57 in the portrait) with 7 px of
    clear gap between the two fingers, instead of one finger behind the other,
    and the second finger stays visible below the line.
  - the hand stays out of the film's boxes: no frame of the beat has the palm
    under the address's backing or under any other overlay, and the fingertip
    keeps clear of the address's ink box by the margin the probe reports.
  - the arm never crosses the hero's own face: the head is 94 px of radius in the
    landscape cut and 151 in the portrait, the hand is staged off its left edge,
    and the fingertip keeps its clearance of the silhouette.
  - `settle` in timings.json is when the point has arrived (28.2 s). It is the
    one time the plate and the film share inside the beat, so it is written once
    and read by both, and the film's first pulse on the address is cued by it.

BUILD. `../../build.sh` generates the four scene JSONs and the md5 manifest;
`--plates` also renders them with vork and `--films` renders both films with
hyperframes. The four scene commands, if run by hand, are:

  python3 build_scene.py --layout landscape --res 1920x1080 --duration 40 \\
      --fps 30 --state day   --out shot1080.json
  python3 build_scene.py --layout landscape --res 1920x1080 --duration 40 \\
      --fps 30 --state night --out shot1080-night.json
  python3 build_scene.py --layout portrait  --res 1080x1920 --duration 40 \\
      --fps 30 --state day   --out shot1080-vertical.json
  python3 build_scene.py --layout portrait  --res 1080x1920 --duration 40 \\
      --fps 30 --state night --out shot1080-vertical-night.json

`--window A B` emits only the frames in [A, B] seconds of the full plate,
re-timed to start at 0, and sets the render duration to B - A: the night is a
four-second window out of a forty-second scene, and rendering all 1200 frames
to throw 1053 of them away costs 48 minutes instead of 6. This is a RENDER
window, not a re-timing of the animation: the scene is built for the full
duration exactly as the day plate is, and only the emitted key times are
shifted. Keys are on the 1/30 s grid and A and B are multiples of it, so no key
is interpolated across the cut.

`--selftest` checks the rig numerically: every station's acting is authored as
world points, so a solve that is a few millimetres out shows up there rather
than as a hand hovering beside a sheet on screen.

ENGINE. vork 0.6.3, API v2. Metres, seconds, radians; lens and sensor in mm;
every colour is linear Rec.709. `composition.view` is the display curve and
`composition.compositor` the graph; a composition states its space ("3d" = a
world). This build of the renderer has no participating media, so the air over
the bench is empty by construction, and it has no skinning or morph targets, so
a sheet is one rigid rounded box: paper is read by how the hand holds it and by
its angle trailing its travel (PAPER_LAG), not by deforming it. A cylinder is
rotationally symmetric, so a cable's segments carry no roll: their aim is built
from a fixed reference (quat_aim_y) rather than as the shortest arc from +Y,
which is singular exactly where a hanging cable points - straight down - and
used to flip a segment 130 deg between two frames.

THE AUDIT. `part_motion.py` beside this file reads the emitted tracks back and
reports, per node, the largest single-frame turn and travel IN WORLD SPACE -
local tracks can be dead still while a parent turns - the number of frames that
step against both of their neighbours, and the longest stretch a palm or a body
holds still. It prints those readings and always exits zero: it is a probe, not
a gate. `hand_speed.py` reports the same for the eight palms and
`move_profile.py` the shape of each arm's moves; both print their readings and
always exit zero, so read them. Nothing in the build runs any of the three. Run
them after touching anything in the rig.

AUTHORING AIDS. Two env vars make the finale's pose measurable instead of
guessed, and neither prints anything unless asked: `POINT_PROBE=25.9,28.2,...`
prints, per frame, where the hand, the two fingers' boxes, the elbow, the head
and the bead land on screen, each finger's width across the point line, the
separation between the pair and the clear gap between them, how far the index's
own axis passes from the address's ink box, and the fingertip's clearance of
that box and of the head; `POINT_SOLVE=t,x,y,elbow_deg;...`
prints the solved pose for a screen point. Both exit without writing a scene.

THE NON-FINITE SAMPLE. vork marks any non-finite sample magenta and records it
in the render's meta.json. This section records what was measured on the
delivered files and nothing else: one real bug in this file, found and fixed
below, and a residual that is renderer-side. No explanation of the residual is
offered here, because none was established - do not follow a guess out of this
paragraph.

  - THE BUG, FOUND AND FIXED: THE RULED LINES SAT EXACTLY ON THE SCREEN.
    `gridV*`/`gridH*` were centred at PZ + 0.010 with a 4 mm thickness, which
    put their BACK faces exactly on the screen's front face at PZ + 0.008 - two
    coplanar surfaces over the whole table, and a ray landing on that shared
    plane has no well-defined surface to shade. The proof is a still, not a
    re-roll: frames 683 (638,945) and 954 (729,920) reproduced exactly at 12
    samples, seed 4, and both came back clean at the same settings once the
    lines were embedded 1.5 mm into the screen (GRID_Z). That is 0.4 px at the
    station's size: the table looks the same.

  - THE COUNT MOVES WITH THE SAMPLE SEQUENCE, NOT WITH THE SCENE. Ten runs of
    the same 1200 frames of the landscape day plate, each with the renderer's
    own meta.json count:
        8 samples,  seed 0   1 mark   frame 781 (26.03 s)
        8 samples,  seed 1   1 mark   frame 783
        8 samples,  seed 2   5 marks  frames 135, 225, 505, 807, 919
        8 samples,  seed 3   5 marks  frames 139, 446, 671, 1047, 1184
        8 samples,  seed 4   1 mark   frame 782
        8 samples,  seed 5   3 marks  frames 758, 915, 1175
        12 samples, seed 4   3 marks  before the coplanar fix
        12 samples, seed 4   2 marks  after it: frames 96, 362
        12 samples, seed 6   6 marks  after it, the first at frame 323
        16 samples, seed 0   2 marks  frames 673, 947 (before the fix)
    No setting tried has produced a plate with none; 12 samples is not clean.
    The residual is renderer-side. That is all this part establishes.

  - WHAT THE FILES CARRY. Counted frame by frame in each delivered file with
    `python3 tools/sentinel_scan.py` (magenta = R >= 100, B >= 110, G <= 80),
    the renderer's meta count and its own coordinates beside it:
        file                 meta  file  meta says             file carries
        bots-v89.mp4           2     1   frames 96, 362        frame 362 (704,904)
        bots-v89n.mp4          0     0   -                     -
        bots-v89-vertical      1     0   frame 1047 (81,1310)  -
        bots-v89n-vertical     0     0   -                     -
    The landscape film carries the same mark - frame 362 (12.07 s), a 2x2 px
    block at (704,904) - and the portrait film carries none in its 984 frames.
    Where the meta and the file disagree, the file is what counts.

  - A SAMPLE CAN BE PRESENT IN A STILL AND ABSENT FROM THE ENCODED VIDEO, and
    the mechanism is not established. A still at 3.2 s (12 samples, seed 4)
    writes (255,0,255) at (683,1040). A 3-frame render at the same settings
    records the same mark at frame 96 in its meta, and the decoded frame 96
    reads (65,86,84) in a neutral 3x3 - no chroma residue, luma equal to its
    neighbours. Frame 362 is the other case: four pixels reading R/B ~ 255 and
    G 8-51, which the film's own encode smears into the 2x2 block it plays.

  - UNVERIFIED LEAD, the only hypothesis in this section: the mark at frame 362
    sits where two ruled lines of the code terminal cross, and those lines share
    a front-face plane at every crossing - all of them are centred on the same z
    with the same depth. The RULE_T comment carries the numbers. It is not
    proven and it was not changed.

  - the scene itself is finite: 1,530,492 numbers in the landscape scene, none
    non-finite, and no primitive with a zero length or a corner radius over
    40 % of its thinnest side; `vork check` passes.

  - IF A MARK COMES BACK: one frame and a couple of pixels is a note - ten runs
    across nine settings have produced no clean plate, so re-rolling is not a
    cure. If it persists across frames, grows or repeats, bisect on a still at
    that frame (four seconds) and look for coplanar or exactly-touching surfaces
    first: that is what this round's bug was.

  - READING THE OBJECT INDEX, if a later round has to: `object_ids[]` is
    one-based in `pass_index`, so entry i describes pass i+1. Look the pass up
    in a `{pass_index: entry}` map, never by array position.
"""
import argparse
import copy
import json
import math
import os
import random
import sys

# The film's schedule and the plate's acting are one schedule: cuts, beats, plate
# windows and each station's work windows live in ../../timings.json, which the
# film compositions and the audio also read.
TIMINGS = json.load(open(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "timings.json")))
TEAL = [0.061, 0.768, 0.527]
VIOLET = [0.328, 0.262, 1.0]
INK = [0.86, 0.84, 0.82]
BG = [0.0015, 0.0018, 0.003]
BENCH_TOP = -0.60
MARK_X, MARK_Y, MARK_Z = 0.0, 2.10, -1.55
BODY_W, BODY_H, BODY_D = 0.34, 0.36, 0.26
HEAD_R = 0.165
# THE HAND: a palm and TWO FINGERS, the same on every hand in the picture - the
# four stations' and the hero's. One size, one arrangement, and no pose ever
# scales a finger or hides one: a hand that grips slides its fingers over the
# prop, it does not retract them.
#   19.2 mm across, from 24 mm: a fifth narrower, because 24 mm on a 62 mm palm
#   is 39 % of its width and read as a clumsy prong. The across-dimension is the
#   one that changed; the 38 mm length and the 14 mm thickness are what they
#   were, so the finger is still a finger and not a needle.
#   The pair stands at FINGER_X off the palm's centre line, which is where the
#   rig has always put it - the fingers come out at the palm's two edges. That
#   offset is NOT scaled with the width: narrowing a pair and holding its centres
#   apart is what turns two fingers into a fork.
FINGER_W, FINGER_L, FINGER_T = 0.0192, 0.038, 0.014
FINGER_X = 0.017
FINGER_R = 0.0048
BROW_TILT = {"docs": -0.045, "code": 0.030, "media": 0.055,
             "net": -0.030, "assist": 0.0}
HEAD_Y = 0.52
# The antenna every bot carries, in its head's own frame: the foot on the skull
# and the centre of the bead. The hero's is raked to his right and raised, and
# only his, for two things the film puts over his head:
#   - the request card (portrait). It is 170 px wide and 40 px tall and sweeps
#     from (141, 973) at 8.87 s to (628, 1227) at 9.17 s, so the bead that stood
#     on his axis was inside the band for five frames - covered to 98 % on 272,
#     clipped to 80 % and 72 % on its neighbours: the brightest object in the
#     frame blinked for 33 ms. Below the band is his skull and above it the
#     film's chat window (y 400-1062 for the whole of s2), so the bead has to go
#     sideways, 193 px to the right, which is this rake.
#   - the s1 tagline (landscape), whose caps line runs at y 661 through the bead
#     at 646-673 and whose "Д" it covered. The bead sits 0.03 higher than that
#     line, which puts its disc 2-4 px above the caps.
# The two pull against each other: the portrait's chat window leaves 27 px of
# headroom and the landscape's caps line needs 12, and the portrait is 1.47x the
# landscape's pixels per metre, so a pure raise cannot satisfy both - hence the
# slight rake to the left as well (x 0.22 -> 0.19), which buys room under the
# text without spending the portrait's headroom. Measured once with
# tools/overlap_check.py on both cuts: no short cover anywhere, no steady cover
# at all in the portrait, and the bead's box never came closer than 38 px to the
# card. That tool is a diagnostic now - it prints what it sees and exits zero -
# and the position above is intent, held by eye as much as by measurement.
#   - the panels that come down onto the bead from above. A card bottom at
#     y 645 and a plate bottom at 650 would cut the disc in half - 12 px of it
#     under the card for 1.3 s, 14 px under the plate for the whole finale. The
#     bead cannot answer that: the s1 caps line is 2-4 px below it and the
#     portrait's chat window 26 px above it, and one world position has to serve
#     both cuts. The overlays sit higher instead: the s3 card ends at 596, the
#     s6 plate at 616, and no panel edge comes within 20 px of the bead while it
#     is visible (plate 21 px, card 37 px at rest, s5 stats 27 px, s4 cards
#     31 px at rest, portrait chat window 26 px, portrait card 28 px). The film
#     side of that rule, which lives in src/cuts/*.json and src/film.tmpl.html:
#       * the s3 report card leaves UPWARD (-150 px, 14.88-15.36 s) once the
#         caption is gone: a downward exit sweeps the bead at 15.13-15.23 s,
#         which is the bright seam this bead cannot afford;
#       * the s2 request chip flies to the hand on the bead's RIGHT - its left
#         edge stays 23 px clear at 9.43 s - instead of dropping over the
#         antenna, and it lands in the same place on the palm;
#       * the s4 cards leave by 60 px rather than 96, and the s5 stats enter
#         with their scale origin on the baseline, so neither crosses the bead
#         on the way out or in.
#     Do not move this bead without re-measuring frames 284, 457, 643, 778 and
#     900 of the landscape film and frame 212 of the portrait.
ANT_DEFAULT = ((0.0, 0.142, 0.0), (0.0, 0.252, 0.0))
ANT_ASSIST = ((0.0, 0.142, 0.0), (0.19, 0.29, 0.0))
SHOULDER = (0.175, 0.33, 0.0)
GRADE = """
import vork;
struct Inputs { Image source; float grain = 0.035; float lift = 0.020;
               float warm = 0.05; float cool = 0.04; };
float4 composite(CompositeContext c, Inputs i) {
    float4 col = compositor_sample(i.source, c.uv);
    float3 rgb = col.rgb;
    float y = 1.0 - c.uv.y;
    rgb.r += i.warm * (1.0 - y) * rgb.r;
    rgb.b += i.cool * y * (0.30 + rgb.b);
    rgb = rgb * (1.0 - i.lift) + i.lift;
    float2 p = c.uv * c.size;
    // v44: two decorrelated hashes, summed. The single sin-hash this replaces
    // (fract(sin(dot(p, float2(12.9898, 78.233))) * 43758.5453)) is a 1-row
    // dither: its row term is a fixed phase per row, so the even and odd rows
    // of a flat patch do not average to the same value. The critique measured
    // 3.6 luma of even/odd offset on the sky. I could not reproduce that figure
    // on the delivered v43 frames (measured 0.02 luma at 17.70 in four patches,
    // source frames and encode alike), but a hash whose rows correlate is a
    // defect waiting for the right gradient, and the second hash - a different
    // y-frequency, offset by half a pixel - costs two instructions.
    float a = fract(sin(dot(p, float2(12.9898, 78.233))) * 43758.5453);
    float b = fract(sin(dot(p + float2(0.5, 0.5), float2(39.3468, 11.135))) * 24634.6345);
    float n = fract(a + b);
    float lum = dot(rgb, float3(0.299, 0.587, 0.114));
    rgb += (n - 0.5) * i.grain * (0.20 + 0.80 * smoothstep(0.0, 0.25, lum));
    return float4(rgb, col.a);
}
"""
VIGNETTE = """
import vork;
struct Inputs { Image source; float strength = 0.6; float radius = 0.55; };
float4 composite(CompositeContext c, Inputs i) {
    float4 col = compositor_sample(i.source, c.uv);
    float2 d = (c.uv - 0.5) * float2(c.size.x / c.size.y, 1.0);
    float v = smoothstep(i.radius, i.radius + 0.85, length(d));
    col.rgb *= 1.0 - i.strength * v;
    return col;
}
"""
MATTE = """
import vork;
struct Inputs { Image source; float x0 = 0.50; float x1 = 0.92;
               float y0 = 0.46; float y1 = 0.62; float strength = 0.8; };
float4 composite(CompositeContext c, Inputs i) {
    float4 col = compositor_sample(i.source, c.uv);
    float wx = smoothstep(i.x0, i.x1, c.uv.x);
    float wy = 1.0 - smoothstep(i.y0, i.y1, c.uv.y);
    col.rgb *= 1.0 - i.strength * wx * wy;
    return col;
}
"""
HAZE = """
import vork;
struct Inputs { Image source; float strength = 0.6; float lift = 0.004; float flip = 1.0;
               float band_y = 0.30; float wide_y = 0.22; };
float4 composite(CompositeContext c, Inputs i) {
    float4 col = compositor_sample(i.source, c.uv);
    float2 p = c.uv;
    float y = i.flip > 0.5 ? p.y : 1.0 - p.y;
    float b = (y - i.band_y) / 0.20;
    float w = (y - i.wide_y) / 0.42;
    float band = exp(-b * b);
    float wide = exp(-w * w);
    float3 teal = float3(0.061, 0.768, 0.527);
    float3 violet = float3(0.328, 0.262, 1.0);
    col.rgb += teal * i.strength * (band * 0.0110 + wide * 0.0050);
    col.rgb += violet * i.strength * wide * 0.0055;
    col.rgb += float3(0.030, 0.040, 0.060) * i.lift * (1.0 - y);
    return col;
}
"""
def norm(v):
    n = math.sqrt(sum(c * c for c in v)) or 1.0
    return [c / n for c in v]
def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
def blend_dir(p, q, u, origin):
    d1 = [p[i] - origin[i] for i in range(3)]
    d2 = [q[i] - origin[i] for i in range(3)]
    h1 = math.hypot(d1[0], d1[2]) or 1e-6
    h2 = math.hypot(d2[0], d2[2]) or 1e-6
    y1, a1 = math.atan2(d1[0], d1[2]), math.atan2(d1[1], h1)
    y2, a2 = math.atan2(d2[0], d2[2]), math.atan2(d2[1], h2)
    dy = (y2 - y1 + math.pi) % (2.0 * math.pi) - math.pi
    y = y1 + dy * u
    a = a1 + (a2 - a1) * u
    r = math.dist(p, origin)
    return [origin[0] + r * math.cos(a) * math.sin(y),
            origin[1] + r * math.sin(a),
            origin[2] + r * math.cos(a) * math.cos(y)]
def quat_from_y(d):
    """Quaternion rotating local +Y onto direction d (vork cylinders are Y-axis)."""
    d = norm(d)
    dot = max(-1.0, min(1.0, d[1]))
    if dot > 0.999999:
        return [0.0, 0.0, 0.0, 1.0]
    if dot < -0.999999:
        return [1.0, 0.0, 0.0, 0.0]
    axis = norm([1.0 * d[2] - 0.0 * d[1], 0.0 * d[0] - 0.0 * d[2], 0.0 * d[1] - 1.0 * d[0]])
    angle = math.acos(dot)
    s = math.sin(angle / 2)
    return [round(axis[0] * s, 6), round(axis[1] * s, 6), round(axis[2] * s, 6),
            round(math.cos(angle / 2), 6)]
def quat_aim_y(d, ref=(0.0, 0.0, 1.0)):
    """A continuous aim of local +Y along d, rolled about a fixed reference.

    quat_from_y takes the shortest arc from +Y, and that arc is singular when d
    points at -Y: the axis is cross(+Y, d), which spins through 180 degrees as d
    crosses straight down. A hanging cord does exactly that - its segments point
    down - so the track jumped 46 to 134 degrees between two frames while the
    cable itself moved a millimetre. Building the whole frame from a reference
    axis that is never near d has no such point.
    """
    y = norm(d)
    r = list(ref)
    if abs(sum(y[k] * r[k] for k in range(3))) > 0.98:
        r = [1.0, 0.0, 0.0]
    x = norm([y[1] * r[2] - y[2] * r[1], y[2] * r[0] - y[0] * r[2],
              y[0] * r[1] - y[1] * r[0]])
    z = [x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2],
         x[0] * y[1] - x[1] * y[0]]
    # rotation matrix with columns x, y, z -> quaternion
    m00, m01, m02 = x[0], y[0], z[0]
    m10, m11, m12 = x[1], y[1], z[1]
    m20, m21, m22 = x[2], y[2], z[2]
    tr = m00 + m11 + m22
    if tr > 0.0:
        s = math.sqrt(tr + 1.0) * 2.0
        q = [(m21 - m12) / s, (m02 - m20) / s, (m10 - m01) / s, 0.25 * s]
    elif m00 > m11 and m00 > m22:
        s = math.sqrt(1.0 + m00 - m11 - m22) * 2.0
        q = [0.25 * s, (m01 + m10) / s, (m02 + m20) / s, (m21 - m12) / s]
    elif m11 > m22:
        s = math.sqrt(1.0 + m11 - m00 - m22) * 2.0
        q = [(m01 + m10) / s, 0.25 * s, (m12 + m21) / s, (m02 - m20) / s]
    else:
        s = math.sqrt(1.0 + m22 - m00 - m11) * 2.0
        q = [(m02 + m20) / s, (m12 + m21) / s, 0.25 * s, (m10 - m01) / s]
    if q[3] < 0.0:
        q = [-c for c in q]
    return [round(c, 6) for c in q]
def rod(name, p0, p1, radius, material, segments=10):
    """A cylinder from p0 to p1: rotated so its local +Y runs along the segment."""
    length = math.dist(p0, p1)
    mid = [(p0[i] + p1[i]) / 2 for i in range(3)]
    direction = [p1[i] - p0[i] for i in range(3)]
    return {
        "type": "mesh", "name": name,
        "translation": [round(c, 5) for c in mid],
        "rotation": quat_from_y(direction),
        "geometry": {"std": "cylinder", "radius": radius, "height": round(length, 5),
                     "segments": segments},
        "materials": [material],
    }
def rbox(name, size, pos, material, radius=0.02, rotation=None, segments=4):
    radius = min(radius, 0.4 * min(size))
    node = {
        "type": "mesh", "name": name,
        "translation": [round(c, 5) for c in pos],
        "geometry": {"std": "rounded_box", "size": size, "radius": radius, "segments": segments},
        "materials": [material],
    }
    if rotation is not None:
        node["rotation"] = {"euler": [round(c, 5) for c in rotation]}
    return node
def bar(name, p0, p1, thickness, material, radius=None):
    length = math.dist(p0, p1)
    mid = [(p0[i] + p1[i]) / 2 for i in range(3)]
    direction = [p1[i] - p0[i] for i in range(3)]
    t = thickness
    return {
        "type": "mesh", "name": name,
        "translation": [round(c, 5) for c in mid],
        "rotation": quat_from_y(direction),
        "geometry": {"std": "rounded_box", "size": [t, round(length, 5), t],
                     "radius": round(radius if radius else t * 0.06, 5),
                     "segments": 2},
        "materials": [material],
    }
def quat_from_basis(y_dir, z_hint):
    y = norm(y_dir)
    dot = sum(z_hint[i] * y[i] for i in range(3))
    z = norm([z_hint[i] - y[i] * dot for i in range(3)])
    x = norm([y[1] * z[2] - y[2] * z[1], y[2] * z[0] - y[0] * z[2],
              y[0] * z[1] - y[1] * z[0]])
    z = [x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2],
         x[0] * y[1] - x[1] * y[0]]
    m = [[x[0], y[0], z[0]], [x[1], y[1], z[1]], [x[2], y[2], z[2]]]
    tr = m[0][0] + m[1][1] + m[2][2]
    if tr > 0:
        s = math.sqrt(tr + 1.0) * 2
        q = [(m[2][1] - m[1][2]) / s, (m[0][2] - m[2][0]) / s,
             (m[1][0] - m[0][1]) / s, 0.25 * s]
    elif m[0][0] > m[1][1] and m[0][0] > m[2][2]:
        s = math.sqrt(1.0 + m[0][0] - m[1][1] - m[2][2]) * 2
        q = [0.25 * s, (m[0][1] + m[1][0]) / s, (m[0][2] + m[2][0]) / s,
             (m[2][1] - m[1][2]) / s]
    elif m[1][1] > m[2][2]:
        s = math.sqrt(1.0 + m[1][1] - m[0][0] - m[2][2]) * 2
        q = [(m[0][1] + m[1][0]) / s, 0.25 * s, (m[1][2] + m[2][1]) / s,
             (m[0][2] - m[2][0]) / s]
    else:
        s = math.sqrt(1.0 + m[2][2] - m[0][0] - m[1][1]) * 2
        q = [(m[0][2] + m[2][0]) / s, (m[1][2] + m[2][1]) / s, 0.25 * s,
             (m[1][0] - m[0][1]) / s]
    return [round(c, 6) for c in q]
def signal(name, p0, p1, cam=None):
    cam = cam or [0.0, 1.2, 7.9]
    d = [p1[i] - p0[i] for i in range(3)]
    node = {"type": "node", "name": name,
            "translation": [round(c, 5) for c in p0],
            "rotation": quat_from_basis(d, [cam[i] - p0[i] for i in range(3)]),
            "scale": [0.001, 0.001, 0.001], "children": []}
    node["children"].append(sphere(f"{name}Head", 0.017, [0.0, 0.0, 0.0],
                                   SIGNAL_HEAD, segments=12, rings=8))
    for k, (yy, ww) in enumerate(((-0.030, 0.023), (-0.062, 0.016),
                                  (-0.098, 0.010), (-0.136, 0.006))):
        node["children"].append(rbox(f"{name}Tail{k}", [ww, 0.036, ww],
                                     [0.0, yy, 0.0], SIGNAL_TAIL,
                                     radius=ww * 0.4, segments=2))
    return node
def grow_line(name, p0, p1, width, material, cam=None, seg=0.065, width_end=None):
    cam = cam or [0.0, 1.2, 7.9]
    length = math.dist(p0, p1)
    d = [p1[i] - p0[i] for i in range(3)]
    node = {"type": "node", "name": name,
            "translation": [round(c, 5) for c in p0],
            "rotation": quat_from_basis(d, [cam[i] - p0[i] for i in range(3)]),
            "scale": [0.001, 0.001, 0.001], "children": []}
    n = max(2, int(round(length / seg)))
    step = length / n
    w1 = width if width_end is None else width_end
    for k in range(n):
        u = (k + 0.5) / n
        w = width + (w1 - width) * u
        thick = round(w * 0.36, 5)
        node["children"].append(rbox(
            f"{name}_{k}", [round(w, 5), round(step, 5), thick],
            [0.0, round(step * (k + 0.5), 5), 0.0], material,
            radius=round(thick * 0.4, 5), segments=2))
    return node
def grow_arc(name, p0, p1, bow, width, material, cam=None, seg=0.25,
             width_end=None):
    cam = cam or [0.0, 1.2, 7.9]
    length = math.dist(p0, p1)
    d = [p1[i] - p0[i] for i in range(3)]
    node = {"type": "node", "name": name,
            "translation": [round(c, 5) for c in p0],
            "rotation": quat_from_basis(d, [cam[i] - p0[i] for i in range(3)]),
            "scale": [0.001, 0.001, 0.001], "children": []}
    n = max(3, int(round(length / seg)))
    step = length / n
    w1 = width if width_end is None else width_end
    for k in range(n):
        u0, u1 = k / n, (k + 1) / n
        um = (u0 + u1) * 0.5
        w = width + (w1 - width) * um
        thick = round(w * 0.36, 5)
        bx = bow * math.sin(math.pi * um)
        ang = -math.atan2(bow * math.pi * math.cos(math.pi * um), length)
        node["children"].append(rbox(
            f"{name}_{k}", [round(w, 5), round(step * 1.25, 5), thick],
            [round(bx, 5), round(length * um, 5), 0.0], material,
            radius=round(thick * 0.4, 5), segments=2,
            rotation=[0.0, 0.0, round(ang, 4)]))
    return node
def sphere(name, radius, pos, material, segments=20, rings=12):    return {
        "type": "mesh", "name": name,
        "translation": [round(c, 5) for c in pos],
        "geometry": {"std": "sphere", "radius": radius, "segments": segments, "rings": rings},
        "materials": [material],
    }
def disc(name, radius, thickness, pos, material, axis="x", segments=24):
    """A short cylinder standing on another axis: ear pods, eyes as flat lenses."""
    rot = {"euler": [0.0, 0.0, round(math.pi / 2, 5)]} if axis == "x" else None
    node = {
        "type": "mesh", "name": name,
        "translation": [round(c, 5) for c in pos],
        "geometry": {"std": "cylinder", "radius": radius, "height": thickness,
                     "segments": segments},
        "materials": [material],
    }
    if rot:
        node["rotation"] = rot
    return node
def torus(name, radius, tube, pos, material, segments=32, rings=10, rotation=None):
    """A ring in the XY plane, axis along +Z: a mount, a rim, a bowl."""
    node = {
        "type": "mesh", "name": name,
        "translation": [round(c, 5) for c in pos],
        "geometry": {"std": "torus", "radius": radius, "tube": tube,
                     "segments": segments, "rings": rings},
        "materials": [material],
    }
    if rotation is not None:
        node["rotation"] = {"euler": [round(c, 5) for c in rotation]}
    return node
def emissive(color, luminance, base=None, roughness=0.4, metal=0.0):
    return {"inputs": {
        "base_color": base if base is not None else color,
        "specular_roughness": roughness,
        "base_metalness": metal,
        "emission_color": color,
        "emission_luminance": luminance,
    }}
def bloom_graph(res, haze=None, design=None, matte=None):
    w, h = design if design else res
    graph = [{
        "name": "beauty",
        "material": {
            "program": {
                "source": "import vork; struct Inputs { Image source; }; "
                          "float4 composite(CompositeContext c, Inputs i) { "
                          "return compositor_load(i.source,int2(c.uv*c.size)); }"
            },
            "inputs": {"source": {"channel": "color"}},
        },
    }]
    base = 2
    levels = 6
    sizes = []
    for _ in range(levels):
        sizes.append((max(1, w // base), max(1, h // base)))
        base *= 2
    graph.append({
        "name": "b0",
        "resolution": list(sizes[0]),
        "material": {"program": "std/bloom", "inputs": {
            "stage": "prepare", "divisor": 2, "threshold": 0.75,
            "original": {"step": "beauty"}, "source": {"step": "beauty"}}},
    })
    prev = "b0"
    for i in range(1, levels):
        graph.append({
            "name": f"b{i}",
            "resolution": list(sizes[i]),
            "material": {"program": "std/bloom", "inputs": {
                "stage": "downsample", "karis": i == 1, "source": {"step": prev}}},
        })
        prev = f"b{i}"
    prev = f"b{levels-1}"
    for i in range(levels - 2, -1, -1):
        graph.append({
            "name": f"u{i}",
            "resolution": list(sizes[i]),
            "material": {"program": "std/bloom", "inputs": {
                "stage": "upsample", "fine": {"step": f"b{i}"}, "source": {"step": prev}}},
        })
        prev = f"u{i}"
    graph.append({
        "name": "bloom",
        "resolution": 1,
        "material": {"program": "std/bloom", "inputs": {
            "stage": "combine", "original": {"step": "beauty"}, "levels": levels,
            "strength": 0.46, "saturation": 1.10, "source": {"step": prev}}},
    })
    graph.append({
        "name": "haze",
        "resolution": 1,
        "material": {
            "program": {"source": HAZE},
            "inputs": {"source": {"step": "bloom"},
                       "strength": (haze or {}).get("strength", 1.0),
                       "lift": 0.0022, "flip": 0.0,
                       "band_y": (haze or {}).get("band", 0.30),
                       "wide_y": (haze or {}).get("wide", 0.22)},
        },
    })
    graph.append({
        "name": "matte",
        "resolution": 1,
        "material": {
            "program": {"source": MATTE},
            "inputs": dict({"source": {"step": "haze"}, "strength": 0.0},
                           **(matte or {})),
        },
    })
    graph.append({
        "name": "vignette",
        "resolution": 1,
        "material": {
            "program": {"source": VIGNETTE},
            "inputs": {"source": {"step": "matte"}, "strength": 0.62, "radius": 0.52},
        },
    })
    graph.append({
        "name": "grade",
        "resolution": 1,
        "material": {
            "program": {"source": GRADE},
            "inputs": {"source": {"step": "vignette"},
                       "grain": 0.035, "lift": 0.020},
        },
    })
    return graph
def bob(name, base, amp, phase, duration, steps=24, axis=1):
    """A gentle vertical float, as eased keys on a node's translation."""
    keys = []
    for i in range(steps + 1):
        t = duration * i / steps
        f = i / steps
        p = list(base)
        p[axis] = base[axis] + amp * math.sin(2 * math.pi * f + phase)
        keys.append([round(t, 4), [round(c, 5) for c in p]])
    return {"tracks": [{"path": ["nodes", name, "translation"], "keys": keys,
                        "interpolation": "CUBICSPLINE"}]}
def pulse(name, lo, hi, phase, duration, steps=24):
    """A material's emission swelling and settling, as eased keys."""
    keys = []
    for i in range(steps + 1):
        t = duration * i / steps
        f = i / steps
        v = lo + (hi - lo) * (0.5 - 0.5 * math.cos(2 * math.pi * f + phase))
        keys.append([round(t, 4), round(v, 4)])
    return {"tracks": [{"path": ["materials", name, "inputs", "emission_luminance"],
                        "keys": keys, "interpolation": "CUBICSPLINE"}]}
def nod(name, yaw_deg, pitch_at, roll_deg=0.0, duration=8.0, steps=24):
    """Euler keys for a part that tilts about its own origin: a head, an arm."""
    keys = []
    yaw = math.radians(yaw_deg)
    roll = math.radians(roll_deg)
    for i in range(steps + 1):
        t = duration * i / steps
        f = i / steps
        keys.append([round(t, 4), {"euler": [round(pitch_at(f), 5), round(yaw, 5),
                                             round(roll, 5)]}])
    return {"tracks": [{"path": ["nodes", name, "rotation"], "keys": keys,
                        "interpolation": "CUBICSPLINE"}]}
def blink(name, times, dur=0.11, closed=0.05):
    keys = [[0.0, [1.0, 1.0, 1.0]]]
    for t0 in times:
        keys.append([round(t0, 4), [1.0, 1.0, 1.0]])
        keys.append([round(t0 + dur * 0.34, 4), [1.0, closed, 1.0]])
        keys.append([round(t0 + dur * 0.66, 4), [1.0, closed, 1.0]])
        keys.append([round(t0 + dur, 4), [1.0, 1.0, 1.0]])
    keys.sort(key=lambda k: k[0])
    return {"tracks": [{"path": ["nodes", name, "scale"], "keys": keys,
                        "interpolation": "LINEAR"}]}
def smile(name, events, wide=1.22, rise=0.12, hold=0.55, fall=0.30):
    keys = [[0.0, [1.0, 1.0, 1.0]]]
    for t0 in events:
        keys.append([round(t0, 4), [1.0, 1.0, 1.0]])
        keys.append([round(t0 + rise, 4), [wide, 1.0, 1.0]])
        keys.append([round(t0 + rise + hold, 4), [wide, 1.0, 1.0]])
        keys.append([round(t0 + rise + hold + fall, 4), [1.0, 1.0, 1.0]])
    keys.sort(key=lambda k: k[0])
    return {"tracks": [{"path": ["nodes", name, "scale"], "keys": keys,
                        "interpolation": "LINEAR"}]}
def smile_bend(prefix, events, lift=0.0052, ang=0.60, rise=0.24, hold=0.55,
               fall=0.36, duration=8.0, steps=48, rest=(-0.058, 0.1505),
               x=0.020, rest_ang=0.0, z=0.1505, half=0.0, hinge=False,
               skull=None, centre=None):
    """The two side pieces of a mouth turning up, eased, from their rest angle.

    `rest_ang` is the curve the mouth holds when it is not smiling, so a face
    can have a soft upturned mouth at rest instead of a straight line that only
    bends for the length of an event.

    `hinge` turns the piece about its INNER end instead of its centre: a box
    rotated about its centre drops its inner end by (half)*sin(angle), which is
    the step you see at the joint of a three-piece mouth, so the piece is moved
    back by exactly that much and the joint stays where the centre piece left
    it. `half` is half the piece's length.

    `skull` (a piece's depth) re-places the piece on the skull as it rises: the
    surface of a sphere moves forward as you go up it, so a mouth piece that
    only changes y and the angle slides INTO the head as the smile opens, and
    the smile is eaten from its tips inwards. That is what a 0.6 rad smile on a
    3 mm-deep mouth did: it read as two thin strokes where the box broke the
    surface. With `skull` the z of every key is solved from the piece's own
    place on the head.

    `centre` = (x, y, depth) of the small piece that fills the vertex between
    the two arms. It has to ride the same envelope as the arms: the arms hinge
    on their inner ends, so their inner ends rise with `lift` while the vertex
    piece, left where it was placed, stayed behind and hung under the joint as a
    dark tick. Given `centre`, the piece gets its own translation track on the
    same envelope, with z solved from the skull like the arms.
    """
    def env(t):
        v = 0.0
        for t0 in events:
            d = t - t0
            if d <= 0.0 or d >= rise + hold + fall:
                continue
            if d < rise:
                v = max(v, 0.5 - 0.5 * math.cos(math.pi * d / rise))
            elif d < rise + hold:
                v = 1.0
            else:
                v = max(v, 0.5 + 0.5 * math.cos(
                    math.pi * (d - rise - hold) / fall))
        return v
    out = []
    for sgn, nm in ((-1, f"{prefix}MouthL"), (1, f"{prefix}MouthR")):
        rk, tk = [], []
        for i in range(steps + 1):
            t = duration * i / float(steps)
            e = env(t)
            a = rest_ang + ang * e
            dx, dy = 0.0, 0.0
            if hinge and half:
                dy = half * math.sin(a)
                dx = -sgn * half * (1.0 - math.cos(a))
            cx = sgn * x + dx
            cy = rest[0] + lift * e + dy
            cz = z if skull is None else face_z(abs(cx), cy, skull, 0.0035)
            rk.append([round(t, 4), {"euler": [0.0, 0.0,
                                               round(sgn * a, 5)]}])
            tk.append([round(t, 4), [round(cx, 5), round(cy, 5),
                                     round(cz, 5)]])
        out.append({"tracks": [{"path": ["nodes", nm, "rotation"],
                                "keys": rk, "interpolation": "LINEAR"}]})
        out.append({"tracks": [{"path": ["nodes", nm, "translation"],
                                "keys": tk, "interpolation": "LINEAR"}]})
    if centre is not None:
        cxk, cyk, cdepth = centre
        ck = []
        for i in range(steps + 1):
            t = duration * i / float(steps)
            e = env(t)
            cy = cyk + lift * e
            cz = (z if skull is None
                  else face_z(abs(cxk), cy, cdepth, 0.0035))
            ck.append([round(t, 4), [round(cxk, 5), round(cy, 5),
                                     round(cz, 5)]])
        out.append({"tracks": [{"path": ["nodes", f"{prefix}MouthC",
                                         "translation"],
                                "keys": ck, "interpolation": "LINEAR"}]})
    return out
def brow_raise(prefix, events, tilt=0.0, lift=0.0048, ang=-0.11,
               rise=0.10, hold=0.40, fall=0.28, duration=8.0, steps=48,
               at=(0.049, 0.072, 0.136), yaw=0.0, skull=None):
    """Both brows lifting, eased, from the rest pose the face spec gave them.

    `yaw` is carried through the track: the brow's rotation track replaces the
    one the rig authored, so a brow that follows the skull has to say so here as
    well as in FACE_*. `skull` (the brow's depth) does for the lift what it does
    for the smile in smile_bend: a brow that only moves up the sphere sinks into
    it, which is why a 4.8 mm lift read as nothing at all.
    """
    def env(t):
        v = 0.0
        for t0 in events:
            d = t - t0
            if d <= 0.0 or d >= rise + hold + fall:
                continue
            if d < rise:
                v = max(v, 0.5 - 0.5 * math.cos(math.pi * d / rise))
            elif d < rise + hold:
                v = 1.0
            else:
                v = max(v, 0.5 + 0.5 * math.cos(
                    math.pi * (d - rise - hold) / fall))
        return v
    out = []
    for sgn, nm in ((-1, f"{prefix}BrowL"), (1, f"{prefix}BrowR")):
        rk, tk = [], []
        for i in range(steps + 1):
            t = duration * i / float(steps)
            e = env(t)
            by = at[1] + lift * e
            bz = at[2] if skull is None else face_z(at[0], by, skull, 0.0015)
            rk.append([round(t, 4), {"euler": [0.0, round(sgn * yaw, 5),
                                               round(tilt + sgn * ang * e, 5)]}])
            tk.append([round(t, 4), [round(at[0] * sgn, 5), round(by, 5),
                                     round(bz, 5)]])
        out.append({"tracks": [{"path": ["nodes", nm, "rotation"], "keys": rk,
                                "interpolation": "LINEAR"}]})
        out.append({"tracks": [{"path": ["nodes", nm, "translation"], "keys": tk,
                                "interpolation": "LINEAR"}]})
    return out
def sway(name, base, yaw_deg, amp_deg, phase, duration, steps=24):
    """A body turning slightly on the spot, layered on top of its hover."""
    keys = []
    for i in range(steps + 1):
        t = duration * i / steps
        f = i / steps
        yaw = math.radians(yaw_deg + amp_deg * math.sin(2 * math.pi * f + phase))
        keys.append([round(t, 4), {"euler": [0.0, round(yaw, 5), 0.0]}])
    return {"tracks": [{"path": ["nodes", name, "rotation"], "keys": keys,
                        "interpolation": "CUBICSPLINE"}]}
def loop_path(points, f):
    n = len(points)
    seg = (f % 1.0) * n
    i = int(seg) % n
    t = seg - int(seg)
    p0, p1 = points[(i - 1) % n], points[i]
    p2, p3 = points[(i + 1) % n], points[(i + 2) % n]
    t2, t3 = t * t, t * t * t
    return [0.5 * (2.0 * p1[j]
                   + (-p0[j] + p2[j]) * t
                   + (2.0 * p0[j] - 5.0 * p1[j] + 4.0 * p2[j] - p3[j]) * t2
                   + (-p0[j] + 3.0 * p1[j] - 3.0 * p2[j] + p3[j]) * t3)
            for j in range(3)]
def rot_y(p, deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return [p[0] * c + p[2] * s, p[1], -p[0] * s + p[2] * c]
def rx(a, v):
    c, s = math.cos(a), math.sin(a)
    return [v[0], v[1] * c - v[2] * s, v[1] * s + v[2] * c]
def ry(a, v):
    c, s = math.cos(a), math.sin(a)
    return [v[0] * c + v[2] * s, v[1], -v[0] * s + v[2] * c]
def rz(a, v):
    c, s = math.cos(a), math.sin(a)
    return [v[0] * c - v[1] * s, v[0] * s + v[1] * c, v[2]]
def euler_rot(e, v):
    return rz(e[2], ry(e[1], rx(e[0], v)))
def smoothstep(a, b, t):
    if b == a:
        return 1.0 if t >= b else 0.0
    u = max(0.0, min(1.0, (t - a) / (b - a)))
    return u * u * (3.0 - 2.0 * u)
def euler_rot_inv(e, v):
    """Inverse of euler_rot: world vector back into a node's own frame."""
    return rx(-e[0], ry(-e[1], rz(-e[2], v)))
def quat_from_euler(e):
    """Quaternion for a Blender XYZ euler (R = Rz.Ry.Rx)."""
    hx, hy, hz = e[0] * 0.5, e[1] * 0.5, e[2] * 0.5
    cx, sx = math.cos(hx), math.sin(hx)
    cy, sy = math.cos(hy), math.sin(hy)
    cz, sz = math.cos(hz), math.sin(hz)
    x = sx * cy * cz - cx * sy * sz
    y = cx * sy * cz + sx * cy * sz
    z = cx * cy * sz - sx * sy * cz
    w = cx * cy * cz + sx * sy * sz
    return [x, y, z, w]
def quat_mul(a, b):
    ax, ay, az, aw = a
    bx, by, bz, bw = b
    return [aw * bx + ax * bw + ay * bz - az * by,
            aw * by - ax * bz + ay * bw + az * bx,
            aw * bz + ax * by - ay * bx + az * bw,
            aw * bw - ax * bx - ay * by - az * bz]
def quat_conj(q):
    return [-q[0], -q[1], -q[2], q[3]]
def _slerp(a, b, w):
    """Shortest-arc spherical blend. w=0 -> a, w=1 -> b."""
    d = sum(a[k] * b[k] for k in range(4))
    if d < 0.0:
        b = [-c for c in b]
        d = -d
    if d > 0.9995:
        r = [a[k] + (b[k] - a[k]) * w for k in range(4)]
    else:
        th = math.acos(max(-1.0, min(1.0, d)))
        s = math.sin(th)
        r = [(math.sin((1.0 - w) * th) * a[k] + math.sin(w * th) * b[k]) / s
             for k in range(4)]
    n = math.sqrt(sum(c * c for c in r)) or 1.0
    return [c / n for c in r]
def quat_rot(q, v):
    p = [v[0], v[1], v[2], 0.0]
    r = quat_mul(quat_mul(q, p), quat_conj(q))
    return [r[0], r[1], r[2]]
def euler_from_quat(q):
    x, y, z, w = q
    m00 = 1.0 - 2.0 * (y * y + z * z)
    m10 = 2.0 * (x * y + z * w)
    m20 = 2.0 * (x * z - y * w)
    m21 = 2.0 * (y * z + x * w)
    m22 = 1.0 - 2.0 * (x * x + y * y)
    sy = max(-1.0, min(1.0, -m20))
    ey = math.asin(sy)
    if abs(sy) < 0.999999:
        ex = math.atan2(m21, m22)
        ez = math.atan2(m10, m00)
    else:
        ex = math.atan2(-2.0 * (y * z - x * w), 1.0 - 2.0 * (x * x + z * z))
        ez = 0.0
    return [ex, ey, ez]
def follow_rate(targets, vmax, amax, k):
    """Follow a per-frame target with a bounded speed AND a bounded change of speed.

    A rate clamp alone produces a trapezoid: the part is at full speed on the
    second frame of a move and at zero on the last, so the move starts and stops
    inside a frame - which is the 0.8 -> 7.3 deg/frame flick the hero's head made
    at 18.70 s, and the 27 deg the integrations worker's head turned in a tenth
    of a second at 21.2 s. A head or a hand accelerates into a turn and eases out
    of it, so the *speed* has to be continuous, not merely bounded. This is a
    first-order follower on position (gain k per frame, which sets the lag) whose
    velocity is itself ramped by at most `amax` per frame.
    """
    if not targets:
        return []
    out = []
    x = targets[0]
    v = 0.0
    for tg in targets:
        vd = max(-vmax, min(vmax, k * (tg - x)))
        v += max(-amax, min(amax, vd - v))
        x += v
        out.append(x)
    return out
def unwrap_series(vals):
    """Make a sequence of angles continuous: no 2*pi jumps between neighbours."""
    if not vals:
        return []
    out = [vals[0]]
    for v in vals[1:]:
        out.append(out[-1] + (v - out[-1] + math.pi) % (2.0 * math.pi) - math.pi)
    return out
def limit_rot(keys, max_step):
    """Clamp a rotation track so no frame turns further than max_step radians.

    The joints of the rig are rate-limited where they are solved, but a track
    that is emitted straight from a keyed pose - the hero's head, a prop's
    turn - has no such guard. This walks the keys and slerps each one back
    toward the previous frame when the step is too large, which rounds a snap
    into two or three frames without moving the pose at either end of it.
    """
    out = []
    prev = None
    for k in keys:
        v = k[1]
        q = quat_from_euler(v["euler"]) if isinstance(v, dict) else list(v)
        if prev is not None:
            dot = sum(q[i] * prev[i] for i in range(4))
            if dot < 0.0:
                q = [-c for c in q]
                dot = -dot
            ang = 2.0 * math.acos(max(-1.0, min(1.0, dot)))
            if ang > max_step:
                u = max_step / ang
                q = [(1.0 - u) * prev[i] + u * q[i] for i in range(4)]
                n = math.sqrt(sum(c * c for c in q)) or 1.0
                q = [c / n for c in q]
        prev = q
        if isinstance(v, dict):
            out.append([k[0], {"euler": [round(c, 5)
                                         for c in euler_from_quat(q)]}])
        else:
            out.append([k[0], [round(c, 6) for c in q]])
    return out
def quat_aim(u, t):
    """The shortest-arc rotation that takes unit vector u onto unit vector t."""
    d = max(-1.0, min(1.0, sum(u[i] * t[i] for i in range(3))))
    if d > 1.0 - 1e-12:
        return [0.0, 0.0, 0.0, 1.0]
    if d < -1.0 + 1e-9:
        ax = cross(u, [1.0, 0.0, 0.0])
        if sum(c * c for c in ax) < 1e-9:
            ax = cross(u, [0.0, 1.0, 0.0])
        n = math.sqrt(sum(c * c for c in ax)) or 1.0
        return [ax[0] / n, ax[1] / n, ax[2] / n, 0.0]
    c = cross(u, t)
    w = 1.0 + d
    n = math.sqrt(sum(v * v for v in c) + w * w) or 1.0
    return [c[0] / n, c[1] / n, c[2] / n, w / n]
def aim_euler(local_vec, world_dir, prev=None):
    """Euler that aims `local_vec` along `world_dir`, continuous with `prev`.

    This used to be solved as (pitch, swing, 0), which cannot point the limb
    along a direction whose y component is larger than the limb's own yz radius
    - and an elbow hanging straight down is exactly such a direction. The aim
    then silently missed by up to a few centimetres and the hand lurched as the
    target moved. A shortest-arc rotation reaches every direction, and the roll
    it leaves the limb with is invisible: the hand's own orientation is keyed
    separately, from the wrist.
    """
    ln = math.sqrt(sum(c * c for c in local_vec)) or 1e-9
    u = [c / ln for c in local_vec]
    tn = math.sqrt(sum(c * c for c in world_dir)) or 1e-9
    t = [c / tn for c in world_dir]
    e = euler_from_quat(quat_aim(u, t))
    if prev is not None:
        e = [e[i] + 2.0 * math.pi * round((prev[i] - e[i]) / (2.0 * math.pi))
             for i in range(3)]
    return e
def cam_basis(c, t):
    """The camera's forward / right / up axes, built exactly as vork builds them."""
    f = [t[i] - c[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in f)) or 1e-9
    f = [v / n for v in f]
    r = [f[1] * 0.0 - f[2] * 1.0, f[2] * 0.0 - f[0] * 0.0, f[0] * 1.0 - f[1] * 0.0]
    n = math.sqrt(sum(v * v for v in r)) or 1e-9
    r = [v / n for v in r]
    u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2],
         r[0] * f[1] - r[1] * f[0]]
    return f, r, u
def project_px(p, c, tgt, lens, w, h):
    """The screen pixel a world point lands on, with vork's 36 mm-on-the-long-side
    sensor: f_px = lens_mm * max(W, H) / 36. The screen-space anchors (the panel
    corner, the s4 hand poses, the s6 anchor) are solved through this, because a
    screen coordinate is not a room coordinate."""
    f, r, u = cam_basis(c, tgt)
    d = [p[i] - c[i] for i in range(3)]
    z = sum(d[i] * f[i] for i in range(3))
    x = sum(d[i] * r[i] for i in range(3))
    y = sum(d[i] * u[i] for i in range(3))
    fp = lens * max(w, h) / 36.0
    return ((0.5 + 0.5 * fp * x / z / (w / 2.0)) * w,
            (0.5 - 0.5 * fp * y / z / (h / 2.0)) * h, z)
def screen_world(sx, sy, c, tgt, lens, w, h, depth):
    """Inverse of project_px: the world point `depth` metres in front of the
    camera that lands on pixel (sx, sy). Exact, no search - the projection is
    linear in the two offsets once the depth is fixed."""
    f, r, u = cam_basis(c, tgt)
    fp = lens * max(w, h) / 36.0
    x = (sx / w - 0.5) * 2 * (w / 2.0) / fp * depth
    y = -(sy / h - 0.5) * 2 * (h / 2.0) / fp * depth
    return [c[k] + f[k] * depth + r[k] * x + u[k] * y for k in range(3)]
UPPER_ARM = (0.062, -0.130, 0.030)
HAND_LOCAL = (0.075, -0.340, 0.175)
LEN_UPPER = math.sqrt(sum(c * c for c in UPPER_ARM))
LEN_FORE = math.dist(HAND_LOCAL, UPPER_ARM)
POLE_BLEND = 0.75
# rad per 30 fps frame: 15 deg. A hand can flick faster than that; a joint
# whose euler flips cannot be allowed to.
MAX_SWING_STEP = 0.26
# the arm works inside this fraction of its own reach (see ArmRig.run)
REACH_MARGIN = 0.965
# and the guard that binds on any rotation track emitted straight from a keyed
# pose: 9 deg a frame, whichever way the part turns
MAX_HEAD_STEP = 0.16
# A head is not a servo. Its speed is bounded, and so is the *change* in that
# speed, so a glance accelerates into the turn and settles out of it instead of
# starting and stopping inside a frame (see follow_rate). The gain is the lag:
# a head that arrives a tenth of a second after the eyes is a head.
# The speed cap is 5 deg a frame TOTAL, which is what an eye reads as a turn and
# not a snap: yaw and pitch are limited separately, so their worst frames can
# compose, and 0.070/0.049 compose to 4.96 deg. Measured before this change the
# row's heads peaked at 7.1 deg a frame (head_net at 19.43 s).
HEAD_VMAX_YAW = 0.070
HEAD_VMAX_PITCH = 0.049
HEAD_AMAX_YAW = 0.020
HEAD_AMAX_PITCH = 0.014
HEAD_FOLLOW_K = 0.42
# A HEAD TURNS, A BODY TURNS WITH IT. Before this the four station heads turned
# on a fixed neck: a head swung up to 7 deg a frame while its body turned 0.5,
# which is a head on a pedestal. The body now takes a share of the head's turn,
# lagged behind it, so the shoulders follow through (see head_follow). The lag
# is two frames: at 0.20 s the body was still finishing the previous move while
# the head had already started the next one, so through a glance the trunk
# turned against the head for a third of a second - a counter-swing, which is
# worse than no follow at all.
BODY_FOLLOW_SHARE = 0.42
BODY_FOLLOW_LAG = 0.07
BODY_FOLLOW_FADE = 0.30
def upper_arm_vec(side):
    return [UPPER_ARM[0] * side, UPPER_ARM[1], UPPER_ARM[2]]
def forearm_vec(side):
    h = arm_hand_local(side)
    e = upper_arm_vec(side)
    return [h[i] - e[i] for i in range(3)]
def arm_solve(shoulder, target, side, pole=(0.0, -0.75, -0.66), prev=None,
              prev_elbow=None):
    a, b = LEN_UPPER, LEN_FORE
    v = [target[i] - shoulder[i] for i in range(3)]
    d = math.sqrt(sum(c * c for c in v)) or 1e-9
    d = max(abs(a - b) + 1e-4, min(a + b - 1e-4, d))
    u = [c / (math.sqrt(sum(x * x for x in v)) or 1e-9) for c in v]
    cos_a = (a * a + d * d - b * b) / (2.0 * a * d)
    cos_a = max(-1.0, min(1.0, cos_a))
    sin_a = math.sqrt(max(0.0, 1.0 - cos_a * cos_a))
    pu = sum(pole[i] * u[i] for i in range(3))
    perp = [pole[i] - pu * u[i] for i in range(3)]
    pn = math.sqrt(sum(c * c for c in perp))
    if pn < 1e-5:
        perp, pn = [0.0, -1.0, 0.0], 1.0
    perp = [c / pn for c in perp]
    elbow_side = []
    for sgn in (1.0, -1.0):
        el = [shoulder[i] + a * (cos_a * u[i] + sgn * sin_a * perp[i])
              for i in range(3)]
        wv = [target[i] - el[i] for i in range(3)]
        wn = math.sqrt(sum(c * c for c in wv)) or 1e-9
        est = [el[i] + LEN_FORE * wv[i] / wn for i in range(3)]
        elbow_side.append((el, [el[i] - shoulder[i] for i in range(3)], est))
    if prev_elbow is None:
        elbow, d_el, _ = elbow_side[0]
    else:
        elbow, d_el, _ = min(elbow_side,
                             key=lambda c: math.dist(c[0], prev_elbow))
    up = upper_arm_vec(side)
    e_arm = aim_euler(up, d_el, None if prev is None else prev[0])
    elbow_got = [shoulder[i] + c for i, c in enumerate(euler_rot(e_arm, up))]
    fore = forearm_vec(side)
    want = [target[i] - elbow_got[i] for i in range(3)]
    want_local = euler_rot_inv(e_arm, want)
    e_elbow = aim_euler(fore, want_local, None if prev is None else prev[1])
    hand = [elbow_got[i] + c for i, c in enumerate(
        euler_rot(e_arm, euler_rot(e_elbow, fore)))]
    return e_arm, e_elbow, hand
def kf(t, keys, default="smooth"):
    if t <= keys[0][0]:
        return keys[0][1]
    if t >= keys[-1][0]:
        return keys[-1][1]
    for i in range(1, len(keys)):
        t1, v1 = keys[i][0], keys[i][1]
        if t <= t1:
            t0, v0 = keys[i - 1][0], keys[i - 1][1]
            name = keys[i][2] if len(keys[i]) > 2 else default
            u = 0.0 if t1 == t0 else (t - t0) / (t1 - t0)
            u = EASES[name](max(0.0, min(1.0, u)))
            if isinstance(v0, (list, tuple)):
                return [v0[k] + (v1[k] - v0[k]) * u for k in range(len(v0))]
            return v0 + (v1 - v0) * u
    return keys[-1][1]
def kf_c1(t, keys, loop=True, duration=None):
    ts = [float(k[0]) for k in keys]
    if any(ts[i] < ts[i - 1] for i in range(1, len(ts))):
        raise ValueError(f"kf_c1 keys out of order: {ts}")
    vec = isinstance(keys[0][1], (list, tuple))
    vs = [list(k[1]) if isinstance(k[1], (list, tuple)) else [k[1]] for k in keys]
    n = len(ts)
    if n == 1:
        return keys[0][1]
    if t <= ts[0]:
        return keys[0][1]
    if t >= ts[-1]:
        return keys[-1][1]
    dim = len(vs[0])
    dur = duration if duration is not None else (ts[-1] - ts[0])
    wrapped = (loop and dur > 0
               and all(abs(vs[0][c] - vs[-1][c]) < 1e-9 for c in range(dim)))
    def at(i):
        if i < 0:
            return ts[n - 2] - dur, vs[n - 2]
        if i > n - 1:
            return ts[1] + dur, vs[1]
        return ts[i], vs[i]
    def tangent(i):
        if i == 0 and not wrapped:
            (t0, v0), (t1, v1) = at(0), at(1)
            h = t1 - t0
            return [(v1[c] - v0[c]) / h for c in range(dim)]
        if i == n - 1 and not wrapped:
            (t0, v0), (t1, v1) = at(n - 2), at(n - 1)
            h = t1 - t0
            return [(v1[c] - v0[c]) / h for c in range(dim)]
        (tp, vp), (t0, v0), (t1, v1) = at(i - 1), at(i), at(i + 1)
        hp, hn = t0 - tp, t1 - t0
        out = []
        for c in range(dim):
            a = (v0[c] - vp[c]) / hp
            b = (v1[c] - v0[c]) / hn
            if a * b <= 0.0:
                out.append(0.0)
            else:
                w1 = 2.0 * hn + hp
                w2 = hn + 2.0 * hp
                out.append((w1 + w2) / (w1 / a + w2 / b))
        return out
    for i in range(1, n):
        if t <= ts[i]:
            h = ts[i] - ts[i - 1]
            u = (t - ts[i - 1]) / h
            m0, m1 = tangent(i - 1), tangent(i)
            u2 = u * u
            u3 = u2 * u
            h00 = 2 * u3 - 3 * u2 + 1
            h10 = u3 - 2 * u2 + u
            h01 = -2 * u3 + 3 * u2
            h11 = u3 - u2
            vals = [h00 * vs[i - 1][c] + h10 * h * m0[c]
                    + h01 * vs[i][c] + h11 * h * m1[c] for c in range(dim)]
            return vals if vec else vals[0]
    return keys[-1][1]
EASES = {
    "linear": lambda u: u,
    "smooth": lambda u: u * u * (3.0 - 2.0 * u),
    "in": lambda u: u * u,
    "in3": lambda u: u * u * u,
    "out": lambda u: 1.0 - (1.0 - u) ** 2,
    "out3": lambda u: 1.0 - (1.0 - u) ** 3,
    "settle": lambda u: 1.0 + 2.70158 * (u - 1.0) ** 3 + 1.70158 * (u - 1.0) ** 2,
    "settle2": lambda u: 1.0 + 2.35 * (u - 1.0) ** 3 + 1.35 * (u - 1.0) ** 2,
    "bite": lambda u: u * u * u,
}
def track(name, field, fn, duration, steps=48, interp="CUBICSPLINE"):
    """Keys for one node field, sampled from fn(fraction_of_clip, seconds)."""
    keys = []
    for i in range(steps + 1):
        t = duration * i / steps
        v = fn(i / steps, t)
        if isinstance(v, dict):
            v = {k: [round(c, 5) for c in val] for k, val in v.items()}
        else:
            v = [round(c, 5) for c in v]
        keys.append([round(t, 4), v])
    return {"tracks": [{"path": ["nodes", name, field], "keys": keys,
                        "interpolation": interp}]}
def track_mat(name, value_fn, duration, steps=48, interp="CUBICSPLINE"):
    """Keys for one material input, sampled from value_fn(fraction, seconds)."""
    keys = []
    for i in range(steps + 1):
        t = duration * i / steps
        keys.append([round(t, 4), round(value_fn(i / steps, t), 4)])
    return {"tracks": [{"path": ["materials", name, "inputs", "emission_luminance"],
                        "keys": keys, "interpolation": interp}]}
SHELL = emissive(TEAL, 0.03, base=[0.092, 0.096, 0.100], roughness=0.40, metal=0.24)
SHELL_DARK = emissive(TEAL, 0.02, base=[0.052, 0.056, 0.060], roughness=0.46, metal=0.32)
SHELL_HEAD = emissive(TEAL, 0.03, base=[0.092, 0.096, 0.100], roughness=0.30, metal=0.42)
SHELL_TORSO = emissive(TEAL, 0.03, base=[0.092, 0.096, 0.100], roughness=0.44, metal=0.20)
SHELL_ARM = emissive(TEAL, 0.03, base=[0.092, 0.096, 0.100], roughness=0.34, metal=0.34)
RUBBER = emissive(TEAL, 0.02, base=[0.010, 0.016, 0.017], roughness=0.75, metal=0.0)
GLASS = {"inputs": {"base_color": [0.020, 0.052, 0.052], "specular_roughness": 0.05,
                    "base_metalness": 0.0, "specular_weight": 0.9}}
CONTACT = {"inputs": {"base_color": [0.0035, 0.0050, 0.0055],
                      "specular_roughness": 0.88, "specular_weight": 0.05}}
CONTACT_RAMP = [{"inputs": {"base_color": [c, c * 1.15, c * 1.25],
                            "specular_roughness": 0.88,
                            "specular_weight": 0.05}}
                for c in (0.020, 0.013, 0.0075, 0.0040, 0.0022)]
RING_DIM = emissive(TEAL, 0.35, base=[0.010, 0.040, 0.036], roughness=0.35)
TRIM = emissive(TEAL, 0.55, base=[0.020, 0.055, 0.050], roughness=0.18, metal=0.70)
RING = emissive(TEAL, 1.40, base=[0.02, 0.06, 0.055], roughness=0.20, metal=0.60)
EYE = emissive(TEAL, 5.20, base=[0.03, 0.14, 0.12], roughness=0.10)
EYE_PUPIL = emissive([0.60, 1.00, 0.96], 9.0, base=[0.05, 0.20, 0.18],
                     roughness=0.06)
EYE_SPARK = emissive([1.00, 1.00, 1.00], 26.0, base=[0.6, 0.6, 0.6],
                     roughness=0.05)
BROW_HERO = {"inputs": {"base_color": [0.013, 0.017, 0.018],
                        "specular_roughness": 0.88, "specular_weight": 0.10,
                        "base_metalness": 0.0, "emission_color": TEAL,
                        "emission_luminance": 0.02}}
MOUTH_HERO = {"inputs": {"base_color": [0.004, 0.012, 0.011],
                         "specular_roughness": 0.90, "specular_weight": 0.08,
                         "base_metalness": 0.0, "emission_color": TEAL,
                         "emission_luminance": 0.0}}
PANEL = emissive([0.90, 0.80, 0.66], 0.05, base=[0.190, 0.172, 0.148],
                 roughness=0.55, metal=0.18)
MOUTH = emissive(TEAL, 1.10, base=[0.02, 0.07, 0.06], roughness=0.25)
ACCENT_V = emissive(VIOLET, 2.20, base=[0.05, 0.04, 0.14], roughness=0.18)
ANTENNA = emissive(VIOLET, 3.60, base=[0.06, 0.05, 0.16], roughness=0.2)
ASSIST_TIP = emissive(VIOLET, 3.60, base=[0.06, 0.05, 0.16], roughness=0.2)
SHEET = emissive(INK, 0.10, base=[0.34, 0.36, 0.34], roughness=0.45)
TRAY = emissive(TEAL, 0.22, base=[0.04, 0.06, 0.062], roughness=0.35, metal=0.6)
TEXT = {"inputs": {"base_color": [0.10, 0.12, 0.12], "specular_roughness": 0.6, "specular_weight": 0.15}}
FRAME_PIC = emissive([0.75, 0.95, 0.92], 0.55, base=[0.10, 0.20, 0.19], roughness=0.35)
FRAME = emissive(VIOLET, 0.50, base=[0.03, 0.02, 0.09], roughness=0.28, metal=0.4)
FRAME_T = emissive(TEAL, 0.46, base=[0.01, 0.05, 0.045], roughness=0.28, metal=0.4)
NODE_A = emissive(TEAL, 3.00, base=[0.02, 0.08, 0.07], roughness=0.2)
NODE_B = emissive(VIOLET, 3.20, base=[0.06, 0.05, 0.18], roughness=0.2)
BEAM_T = emissive(TEAL, 1.70, base=[0.01, 0.05, 0.045], roughness=0.3)
BEAM_V = emissive(VIOLET, 1.70, base=[0.04, 0.03, 0.12], roughness=0.3)
FEED = emissive(VIOLET, 0.60, base=[0.03, 0.02, 0.09], roughness=0.35)
PACKET = emissive([0.9, 1.0, 0.98], 5.50, base=[0.4, 0.45, 0.44], roughness=0.2)
WALL = {"inputs": {"base_color": [0.010, 0.013, 0.016],
                   "specular_roughness": 0.85, "specular_weight": 0.20}}
BENCH = {"inputs": {"base_color": [0.004, 0.005, 0.006],
                    "specular_roughness": 0.22, "base_metalness": 0.26,
                    "specular_weight": 0.90}}
RISER = {"inputs": {"base_color": [0.004, 0.006, 0.008],
                    "specular_roughness": 0.80, "base_metalness": 0.04,
                    "specular_weight": 0.30}}
RISER_LIP = emissive(TEAL, 0.16, base=[0.016, 0.042, 0.040], roughness=0.34,
                     metal=0.55)
HUB = emissive(VIOLET, 0.40, base=[0.075, 0.045, 0.30], roughness=0.24, metal=1.0)
DUST = emissive(TEAL, 0.32, base=[0.02, 0.06, 0.055], roughness=0.3)
BOKEH_T = emissive(TEAL, 0.35, base=[0.02, 0.06, 0.055], roughness=0.5)
BOKEH_V = emissive(VIOLET, 0.30, base=[0.04, 0.03, 0.12], roughness=0.5)
CHEST_MB = emissive([0.042, 0.402, 0.351], 0.10, base=[0.042, 0.402, 0.351],
                    roughness=0.42, metal=0.0)
NET_CABLE = emissive([0.36, 0.28, 0.95], 0.30, base=[0.045, 0.036, 0.105],
                     roughness=0.45, metal=0.0)
NET_PORT = [emissive(VIOLET, 0.07, base=[0.055, 0.046, 0.130],
                     roughness=0.35, metal=0.10) for _ in range(4)]
NET_SEAM = emissive(VIOLET, 0.13, base=[0.040, 0.034, 0.100], roughness=0.40,
                    metal=0.05)
PAPER_EDGE = emissive([0.42, 0.46, 0.45], 0.06, base=[0.26, 0.29, 0.28],
                      roughness=0.60)
PAGE_EDGE_TEAL = emissive([0.30, 1.00, 0.86], 0.50, base=[0.02, 0.09, 0.08],
                          roughness=0.35)
PAGE_HEAD_TEAL = emissive([0.30, 1.00, 0.86], 0.20, base=[0.03, 0.10, 0.09],
                          roughness=0.45)
PAGE_SEAL = emissive(VIOLET, 0.35, base=[0.055, 0.045, 0.16], roughness=0.40)
CODE_BODY = emissive([0.05, 0.09, 0.12], 0.05, base=[0.014, 0.020, 0.026],
                     roughness=0.32, metal=0.10)
CODE_HEAD = emissive([0.30, 0.36, 0.42], 0.16, base=[0.075, 0.090, 0.105],
                     roughness=0.40)
CODE_RIM = emissive([0.30, 1.00, 0.86], 0.42, base=[0.02, 0.09, 0.08],
                    roughness=0.40)
CODE_KEY = emissive(VIOLET, 1.30, base=[0.05, 0.04, 0.14], roughness=0.40)
CODE_STR = emissive([0.30, 1.00, 0.86], 0.85, base=[0.03, 0.10, 0.09],
                    roughness=0.45)
CODE_TXT = emissive([0.86, 0.90, 0.92], 0.42, base=[0.22, 0.25, 0.26],
                    roughness=0.45)
CODE_DIM = emissive([0.55, 0.62, 0.66], 0.10, base=[0.12, 0.14, 0.15],
                    roughness=0.50)
S6_PAPER_P = {"inputs": {"base_color": [0.005, 0.005, 0.005],
                         "specular_roughness": 0.90, "specular_weight": 0.20,
                         "base_metalness": 0.0,
                         "emission_color": [1.00, 0.62, 0.45],
                         "emission_luminance": 1.00}}
S6_TEXT_P = {"inputs": {"base_color": [0.002, 0.002, 0.002],
                        "specular_roughness": 1.00, "specular_weight": 0.02}}
S6_HEAD_P = emissive([0.10, 0.62, 0.52], 0.05, base=[0.04, 0.26, 0.22],
                     roughness=0.50)
S6_EDGE_P = emissive([0.10, 0.62, 0.52], 0.04, base=[0.03, 0.20, 0.17],
                     roughness=0.45)
S6_SEAL_P = emissive([0.80, 0.12, 1.00], 0.30, base=[0.16, 0.03, 0.40], roughness=0.60)
BIT_DIM = emissive(TEAL, 0.75, base=[0.010, 0.036, 0.033], roughness=0.30)
BIT_MID = emissive(TEAL, 1.55, base=[0.014, 0.048, 0.044], roughness=0.30)
BIT_HOT = emissive([0.80, 1.00, 0.96], 3.20, base=[0.10, 0.24, 0.22], roughness=0.25)
RULE = emissive(TEAL, 0.42, base=[0.008, 0.028, 0.026], roughness=0.32)
TYPED = emissive([0.85, 1.00, 0.97], 4.60, base=[0.20, 0.34, 0.32], roughness=0.22)
PROMPT = emissive(TEAL, 3.00, base=[0.04, 0.12, 0.10], roughness=0.25)
SCREEN = emissive(TEAL, 0.10, base=[0.004, 0.014, 0.014], roughness=0.09)
KEYS = emissive(TEAL, 0.16, base=[0.020, 0.030, 0.032], roughness=0.44,
                metal=0.10)
CANVAS = emissive([0.16, 0.24, 0.23], 0.0, base=[0.014, 0.020, 0.022], roughness=0.62)
CANVAS_EDGE = emissive(TEAL, 0.16, base=[0.018, 0.040, 0.040], roughness=0.30,
                       metal=0.50)
STROKE = emissive([0.30, 1.00, 0.86], 3.40, base=[0.02, 0.10, 0.09], roughness=0.22)
STROKE_TIP = emissive([0.85, 1.00, 0.97], 4.20, base=[0.20, 0.40, 0.38], roughness=0.20)
STRIP = emissive([0.55, 0.70, 0.68], 0.06, base=[0.030, 0.040, 0.042], roughness=0.55)
STRIP_EDGE = emissive([0.60, 0.78, 0.74], 0.52, base=[0.28, 0.34, 0.33], roughness=0.40)
CUTBAR = emissive([0.62, 0.78, 0.76], 0.30, base=[0.10, 0.13, 0.13],
                  roughness=0.16, metal=0.85)
CUTFLASH = emissive([0.85, 1.00, 0.97], 0.0, base=[0.20, 0.36, 0.34], roughness=0.2)
HUB_MARK = emissive([0.04, 0.98, 0.76], 2.20, base=[0.010, 0.060, 0.054],
                    roughness=0.30)
CORE_LAMP = emissive(VIOLET, 2.20, base=[0.030, 0.024, 0.090], roughness=0.30)
SIGNAL_HEAD = emissive([0.88, 1.00, 0.98], 6.40, base=[0.30, 0.40, 0.38],
                       roughness=0.20)
SIGNAL_TAIL = emissive([0.30, 1.00, 0.86], 2.10, base=[0.02, 0.09, 0.08],
                       roughness=0.45)
LINK_WIRE_NEAR = emissive([0.34, 1.00, 0.86], 1.80, base=[0.02, 0.10, 0.08],
                          roughness=0.38)
LINK_WIRE_FAR = emissive([0.30, 1.00, 0.84], 0.80, base=[0.02, 0.09, 0.07],
                         roughness=0.38)
WIRE_BUS_W, WIRE_BUS_W1 = 0.0042, 0.0018
LINK_WIRE_BUS = emissive([0.34, 1.00, 0.86], 1.35, base=[0.02, 0.10, 0.08],
                         roughness=0.38)
LINK_UP = emissive([0.34, 1.00, 0.86], 2.60, base=[0.02, 0.10, 0.08],
                   roughness=0.38)
S6_FILAMENT = emissive([0.34, 1.00, 0.86], 2.10, base=[0.02, 0.10, 0.08],
                       roughness=0.38)
LINK_PACKET = emissive([0.62, 1.00, 0.92], 1.90, base=[0.03, 0.12, 0.10],
                       roughness=0.30)
WIRE_NEAR_W, WIRE_NEAR_W1 = 0.010, 0.0065
WIRE_FAR_W, WIRE_FAR_W1 = 0.010, 0.0070
MARK_GLOW_BASE = 42.0
MARK_STYLE = "none"
MARK_TUBE_R = 0.023
LINK_PHASE = 0.0
NODE_LINK = [
    emissive(TEAL, 0.30, base=[0.02, 0.08, 0.07], roughness=0.2),
    emissive(VIOLET, 0.30, base=[0.06, 0.05, 0.18], roughness=0.2),
    emissive(TEAL, 0.30, base=[0.02, 0.08, 0.07], roughness=0.2),
]
def sheet(name, size, pos, rot, title=True):
    g = {"type": "node", "name": name,
         "translation": [round(c, 5) for c in pos],
         "rotation": {"euler": [round(c, 5) for c in rot]},
         "children": []}
    c = g["children"]
    c.append(rbox(f"{name}Plate", [size[0], 0.011, size[1]], [0.0, 0.0, 0.0],
                  SHEET, radius=0.002, segments=2))
    c.append(rbox(f"{name}Edge", [0.012, 0.0062, size[1] * 0.94],
                  [-size[0] * 0.47, 0.0, 0.0], PAPER_EDGE, radius=0.0024, segments=2))
    if title:
        c.append(rbox(f"{name}Head", [size[0] * 0.52, 0.004, size[1] * 0.075],
                      [-size[0] * 0.13, 0.0042, -size[1] * 0.34],
                      TEXT, radius=0.0016, segments=2))
    for k in range(4):
        w = size[0] * (0.62 if k % 3 else 0.40)
        z = -size[1] * 0.15 + k * size[1] * 0.145
        c.append(rbox(f"{name}Line{k}", [w, 0.004, size[1] * 0.042],
                      [-size[0] * 0.08, 0.0040, z],
                      TEXT, radius=0.0016, segments=2))
        c.append(rbox(f"{name}LineB{k}", [w, 0.004, size[1] * 0.042],
                      [-size[0] * 0.08, -0.0040, z],
                      TEXT, radius=0.0016, segments=2))
    if title:
        c.append(rbox(f"{name}HeadB", [size[0] * 0.52, 0.004, size[1] * 0.075],
                      [-size[0] * 0.13, -0.0042, -size[1] * 0.34],
                      TEXT, radius=0.0016, segments=2))
    return g
def brand_sheet(node, size, edge=True, head=True, seal=False):
    for face in (1.0, -1.0):
        if edge:
            node["children"].append(rbox(
                f"{node['name']}EdgeT{'F' if face > 0 else 'B'}",
                [0.013, 0.0022, size[1] * 0.94],
                [-size[0] * 0.47, face * 0.0056, 0.0], PAGE_EDGE_TEAL,
                radius=0.0008, segments=2))
        if head:
            node["children"].append(rbox(
                f"{node['name']}HeadT{'F' if face > 0 else 'B'}",
                [size[0] * 0.52, 0.0022, size[1] * 0.075],
                [-size[0] * 0.13, face * 0.0056, -size[1] * 0.34],
                PAGE_HEAD_TEAL, radius=0.0008, segments=2))
        if seal:
            node["children"].append(rbox(
                f"{node['name']}Seal{'F' if face > 0 else 'B'}",
                [size[0] * 0.21, 0.0024, size[0] * 0.21],
                [size[0] * 0.30, face * 0.0058, size[1] * 0.34],
                PAGE_SEAL, radius=0.0012, segments=3))
    return node
def work_document(name, size, pos, kind="check"):
    w, h = size
    g = {"type": "node", "name": name,
         "translation": [round(c, 5) for c in pos],
         "rotation": {"euler": [0.0, 0.0, 0.0]}, "children": []}
    c = g["children"]
    c.append(rbox(f"{name}Plate", [w, 0.011, h], [0.0, 0.0, 0.0], SHEET,
                  radius=0.002, segments=2))
    for face in (1.0, -1.0):
        sfx = "F" if face > 0 else "B"
        y = face * 0.0058
        c.append(rbox(f"{name}Edge{sfx}", [0.015, 0.0024, h * 0.93],
                      [-w * 0.465, y, 0.0], PAGE_EDGE_TEAL, radius=0.0009,
                      segments=2))
        c.append(rbox(f"{name}Head{sfx}", [w * 0.46, 0.0024, h * 0.055],
                      [-w * 0.09, y, -h * 0.395], PAGE_HEAD_TEAL,
                      radius=0.0009, segments=2))
        if kind == "check":
            c.append(rbox(f"{name}Rule{sfx}", [0.0022, 0.0024, h * 0.44],
                          [0.004, y, -h * 0.02], TEXT, radius=0.0008,
                          segments=2))
            for k in range(4):
                z = -h * 0.235 + k * h * 0.105
                c.append(rbox(f"{name}L{k}{sfx}", [w * 0.25, 0.0024, h * 0.030],
                              [-w * 0.135, y, z], TEXT, radius=0.0008,
                              segments=2))
                c.append(rbox(f"{name}R{k}{sfx}", [w * 0.20, 0.0024, h * 0.030],
                              [w * 0.135, y, z], TEXT, radius=0.0008,
                              segments=2))
            c.append(rbox(f"{name}TickA{sfx}", [w * 0.134, 0.0026, h * 0.013],
                          [-w * 0.080, y, h * 0.300], PAGE_EDGE_TEAL,
                          radius=0.0009, segments=2,
                          rotation=[0.0, math.radians(-26.6), 0.0]))
            c.append(rbox(f"{name}TickB{sfx}", [w * 0.292, 0.0026, h * 0.013],
                          [w * 0.070, y, h * 0.215], PAGE_EDGE_TEAL,
                          radius=0.0009, segments=2,
                          rotation=[0.0, math.radians(52.0), 0.0]))
        else:
            for k in range(3):
                c.append(rbox(f"{name}L{k}{sfx}", [w * 0.70, 0.0024, h * 0.026],
                              [-w * 0.06, y, -h * 0.235 + k * h * 0.072],
                              TEXT, radius=0.0008, segments=2))
            c.append(rbox(f"{name}Base{sfx}", [w * 0.72, 0.0024, 0.0024],
                          [-w * 0.06, y, h * 0.245], TEXT, radius=0.0008,
                          segments=2))
            for k, bh in enumerate((0.30, 0.52, 0.40, 0.70)):
                c.append(rbox(f"{name}Bar{k}{sfx}", [w * 0.11, 0.0024, h * bh],
                              [-w * 0.30 + k * w * 0.16, y,
                               h * 0.245 - h * bh * 0.5],
                              PAGE_EDGE_TEAL if k == 3 else TEXT,
                              radius=0.0008, segments=2))
    return g
def code_window(name, size, pos):
    w, h = size
    g = {"type": "node", "name": name,
         "translation": [round(c, 5) for c in pos],
         "rotation": {"euler": [0.0, 0.0, 0.0]}, "children": []}
    c = g["children"]
    c.append(rbox(f"{name}Body", [w, 0.010, h], [0.0, 0.0, 0.0], CODE_BODY,
                  radius=0.0022, segments=3))
    for face in (1.0, -1.0):
        sfx = "F" if face > 0 else "B"
        y = face * 0.0056
        for nm2, sz, ps in (
                ("RimT", [w * 0.99, 0.0022, 0.0034], [0.0, y, -h * 0.49]),
                ("RimB", [w * 0.99, 0.0022, 0.0034], [0.0, y, h * 0.49]),
                ("RimL", [0.0034, 0.0022, h * 0.98], [-w * 0.49, y, 0.0]),
                ("RimR", [0.0034, 0.0022, h * 0.98], [w * 0.49, y, 0.0])):
            c.append(rbox(f"{name}{nm2}{sfx}", sz, ps, CODE_RIM, radius=0.0010,
                          segments=2))
        c.append(rbox(f"{name}Head{sfx}", [w * 0.94, 0.0024, h * 0.085],
                      [0.0, y, -h * 0.405], CODE_HEAD, radius=0.0010,
                      segments=2))
        c.append(sphere(f"{name}Dot{sfx}", 0.0055, [-w * 0.395, y, -h * 0.405],
                        CODE_KEY, segments=12, rings=8))
        c.append(rbox(f"{name}Gut{sfx}", [0.0022, 0.0022, h * 0.62],
                      [-w * 0.315, y, h * 0.075], CODE_DIM, radius=0.0009,
                      segments=2))
        rows = ((0.00, 0.120, ((0.150, CODE_TXT), (0.060, CODE_KEY))),
                (0.10, 0.075, ((0.175, CODE_TXT),)),
                (0.10, 0.060, ((0.090, CODE_STR), (0.050, CODE_TXT))),
                (0.20, 0.095, ((0.120, CODE_TXT),)),
                (0.20, 0.055, ((0.075, CODE_STR),)),
                (0.00, 0.060, ((0.080, CODE_KEY), (0.045, CODE_TXT))))
        for k, (ind, kw, rest) in enumerate(rows):
            z = -h * 0.230 + k * h * 0.096
            x = -w * 0.275 + ind * w
            c.append(rbox(f"{name}K{k}{sfx}", [kw * w, 0.0022, h * 0.060],
                          [x + kw * w * 0.5, y, z], CODE_KEY, radius=0.0013,
                          segments=2))
            x += (kw + 0.040) * w
            for j, (bw, mat) in enumerate(rest):
                c.append(rbox(f"{name}R{k}_{j}{sfx}", [bw * w, 0.0022, h * 0.060],
                              [x + bw * w * 0.5, y, z], mat, radius=0.0013,
                              segments=2))
                x += (bw + 0.032) * w
        c.append(rbox(f"{name}Caret{sfx}", [0.0040, 0.0024, h * 0.062],
                      [-w * 0.272, y, h * 0.310], CODE_RIM, radius=0.0012,
                      segments=2))
    return g
def bot_body(name, pos, yaw, chest_mat=None, lamp_mat=None, bare_chest=False):
    group = {"type": "node", "name": name,
             "translation": [round(c, 4) for c in pos],
             "rotation": {"euler": [0.0, round(math.radians(yaw), 5), 0.0]},
             "children": []}
    c = group["children"]
    c.append({"type": "mesh", "name": f"{name}Ring",
              "translation": [0.0, 0.015, 0.0],
              "geometry": {"std": "torus", "radius": 0.128, "tube": 0.011,
                           "segments": 64, "rings": 12},
              "materials": [RING]})
    c.append({"type": "mesh", "name": f"{name}RingIn",
              "translation": [0.0, 0.015, 0.0],
              "geometry": {"std": "torus", "radius": 0.100, "tube": 0.004,
                           "segments": 64, "rings": 8},
              "materials": [TRIM]})
    c.append(rbox(f"{name}Body", [BODY_W, BODY_H, BODY_D], [0.0, 0.19, 0.0], SHELL_TORSO,
                  radius=0.075))
    c.append(rbox(f"{name}Back", [0.20, 0.20, 0.07], [0.0, 0.22, -0.145], SHELL_DARK,
                  radius=0.03))
    if not bare_chest:
        c.append(rbox(f"{name}Chest", [0.130, 0.028, 0.012], [0.0, 0.225, 0.132],
                      chest_mat or TRIM, radius=0.004))
        c.append(rbox(f"{name}Plate", [0.170, 0.105, 0.014], [0.0, 0.212, 0.124], PANEL,
                      radius=0.010, segments=3))
    for side in (-1, 1):
        if not bare_chest:
            c.append(rbox(f"{name}Lamp{side}", [0.014, 0.014, 0.008],
                          [0.078 * side, 0.300, 0.130], lamp_mat or ACCENT_V,
                          radius=0.003))
        c.append(sphere(f"{name}Pad{side}", 0.048, [0.175 * side, 0.330, 0.0],
                        PANEL, segments=16, rings=10))
    return group
def chest_wordmark(name, cx, y0, z, h, mat):
    d = 0.26 * h
    r = d / 2.0
    m_r = (1.47 * h - d) / 4.0
    m_left = r
    m_mid = m_left + 2.0 * m_r
    m_right = m_left + 4.0 * m_r
    shoulder = h - r - m_r
    b_left = 1.73 * h
    b_stem_x = b_left + r
    b_r = (h - d) / 2.0
    b_asc = 1.38 * h
    total = 2.73 * h
    x0 = cx - total / 2.0
    def arc(cx_, cy_, rad, n=14):
        return [(cx_ + rad * math.cos(math.pi - math.pi * k / n),
                 cy_ + rad * math.sin(math.pi - math.pi * k / n))
                for k in range(n + 1)]
    def run(nm, pts, width):
        """A bent tube: short rods along the polyline, no long thin cylinder."""
        out = []
        clean = [pts[0]]
        for p in pts[1:]:
            if math.dist(p, clean[-1]) > 1e-9:
                clean.append(p)
        k = 0
        for a, b in zip(clean, clean[1:]):
            ln = math.dist(a, b)
            segs = max(1, int(math.ceil(ln / (1.6 * width))))
            for s in range(segs):
                pa = [a[0] + (b[0] - a[0]) * s / segs, a[1] + (b[1] - a[1]) * s / segs]
                pb = [a[0] + (b[0] - a[0]) * (s + 1) / segs,
                      a[1] + (b[1] - a[1]) * (s + 1) / segs]
                out.append(rod(f"{nm}_{k}",
                               [x0 + pa[0], y0 + pa[1], z],
                               [x0 + pb[0], y0 + pb[1], z], r, mat, 10))
                k += 1
        return out
    nodes = []
    nodes += run(f"{name}M", [(m_left, 0.0), (m_left, shoulder)]
                 + arc(m_left + m_r, shoulder, m_r)
                 + arc(m_mid + m_r, shoulder, m_r)
                 + [(m_right, 0.0)], d)
    nodes += run(f"{name}Mid", [(m_mid, shoulder), (m_mid, 0.0)], d)
    nodes += run(f"{name}BStem", [(b_stem_x, 0.0), (b_stem_x, b_asc)], d)
    nodes.append({
        "type": "mesh", "name": f"{name}Bowl",
        "translation": [round(x0 + b_stem_x + b_r, 5),
                        round(y0 + h - r - b_r, 5), round(z, 5)],
        "rotation": {"euler": [round(math.pi / 2, 5), 0.0, 0.0]},
        "geometry": {"std": "torus", "radius": round(b_r, 5),
                     "tube": round(r, 5), "segments": 40, "rings": 10},
        "materials": [mat],
    })
    return nodes
# THE FACE SPEC. One rig builds all five faces; the dict below says what each
# part is and where it sits in the head's own frame, so the hero's face is a
# FORK OF THE VALUES, not a second rig. Sizes are head-local units (the head
# group carries the cut's scale, so a millimetre here is a millimetre on every
# bot at its own size).
#   eye / pupil   radius, x, y, z, material (x is mirrored per side)
#   spark         radius, dx, dy, dz from the PUPIL's centre, material. The
#                 offset is not mirrored: every catchlight in the picture falls
#                 on the same side, because the key does.
#   brow          size, position, corner radius, material, yaw (mirrored). The
#                 yaw is what makes the brow follow the skull instead of
#                 sticking out at its outer end: a flat slab on a sphere floats
#                 proud of it at the far end and casts the shadow that reads as
#                 a frown.
#   mouth         centre piece: size, position, material, corner radius
#   mouth_side    side piece: size, position, material, corner radius, and the
#                 REST angle it is turned up by (the LAST field), so the mouth
#                 has a soft curve at rest instead of being a straight line that
#                 only bends for 0.9 s at a time. Read it by name, not by index:
#                 the rest angle is index 4 and the corner radius is index 3.
FACE_STATION = {
    "eye": (0.031, 0.058, 0.015, 0.139, EYE),
    "pupil": (0.017, 0.058, 0.015, 0.158, EYE_PUPIL),
    "spark": (0.0055, -0.010, 0.009, 0.008, EYE_SPARK),
    "brow": ((0.073, 0.030, 0.016), (0.049, 0.072, 0.136), 0.006, GLASS, 0.0),
    "mouth": ((0.028, 0.009, 0.006), (0.0, -0.058, 0.151), MOUTH, 0.003),
    "mouth_side": ((0.016, 0.0085, 0.006), (0.020, -0.058, 0.1505), MOUTH,
                   0.003, 0.0),
}
# THE HERO'S FACE - the anatomy the v89 plates carried, softened and opened up
# from the stations' face: the eye place a millimetre out (0.031 -> 0.0325), the
# brow shorter, thinner, matte and lying on the skull, the mouth wider with its
# side pieces turned up 0.30 rad at rest so he holds a soft smile instead of a
# straight bar. His eye and his brow are then the drawn ones below (FACE_HERO),
# so the fork between the hero and the stations is still a set of values in one
# rig and the stations keep their own face, frame for frame.
def face_z(x, y, depth, proud=0.002):
    """The z that puts a face part's front face `proud` of the skull at (x, y).

    A part placed by eye on a sphere is proud at its centre and buried at its
    ends, or the other way round; the mouth and the brow are placed on the skull
    instead of at a number that happened to look right on one frame.
    """
    return round(math.sqrt(max(0.0, HEAD_R ** 2 - x * x - y * y)) + proud
                 - depth * 0.5, 5)
def face_plane(x, y):
    """The point where the eye's axis leaves the skull, and the euler that lays a
    flat part tangent to the skull there (R = Rz.Ry.Rx maps +Z onto the normal).

    A ring or a tile that is squared to the lens instead of to the skull floats
    at its outer end and sinks at its inner one: the eye sits 20.6 deg round the
    head from the pole, so a mount squared to +Z stands 15 mm proud on the far
    side and is buried on the near side.
    """
    z = math.sqrt(max(0.0, HEAD_R ** 2 - x * x - y * y))
    return (round(z, 5),
            round(-math.asin(max(-1.0, min(1.0, y / HEAD_R))), 5),
            round(math.atan2(x, z), 5))
def lens_sphere(rho, proud):
    """Radius and depth of a sphere whose cap stands `proud` of the skull and
    meets it on a circle of radius `rho`.

    The skull and the lens are two spheres and their intersection IS the eye's
    edge, so the lens cannot be sized by its own radius: a 72 mm sphere sunk
    64 mm behind the face comes out as an 81 mm eye, not a 64 mm one.
    """
    R = HEAD_R
    dr = R + proud
    a = math.sqrt(max(1e-9, R * R - rho * rho))
    d = (dr * dr - R * R) / (2.0 * (dr - a))
    return round(dr - d, 5), round(-(R - d), 5)
# THE HERO'S FACE - the owner's choice out of the round that followed the
# pupils' rejection, taken through two further rounds of his own notes: the eyes
# a little larger, the ring round them about half as thin again, and the face
# charming rather than prim ("все еще выглядит немного чопорно"). A DRAWN lens
# inside a hairline ring.
#
# NO PUPIL AND NO CATCHLIGHT BODY. Nothing sits in the middle of the eye and
# nothing small stands in front of it: the bead that read as a glass eyeball is
# gone rather than darkened or shrunk. What the eye shows is a drawing carried by
# the lens's OWN vertices (see THE LENS AS A PAINTED DOME below) - a slight
# vertical falloff, a large soft highlight in the upper right of each lens and a
# smaller one low and left - so a highlight is a patch of the lens's surface
# and not a second body standing on it.
#
# THE RING is a TORUS standing proud of the skull, not a shallow dome, and that
# is what makes its outline clean: a dome meets the skull at 11 deg, and the
# skull is a 32x20 mesh whose facets sit up to 0.8 mm inside the ideal sphere, so
# at 11 deg the meeting line wanders 4 mm and the mount's edge comes out as a
# polygon with notches (measured 4.3 px peak-to-peak against a fitted ellipse).
# A ring standing clear of the skull is bounded by its own silhouette, which is
# the ring's own tessellation and nothing else. Its tube halved twice - 5.0 ->
# 2.5 -> 1.25 mm - and the INNER edge is the circle that stayed put both times
# (32.5 -> 35.0 mm, the growth the owner asked for): it is what the lens is seen
# through. The centre radius is 36.25 mm and the outer edge 37.5 mm, so the dark
# footprint round the eye did not grow while the eye did. The tube's
# cross-section is sub-pixel at 1.25 mm, so the ring's tessellation went 40x12 ->
# 96x20: its outline is all the eye has to read the frame by.
#
# THE RING IS LOAD-BEARING IN THE TWO DAY PLATES, a frame at night. In the day
# plates the lens sits close to the skull's own luma - a few luma over the
# forehead in the landscape day and slightly UNDER it in the portrait - so the
# dark band is what makes the eye read as an eye rather than as a shadow. At
# night the lens is 40 and 23 luma over the forehead and 80-110 over the skull
# beside it, so it reads on its own and the ring only frames it and stops it
# blooming into the dark. That is why the lens's own edge goes dark where the
# ring's band begins: the drawing fades to 2 % of its value over its last 6 % of
# radius, so the band is never lit by the lens standing behind it. Without that
# fade the band stopped reading as a line over a 66 deg arc of the left eye at
# 4.0 s - the lens's rim was lighting the band's inner wall. The measurement is
# in lens_drawn's docstring.
#
# THE RING HAS TO READ ON BOTH EYES, and on the shadow side of the head it did
# not. The head is lit from one side, so the right eye's outer edge sits against
# a skull of ~85 luma in the landscape day plate where the left eye's sits
# against ~150; a band at ~67 there separates on 68 % of the circumference with
# its weakest 30 deg arc at 19 luma, which is a smudge, not a line. Two changes,
# both measured on the same still with tools/ring_probe.py:
#   - the SEAT IS MATTE (roughness 0.62 -> 0.85, metalness 0.25 -> 0,
#     specular_weight 0.22 -> 0.06, base 0.0022/0.0060/0.0068 ->
#     0.0010/0.0025/0.0030). A 1.25 mm tube is mostly grazing edge, and its
#     specular sheen was what lifted the band off a skull that had gone dark.
#   - the ring's PLANE sits ON the face's tangent point (EYE_RING_Z 0.0, was
#     3 mm behind it), so the whole tube stands in front of the skull. Viewed
#     obliquely - which the outer side of the right eye always is - the tube
#     then occludes the lit skull behind it instead of letting it show through
#     under the ring.
# Neither touches what the owner chose: the tube is still 1.25 mm, the inner
# edge 35.0 mm, the outer 37.5 mm, and the lens is untouched.
EYE_LENS = emissive(TEAL, 0.55, base=[0.008, 0.070, 0.058], roughness=0.075)
EYE_SEAT = {"inputs": {"base_color": [0.0010, 0.0025, 0.0030],
                       "specular_roughness": 0.85, "base_metalness": 0.0,
                       "specular_weight": 0.06}}
# The ring's four figures, named here because the whole look of this face rests
# on them: the inner edge is the lens's visible circle, the tube is the
# hairline, and the dark footprint's outer edge is where it always was.
EYE_RING_INNER = 0.0350
EYE_RING_TUBE = 0.00125
EYE_RING_Z = 0.0
# The lens behind it: the same sphere the plain eye was cut from, meeting the
# skull on a circle a millimetre outside the ring's inner edge, so the ring's
# band passes BEHIND the lens and the lit body can be wider than the ring's
# aperture - which is how the eye reads larger than the one this replaces.
EYE_LENS_RHO = 0.0362
def _ring():
    """The hairline ring: a torus at the centre of its own band."""
    return ("Seat", {"kind": "torus",
                     "radius": round(EYE_RING_INNER + EYE_RING_TUBE, 5),
                     "tube": EYE_RING_TUBE, "segments": 96, "rings": 20},
            (0.0, 0.0, EYE_RING_Z), EYE_SEAT)
# ---------------------------------------------------------------------------
# THE LENS AS A PAINTED DOME - the capability this round added, and why.
#
# A constant OpenPBR material shades a dome with the room's light and nothing
# else: it can give an eye a gradient from the key, but it cannot draw one. The
# things this face needs - a slight vertical falloff, a soft upper highlight with
# a smaller one low and left, an edge that goes dark - are drawings, and a body
# laid on the lens to carry them is the one thing the brief forbids (nothing
# standing in or on the eye). vork's std/openpbr accepts a named vertex attribute
# in any input, so the drawing is carried by the lens's OWN vertices: COLOR_0
# holds the eye's colour per vertex, emission_color binds it, and the lens is a
# mesh with its colour painted into its geometry. No second body, no coplanar
# shell, no texture.
#
# The mesh is a CLOSED solid: the front surface, a short wall at its rim and a
# back disc inside the head, so no hole shows under the edge from the camera's
# 20 deg. It is the same sphere the plain eye was cut from (lens_sphere), which
# is why its silhouette is the skull intersection and the ring's band passes
# behind it.
def lens_dome(name, rho, proud, colour, material, segments=64, rings=24,
              wall=0.0020, wall_colour=None):
    """A painted lens with the dome's own silhouette - the plain eye's shape.

    It ends on the SKULL: it is the same sphere `lens_sphere` sinks into the
    head, from its apex down to the circle where it meets the skull, with the
    drawing painted on its vertices. The shape is what lets a drawn eye inside a
    ring read at its full size: a lens ending on a circle in the eye's tangent
    plane can never show a lit body wider than the ring's inner circle (35.0 mm,
    38.2 px in the landscape cut), while this one's silhouette is the skull
    intersection (36.2 mm, 39.5 px) and the ring's band passes BEHIND it - which
    is how the eye reads larger than the aperture it is seen through.

    The rim is closed by a short wall and a back disc, both inside the head, so
    no hole shows under the edge from the camera's 20 deg. The wall is short
    because the ring's tube passes through this circle: a deep wall would cut
    through it, and 2 mm is already below the skull's own surface there.
    """
    r, dz = lens_sphere(rho, proud)
    phi = math.asin(min(1.0, rho / r))
    pos, nrm, col, idx = [], [], [], []
    edge = [0.004, 0.012, 0.010]

    def vertex(p, n, c):
        pos.append([round(v, 6) for v in p])
        nrm.append([round(v, 5) for v in n])
        col.append([round(v, 5) for v in c])
        return len(pos) - 1

    apex = vertex((0.0, 0.0, dz + r), (0.0, 0.0, 1.0), colour(0.0, 0.0))
    rows = []
    for i in range(1, rings + 1):
        a = phi * i / rings
        row = []
        for j in range(segments):
            t = 2.0 * math.pi * j / segments
            x, y = r * math.sin(a) * math.cos(t), r * math.sin(a) * math.sin(t)
            row.append(vertex((x, y, dz + r * math.cos(a)),
                              (math.sin(a) * math.cos(t),
                               math.sin(a) * math.sin(t), math.cos(a)),
                              colour(x, y)))
        rows.append(row)
    for j in range(segments):
        j2 = (j + 1) % segments
        idx.extend([apex, rows[0][j], rows[0][j2]])
    for i in range(rings - 1):
        for j in range(segments):
            j2 = (j + 1) % segments
            a, b = rows[i][j], rows[i][j2]
            c, d = rows[i + 1][j], rows[i + 1][j2]
            idx.extend([a, c, d, a, d, b])
    z_rim = dz + r * math.cos(phi)
    rim_row, low_row = [], []
    for j in range(segments):
        t = 2.0 * math.pi * j / segments
        x, y = rho * math.cos(t), rho * math.sin(t)
        # The wall's own colour. A dark one draws the eye's edge a pixel inside
        # its own silhouette - measured: it cost the lit body ~1 px a side, and
        # the eye then read no larger than the aperture it sits behind, which is
        # the whole point of the dome. The ring separates the eye from the skull
        # here (the dome's edge meets the skull tangentially), so the wall
        # carries the drawing's own edge value instead.
        wc = wall_colour if wall_colour is not None else colour(x, y)
        rim_row.append(vertex((x, y, z_rim), (math.cos(t), math.sin(t), 0.0), wc))
        low_row.append(vertex((x, y, z_rim - wall),
                              (math.cos(t), math.sin(t), 0.0), wc))
    for j in range(segments):
        j2 = (j + 1) % segments
        idx.extend([rim_row[j], low_row[j], low_row[j2],
                    rim_row[j], low_row[j2], rim_row[j2]])
    back = vertex((0.0, 0.0, z_rim - wall), (0.0, 0.0, -1.0), edge)
    back_row = [vertex((rho * math.cos(2 * math.pi * j / segments),
                        rho * math.sin(2 * math.pi * j / segments),
                        z_rim - wall), (0.0, 0.0, -1.0), edge)
                for j in range(segments)]
    for j in range(segments):
        j2 = (j + 1) % segments
        idx.extend([back, back_row[j2], back_row[j]])
    return {"type": "mesh", "name": name,
            "geometry": {"attributes": {
                "POSITION": {"type": "vec3", "data": pos},
                "NORMAL": {"type": "vec3", "data": nrm},
                "COLOR_0": {"type": "vec3", "data": col}},
                "indices": {"type": "u32", "data": idx}},
            "materials": [material]}


def lens_drawn(rim, top=1.05, bottom=0.30, glints=(), soft=2.2,
               rim_fade=(0.94, 0.02)):
    """The eye drawn the way the reference the owner named draws one.

    A slight vertical falloff - the top of the eye lighter than the bottom - and
    two soft highlights lying on the lens's own surface: a large one in the
    upper right of the lens and a small one low and left - the same side on both
    eyes, because one key light lights both; the drawing is authored once and not
    mirrored, so on the left eye the large patch sits upper-INNER. `glints` is a
    list of (x, y, radius, weight) in metres; each is a Gaussian on the lens's
    own vertices, so it is a patch of the lens's surface and not a body on it.
    `soft` is the Gaussian's exponent: the lower it is, the wider and softer the
    patch, and a patch wide enough to read as a lit area rather than a dot is
    what keeps it from looking like a second body in the eye.

    THE RIM GOES DARK, and the reason it can is the SHAPE it is painted on. An
    earlier version of this drawing ended on a circle in the eye's own tangent
    plane, 0.1 mm inside the ring, and its edge lit the ring's inner wall: on the
    shadow side of the eye - skull 133 against 145 on the lit side - the band
    stopped reading as a line over a 66 deg arc of the left eye at 4.0 s (notch
    23 luma against the plain lens's 62, 85 % of the circumference separating).
    On the dome the same break does not occur, because the ring's visible band
    lies OUTSIDE the lens's silhouette (the dome meets the skull at 36.2 mm and
    the band runs 35.0-37.5 mm, its inner part behind the lens): measured at the
    same moment, the band separates on 100 % of the circumference with no fade at
    all, and the lit body reaches 36x40 px. So `rim_fade` is not a rescue - it is
    the last 6 % of the radius going dark, which buys a slightly stronger band on
    the night's shadow side (97 % of the circumference separating against 94 %
    with none) and costs nothing in the day (36x40 either way). It is kept
    because a drawn eye should have an edge of its own, and because the day is
    not the state that decides this.

    A BRIGHTER LENS IS NOT FREE: the scene's bloom veils the eye's whole
    neighbourhood, so the band's luma follows the lens's total emission. Raising
    top/bottom from 1.05/0.50 to 2.20/0.70 lifted the landscape day band from 82
    to 91.6 luma and broke the ring again (85 % of the circumference, worst arc
    18 luma); the values here sit where the lens is bright enough to read as lit
    and dark enough at its edge for the ring to stay a line.
    """
    # The glint's core is HOT, not white: the emission carries it through
    # emission_luminance 0.60, so a colour of 1.0 lands well under the tone
    # curve's white and reads as a pale patch on the lens rather than as the
    # catchlight the drawing wants. 2.6 puts the core at white and lets the
    # Gaussian's own falloff do the softening.
    white = (3.40, 3.40, 3.20)

    def f(x, y):
        k = bottom + (top - bottom) * (0.5 + 0.5 * y / rim)
        u = min(1.0, math.hypot(x, y) / rim)
        k *= 1.0 - (1.0 - rim_fade[1]) * smoothstep(rim_fade[0], 1.0, u)
        c = [TEAL[i] * k for i in range(3)]
        for gx, gy, gr, gw in glints:
            d2 = ((x - gx) ** 2 + (y - gy) ** 2) / (gr * gr)
            w = gw * math.exp(-soft * d2)
            c = [c[i] + (white[i] * 1.35 - c[i]) * min(1.0, w) for i in range(3)]
        return c
    return f


LENS_PAINT = {"inputs": {
    "base_color": [0.004, 0.020, 0.017], "specular_roughness": 0.30,
    "base_metalness": 0.0, "specular_weight": 0.30,
    "emission_color": {"attribute": "COLOR_0"},
    "emission_luminance": 0.60}}
# WHAT THE FACE MEASURES AT DELIVERY SIZE, from tools/ring_probe.py and
# tools/face_probe.py on stills rendered at each plate's own settings - the
# figures this face was chosen on, kept here so a later change has something to
# be measured against. BOTH EYES: L is the eye on the key's side, R the one
# facing away, and R is the harder case in every state.
#
#   state                  lit lens L  ring width (geom) L / R  separates L / R  weakest 30 deg arc L / R
#   landscape day neutral  39x40 px    1.41 / 1.34 px           100 % / 95 %     42.9 / 28.8 luma
#   landscape day smile    37x40       1.36 / 1.38              100 % / 100 %    38.3 / 35.5
#   portrait  day neutral  62x65       2.29 / 2.20              100 % / 100 %    78.0 / 70.8
#   portrait  day smile    58x64       2.20 / 2.25              100 % / 100 %    76.1 / 81.7
#   landscape night        41x42       1.46 / 1.40              100 % / 97 %     35.4 / 29.3
#   portrait  night        65x69       2.43 / 2.36              100 % / 100 %    62.8 / 47.7
#
# The face these figures belong to was measured the same way, from scenes rebuilt
# with the ring where it used to be, and on the eye that faces away from the key
# it read 68 % / 19.3 luma in the landscape day neutral and 64 % / 11.3 at night:
# that eye's band was not a line, and one-eye tables did not show it.
#
# The ring's geometric width is the tube projected on the head - half the tube
# this face replaces - and its RENDERED equivalent width is 1.6-2.4 px depending
# on the state, because the band is read against a lit skull, not against black.
# THE FACE. Its brow is shorter than the stations' and canted: `brow_cant` is a
# MIRRORED roll that raises the outer end of both brows (the stations'
# `brow_tilt` is the asymmetric lean and is untouched). 0.14 rad at a 5.8 mm
# radius lifts an outer end about 1 mm, a few pixels at delivery size, and it is
# what stops the two straight level bars from being the sternest thing on the
# face. The mouth is wider than the stations' and its side pieces turn up 0.30
# rad at rest.
FACE_HERO = {
    "eye_place": (0.058, 0.014),
    "eye_parts": [_ring(),
                  ("Body", {"kind": "dome", "rho": EYE_LENS_RHO, "proud": 0.009,
                            "colour": lens_drawn(
                                EYE_LENS_RHO, top=1.10, bottom=0.80,
                                rim_fade=(0.94, 0.02), soft=1.50,
                                glints=((0.0125, 0.0125, 0.0105, 1.00),
                                        (-0.0110, -0.0130, 0.0068, 0.45)))},
                   (0.0, 0.0, 0.0), LENS_PAINT)],
    "brow": ((0.042, 0.013, 0.012), (0.048, 0.074, face_z(0.048, 0.074, 0.012,
                                                          0.001)),
             0.0058, BROW_HERO, 0.34),
    "brow_cant": 0.14,
    "mouth": ((0.0076, 0.0034, 0.006),
              (0.0, -0.0565, face_z(0.0, -0.0565, 0.006)), MOUTH_HERO, 0.0015),
    "mouth_side": ((0.034, 0.009, 0.006),
                   (0.0165, -0.0565, face_z(0.0165, -0.0565, 0.006)),
                   MOUTH_HERO, 0.0027, 0.30),
}
def eye_assembly(name, side, face):
    """The eye as one node at the eye's own centre, every part under it.

    The blink is a scale on this node, so it squashes the whole eye about its
    middle: a mount left outside the blink would hang in the air on a shut lid.
    """
    # A face with eye parts carries the eye's PLACE in its own key; the stations'
    # face has no parts and carries (radius, x, y, z, material) in "eye" for the
    # sphere bot_head builds instead. One key for two meanings is how an eye ends
    # up 25 mm from where it belongs.
    ex, ey = face["eye_place"]
    zs, pitch, yaw = face_plane(ex, ey)
    node = {"type": "node", "name": f"{name}Eye{side}",
            "translation": [round(ex * side, 5), round(ey, 5), zs],
            "rotation": {"euler": [pitch, round(yaw * side, 5), 0.0]},
            "children": []}
    for suffix, spec, off, mat in face["eye_parts"]:
        p = [round(off[0] * side, 5), off[1], off[2]]
        nm = f"{name}Eye{side}{suffix}"
        kind = spec["kind"]
        if kind == "sphere":
            m = sphere(nm, spec["radius"], p, mat,
                       segments=spec.get("segments", 96),
                       rings=spec.get("rings", 48))
            if spec.get("scale"):
                m["scale"] = [round(c, 4) for c in spec["scale"]]
        elif kind == "torus":
            # vork's torus lies flat by default (its axis is +Y); a mount has to
            # face the way the eye does, so it is turned onto +Z here and the
            # assembly's own tilt then squares it to the skull.
            m = torus(nm, spec["radius"], spec["tube"], p, mat,
                      segments=spec.get("segments", 40),
                      rings=spec.get("rings", 12),
                      rotation=spec.get("rotation", [round(math.pi / 2, 5), 0.0,
                                                     0.0]))
        elif kind == "rbox":
            m = rbox(nm, list(spec["size"]), p, mat, radius=spec["radius"],
                     segments=4)
        elif kind == "cylinder":
            # Axis along X, so a wide bar's surface curves across its height:
            # a flat bar is one normal and shades as one value.
            m = {"type": "mesh", "name": nm, "translation": p,
                 "rotation": {"euler": [0.0, 0.0, round(math.pi / 2, 5)]},
                 "geometry": {"std": "cylinder", "radius": spec["radius"],
                              "height": spec["height"],
                              "segments": spec.get("segments", 28)},
                 "materials": [mat]}
        elif kind == "capsule":
            m = {"type": "mesh", "name": nm, "translation": p,
                 "rotation": {"euler": [0.0, 0.0, round(math.pi / 2, 5)]},
                 "geometry": {"std": "capsule", "radius": spec["radius"],
                              "height": spec["height"],
                              "segments": spec.get("segments", 20),
                              "rings": spec.get("rings", 10)},
                 "materials": [mat]}
        elif kind == "dome":
            # The same drawing on the shipped eye's own shape: a sphere sunk
            # into the skull, so the eye's edge is the skull intersection and
            # the lens can be wider than its ring's inner circle (lens_dome).
            m = lens_dome(nm, spec["rho"], spec["proud"], spec["colour"], mat,
                          segments=spec.get("segments", 64),
                          rings=spec.get("rings", 24),
                          wall=spec.get("wall", 0.0020))
            # lens_dome places the sphere itself (its apex `proud` above the
            # skull at the axis), so the part's own offset is the eye's.
            m["translation"] = p
        else:
            raise SystemExit(f"eye part {suffix}: unknown kind {kind}")
        node["children"].append(m)
    return node
def bot_head(name, pos, yaw, tip_mat=None, brow_tilt=0.0, ant=None,
             face=None):
    face = face or FACE_STATION
    group = {"type": "node", "name": name,
             "translation": [round(c, 4) for c in pos],
             "rotation": {"euler": [0.0, round(math.radians(yaw), 5), 0.0]},
             "children": []}
    c = group["children"]
    ant = ant or ANT_DEFAULT
    foot, tip = ant
    d = [tip[i] - foot[i] for i in range(3)]
    ln = math.sqrt(sum(v * v for v in d)) or 1.0
    # The rod stops 14 mm short of the bead's centre, i.e. inside it: a rod that
    # ended on the surface would show its own cap through the bead's shell.
    rod_end = [tip[i] - d[i] / ln * 0.014 for i in range(3)]
    pupil = face.get("pupil")
    spark = face.get("spark")
    (bw, bh, bd), (bx, by, bz), brad, bmat, byaw = face["brow"]
    (mw, mh, md), (mx, my, mz), mmat, mrad = face["mouth"]
    (sw, sh, sd), (sx, sy, sz), smat2, srad, srest = face["mouth_side"]
    c.append(sphere(f"{name}Shell", HEAD_R, [0.0, 0.0, 0.0], SHELL_HEAD,
                    segments=32, rings=20))
    for side in (-1, 1):
        if face.get("eye_parts"):
            c.append(eye_assembly(name, side, face))
        else:
            # A face with no eye parts is the stations' own: a lit sphere, a bead
            # for a pupil and a spark on it. The hero's eye is an assembly of
            # parts (eye_assembly), so his "eye" carries only the eye's place.
            er, ex, ey, ez, emat = face["eye"]
            pr, px, py, pz, pmat = pupil
            sr, sdx, sdy, sdz, smat = spark
            c.append(sphere(f"{name}Eye{side}", er, [ex * side, ey, ez],
                            emat, segments=24, rings=16))
            c.append(sphere(f"{name}Pupil{side}", pr, [px * side, py, pz],
                            pmat, segments=16, rings=12))
            c.append(sphere(f"{name}Spark{side}", sr,
                            [px * side + sdx, py + sdy, pz + sdz],
                            smat, segments=10, rings=8))
        c.append(disc(f"{name}Ear{side}", 0.044, 0.022, [0.158 * side, -0.005, 0.0],
                      PANEL, axis="x", segments=20))
    c.append(rbox(f"{name}MouthC", list((mw, mh, md)), list((mx, my, mz)),
                  mmat, radius=mrad, segments=3))
    for sgn in (-1, 1):
        c.append(rbox(f"{name}Mouth{'L' if sgn < 0 else 'R'}",
                      list((sw, sh, sd)), [sx * sgn, sy, sz],
                      smat2, radius=srad, segments=3,
                      rotation=[0.0, 0.0, sgn * srest]))
    # The brow's roll: `brow_tilt` is the station's own asymmetric lean (the same
    # sign on both brows, which is how the specialists read as busy rather than
    # blank), and `brow_cant` is a face's MIRRORED lean - positive raises the
    # outer end of both brows. A face that names neither gets the tilt it always
    # had, and the + 0.0 keeps a mirrored zero from printing as -0.0.
    cant = face.get("brow_cant", 0.0)
    for sgn, nm in ((-1, "BrowL"), (1, "BrowR")):
        c.append(rbox(f"{name}{nm}", list((bw, bh, bd)),
                      [bx * sgn, by, bz], bmat, radius=brad,
                      segments=4,
                      rotation=[0.0, sgn * byaw,
                                round(brow_tilt + sgn * cant, 5) + 0.0]))
    c.append(rod(f"{name}Ant", foot, rod_end, 0.006,
                 SHELL_DARK, 8))
    c.append(sphere(f"{name}Tip", 0.022, list(tip), tip_mat or ANTENNA,
                    segments=12, rings=8))
    return group
def arm_hand_local(side):
    """Where the hand sits in an arm node's own frame (see bot_arm)."""
    return [HAND_LOCAL[0] * side, HAND_LOCAL[1], HAND_LOCAL[2]]
ARM_REACH = math.sqrt(sum(c * c for c in arm_hand_local(1)))
def arm_hand(shoulder, yaw_deg, pitch, side):
    """World position of a hand, given its shoulder, the bot yaw and the pitch."""
    off = euler_rot([pitch, math.radians(yaw_deg), 0.0], arm_hand_local(side))
    return [shoulder[i] + off[i] for i in range(3)]
def bot_arm(name, shoulder, yaw, pitch_at, duration, side, hand_scale=1.0):
    node = {"type": "node", "name": name,
            "translation": [round(c, 5) for c in shoulder],
            "rotation": {"euler": [0.0, round(math.radians(yaw), 5), 0.0]},
            "children": []}
    elbow = upper_arm_vec(side)
    hand = arm_hand_local(side)
    fore = forearm_vec(side)
    node["children"].append(rod(f"{name}Upper", [0.0, 0.0, 0.0], elbow, 0.030,
                                SHELL_ARM, 10))
    node["children"].append(sphere(f"{name}Elbow", 0.033, elbow, RUBBER,
                                   segments=12, rings=8))
    elbow_node = {"type": "node", "name": f"{name}ElbowNode",
                  "translation": [round(c, 5) for c in elbow],
                  "rotation": {"euler": [0.0, 0.0, 0.0]}, "children": []}
    elbow_node["children"].append(rod(f"{name}Fore", [0.0, 0.0, 0.0], fore, 0.026,
                                      SHELL_ARM, 10))
    wrist = {"type": "node", "name": f"{name}Wrist",
             "translation": [round(c, 5) for c in fore],
             "rotation": {"euler": [0.0, 0.0, 0.0]}, "children": []}
    if abs(hand_scale - 1.0) > 1e-9:
        wrist["scale"] = [round(hand_scale, 4)] * 3
    wrist["children"].append(rbox(f"{name}Palm", [0.062, 0.034, 0.024],
                                  [0.0, 0.0, 0.0], SHELL,
                                  radius=0.0088, segments=5))
    for k, sd in enumerate((-1, 1)):
        jaw = {"type": "node", "name": f"{name}Jaw{k}",
               "translation": [round(FINGER_X * sd, 5), -0.015, 0.0], "children": []}
        jaw["children"].append(rbox(f"{name}Jaw{k}F", [FINGER_W, FINGER_L, FINGER_T],
                                    [0.0, -FINGER_L / 2, 0.0], SHELL,
                                    radius=FINGER_R, segments=4))
        wrist["children"].append(jaw)
    elbow_node["children"].append(wrist)
    node["children"].append(elbow_node)
    return node, {"wrist": f"{name}Wrist", "elbow": f"{name}ElbowNode",
                  "jaw": (f"{name}Jaw0", f"{name}Jaw1")}
EASE_FLOOR = 0.12      # m/s: below this a hand is resting (same floor move_profile uses)
EASE_GAP = 2           # rest frames tolerated inside one move
EASE_BLEND = 0.62      # 0 = keep the authored timing, 1 = full raised cosine
EASE_MIN_FRAMES = 4    # a 3-frame flick is already a single frame of travel
EASE_SPLIT = 0.55      # a dip below this fraction of the hump's peak ends it


def moves_of(sp):
    """Split a speed series into moves: humps of travel between two dips.

    A *run* of travel is not a move. A busy hand is above the rest floor most of
    the time, so a run can span three reaches, and easing a whole run would
    stretch one raised cosine over all three. A move ends where the speed dips
    well below the hump it belongs to, which is exactly the moment a hand slows
    into a corner before the next reach.
    """
    n = len(sp)
    out = []
    i = 1
    while i < n:
        if sp[i] <= EASE_FLOOR:
            i += 1
            continue
        a = i
        peak = sp[i]
        j = i
        while j + 1 < n:
            if sp[j + 1] > EASE_FLOOR:
                j += 1
                if sp[j] > peak:
                    peak = sp[j]
                continue
            # a dip: bridge it only if it is short, and end the move if it is deep
            k = j + 1
            while k + 1 < n and sp[k + 1] <= EASE_FLOOR:
                k += 1
            if k - j > EASE_GAP or k >= n - 1:
                break
            if sp[j + 1] < EASE_SPLIT * peak:
                # A dip only ends a move if a new hump follows it. Every move
                # decelerates into its own end, and that tail is far below the
                # hump's peak - cutting there would ease only the front half of
                # the move and leave the hand's arrival exactly as abrupt.
                _m = j + 1
                _rise = max(sp[_m + 1:min(n, _m + 14)] or [0.0])
                if _rise < 2.2 * sp[_m]:
                    break
            j = k
        out.append((a, j))
        i = j + 1
    return out


def ease_moves(tg, fps):
    """Re-time the inside of every move so a hand leaves and arrives at rest.

    A keyed target path travels at a constant speed between two keys, so a move
    that begins after a dwell begins at full speed on its first frame and stops
    dead on its last. That is the loudest puppet tell in the whole plate and it
    is a *timing* fault, not a path fault: the points are where the hand has to
    be, the speed between them is nobody's decision.

    So the path is kept and only the clock along it is changed. Every move is
    re-sampled through a raised cosine blended with the original timing: the
    first and last frames of the move travel at a fraction of the average, the
    middle carries the speed. Both endpoints stay exactly where they were, so no
    prop contact moves and no arrival time changes.
    """
    n = len(tg)
    if n < 8:
        return [list(p) for p in tg]
    sp = [0.0] * n
    for i in range(1, n):
        sp[i] = math.dist(tg[i], tg[i - 1]) * fps
    out = [list(p) for p in tg]
    for i, j in moves_of(sp):
        if j - i + 1 < EASE_MIN_FRAMES:
            continue
        span = float(j - i)
        for q in range(i, j + 1):
            u = (q - i) / span
            s = ((1.0 - EASE_BLEND) * u
                 + EASE_BLEND * (0.5 - 0.5 * math.cos(math.pi * u)))
            x = i + s * span
            a = int(math.floor(x))
            b = min(j, a + 1)
            f = x - a
            out[q] = [tg[a][k] + (tg[b][k] - tg[a][k]) * f for k in range(3)]
    return out


def enliven(frames, grip_fn, fps):
    """Give a target path the two things a list of target points cannot say.

    A hand that is free does two things the module's own keys do not author:

      - it winds up: a small, quick move *against* the direction it is about to
        go, two frames before it commits. Without it a reach leaves from rest at
        full speed, which reads as a puppet rather than a body.
      - it never quite stops: a waiting hand drifts a millimetre or two on a
        slow cycle, and a hand that has just arrived overshoots by a hair and
        settles back. A dead-still hand is the loudest tell that a rig is
        keyed rather than alive.

    Both are gated on the grip: a hand that is holding something is carrying a
    load, the load is the follow-through, and its contact must not move.
    """
    n = len(frames)
    raw = [list(f[2]) for f in frames]
    tg = ease_moves(raw, fps)
    sp = [0.0] * n
    raw_sp = [0.0] * n
    for i in range(1, n):
        sp[i] = math.dist(tg[i], tg[i - 1]) * fps
        raw_sp[i] = math.dist(raw[i], raw[i - 1]) * fps
    off = [[0.0, 0.0, 0.0] for _ in range(n)]
    DWELL, MIN_DWELL = 0.06, 3

    def add(i, u, amp):
        if 0 <= i < n:
            for k in range(3):
                off[i][k] += u[k] * amp

    # A move starts where the hand leaves a slow stretch, not only where it
    # leaves a full stop: a hand that was drifting at 8 cm/s and then commits
    # to a reach still draws back first. Detecting dwells alone left most of the
    # plate's moves (110 of 162) with no anticipation at all.
    starts = [a for (a, _b) in moves_of(sp) if a > 0]
    _winds = 0
    for a0 in starts:
        if a0 >= n - 4:
            continue
        e = a0
        while e + 1 < n and sp[e + 1] > 0.03:
            e += 1
        look = min(n - 1, e + 3)
        d = [tg[look][k] - tg[a0][k] for k in range(3)]
        ln = math.sqrt(sum(c * c for c in d))
        if ln < 0.020:
            continue
        # A hand that is holding something still winds up: a pen or a blade
        # hops 2-3 mm off the surface before it starts a stroke, and a hand
        # carrying a sheet pulls back before it commits. The wind-up used to be
        # skipped entirely whenever the hand gripped anything, which left every
        # tool hand in the plate with no anticipation at all (110 of 162 moves).
        # The amplitude is what the grip buys: a loaded hand moves less.
        #
        # It is deliberately small. A pull-back big enough to stay above the
        # speed floor - about 6 mm in two frames - is a visible backward hop
        # before every keystroke, and it measured as six new hand-speed jerks
        # in the row; a 4-5 mm draw-back that the hand makes while it is still
        # settling into the move reads as a preparation and costs nothing.
        _g = min(grip_fn(frames[q][0]) for q in range(a0, e + 1))
        u = [c / ln for c in d]
        if _g > 0.45:
            a = max(0.0034, min(0.0044, 0.10 * ln))
        else:
            a = max(0.0045, min(0.0080, 0.20 * ln))
        _winds += 1
        add(a0 - 2, u, 0.0)
        add(a0 - 1, u, -0.35 * a)
        add(a0, u, -a)
        add(a0 + 1, u, -1.7 * a)
        add(a0 + 2, u, -0.9 * a)
        add(a0 + 3, u, 0.0)
        b = max(0.0012, min(0.0030, 0.10 * ln))
        add(e, u, 0.0)
        add(e + 1, u, b)
        add(e + 2, u, 0.30 * b)
        add(e + 3, u, 0.0)
    # A HAND WITH NO MOVE AT ALL STILL HAS TO BE ALIVE. The wind-up above only
    # fires at the start of a move, so a hand that has no move - the coder's
    # left hand, which never travels at all (0.05 mm a frame for the whole
    # clip), and the media worker's right, which rests on its strip for the last
    # nine seconds - stayed a statue. Where the path is still for longer than
    # STILL_MIN the hand re-grips: it lifts, shifts and settles back onto the
    # same point, so nothing it rests on is slid along, and it ends where it
    # began, so no contact moves.
    #
    # A hand that is holding something gets one too, smaller and only after a
    # longer stillness: a hand that has not moved for three seconds with a pen
    # in it is resting, not drawing, and a resting hand re-seats its grip. The
    # hands that are actually working never qualify - they are never still that
    # long - so no stroke is interrupted.
    STILL_SPD, STILL_MIN, STILL_MIN_GRIP = 0.030, 1.8, 2.6
    _gs = 0
    i = 0
    while i < n:
        if sp[i] > STILL_SPD:
            i += 1
            continue
        j = i
        while j + 1 < n and sp[j + 1] <= STILL_SPD:
            j += 1
        span = (j - i) / fps
        _g = max(grip_fn(frames[q][0]) for q in range(i, j + 1))
        if span >= (STILL_MIN_GRIP if _g >= 0.45 else STILL_MIN):
            lift, shift = (0.009, 0.007) if _g >= 0.45 else (0.016, 0.010)
            k = 1 if span < 4.2 else int(round(span / 2.6))
            for m in range(k):
                t0 = frames[i][0] + span * (m + 0.5) / k - 0.31
                d = 1.0 if (m + _gs) % 2 == 0 else -1.0
                for q in range(i, j + 1):
                    u = (frames[q][0] - t0) / 0.62
                    if 0.0 < u < 1.0:
                        w = math.sin(math.pi * u) ** 2
                        off[q][1] += lift * w
                        off[q][0] += shift * d * w
                        off[q][2] += 0.4 * shift * d * w
            _gs += 1
        i = j + 1
    # the waiting hand: a slow drift, different on every arm, never a pose
    ph = sum(ord(c) for c in (frames[0][1].__repr__() or "")) * 0.017
    per = 7.3
    for i in range(n):
        t = frames[i][0]
        # Even a hand that is holding something is alive: a fraction of a
        # millimetre, well under a pixel, but it keeps a waiting station from
        # reading as a statue. A free hand gets the full drift.
        amp = 1.0 if grip_fn(t) < 0.45 else 0.34
        w = amp * (0.0018 * math.sin(2 * math.pi * t / per + ph)
                   + 0.0009 * math.sin(2 * math.pi * t / (per * 0.53) + 2.1 * ph))
        off[i][1] += w
        off[i][0] += 0.6 * w * math.sin(2 * math.pi * t / (per * 1.31) + ph)
    if os.environ.get("ENLIVENDEBUG"):
        print("  enliven: %d moves, %d winds, %d free frames"
              % (sum(1 for x in sp if x > DWELL), _winds,
                 sum(1 for f in frames if grip_fn(f[0]) < 0.45)), file=sys.stderr)
    return [(frames[i][0], frames[i][1],
             [tg[i][k] + off[i][k] for k in range(3)]) for i in range(n)]


class ArmRig:
    """One station arm solved from a hand target in world space.

    The two-bone solve is what lets the acting be authored as where the hand has
    to be (a key, a sheet's edge, a cord) instead of as joint angles: the pose
    follows the target, and a millimetre of error shows up in --selftest rather
    than as a hand hovering beside the prop.
    """

    def __init__(self, kind, base, yaw, side, duration, steps=240, pole=None):
        self.kind, self.base, self.yaw, self.side = kind, base, yaw, side
        self.pole = pole or (0.0, -0.75, -0.66)
        self.duration, self.steps = duration, steps
        self.sh_local = [SHOULDER[0] * side, SHOULDER[1], SHOULDER[2]]
        self.node, self.parts = bot_arm(f"arm_{kind}_{side}", [0, 0, 0], yaw,
                                        None, duration, side)
        self.samples = []
        self.tracks = []
        self.clip = 0.0
        self.clip_t = 0.0
        self.err = 0.0
        self.err_t = 0.0
    def shoulder_at(self, bob, pitch, yaw_extra, roll):
        e_body = [pitch, math.radians(self.yaw) + yaw_extra, roll]
        off = euler_rot(e_body, self.sh_local)
        return [self.base[0] + off[0], self.base[1] + bob + off[1],
                self.base[2] + off[2]]
    def run(self, target_fn, body_fn, grip_fn, wrist_yaw_fn=None):
        kr, kp, kw, ke = [], [], [], []
        ja, jb = [], []
        frames = []
        for i in range(self.steps + 1):
            t = self.duration * i / self.steps
            bob, pitch, yaw_extra, roll = body_fn(t)
            frames.append((t, self.shoulder_at(bob, pitch, yaw_extra, roll),
                           target_fn(t)))
        frames = enliven(frames, grip_fn,
                         float(self.steps) / max(1e-9, self.duration))
        pole_cur = list(self.pole)
        up_arm = upper_arm_vec(self.side)
        prev_aim = None
        prev_elbow = None
        prev_sig = None
        for _pass in range(8):
            kr, kp, kw, ke = [], [], [], []
            ja, jb, smp = [], [], []
            # The aim continuity starts fresh at the first frame of every pass.
            # It used to carry the LAST frame's aim into frame 0 through the
            # swing clamp, so the plate's first frame was pulled toward the aim
            # of its final one - a coupling across the whole plate that showed
            # up as a 31 mm step of the documents worker's hand between frame 0
            # and frame 1 the moment the trunk began to follow its head.
            prev_aim, prev_elbow = None, None
            for t, sh, tgt in frames:
                # NEVER AT FULL STRETCH. Near the end of a two-bone arm's
                # reach the elbow angle is hypersensitive: a millimetre of hand
                # travel turns the joint several degrees, which is where the
                # 17-deg-a-frame elbow steps came from. The target is pulled in
                # to 96 % of the reach when it goes past that, by at most 1 cm.
                _d = math.dist(sh, tgt)
                _reach = LEN_UPPER + LEN_FORE
                if _d > REACH_MARGIN * _reach:
                    _k = REACH_MARGIN * _reach / _d
                    tgt = [sh[i] + (tgt[i] - sh[i]) * _k for i in range(3)]
                _over = math.dist(sh, tgt) - (LEN_UPPER + LEN_FORE)
                if _over > self.clip:
                    self.clip, self.clip_t = _over, t
                e_arm, e_elbow, hand = arm_solve(sh, tgt, self.side, pole_cur,
                                                 prev_aim, prev_elbow)
                # THE SWING IS RATE-LIMITED. When a target is just out of the
                # arm's reach the aim is ill-conditioned: the forearm's roll
                # about its own axis is free, and it flips by 140 deg between
                # two frames while the palm moves 9 mm - the hand turns over.
                # No wrist rolls that fast, so the swing may not either.
                if prev_aim is not None:
                    for _e, _i in ((e_arm, 0), (e_elbow, 1)):
                        _d = _e[1] - prev_aim[_i][1]
                        _d = (_d + math.pi) % (2.0 * math.pi) - math.pi
                        if abs(_d) > MAX_SWING_STEP:
                            _e[1] = prev_aim[_i][1] + math.copysign(
                                MAX_SWING_STEP, _d)
                prev_aim = (list(e_arm), list(e_elbow))
                d_el = euler_rot(e_arm, up_arm)
                prev_elbow = [sh[i] + c for i, c in enumerate(euler_rot(e_arm, up_arm))]
                dn = math.sqrt(sum(c * c for c in d_el)) or 1e-9
                pole_cur = [POLE_BLEND * d_el[k] / dn
                            + (1.0 - POLE_BLEND) * self.pole[k]
                            for k in range(3)]
                _err = math.dist(hand, tgt)
                if _err > self.err:
                    self.err, self.err_t = _err, t
                q = quat_mul(quat_from_euler(e_arm), quat_from_euler(e_elbow))
                smp.append((t, hand, q, sh))
                # all three components: a shortest-arc aim carries a roll, and
                # dropping it here put the rendered hand where the solver had
                # not put it - an 11 cm jump in one frame at the arm's reach.
                kr.append([round(t, 4), {"euler": [round(e_arm[0], 5),
                                                   round(e_arm[1], 5),
                                                   round(e_arm[2], 5)]}])
                ke.append([round(t, 4), {"euler": [round(e_elbow[0], 5),
                                                   round(e_elbow[1], 5),
                                                   round(e_elbow[2], 5)]}])
                kp.append([round(t, 4), [round(c, 5) for c in sh]])
                # THE PALM'S WORLD ORIENTATION IS THE TRACK; ITS LOCAL ANGLE IS
                # NOT. A wrist's local rotation is the inverse of the arm chain,
                # so it turns exactly as fast as the shoulder and the elbow do
                # together - up to 16 deg a frame - while the palm is authored
                # to hold one orientation in the world. Clamping the LOCAL track
                # (as this used to) does not bound what is seen: the clamp
                # saturates for half a second, the arm drags the palm round and
                # the palm snaps back - the sheet in the docs worker's hand
                # wobbled by up to 14 deg in a single frame at 27.70 s, and by
                # 4-7 deg through the whole swing. The world orientation is what
                # the eye reads, so that is what is authored, and the local
                # track is whatever compensation it takes to hold it.
                w = quat_conj(q)
                if wrist_yaw_fn is not None:
                    w = quat_mul(w, quat_from_euler([0.0, wrist_yaw_fn(t), 0.0]))
                kw.append([round(t, 4), [round(c, 6) for c in w]])
                g = max(0.0, min(1.0, grip_fn(t)))
                spread = FINGER_X - 0.003 * g
                ja.append([round(t, 4), [round(-spread, 5), 0.004, 0.0]])
                jb.append([round(t, 4), [round(spread, 5), 0.004, 0.0]])
            sig = (smp[0][2][0], smp[0][2][1], smp[0][2][2], smp[0][2][3])
            if prev_sig is not None and max(abs(sig[i] - prev_sig[i])
                                            for i in range(4)) < 1e-5:
                break
            prev_sig = sig
        self.samples.extend(smp)
        n = self.node["name"]
        self.tracks.append({"tracks": [{"path": ["nodes", n, "rotation"],
                                        "keys": kr, "interpolation": "LINEAR"}]})
        self.tracks.append({"tracks": [{"path": ["nodes", n, "translation"],
                                        "keys": kp, "interpolation": "LINEAR"}]})
        self.tracks.append({"tracks": [{"path": ["nodes", self.parts["elbow"],
                                                 "rotation"],
                                        "keys": ke, "interpolation": "LINEAR"}]})
        # The wrist's local rotation is the inverse of the arm chain, so its own
        # step is the *sum* of the shoulder's and the elbow's: bounding each of
        # those does not bound this - and bounding it here would drag the palm
        # round with the arm (see above). What is emitted is the palm's world
        # orientation, which moves at the speed of the authored turn only.
        self.tracks.append({"tracks": [{"path": ["nodes", self.parts["wrist"],
                                                 "rotation"],
                                        "keys": kw,
                                        "interpolation": "LINEAR"}]})
        for name, keys in ((self.parts["jaw"][0], ja), (self.parts["jaw"][1], jb)):
            self.tracks.append({"tracks": [{"path": ["nodes", name, "translation"],
                                            "keys": keys,
                                            "interpolation": "LINEAR"}]})
        return self
    def hand_at(self, t):
        """Hand world position and world rotation quaternion at time t."""
        if not self.samples:
            return None, None
        i = int(round(t / self.duration * self.steps))
        i = max(0, min(self.steps, i))
        _, hand, q, _ = self.samples[i]
        return hand, q
AUTHORED = {"docs": (-1.75, 0.10), "code": (-0.585, 0.10),
            "media": (0.585, 0.10), "net": (1.75, 0.10)}
STATION_ORDER = ("docs", "code", "media", "net")
# Per-cut staging. Everything that differs between the two cuts is a parameter
# here, never a copy of build(): where each station's base stands, the camera and
# its sway, the mark's height, the screen-space anchors solved against this
# cut's camera (panel corner, s4 hand poses, s6 anchor), the light rig and the
# bloom design. A station's block is authored once in AUTHORED coordinates and
# moved onto its slot by place(), so a re-frame is a translation, not a re-pose.
LAYOUTS = {
    "landscape": {
        # The two workers beside the hero stand outboard (0.90): the hero's own
        # body would cover their inner 35 px and the inner 16-25 px of their
        # heads; at 0.90 the gap between his silhouette (759-1153) and theirs is
        # 24 px on each side.
        "place": {"docs": (-2.05, 0.0, -0.45), "code": (-0.90, 0.0, -0.45),
                  "media": (0.90, 0.0, -0.45), "net": (2.05, 0.0, -0.45)},
        "mark_y": 2.25,
        "s4_recv": {-1: (-0.596, 0.037, -0.631), 1: (-0.779, -0.074, -0.374)},
        "s4_lift": {-1: (-0.845, -0.121, -0.786), 1: (-1.015, -0.024, -0.530)},
        "stars": [(2.65, 0.85, -2.4), (3.15, 1.30, -3.6), (2.55, 1.60, -5.4),
                  (2.95, 0.40, -1.6), (2.20, 1.85, -4.6), (2.35, 0.50, -6.8)],
        "bundle_stars": [((1862, 706), -2.6)],
        "panel_corner": (397, 632), "panel_corner_depth": 8.0,
        "star_px": {2: ((1690, 268), -5.0), 5: ((1354, 534), -5.9),
                    0: ((1832, 332), -4.6), 4: ((1508, 206), -6.2)},
        # The point, in this cut's pixels: the rise as (t, x, y, elbow deg), then
        # the pose it settles into. The settle's TIME is not here: it is the one
        # time the plate and the film share (`settle` in timings.json), so the
        # film's first pulse can be cued by it and neither file writes it twice.
        # The hand comes up beside the head; its DIRECTION is not here either -
        # it is derived from the address's ink box in timings.json, so the line
        # of the hand always runs at where the address actually is.
        "point": {"rise": [(26.55, 748, 995, -32), (27.10, 766, 900, -22),
                           (27.60, 771, 800, -16)],
                  "settle": (771, 735, -14)},
        "riser": None,
        "assist": {"pos": (-0.05, BENCH_TOP, 0.75), "scale": 1.42},
        "face_fill": 14.0,
        "camera": {"pos": (-0.30, 1.14, 7.90), "target": (0.0, 0.78, -0.20),
                   "lens": 52.0, "focus": 6.6, "fstop": 2.2,
                    "sway": (0.26, 0.02, 0.22)},
        "haze": {"band": 0.30, "wide": 0.22},
        "push": (0.12, 0.03, -0.34),
    },
    "portrait": {
        # The coder stands back and outboard (-1.40/-3.60) so the media worker's
        # head does not cover his: at a nearer slot the two head boxes overlap by
        # 72-92 px of his 137 px and the media head is the one in front. He is
        # further back than he used to be for a second reason: the media worker's
        # canvas stands between him and the lens, and at -2.75 its top edge cut
        # 52 % of his key deck and 75 % of the hand pressing it - the typing, the
        # one action that station exists to show, was invisible in this cut. A
        # metre further back lifts the deck 29 px in the frame, clear of the
        # canvas's top edge by 7-18 px through the film, and the step out to
        # -1.40 keeps his head off the media head (0 px overlap at the five
        # sampled times). The media worker is untouched: lowering his canvas
        # instead put its lower half out of his arm's reach (p90 129 mm of
        # error), so the station that moved is the one whose work is on the
        # glass, not the one whose work is under a hand.
        "place": {"media": (-0.56, 0.0, -0.85), "docs": (0.86, 0.0, -1.45),
                  "code": (-1.40, 0.0, -3.60), "net": (1.38, 0.0, -3.70)},
        "mark_y": 2.35,
        "canvas_dy": -0.085,
        "canvas_h": 0.200,
        "stars": [(1.45, 0.95, -3.2), (1.62, 1.45, -4.6), (1.30, 1.75, -5.6),
                  (1.48, 0.45, -2.6), (1.10, 2.05, -5.0), (1.38, 0.55, -7.0)],
        "bundle_stars": [((990, 300), -5.2)],
        "feed_arc": 0.230,
        "feed_arc_up": 0.215,
        "s2_slip_arc": 1.75,
        "bundle_bow": [-0.060],
        "panel_corner": (130, 1058), "panel_corner_depth": 5.6,
        "star_px": {2: ((1034, 700), -5.0), 5: ((838, 1059), -5.9),
                    0: ((1022, 872), -4.6), 4: ((76, 1128), -6.2)},
        # The portrait point. The head stands between the hand and the address
        # and is 300 px wide, so the hand is offset to the head's left, in the
        # dark pocket above the media worker's head, and the direction is
        # carried by the hand: the angle comes from the address's ink box in
        # timings.json, exactly as in the landscape cut.
        "point": {"rise": [(26.55, 230, 1645, -32), (27.10, 238, 1460, -20),
                           (27.60, 280, 1310, -13)],
                  "settle": (302, 1225, -10)},
        "palm_l": (-0.80, 0.40, -0.20),
        "palm_r": (-0.40, -0.39, -0.72),
        "s4_recv": {-1: (-0.469, 0.141, -0.529), 1: (-0.666, -0.099, -0.290)},
        "s4_lift": {-1: (-0.750, 0.106, -0.739), 1: (-0.941, -0.072, -0.484)},
        "link_to": "bead",
        "riser": None,
        "assist": {"pos": (0.0, BENCH_TOP, 1.15), "scale": 1.40},
        "bloom_design": (1080, 1920),
        "camera": {"pos": (0.0, 0.62, 5.62), "target": (0.0, 0.80, -0.60),
                   "lens": 52.0, "focus": 4.9, "fstop": 2.8,
                    "sway": (0.05, 0.020, 0.22)},
        "fill": {"translation": [0.0, 3.20, 4.40], "target": [0, -0.10, -0.20],
                 "energy": 120.0, "size": 2.4},
        "face_fill": 0.0,
        "bench_gloss": {"specular_roughness": 0.26, "base_metalness": 0.20},
        "night_matte": {"strength": 0.85, "x0": 0.40, "x1": 0.55,
                        "y0": 0.52, "y1": 0.60},
        "pool_gain": 0.40,
        "extra_lights": [
            {"type": "light", "name": "benchWash", "shape": "rectangle",
             "translation": [0.0, 0.30, 1.70], "target": [0.0, -0.60, 0.10],
             "energy": 70.0, "size": 2.6, "color": TEAL},
            {"type": "light", "name": "benchWash2", "shape": "rectangle",
             "translation": [-1.60, 0.55, 1.10], "target": [-0.55, -0.60, 0.10],
             "energy": 30.0, "size": 1.6, "color": VIOLET},
            {"type": "light", "name": "benchStreak", "shape": "rectangle",
             "translation": [0.0, 0.72, 2.90], "target": [0.0, -0.60, 0.30],
             "energy": 110.0, "size": 1.3, "color": TEAL},
            {"type": "light", "name": "frontKey", "shape": "rectangle",
             "translation": [0.0, 0.62, 2.30], "target": [0.0, -0.30, -0.20],
             "energy": 105.0, "size": 1.9, "color": INK},
            {"type": "light", "name": "backGlow", "shape": "rectangle",
             "translation": [0.0, 0.45, -3.60], "target": [0.0, 0.10, -6.60],
             "energy": 45.0, "size": 2.2, "color": TEAL},
        ],
        "practical_gain": 0.80,
        "light_overrides": {"rim": {"energy": 410.0},
                            "key": {"energy": 1500.0,
                                    "translation": [-2.8, 3.2, 3.0]}},
        "haze": {"band": 0.60, "wide": 0.44, "strength": 0.40},
    },
}
# The materials a build may write to. They are module-level dicts and the night
# changes them in place, so build() works on copies of this snapshot: taken once,
# at import, before any build can have touched them.
_MATERIALS_AT_IMPORT = copy.deepcopy(
    (SHEET, PAPER_EDGE, LINK_WIRE_NEAR, LINK_WIRE_FAR, NODE_LINK))
def build(res=(1920, 1080), duration=8.0, fps=24, layout="landscape",
          state="day"):
    nodes, anim = [], []
    rnd = random.Random(7)
    DUR = duration
    # A BUILD IS A FUNCTION OF ITS ARGUMENTS, and the night broke that: it is
    # expressed by changing materials in place (the sheet, the paper's edge, the
    # link wires, the node links), and those are module-level dicts. A day scene
    # built after a night one in the same process therefore came out with the
    # night's materials - measured: LINK_WIRE_NEAR emission 1.8 -> 1.05, and the
    # whole frame 7 % darker in the portrait - a wrong scene that looks entirely
    # plausible. Nothing in ./build.sh calls build() twice, so no emitted scene
    # ever carried it; a probe or a sweep that renders several states in one
    # process does. So every build takes its own copies, before a single node
    # exists, and the module's own dicts are never written to.
    global SHEET, PAPER_EDGE, LINK_WIRE_NEAR, LINK_WIRE_FAR, NODE_LINK
    (SHEET, PAPER_EDGE, LINK_WIRE_NEAR, LINK_WIRE_FAR,
     NODE_LINK) = copy.deepcopy(_MATERIALS_AT_IMPORT)
    # The hero's face. Only his head and his own face tracks read this; the four
    # stations keep FACE_STATION, frame for frame.
    hero_face = FACE_HERO
    # One module is 8 s. Each station plays it on its own period and phase, so
    # the four never beat in unison.
    MOD = 8.0
    STEPS = int(round(DUR * 30))
    PERIOD = {"docs": 7.40, "code": 8.90, "media": 9.70, "net": 11.30}
    PHASE = {"docs": 0.00, "code": 0.37, "media": 0.61, "net": 0.19}
    WOBBLE = {"docs": 0.035, "code": 0.028, "media": 0.041, "net": 0.022}
    WOBBLE_T = {"docs": 17.3, "code": 13.7, "media": 19.1, "net": 23.9}
    def clock(period, phase=0.0, wobble=0.035, wob_period=17.3):
        def fn(t):
            phi = (t / period + phase
                   + wobble * math.sin(2 * math.pi * t / wob_period + 3.0 * phase))
            return MOD * (phi - math.floor(phi))
        return fn
    WORK = {k: [tuple(w) for w in wins] for k, wins in TIMINGS["work"].items()}
    # THE ACTING CLOCK IS CONTINUOUS. It used to be gated: the module ran only
    # inside a work window and stood still outside it, and because a window is
    # shorter than the module the module was also played faster inside one
    # (1.6x for the 5 s windows). Both faults are structural, not cosmetic: an
    # arm froze in the middle of a move at every window edge and the same
    # authored move was played at two speeds in two different windows.
    #
    # Now the module always advances. Inside a work window it advances at the
    # module's own rate, so the authored moves play at the speed they were
    # authored at; between windows it advances at HANDLING_RATE, which is what
    # keeps the row alive - the bot keeps handling its props, slowly, instead of
    # turning to stone. The rate changes over RATE_RAMP seconds, so no move is
    # ever played at two speeds in two adjacent frames.
    HANDLING_RATE = 0.62
    RATE_RAMP = 0.75
    CLOCK_HZ = 240
    def _rate(kind, t):
        w = 0.0
        for a, b in WORK[kind]:
            w = max(w, smoothstep(a - RATE_RAMP, a + RATE_RAMP, t)
                       * (1.0 - smoothstep(b - RATE_RAMP, b + RATE_RAMP, t)))
        return HANDLING_RATE + (1.0 - HANDLING_RATE) * w
    def _clock_table(kind):
        n = int(round(duration * CLOCK_HZ)) + 2
        tab = [0.0]
        for i in range(1, n):
            t0, t1 = (i - 1) / CLOCK_HZ, i / CLOCK_HZ
            tab.append(tab[-1] + _rate(kind, 0.5 * (t0 + t1)) * (t1 - t0))
        return tab
    _CTAB = {k: _clock_table(k) for k in PERIOD}
    def _raw_clock(kind, t):
        tab = _CTAB[kind]
        x = max(0.0, t) * CLOCK_HZ
        i = min(int(x), len(tab) - 2)
        u = x - i
        return tab[i] + (tab[i + 1] - tab[i]) * u
    # One phase anchor per station: the module phase that must sit at a given
    # plate time. docs is anchored at the hand-over (the page is taken from the
    # rack sheet's own corner, so the module has to be at its top at 26.20 s);
    # the others at the start of their first window, as before.
    PHASE_AT = {"docs": 26.20, "code": 16.00, "media": 17.60, "net": 0.0}
    _PHASE_OFF = {k: (-_raw_clock(k, PHASE_AT[k])) % MOD for k in PERIOD}
    def acting_clock(kind):
        def fn(t):
            return (_raw_clock(kind, t) + _PHASE_OFF[kind]) % MOD
        return fn
    LCLK = {k: clock(PERIOD[k], PHASE[k], WOBBLE[k], WOBBLE_T[k])
            for k in PERIOD}
    CLK = {k: acting_clock(k) for k in PERIOD}
    def wt(kind, fn):
        """A station function (module time) lifted onto the plate's clock."""
        c = CLK[kind]
        return lambda t: fn(c(t))
    def wtl(kind, fn):
        """The same, on the head's clock: the look is not gated."""
        c = LCLK[kind]
        return lambda t: fn(c(t))
    # ROUNDS. The module is 8 s and the film is 32.8, so every station used to
    # play the same eight seconds three times - the same sequence of moves, the
    # same props, the same targets, the same rhythm, a seam and then the loop
    # again. A round of work is now a *variant*: the same station, the same
    # props, a different job in them. The variant is a pure function of the
    # round index, so it is deterministic and it never cuts inside a move: the
    # index only changes where the module time wraps, and the station is back at
    # its rest pose there. Four variants, so the four rounds the film shows are
    # four different rounds (docs 0/9.0/18.15/26.2 s, code 3.2/16.0/24.1 s,
    # media 4.7/17.6/25.95 s).
    def round_at(kind, t):
        """Which pass through the module the station is on at plate time t."""
        return int(math.floor((_raw_clock(kind, t) + _PHASE_OFF[kind]) / MOD))
    ROUND = {k: (lambda t, k=k: round_at(k, t)) for k in PERIOD}
    def wtr(kind, fn):
        """A station function of (module time, round variant)."""
        c, r = CLK[kind], ROUND[kind]
        return lambda t: fn(c(t), r(t))
    def head_follow(kind, body_fn, look_fn):
        """The shoulders take a share of the head's turn, lagged behind it.

        A station head used to turn on a fixed neck: up to 7 deg a frame while
        its body turned half a degree, which reads as a head on a pedestal. The
        body now follows the head's *relative* yaw through a slow follower, so
        the trunk turns and the head's own turn is the remainder. It is applied
        before the arms are solved, so a shoulder that turns carries its hand
        with it and no contact moves.
        """
        n = STEPS
        rel = []
        for i in range(n + 1):
            t = duration * i / float(n)
            bob, pitch, yaw_extra, roll = body_fn(t)
            e_body = [pitch, math.radians(yaws[kind]) + yaw_extra, roll]
            off = euler_rot(e_body, [0.0, HEAD_Y, 0.0])
            hp = [bases[kind][0] + off[0], bases[kind][1] + bob + off[1],
                  bases[kind][2] + off[2]]
            tgt = look_fn(max(0.0, t - 3.0 * duration / float(n)))
            d = [tgt[k] - hp[k] for k in range(3)]
            yaw = math.atan2(d[0], d[2])
            # Relative to the TRUNK's own yaw, not the station's base yaw: the
            # authored body turn is part of the body, so a trunk that leans one
            # way while the head looks the other way is a bigger relative turn
            # and the follow has to take it back. Measured against the base yaw
            # instead, the documents station's authored -4 deg page-turn pulse
            # ran against the glance and the net share of the head's turn fell
            # to 0.25 - a counter-swing, which is what this is here to prevent.
            r = (yaw - math.radians(yaws[kind]) - yaw_extra + math.pi) \
                % (2 * math.pi) - math.pi
            rel.append(max(-0.85, min(0.85, r)))
        follow = follow_rate(unwrap_series(rel), HEAD_VMAX_YAW, HEAD_AMAX_YAW,
                             HEAD_FOLLOW_K)
        lag = max(1, int(round(BODY_FOLLOW_LAG * n / duration)))
        # The lag is a delay, and a delay that is spliced in with zeros is a
        # step at the splice: the body yawed 16 deg in one frame at 0.2 s. The
        # delayed series is faded in at the start of the plate instead, over a
        # fixed time rather than over the lag - the lag is two frames now, and
        # a two-frame fade put 7.6 deg/frame into the plate's first tenth of a
        # second. Nothing is spliced after that, so the fade is the only thing
        # between a settled body and a jump.
        fade = max(lag, int(round(BODY_FOLLOW_FADE * n / duration)))
        tab = []
        for i in range(len(follow)):
            j = max(0, i - lag)
            w = min(1.0, i / float(fade))
            w = w * w * (3.0 - 2.0 * w)
            tab.append(BODY_FOLLOW_SHARE * follow[j] * w)
        def fn(t):
            bob, pitch, yaw_extra, roll = body_fn(t)
            x = max(0.0, min(float(n), t * n / duration))
            i = min(n - 1, int(x))
            u = x - i
            y = tab[i] + (tab[i + 1] - tab[i]) * u
            return bob, pitch, yaw_extra + y, roll
        return fn
    # The layout's own dict, copied: the night dims lights in place and the
    # extra lights are inserted into the scene by reference, so writing through
    # them used to leave the layout dimmed for every later build in the process
    # (measured: the bench wash 70 -> 30.1 on the next day build).
    LAY = copy.deepcopy(LAYOUTS[layout])
    PANEL_CORNER = LAY["panel_corner"]
    CORNER_DEPTH = LAY["panel_corner_depth"]
    CAM = LAY["camera"]
    PUSH = LAY.get("push", (0.10, 0.02, -0.30))
    SWX, SWY, SWZ = CAM["sway"]
    def cam_layer(t, period, phase):
        return math.sin(2 * math.pi * t / period + phase)
    def cam_at(t):
        u = smoothstep(0.0, 33.0, t)
        dx = 0.55 * cam_layer(t, 9.3, 0.0) + 0.45 * cam_layer(t, 13.1, 0.9)
        dy = 0.60 * cam_layer(t, 11.7, 1.4) + 0.40 * cam_layer(t, 9.3, 2.3)
        dz = 0.60 * cam_layer(t, 13.1, 0.6) + 0.40 * cam_layer(t, 11.7, 2.9)
        return [CAM["pos"][0] + PUSH[0] * u + SWX * dx,
                CAM["pos"][1] + PUSH[1] * u + SWY * dy,
                CAM["pos"][2] + PUSH[2] * u + SWZ * dz]
    def corner_world(t):
        return screen_world(PANEL_CORNER[0], PANEL_CORNER[1], cam_at(t),
                            CAM["target"], CAM["lens"], res[0], res[1],
                            CORNER_DEPTH)
    def s6_view(p, t):
        """(screen x, screen y, depth) of a world point at time t."""
        f, r, u = cam_basis(cam_at(t), CAM["target"])
        fp = CAM["lens"] * max(res[0], res[1]) / 36.0
        d = [p[k] - cam_at(t)[k] for k in range(3)]
        dep = sum(d[k] * f[k] for k in range(3))
        return (res[0] / 2.0 + sum(d[k] * r[k] for k in range(3)) * fp / dep,
                res[1] / 2.0 - sum(d[k] * u[k] for k in range(3)) * fp / dep,
                dep)
    STARS = list(LAY["stars"])
    for idx, ((sx, sy), bz) in LAY.get("star_px", {}).items():
        STARS[idx] = [round(c, 4) for c in screen_world(
            sx, sy, cam_at(12.9), CAM["target"], CAM["lens"], res[0], res[1],
            CAM["pos"][2] - bz)]
    for (bx, by), bz in LAY.get("bundle_stars", ()):
        STARS.append([round(c, 4) for c in screen_world(
            bx, by, cam_at(16.5), CAM["target"], CAM["lens"], res[0], res[1],
            CAM["pos"][2] - bz)])
    OFFSET = {k: (LAY["place"][k][0] - AUTHORED[k][0], LAY["place"][k][1],
                  LAY["place"][k][2] - AUTHORED[k][1]) for k in STATION_ORDER}
    mark_y = LAY["mark_y"]
    MARK_IN_NET = [MARK_X - OFFSET["net"][0],
                   mark_y - OFFSET["net"][1],
                   MARK_Z - OFFSET["net"][2]]
    def mark():
        """Where a station's block starts, so `place` can move it as a whole."""
        return len(nodes), len(anim)
    def place(kind, start):
        dx, dy, dz = OFFSET[kind]
        if dx == 0.0 and dy == 0.0 and dz == 0.0:
            return
        i0, a0 = start
        for nd in nodes[i0:]:
            t = nd.get("translation")
            if t:
                nd["translation"] = [round(t[0] + dx, 5), round(t[1] + dy, 5),
                                     round(t[2] + dz, 5)]
        top = {n.get("name") for n in nodes}
        for tr in anim[a0:]:
            for tk in tr["tracks"]:
                p = tk["path"]
                if (len(p) == 3 and p[0] == "nodes" and p[1] in top
                        and p[2] == "translation"):
                    tk["keys"] = [[k[0], [round(k[1][0] + dx, 5),
                                          round(k[1][1] + dy, 5),
                                          round(k[1][2] + dz, 5)]]
                                 for k in tk["keys"]]
    bench_mat = BENCH
    if "bench_gloss" in LAY:
        bench_mat = {"inputs": dict(BENCH["inputs"], **LAY["bench_gloss"])}
    nodes.append(rbox("bench", [18.0, 0.26, 6.0], [0.0, BENCH_TOP - 0.13, -1.20],
                      bench_mat, radius=0.05, segments=6))
    DULL = [{"inputs": {"base_color": [0.004, 0.005, 0.006],
                        "specular_roughness": r, "base_metalness": 0.16,
                        "specular_weight": w}}
            for r, w in ((0.245, 0.88), (0.285, 0.80), (0.345, 0.70),
                         (0.430, 0.56))]
    PATCHES = [(-1.25, 0.35, 1.55), (-0.10, -0.35, 1.85), (1.20, 0.30, 1.45),
               (-0.70, -1.35, 1.70), (1.60, -1.15, 1.30)]
    for i, (px_, pz_, pr_) in enumerate(PATCHES):
        for k, sc in enumerate((1.0, 0.84, 0.70, 0.56)):
            nodes.append(disc(f"dull{i}_{k}", pr_ * sc, 0.0008,
                              [px_, BENCH_TOP + 0.0002 + k * 0.0003, pz_],
                              DULL[k], axis="y", segments=48))
    if LAY["riser"]:
        r = LAY["riser"]
        depth = r["front_z"] - r["back_z"]
        nodes.append(rbox("riser", [2 * r["half_w"], r["rise"], depth],
                          [0.0, BENCH_TOP + r["rise"] / 2,
                           (r["front_z"] + r["back_z"]) / 2],
                          RISER, radius=0.02, segments=4))
        nodes.append(rbox("riserLip", [2 * r["half_w"], 0.012, 0.014],
                          [0.0, BENCH_TOP + r["rise"] - 0.006,
                           r["front_z"] - 0.007],
                          RISER_LIP, radius=0.004, segments=2))
    stations = [(-1.75, "docs"), (-0.585, "code"), (0.585, "media"), (1.75, "net")]
    yaws = {"docs": -9.0, "code": 13.0, "media": -7.0, "net": 6.0}
    bases = {kind: [x, BENCH_TOP, 0.10] for x, kind in stations}
    PLACED = {k: [AUTHORED[k][0] + OFFSET[k][0], BENCH_TOP + OFFSET[k][1],
                  AUTHORED[k][1] + OFFSET[k][2]] for k in STATION_ORDER}
    for x, kind in stations:
        m = mark()
        for k, (rr, cc) in enumerate(zip((0.27, 0.22, 0.17, 0.125, 0.080),
                                         CONTACT_RAMP)):
            nodes.append(disc(f"contact_{kind}_{k}", rr, 0.0012,
                              [x, BENCH_TOP + 0.0006 + k * 0.0004, 0.10],
                              cc, axis="y", segments=44))
        nodes.append(bot_body(f"bot_{kind}", bases[kind], yaws[kind]))
        nodes.append(bot_head(f"head_{kind}", [x, BENCH_TOP + HEAD_Y, 0.10],
                              yaws[kind],
                              brow_tilt=BROW_TILT.get(kind, 0.0)))
        place(kind, m)
    BODY, LOOK = {}, {}
    # (kind, station, launch, land, release, gone)
    #
    # TWO OBJECTS, ONE PALM. The code window and the research sheet are both
    # delivered to the hero's left hand, and their windows used to overlap: the
    # code was released at 18.55 and the sheet landed at 18.66, so for seven
    # frames the two panels shared the same volume (59 mm deep in the portrait
    # cut, where the camera sits close enough for the pass-through to read as
    # one object). No spatial re-route can fix that - both are at the palm
    # inside 0.11 s, and a panel cannot travel far enough in that time without
    # a snap. So the two windows are pulled apart instead: the code is released
    # 0.20 s earlier (its catch moves with it, so it is still held 0.40 s) and
    # the sheet lands 0.20 s later, which leaves 0.51 s between the release and
    # the catch. The film's card pulse follows t_rel in the template; the
    # receipts, the order of the three jobs and every other time are untouched.
    #
    # It is declared here, above the stations, because the moment a card leaves
    # its station is also the moment that station looks up at it: the glance is
    # composed onto the look BEFORE the body follows the look (see with_glance
    # and head_follow), and that happens station by station.
    S4_PLAN = (
        ("check",     "docs",   15.70,  16.88, 17.50,   18.15),
        ("code",      "code",   16.95,  17.95, 18.35,   19.20),
        ("research",  "media",  17.87,  18.86, 19.35,   19.95),
    )
    S4_SEND = {st: launch - 0.02 for (k, st, launch, land, rel, gone) in S4_PLAN}
    # THE GLANCE AT THE CORE, and the body under it. A station looks up at the
    # violet core once early in the plate and again when it hands its object to
    # the hero. This used to be composed onto the look AFTER head_follow had
    # already turned the body, so the trunk stood still - or, where the authored
    # body turn ran the other way, swung against the head - and the head did all
    # 24-45 deg on its own, on a fixed body. It is composed before the follow
    # now, so the trunk takes its share of the glance in the same direction and
    # the head turns the remainder, which is what the other stations' bodies do
    # for an ordinary look.
    GLANCE = {"docs": ((4.10, 0.55, 0.20, 0.70), (S4_SEND["docs"], 0.55, 0.30, 1.00)),
              "code": ((9.30, 0.55, 0.20, 0.70), (S4_SEND["code"], 0.55, 0.30, 1.00)),
              "media": ((13.70, 0.55, 0.20, 0.70),
                        (S4_SEND["media"], 0.55, 0.30, 1.00))}
    GLANCE_AMOUNT = 0.72
    CORE_LOOK = [LAY["assist"]["pos"][0], BENCH_TOP + 0.66, LAY["assist"]["pos"][2]]
    def with_glance(kind, fn):
        if kind not in GLANCE:
            return fn
        times = GLANCE[kind]
        origin = [bases[kind][0], bases[kind][1] + HEAD_Y, bases[kind][2]]
        def g(t):
            p = fn(t)
            w = 0.0
            for t0, rise, hold, fall in times:
                t1 = t0 + rise + hold
                t2 = t1 + fall
                w = max(w, smoothstep(t0, t0 + rise, t)
                        * (1.0 - smoothstep(t1, t2, t)))
            if w <= 0.0:
                return p
            return blend_dir(p, CORE_LOOK, w * GLANCE_AMOUNT, origin)
        return g

    def emit_body(kind, fn):
        kr, kt = [], []
        # Sampled at the frame rate. At 15 Hz a body turn that took two frames
        # became a two-frame linear ramp with a corner at each end - which is
        # how the integrations worker's 4 deg yaw step at 21.8 s read as a
        # 16 mm teleport of its head and both shoulders.
        for i in range(STEPS + 1):
            t = duration * i / float(STEPS)
            bob, pitch, yaw_extra, roll = fn(t)
            kr.append([round(t, 4), {"euler": [round(pitch, 5),
                                               round(math.radians(yaws[kind]) + yaw_extra, 5),
                                               round(roll, 5)]}])
            p = list(bases[kind])
            p[1] += bob
            kt.append([round(t, 4), [round(c, 5) for c in p]])
        anim.append({"tracks": [{"path": ["nodes", f"bot_{kind}", "rotation"],
                                 "keys": kr, "interpolation": "LINEAR"}]})
        anim.append({"tracks": [{"path": ["nodes", f"bot_{kind}", "translation"],
                                 "keys": kt, "interpolation": "LINEAR"}]})
    MIME_PERIOD = {"docs": 9.1, "code": 7.3, "media": 11.7, "net": 8.3}
    MIME_PHASE = {"docs": 0.0, "code": 1.3, "media": 2.6, "net": 3.9}
    ARRIVALS = {k: [] for k in STATION_ORDER}
    def mime(kind, t):
        per, ph = MIME_PERIOD[kind], MIME_PHASE[kind]
        mp = (0.055 * math.sin(2 * math.pi * t / per + ph)
              + 0.025 * math.sin(2 * math.pi * t / (per * 0.61) + 2.0 * ph))
        my = 0.070 * math.sin(2 * math.pi * t / (per * 1.37) + 1.7 * ph)
        mr = 0.060 * math.sin(2 * math.pi * t / (per * 1.90) + 2.3 * ph)
        for t0 in ARRIVALS[kind]:
            d = t - t0
            if -0.12 < d < 0.95:
                w = smoothstep(-0.12, 0.10, d) * (1.0 - smoothstep(0.38, 0.95, d))
                mp -= 0.20 * w
                mr += 0.05 * w
        return mp, my, mr
    def emit_head(kind, body_fn, look_fn):
        kr, kt = [], []
        n = STEPS
        # A HEAD IS NOT A SERVO. The look target is a point, and a point can
        # jump: the integrations worker's target hands over between a base
        # direction and a cord's plug, and a direction that swings behind the
        # head's own axis turns the yaw by 35 deg between two keys. The head
        # therefore follows its target through a lag, and neither its speed nor
        # its change of speed is free. The lag is also the life: a head that
        # arrives a tenth of a second after the eyes is a head.
        rows = []
        for i in range(n + 1):
            t = duration * i / float(n)
            bob, pitch, yaw_extra, roll = body_fn(t)
            e_body = [pitch, math.radians(yaws[kind]) + yaw_extra, roll]
            off = euler_rot(e_body, [0.0, HEAD_Y, 0.0])
            hp = [bases[kind][0] + off[0], bases[kind][1] + bob + off[1],
                  bases[kind][2] + off[2]]
            t_look = max(0.0, t - 3.0 * duration / float(n))
            tgt = look_fn(t_look)
            d = [tgt[i] - hp[i] for i in range(3)]
            horiz = math.hypot(d[0], d[2]) or 1e-6
            yaw = math.atan2(d[0], d[2])
            rel = (yaw - math.radians(yaws[kind]) + math.pi) % (2 * math.pi) - math.pi
            rel = max(-0.85, min(0.85, rel))
            yaw = math.radians(yaws[kind]) + rel
            p_ang = max(-0.65, min(0.65, -math.atan2(d[1], horiz)))
            rows.append((t, hp, yaw, p_ang))
        # The two angles follow the target through the accel-limited follower,
        # so a target that jumps is a turn that starts slowly and settles, not
        # a trapezoid with a corner at each end.
        yaw_s = follow_rate(unwrap_series([r[2] for r in rows]),
                            HEAD_VMAX_YAW, HEAD_AMAX_YAW, HEAD_FOLLOW_K)
        pit_s = follow_rate([r[3] for r in rows],
                            HEAD_VMAX_PITCH, HEAD_AMAX_PITCH, HEAD_FOLLOW_K)
        prev_e = None
        for (t, hp, _yaw, _p), yaw_f, pit_f in zip(rows, yaw_s, pit_s):
            mp, my, mr = mime(kind, t)
            _e = [pit_f + mp, yaw_f + my, mr]
            # LINEAR between keys, so the three euler numbers have to be
            # continuous: unwrap each against the previous frame.
            if prev_e is not None:
                _e = [_e[k] + 2.0 * math.pi * round((prev_e[k] - _e[k])
                                                    / (2.0 * math.pi))
                      for k in range(3)]
            prev_e = _e
            kr.append([round(t, 4), {"euler": [round(c, 5) for c in _e]}])
            kt.append([round(t, 4), [round(c, 5) for c in hp]])
        anim.append({"tracks": [{"path": ["nodes", f"head_{kind}", "rotation"],
                                 "keys": kr, "interpolation": "LINEAR"}]})
        anim.append({"tracks": [{"path": ["nodes", f"head_{kind}", "translation"],
                                 "keys": kt, "interpolation": "LINEAR"}]})
    def WRIST_ACROSS(t):
        """Roll the wrist so the fingers close across the object's thickness."""
        return math.radians(90.0)
    def idle(t, per, ph, amp=1.0):
        """A slow wobble, as a harmonic of the module so the loop is seamless.

        The acting clock wraps at MOD every 8 s of module time. Any term that is
        not periodic in MOD jumps at the wrap, and this one was not: its 11.7 s
        and 5.0 s periods turned into an 11 mm step of the media worker's body
        every time the clock came round - the largest single-frame body step in
        the plate. The period is therefore snapped to a whole number of cycles
        per module; only the phase is free, which is what desynchronises the
        stations anyway.
        """
        k1 = max(1, int(round(MOD / per)))
        k2 = max(2, int(round(k1 / 0.43)))
        return amp * (0.012 * math.sin(2 * math.pi * k1 * t / MOD + ph)
                      + 0.006 * math.sin(2 * math.pi * k2 * t / MOD + 1.7 * ph))
    docs_start = mark()
    def contact_under(parent, name, cx, cz, r):
        for k, (rr, cc) in enumerate(zip((r, r * 0.82, r * 0.64, r * 0.47, r * 0.30),
                                         CONTACT_RAMP)):
            parent["children"].append(disc(f"{name}_{k}", rr, 0.0012,
                                           [cx, 0.0006 + k * 0.0004, cz],
                                           cc, axis="y", segments=40))
    DOCS_X, DOCS_YAW = -1.75, yaws["docs"]
    def docs_world(p):
        r = rot_y(p, DOCS_YAW)
        return [DOCS_X + r[0], BENCH_TOP + r[1], 0.10 + r[2]]
    SHEET_W, SHEET_H = 0.14, 0.185
    # The grip is at the page's top edge, not 40 mm above it: the fingers hang
    # from the wrist, so a grip in the air leaves the paper unheld. It is also
    # 18 mm lower, which keeps the corner inside the arms' reach when the page
    # is presented high in round 3.
    G_R = [0.058, 0.012, -0.108]
    G_L = [-0.058, 0.012, -0.108]
    C_RACK = [0.100, 0.145, 0.250]
    C_HI = [0.100, 0.382, 0.270]
    C_DISP = [0.090, 0.375, 0.295]
    docs = {"type": "node", "name": "docsProp",
            "translation": [DOCS_X, BENCH_TOP, 0.10],
            "rotation": {"euler": [0.0, round(math.radians(DOCS_YAW), 5), 0.0]},
            "children": []}
    docs["children"].append(rbox("tray", [0.21, 0.016, 0.19], [0.100, 0.030, 0.255],
                                 TRAY, radius=0.006, segments=3))
    docs["children"].append(rbox("trayBack", [0.21, 0.050, 0.014],
                                 [0.100, 0.058, 0.168], TRAY, radius=0.005,
                                 segments=3))
    for sd in (-1, 1):
        docs["children"].append(rbox(f"trayRail{sd}", [0.012, 0.028, 0.19],
                                     [0.100 + 0.105 * sd, 0.048, 0.255], TRAY,
                                     radius=0.005, segments=2))
    for k in range(1, 9):
        docs["children"].append(sheet(
            f"sheetStack{k}", [SHEET_W, SHEET_H],
            [0.100, 0.150 - 0.008 * k, 0.250 - 0.0137 * k],
            [60.0 * math.pi / 180.0, math.radians(DOCS_YAW), 0.0], title=False))
    PILE_X, PILE_Z = 0.345, 0.240
    PILE_N = 12
    PILE_STEP = 0.0062
    docs["children"].append(rbox("pileTray", [0.185, 0.014, 0.235],
                                 [PILE_X, 0.030, PILE_Z], TRAY, radius=0.005,
                                 segments=3))
    PILE_TOP_X, PILE_TOP_Y, PILE_TOP_Z = PILE_X, 0.0, PILE_Z
    PILE_TOP_YAW = 0.0
    PILE_LINE_OFF = [-0.014, 0.0, 0.0]
    for k in range(PILE_N):
        jitter = 0.006 * math.sin(k * 2.4)
        _py = 0.040 + k * PILE_STEP
        _pyaw = 0.055 * math.sin(k * 1.7)
        if k == PILE_N - 1:
            # the top page is the one round 2 works on; it is animated, so its
            # rest pose is remembered here rather than written twice
            PILE_TOP_X, PILE_TOP_Y, PILE_TOP_Z = PILE_X + jitter, _py, PILE_Z + jitter * 0.6
            PILE_TOP_YAW = _pyaw
            PILE_LINE_OFF = [-0.014, 0.0022, 0.0]
        docs["children"].append(rbox(
            f"pileSheet{k}", [0.165, 0.004, 0.205],
            [PILE_X + jitter, _py, PILE_Z + jitter * 0.6],
            SHEET, radius=0.0016, segments=2,
            rotation=[0.0, _pyaw, 0.0]))
        docs["children"].append(rbox(
            f"pileLine{k}", [0.105, 0.0032, 0.010],
            [PILE_X + jitter - 0.014, 0.0422 + k * PILE_STEP, PILE_Z + jitter * 0.6],
            TEXT, radius=0.0012, segments=2,
            rotation=[0.0, _pyaw, 0.0]))
    PILE_TOP = 0.040 + PILE_N * PILE_STEP
    contact_under(docs, "contactTray", 0.100, 0.255, 0.135)
    contact_under(docs, "contactPile", PILE_X, PILE_Z, 0.125)
    nodes.append(docs)
    held = sheet("sheetA", [SHEET_W, SHEET_H], docs_world(C_RACK),
                 [60.0 * math.pi / 180.0, math.radians(DOCS_YAW), 0.0])
    nodes.append(held)
    # ---- THE FOUR ROUNDS OF THE DOCUMENTS STATION --------------------------
    # The module used to be the same eight seconds four times over: the same
    # page, the same three targets, the same rhythm, a seam, and round again.
    # It is now four rounds of four different jobs in the same props:
    #   0  check the page    the rack page is lifted, turned and tapped twice
    #   1  read the sheet    the loose sheet is taken out of the rack, read, and
    #                        set back crooked - and it stays crooked
    #   2  clear the pile    the pile's top page is carried off and laid flat on
    #                        the bench - the pile is one page short from then on
    #   3  present the page  both hands hold the rack page up, turned and high
    # The page being worked, the target, the order and the rhythm all differ
    # round to round, and rounds 1 and 2 leave the props somewhere else, so the
    # station reads as a sequence of jobs and not as a loop.
    C_HI3 = [0.090, 0.382, 0.278]
    PAPER_LAG = 0.075
    # THE PAGE IS IN THE AIR ONLY WHILE A HAND IS ON IT. The rack page used to
    # follow round 0's path in every round, so in the three rounds that work on
    # other props it rose 0.25 m out of the tray on its own and stood there
    # unheld - 157 mm from the nearest finger at 24.2-25.1 s, which is 55 px at
    # 1080p and the plainest wrong thing in the row. Each round now authors the
    # page it actually works, and the rounds that work on the loose sheet and on
    # the pile leave it in the tray, where a hand rests on its corner.
    #   hold: "L" the left hand carries it, "LR" both hands, "" nobody.
    DOCS_ROUNDS = [
        {"ctr": [(0.00, C_RACK), (0.55, C_RACK), (1.35, C_HI), (2.55, C_HI),
                 (3.60, C_DISP), (6.10, C_DISP), (6.95, C_RACK), (8.00, C_RACK)],
         "tilt": [(0.00, 60.0), (0.55, 60.0), (1.35, 74.0), (2.55, 74.0),
                  (3.60, 88.0), (6.10, 88.0), (6.95, 60.0), (8.00, 60.0)],
         "turn": (1.35, 2.35, 5.60, 6.50, -31.0), "job": "tap", "hold": "L"},
        {"ctr": [(0.00, C_RACK), (8.00, C_RACK)],
         "tilt": [(0.00, 60.0), (8.00, 60.0)],
         "turn": (0.00, 0.00, 0.00, 0.00, 0.0), "job": "read", "hold": ""},
        {"ctr": [(0.00, C_RACK), (8.00, C_RACK)],
         "tilt": [(0.00, 60.0), (8.00, 60.0)],
         "turn": (0.00, 0.00, 0.00, 0.00, 0.0), "job": "pile", "hold": ""},
        {"ctr": [(0.00, C_RACK), (0.55, C_RACK), (1.50, C_HI3), (6.20, C_HI3),
                 (7.05, C_RACK), (8.00, C_RACK)],
         "tilt": [(0.00, 60.0), (0.55, 60.0), (1.50, 86.0), (6.20, 86.0),
                  (7.05, 60.0), (8.00, 60.0)],
         "turn": (1.50, 2.50, 5.60, 6.60, -26.0), "job": "hold", "hold": "LR"},
    ]
    def docs_pose(t, r=0):
        """World centre and euler of the handled page at module time t, round r.

        The sheet's angle trails its own travel by 75 ms: a held sheet turns
        after the hand does, not with it. The hand is solved against this same
        pose, so the grip stays exactly on the sheet's corner - the lag is in
        the paper, not in the contact.
        """
        R = DOCS_ROUNDS[r % len(DOCS_ROUNDS)]
        tl = t - PAPER_LAG
        if tl < 0.0:
            tl += MOD
        t0, t1, t2, t3, amt = R["turn"]
        yaw = math.radians(DOCS_YAW) + math.radians(amt) * (
            smoothstep(t0, t1, tl) - smoothstep(t2, t3, tl))
        return docs_world(kf_c1(t, R["ctr"], duration=MOD)), [
            math.radians(kf_c1(tl, R["tilt"], duration=MOD)), yaw, 0.0]
    def sheet_point(t, g, r=0):
        c, e = docs_pose(t, r)
        off = euler_rot(e, g)
        return [c[i] + off[i] for i in range(3)]
    TAP = [0.030, 0.004, 0.045]
    REST_R = docs_world([PILE_X, PILE_TOP + 0.042, PILE_Z])
    def tap_point(t, r=0):
        c, e = docs_pose(t, r)
        off = euler_rot(e, TAP)
        return [c[i] + off[i] for i in range(3)]
    IN_EUL = [math.radians(75.0), math.radians(DOCS_YAW), 0.0]
    IN_H = 0.20
    IN_NEAR_Z, IN_NEAR_Y = 0.350, 0.048
    IN_C = [0.100,
            IN_NEAR_Y + 0.5 * IN_H * math.sin(IN_EUL[0])
            + 0.0055 * math.cos(IN_EUL[0]),
            IN_NEAR_Z - 0.5 * IN_H * math.cos(IN_EUL[0])
            + 0.0055 * math.sin(IN_EUL[0])]
    IN_POS = docs_world(IN_C)
    IN_READ = docs_world([0.200, 0.370, 0.320])
    IN_READ_EUL = [math.radians(86.0), math.radians(DOCS_YAW) - 0.22, 0.0]
    # The grip is ON the paper, not above it. It used to sit 42 mm above the
    # sheet's top edge and 22 mm in front of its face, so the hand carried the
    # loose sheet with a 27-44 mm gap between the paper and the nearest finger -
    # 9-15 px at 1080p, a hand holding nothing. The fingers hang from the wrist
    # along the world's vertical, so the grip is placed at the top edge with the
    # fingers falling down the face.
    G_IN = [0.060, 0.012, -0.112]
    # Where the loose sheet is left after round 1 has handled it: a hand's width
    # out of square in the rack, and it is still there for the rest of the plate.
    IN_ASKEW_C = [IN_C[0] + 0.018, IN_C[1], IN_C[2] - 0.012]
    IN_EUL_ASKEW = [IN_EUL[0] + math.radians(3.5),
                    IN_EUL[1] + math.radians(11.0), 0.0]
    IN_ASKEW = docs_world(IN_ASKEW_C)
    IN_CARRY = (2.70, 3.55, 5.35, 6.45)
    def in_pose(t, r=0):
        """The loose sheet: in the rack, or in a hand that is carrying it.

        It used to rise 0.20 m out of the tray on its own at the start of every
        module, four times, while both hands were elsewhere - a sheet that lifts
        itself is the plainest wrong thing in the row. It now moves only inside
        round 1, and only between the frames where the right hand closes on its
        corner and where it lets go.
        """
        # NOT a modulo. The plate runs one pass further than the film needs
        # (round 4 starts at 39.03 s), and wrapping the index put the loose
        # sheet back in the rack in a single frame - 21.6 mm of teleport with no
        # hand near it, the one thing this station is supposed to have none of.
        # A round may reuse the last variant; it may not undo what it did.
        r = min(r, len(DOCS_ROUNDS) - 1)
        if r == 0:
            return IN_POS, IN_EUL
        if r != 1:
            return IN_ASKEW, IN_EUL_ASKEW
        a, b, c_, d = IN_CARRY
        c = kf_c1(t, [(0.00, IN_POS), (a, IN_POS), (b, IN_READ),
                      (c_, IN_READ), (d, IN_ASKEW), (8.00, IN_ASKEW)],
                  duration=MOD)
        e = kf_c1(t, [(0.00, IN_EUL), (a, IN_EUL), (b, IN_READ_EUL),
                      (c_, IN_READ_EUL), (d, IN_EUL_ASKEW),
                      (8.00, IN_EUL_ASKEW)], duration=MOD)
        return c, e
    def in_corner(t, r=0, g=None):
        c, e = in_pose(t, r)
        off = euler_rot(e, g or G_IN)
        return [c[i] + off[i] for i in range(3)]
    nodes.append(sheet("sheetIn", [0.15, IN_H], IN_POS, IN_EUL))
    def in_pos_fn(f, t):
        # t is the plate's time: the round index must be read from the plate's
        # clock, not from the module's, or every round looks like round zero and
        # the loose sheet never leaves the rack.
        return in_pose(CLK["docs"](t), ROUND["docs"](t))[0]
    def in_rot_fn(f, t):
        return {"euler": [round(v, 5) for v in
                          in_pose(CLK["docs"](t), ROUND["docs"](t))[1]]}
    anim.append(track("sheetIn", "translation", in_pos_fn, duration,
                      steps=STEPS, interp="LINEAR"))
    anim.append(track("sheetIn", "rotation", in_rot_fn, duration,
                      steps=STEPS, interp="LINEAR"))
    # The pile's top page is the page round 2 works on. It is a real page of the
    # pile from the first frame, it is carried off inside round 2 and it lies on
    # the bench from then on - the pile never gets it back.
    FILE_FROM = [PILE_TOP_X, PILE_TOP_Y, PILE_TOP_Z]
    FILE_TO = [0.212, 0.0068, 0.238]
    FILE_AIR = [0.258, 0.152, 0.236]
    FILE_TO_YAW = math.radians(7.0)
    G_FILE = [0.070, 0.0, 0.088]
    def file_pose(t, r=0):
        """The pile's top page, in the documents prop's own frame.

        Local, because the page is a child of the prop: its translation and
        rotation are relative to the prop, exactly like the pages it lies with.
        The round index is NOT folded here: once the page has been filed onto
        the bench it stays there for the rest of the plate, so the fifth pass
        through the module may not put it back on the pile (it teleported 172 mm
        in one frame at 39.03 s when it did).
        """
        if r < 2:
            return FILE_FROM, 0.0, PILE_TOP_YAW
        if r > 2:
            return FILE_TO, 0.0, FILE_TO_YAW
        c = kf_c1(t, [(0.00, FILE_FROM), (2.85, FILE_FROM), (3.65, FILE_AIR),
                      (4.75, FILE_AIR), (5.60, FILE_TO), (8.00, FILE_TO)],
                  duration=MOD)
        tilt = kf_c1(t, [(0.00, 0.0), (2.85, 0.0), (3.65, 64.0), (4.75, 64.0),
                         (5.60, 0.0), (8.00, 0.0)], duration=MOD)
        yaw = kf_c1(t, [(0.00, 0.0), (2.85, 0.0), (3.65, -16.0), (4.75, -16.0),
                        (5.60, 7.0), (8.00, 7.0)], duration=MOD)
        return c, math.radians(tilt), math.radians(yaw)
    def file_corner(t, r=0):
        """The corner of that page, in world space, for the hand to hold."""
        c, tilt, yaw = file_pose(t, r)
        off = euler_rot([tilt, math.radians(DOCS_YAW) + yaw, 0.0], G_FILE)
        return docs_world([c[i] + off[i] for i in range(3)])
    def pile_page_fn(field):
        def fn(f, t):
            tm, r = CLK["docs"](t), ROUND["docs"](t)
            c, tilt, yaw = file_pose(tm, r)
            if field == "t":
                return c
            return {"euler": [round(tilt, 5), round(yaw, 5), 0.0]}
        return fn
    anim.append(track("pileSheet11", "translation", pile_page_fn("t"), duration,
                      steps=STEPS, interp="LINEAR"))
    anim.append(track("pileSheet11", "rotation", pile_page_fn("r"), duration,
                      steps=STEPS, interp="LINEAR"))
    def pile_line_fn(f, t):
        tm, r = CLK["docs"](t), ROUND["docs"](t)
        c, tilt, yaw = file_pose(tm, r)
        off = euler_rot([tilt, yaw, 0.0], PILE_LINE_OFF)
        return [c[i] + off[i] for i in range(3)]
    anim.append(track("pileLine11", "translation", pile_line_fn, duration,
                      steps=STEPS, interp="LINEAR"))
    anim.append(track("pileLine11", "rotation", pile_page_fn("r"), duration,
                      steps=STEPS, interp="LINEAR"))
    def blend3(a, b, u):
        u = max(0.0, min(1.0, u))
        u = u * u * (3.0 - 2.0 * u)
        return [a[i] + (b[i] - a[i]) * u for i in range(3)]
    def docs_tap(t, r=0):
        tap = tap_point(t, r)
        hover = [tap[0], tap[1] + 0.030, tap[2] - 0.010]
        press = [tap[0], tap[1] + 0.001, tap[2] - 0.002]
        return kf_c1(t, [
            (2.10, sheet_point(2.10, G_R, r)),
            (2.55, REST_R),
            (2.72, [REST_R[0], REST_R[1] + 0.014, REST_R[2] - 0.012]),
            (3.35, hover),
            (3.55, press),
            (3.63, press),
            (3.77, hover),
            (3.97, press),
            (4.05, press),
            (4.19, hover),
            (4.70, REST_R),
        ], duration=MOD)
    def docs_right(t, r=0):
        """The right hand's round: a different job, a different rhythm."""
        if t >= 7.55:
            # Hand over to the next round: back to the held page's corner while
            # the page is still going into the rack, so the module wraps without
            # a seam. It was a 0.15 s blend - 11 cm in four frames - and it is
            # the last snap the row had.
            return blend3(_right_body(7.55, r), sheet_point(7.98, G_R, r),
                          (t - 7.55) / 0.43)
        return _right_body(t, r)
    def _right_body(t, r=0):
        job = DOCS_ROUNDS[r % len(DOCS_ROUNDS)]["job"]
        if t <= 2.10:
            return sheet_point(t, G_R, r)
        if job == "tap":
            if t <= 4.70:
                return docs_tap(t, r)
            return kf_c1(t, [(4.70, REST_R),
                             (5.55, [REST_R[0] - 0.010, REST_R[1] + 0.018,
                                     REST_R[2] - 0.004]),
                             (6.40, REST_R),
                             (7.00, [REST_R[0] + 0.007, REST_R[1] + 0.011,
                                     REST_R[2]]),
                             (7.55, REST_R)], duration=MOD)
        if job == "read":
            if t <= 2.62:
                return blend3(sheet_point(2.10, G_R, r), in_corner(2.62, r),
                              (t - 2.10) / 0.52)
            if t <= 6.45:
                return in_corner(t, r)
            if t <= 7.20:
                return blend3(in_corner(6.45, r), REST_R, (t - 6.45) / 0.75)
            return REST_R
        if job == "pile":
            if t <= 2.90:
                return blend3(sheet_point(2.10, G_R, r), file_corner(2.90, r),
                              (t - 2.10) / 0.80)
            if t <= 5.60:
                return file_corner(t, r)
            if t <= 6.35:
                return blend3(file_corner(5.60, r), REST_R, (t - 5.60) / 0.75)
            return kf_c1(t, [(6.35, REST_R),
                             (7.05, [REST_R[0], REST_R[1] + 0.012, REST_R[2]]),
                             (7.55, REST_R)], duration=MOD)
        return sheet_point(t, G_R, r)   # "hold": the page stays in both hands
    REST_L = docs_world([-0.005, 0.079, 0.290])
    def docs_left(t, r=0):
        """The left hand: it carries the page, or it rests on the rack's rail.

        It is on the page's corner in exactly the rounds that lift the page and
        on the rail in the rounds that work the loose sheet and the pile, so no
        frame of the plate has a page in the air without a hand on it. The rest
        is not a statue either: round 1 drums two taps on the rail and round 2
        slides along it, so the two waiting rounds are not the same waiting.
        """
        r = r % len(DOCS_ROUNDS)
        page = sheet_point(t, G_L, r)
        d = 0.004 * math.sin(2 * math.pi * 1.0 * t / MOD + 0.6)
        rest = [REST_L[0] + d, REST_L[1], REST_L[2]]
        if r == 0:
            # carries the page until it is back in the tray, then lets go
            return blend3(page, rest, smoothstep(6.80, 7.80, t))
        if r == 1:
            # two small taps on the rail while the right hand reads
            tap = (smoothstep(3.10, 3.22, t) * (1.0 - smoothstep(3.30, 3.44, t))
                   + smoothstep(3.80, 3.92, t) * (1.0 - smoothstep(4.00, 4.14, t)))
            return [rest[0], rest[1] + 0.011 * tap, rest[2]]
        if r == 2:
            # drifts along the rail, then takes the page's corner for round 3,
            # which lifts it - so the wrap has no seam
            drift = 0.030 * smoothstep(2.20, 5.60, t)
            return blend3([rest[0] + drift, rest[1], rest[2]], page,
                          smoothstep(6.60, 7.75, t))
        return page      # round 3: both hands carry the page
    def docs_grip_l(t, r=0):
        r = r % len(DOCS_ROUNDS)
        if r == 0:
            return 1.0 - smoothstep(6.80, 7.20, t)
        if r == 1:
            return 0.0
        if r == 2:
            return smoothstep(6.60, 7.05, t)
        return 1.0
    def docs_grip_r(t, r=0):
        job = DOCS_ROUNDS[r % len(DOCS_ROUNDS)]["job"]
        if job == "hold":
            return kf_c1(t, [(0.00, 0.0), (0.30, 1.0), (7.35, 1.0),
                             (7.62, 0.0), (8.00, 0.0)], duration=MOD)
        if job == "tap":
            return kf_c1(t, [(0.00, 0.0), (0.30, 1.0), (2.10, 1.0), (2.34, 0.0),
                             (7.72, 0.0), (7.94, 0.0), (8.00, 0.0)], duration=MOD)
        if job == "read":
            return kf_c1(t, [(0.00, 0.0), (0.30, 1.0), (2.10, 1.0), (2.36, 0.0),
                             (2.56, 0.0), (2.72, 1.0), (6.30, 1.0), (6.55, 0.0),
                             (8.00, 0.0)], duration=MOD)
        return kf_c1(t, [(0.00, 0.0), (0.30, 1.0), (2.10, 1.0), (2.36, 0.0),
                         (2.78, 0.0), (2.96, 1.0), (5.45, 1.0), (5.66, 0.0),
                         (8.00, 0.0)], duration=MOD)
    def docs_load(t, r=0):
        """0..1: how much the arms are carrying, for the trunk to sag under.

        Only the rounds that lift the page load the trunk; the rounds that work
        the loose sheet and the pile leave it in the tray and the bot stays
        upright over its work.
        """
        R = DOCS_ROUNDS[r % len(DOCS_ROUNDS)]
        if len(R["ctr"]) < 4:
            return 0.0
        up = smoothstep(R["ctr"][2][0] - 0.10, R["ctr"][2][0] + 0.50, t)
        down = smoothstep(R["ctr"][-2][0] - 0.40, R["ctr"][-2][0] + 0.30, t)
        return up * (1.0 - down)
    def docs_body(t, r=0):
        R = DOCS_ROUNDS[r % len(DOCS_ROUNDS)]
        load = docs_load(t, r)
        lift_t = R["ctr"][2][0] if len(R["ctr"]) > 2 else -1.0
        bob = (0.010 * math.sin(2 * math.pi * t / MOD + 1.1)
               - 0.026 * load + idle(t, 9.1, 0.0, 1.15))
        # a deeper look down at the rack at the start of the round: the bot is
        # reaching for a page that is below its chin
        pitch = (-0.155 * smoothstep(lift_t - 0.55, lift_t + 0.20, t)
                 * (1.0 - smoothstep(lift_t + 0.55, lift_t + 1.15, t)))
        pitch += 0.05 * load
        turn = R["turn"]
        yaw = (math.radians(-4.0 + 1.6 * (r % 4))
               * smoothstep(turn[0], turn[1], t)
               * (1.0 - smoothstep(turn[2], turn[3], t)))
        roll = (0.012 * math.sin(2 * math.pi * t / MOD + 2.2)
                + 0.6 * idle(t, 9.1, 0.0, 1.15) + 0.020 * load)
        return bob, pitch, yaw, roll
    def docs_look(t, r=0):
        """The head watches the hand that is working, not a fixed point."""
        return docs_right(t, r)
    BODY["docs"], LOOK["docs"] = wtr("docs", docs_body), wtr("docs", docs_look)
    LOOK["docs"] = with_glance("docs", LOOK["docs"])
    BODY["docs"] = head_follow("docs", BODY["docs"], LOOK["docs"])
    # THE HAND-OVER IS GONE WITH THE SHEET. This station used to reach across
    # to the hero's palm at 26.7 s, take the top sheet off the pile and lift it
    # to him; the hero now points at the address and the sheet never leaves the
    # pile, so the reach has nothing to carry and the hand stays on its own
    # work. The station's clock anchor (PHASE_AT) still pins the module phase at
    # 26.20 s, so nothing before 26.02 s moves: only the reach itself goes.
    rig_docs_r = ArmRig("docs", bases["docs"], yaws["docs"], 1, duration, steps=STEPS)
    rig_docs_l = ArmRig("docs", bases["docs"], yaws["docs"], -1, duration, steps=STEPS)
    # THE WRIST TURNS WITH THE SHEET. A constant roll carried every sheet like a
    # tray: the sheet turned -31 deg to be read and the hand holding its corner
    # did not. The palm now follows the sheet it holds, so the grip stays put
    # relative to the paper and the hand reads as holding it, not balancing it.
    def docs_wrist(t, r=0):
        c, e = docs_pose(t, r)
        return math.radians(90.0) + 0.92 * (e[1] - math.radians(DOCS_YAW))
    # The arms are solved against the FOLLOWED body, not the authored one: the
    # trunk turns under the head, so the shoulder socket turns with it, and an
    # arm solved against the unturned trunk hangs off its own shoulder by up to
    # 0.175 m x sin(turn) - 55 mm at the documents station's glance.
    rig_docs_r.run(wtr("docs", docs_right), BODY["docs"],
                   wtr("docs", docs_grip_r), docs_wrist)
    rig_docs_l.run(wtr("docs", docs_left), BODY["docs"],
                   wtr("docs", docs_grip_l), docs_wrist)
    if os.environ.get("DOCSDEBUG"):
        _pile = [PLACED["docs"][i] + rot_y([PILE_X, PILE_TOP + 0.009, PILE_Z],
                                           yaws["docs"])[i] for i in range(3)]
        _pp = project_px(_pile, cam_at(26.6), CAM["target"], CAM["lens"],
                         res[0], res[1])
        print("PILE world=%s screen=(%.0f,%.0f) d=%.2f clip=%.3f reach=%.3f"
              % ([round(c, 3) for c in _pile], _pp[0], _pp[1], _pp[2],
                 rig_docs_r.clip, LEN_UPPER + LEN_FORE), file=sys.stderr)
        print("REST_R world=%s screen=(%.0f,%.0f)"
              % ([round(c, 3) for c in REST_R],
                 project_px(REST_R, cam_at(20.48), CAM["target"], CAM["lens"],
                            res[0], res[1])[0],
                 project_px(REST_R, cam_at(20.48), CAM["target"], CAM["lens"],
                            res[0], res[1])[1]), file=sys.stderr)
        for (_t, _h, _q, _sh) in rig_docs_r.samples:
            if _t in (20.40, 20.48, 20.55, 26.20, 26.60):
                print("sh t=%.2f shoulder=%s d2REST=%.3f d2pile=%.3f"
                      % (_t, [round(c, 3) for c in _sh],
                         math.dist(_sh, REST_R), math.dist(_sh, _pile)),
                      file=sys.stderr)
        for (_t, _h, _q, _sh) in rig_docs_r.samples:
            if 25.90 <= _t <= 27.80 and abs(_t * 30.0 - round(_t * 30.0)) < 0.01:
                _v = project_px(_h, cam_at(_t), CAM["target"], CAM["lens"],
                                res[0], res[1])
                print("docsR t=%.2f hand=%s screen=(%.0f,%.0f) d=%.2f "
                      "dist2pile=%.3f"
                      % (_t, [round(c, 3) for c in _h], _v[0], _v[1], _v[2],
                         math.dist(_h, _pile)), file=sys.stderr)
    nodes.append(rig_docs_r.node)
    nodes.append(rig_docs_l.node)
    anim.extend(rig_docs_r.tracks)
    anim.extend(rig_docs_l.tracks)
    def sheet_pos_fn(f, t):
        # the round index must come from the plate's clock: the page's path is
        # a function of which round the station is on, not of module time alone
        return docs_pose(CLK["docs"](t), ROUND["docs"](t))[0]
    def sheet_rot_fn(f, t):
        return {"euler": [round(v, 5) for v in
                          docs_pose(CLK["docs"](t), ROUND["docs"](t))[1]]}
    anim.append(track("sheetA", "translation", sheet_pos_fn, duration,
                      steps=STEPS, interp="LINEAR"))
    anim.append(track("sheetA", "rotation", sheet_rot_fn, duration,
                      steps=STEPS, interp="LINEAR"))
    place("docs", docs_start)
    code_start = mark()
    CODE_YAW = yaws["code"]
    code = {"type": "node", "name": "codeProp",
            "translation": [-0.80, BENCH_TOP, 0.10],
            "rotation": {"euler": [0.0, round(math.radians(CODE_YAW), 5), 0.0]},
            "children": []}
    CODE_YAW = yaws["code"]
    code = {"type": "node", "name": "codeProp",
            "translation": [-0.585, BENCH_TOP, 0.10],
            "rotation": {"euler": [0.0, round(math.radians(CODE_YAW), 5), 0.0]},
            "children": []}
    PX, PY, PZ = 0.02, 0.262, 0.262
    SCR_W, SCR_H = 0.42, 0.30
    code["children"].append(rbox("screen", [SCR_W, SCR_H, 0.016], [PX, PY, PZ],
                                 SCREEN, radius=0.008, segments=4))
    code["children"].append(rbox("screenBezel", [SCR_W + 0.022, SCR_H + 0.022, 0.010],
                                 [PX, PY, PZ - 0.007], TRIM, radius=0.008,
                                 segments=4))
    code["children"].append(rbox("screenFoot", [0.16, 0.020, 0.050],
                                 [PX, 0.030, PZ - 0.010], TRIM, radius=0.006,
                                 segments=3))
    def cell_bar(name, pos, width, height, material, thick=0.005):
        g = {"type": "node", "name": name,
             "translation": [round(c, 5) for c in pos], "children": []}
        g["children"].append(rbox(f"{name}Bar", [width, height, thick],
                                  [0.0, 0.0, 0.0], material,
                                  radius=0.0016, segments=2))
        return g
    RULE_T = 0.0022
    # THE RULED LINES SIT INSIDE THE SCREEN, NOT ON IT. They used to be centred
    # at PZ + 0.010 with a 4 mm thickness, which put their BACK faces exactly on
    # the screen's front face (PZ + 0.008): two coplanar surfaces, a ray landing
    # on their shared plane, and a shading point with no well-defined surface.
    # The proof is a still, not a re-roll: frames 683 (638,945) and 954 (729,920)
    # reproduced exactly at 12 samples, seed 4, and both came back clean at the
    # same settings once the lines were embedded 1.5 mm into the screen, which is
    # 0.4 px at the station's size: the lines do not move on screen, and no rule
    # shares a plane with the screen any more. That is the pair this fix settles
    # - a rule against the screen. What a rule does against another rule is the
    # lead below, and the marks that remain in the delivered plates are elsewhere
    # and are described in the header, "THE NON-FINITE SAMPLE".
    # UNVERIFIED LEAD: the vertical and the horizontal rules below are all
    # centred on the same z with the same 4 mm depth, so at every crossing their
    # FRONT faces are exactly coplanar over a 2.2 x 2.2 mm square - the same
    # class of condition as the bug above. The one mark the delivered set still
    # carries on this station (landscape frame 362, (704,904)) sits at such a
    # crossing. That is a correlation, not a cause: it was not tested, and it was
    # not changed, because the delivered plates were rendered from this geometry
    # and a change here needs its own render to stay honest. If a mark on the
    # table ever becomes a blocker, give the H rules a 0.2 mm z offset first.
    GRID_Z = 0.0085
    grid_x0, grid_x1 = -0.152, 0.192
    grid_y0, grid_y1 = 0.169, 0.391
    for k, gx in enumerate((grid_x0, -0.066, 0.020, 0.106, grid_x1)):
        code["children"].append(rbox(
            f"gridV{k}", [RULE_T, grid_y1 - grid_y0, 0.004],
            [gx, 0.5 * (grid_y0 + grid_y1), PZ + GRID_Z], RULE,
            radius=0.0008, segments=2))
    for k, gy in enumerate((grid_y0, 0.243, 0.317, grid_y1)):
        code["children"].append(rbox(
            f"gridH{k}", [grid_x1 - grid_x0, RULE_T, 0.004],
            [0.5 * (grid_x0 + grid_x1), gy, PZ + GRID_Z], RULE,
            radius=0.0008, segments=2))
    BIT_COLS, BIT_ROWS = 4, 3
    BIT_PITCH_X, BIT_PITCH_Y = 0.086, 0.074
    bit_x0 = PX - 0.5 * (BIT_COLS - 1) * BIT_PITCH_X
    bit_y0 = 0.354
    # THE TABLE FILLS UP. Every line the coder commits lights one cell of the
    # ruled table, in order, for good: twelve cells, three lines a round, so by
    # the end of the plate the whole table is lit and the station's work has a
    # visible result that is different at every point in the film. Before this
    # the table was a static picture of a table and never changed.
    BIT_CELL_MATS = []
    CODE_CELL_MAT = {}
    for i in range(BIT_ROWS):
        for j in range(BIT_COLS):
            w = 0.052 if i == 0 else 0.030 + 0.004 * ((i * 7 + j * 5) % 5)
            _nm = f"BITCELL{i}_{j}"
            BIT_CELL_MATS.append((_nm, i * BIT_COLS + j))
            CODE_CELL_MAT[_nm] = emissive(TEAL, 0.75, base=[0.010, 0.036, 0.033],
                                          roughness=0.30)
            code["children"].append(cell_bar(
                f"bit{i}_{j}",
                [bit_x0 + j * BIT_PITCH_X, bit_y0 - i * BIT_PITCH_Y, PZ + 0.011],
                w, 0.011 if i == 0 else 0.010, _nm))
    N_CELLS = 4
    CELL_PITCH = 0.076
    CELL_X0 = -0.010
    IN_Y = PY - 0.118
    code["children"].append(rbox("promptMark", [0.024, 0.024, 0.005],
                                 [CELL_X0 - 0.040, IN_Y, PZ + 0.011], PROMPT,
                                 radius=0.004, segments=3))
    for k in range(N_CELLS):
        code["children"].append(cell_bar(
            f"typed{k}", [CELL_X0 + k * CELL_PITCH, IN_Y, PZ + 0.011],
            0.040, 0.009, TYPED))
    contact_under(code, "contactPanel", PX, PZ - 0.010, 0.090)
    KEY_X0 = CELL_X0
    DECK_C = [KEY_X0 + 1.5 * CELL_PITCH, 0.036, 0.190]
    DECK_TILT = math.radians(28.0)
    deck = {"type": "node", "name": "keyDeck",
            "translation": [round(c, 5) for c in DECK_C],
            "rotation": {"euler": [round(DECK_TILT, 5), 0.0, 0.0]},
            "children": []}
    deck["children"].append(rbox("keyPlate", [0.360, 0.026, 0.078],
                                 [0.0, 0.0, 0.0], KEYS,
                                 radius=0.008, segments=4))
    for k in range(N_CELLS):
        kx = KEY_X0 + k * CELL_PITCH - DECK_C[0]
        deck["children"].append(rbox(f"key{k}", [0.056, 0.018, 0.046],
                                     [round(kx, 5), 0.022, 0.004], KEYS,
                                     radius=0.005, segments=3))
        lit = rbox(f"keyLit{k}", [0.036, 0.009, 0.004],
                   [round(kx, 5), 0.024, 0.028], TYPED, radius=0.0016,
                   segments=2)
        lit["scale"] = [0.06, 0.06, 0.06]
        deck["children"].append(lit)
    SEND_X = -0.152
    deck["children"].append(rbox("keySend", [0.050, 0.018, 0.046],
                                 [SEND_X, 0.022, 0.004], KEYS, radius=0.005,
                                 segments=3))
    _sl = rbox("keySendLit", [0.030, 0.009, 0.004], [SEND_X, 0.024, 0.028],
               TYPED, radius=0.0016, segments=2)
    _sl["scale"] = [0.06, 0.06, 0.06]
    deck["children"].append(_sl)
    code["children"].append(deck)
    nodes.append(code)
    def send_pt():
        """The top face of the send key, in the code prop's own frame."""
        off = rx(DECK_TILT, [SEND_X, 0.032, 0.004])
        return [DECK_C[i] + off[i] for i in range(3)]
    def key_pt(k):
        """The top face of key k, in the code prop's own frame."""
        off = rx(DECK_TILT, [KEY_X0 + k * CELL_PITCH - DECK_C[0], 0.032, 0.0])
        return [DECK_C[i] + off[i] for i in range(3)]
    def cell_world(k):
        """World point the fingertip must reach to press key k."""
        return code_world(key_pt(k))
    # THE CODER'S FOUR ROUNDS. Three lines a round, but a different number of
    # characters per line, a different width for each character, a different
    # rhythm and a different start - so the row the bot leaves on the glass is
    # never the same shape twice, and the left hand commits each line on the
    # send key at the deck's left end instead of resting for seven seconds.
    CODE_ROUNDS = [
        {"w": [0.040, 0.040, 0.040, 0.040], "gaps": [0.48, 0.44, 0.52, 0.42],
         "pause": 0.22, "t0": 0.90},
        {"w": [0.032, 0.052, 0.038], "gaps": [0.56, 0.50, 0.62],
         "pause": 0.40, "t0": 1.15},
        {"w": [0.052, 0.034, 0.044, 0.028], "gaps": [0.44, 0.58, 0.42, 0.54],
         "pause": 0.26, "t0": 0.80},
        {"w": [0.058, 0.040], "gaps": [0.74, 0.62], "pause": 0.55, "t0": 1.45},
    ]
    LINES_PER_ROUND = 3
    for _R in CODE_ROUNDS:
        assert len(_R["w"]) == len(_R["gaps"])
        _span = _R["t0"] + LINES_PER_ROUND * (sum(_R["gaps"]) + _R["pause"])
        assert _span < 7.6, _span
    def code_plan(r):
        """(presses, sends) for round variant r, in module seconds.

        presses: (time, cell, width) for the right hand on the key deck.
        sends:   the time the left hand presses the send key at the deck's end,
                 which is also the frame the line clears off the glass.
        """
        P = CODE_ROUNDS[r % len(CODE_ROUNDS)]
        presses, sends = [], []
        t = P["t0"]
        for _ln in range(LINES_PER_ROUND):
            for i, w in enumerate(P["w"]):
                presses.append((round(t, 4), i, w))
                t += P["gaps"][i]
            sends.append(round(t + 0.08, 4))
            t += P["pause"]
        return presses, sends
    def cursor_keys_for(r):
        P = CODE_ROUNDS[r % len(CODE_ROUNDS)]
        pr, _sn = code_plan(r)
        keys = [(0.00, 0.0), (P["t0"], 0.0)]
        n = len(P["w"])
        for i, (tt, c, _w) in enumerate(pr):
            nxt = float(c + 1) if c < n - 1 else 0.0
            gap = P["gaps"][c] + (P["pause"] if c == n - 1 else 0.0)
            keys.append((tt, float(c)))
            keys.append((tt + max(0.12, gap - 0.06), nxt))
        return keys
    def cursor_x(t, r=0):
        return kf(t, cursor_keys_for(r))
    def press(t, r=0):
        v = 0.0
        pr, _sn = code_plan(r)
        for tt, _c, _w in pr:
            a = smoothstep(tt - 0.24, tt - 0.02, t)
            b = 1.0 - smoothstep(tt + 0.02, tt + 0.26, t)
            v = max(v, a * b)
        return v
    def send(t, r=0):
        """0..1: how far into a press of the send key the left hand is."""
        v = 0.0
        _pr, sn = code_plan(r)
        for tt in sn:
            a = smoothstep(tt - 0.22, tt - 0.02, t)
            b = 1.0 - smoothstep(tt + 0.02, tt + 0.30, t)
            v = max(v, a * b)
        return v
    def cell_on(k, t, r):
        """0..1: is character k of the line on the glass at module time t."""
        P = CODE_ROUNDS[r % len(CODE_ROUNDS)]
        pr, sn = code_plan(r)
        n = len(P["w"])
        v = 0.0
        for i, (tt, c, _w) in enumerate(pr):
            if c != k:
                continue
            ln = i // n
            on = smoothstep(tt, tt + 0.06, t)
            on *= 1.0 - smoothstep(sn[ln] - 0.04, sn[ln] + 0.14, t)
            v = max(v, on)
        return max(0.06, v)
    for k in range(N_CELLS):
        def _typed_scale(f, t, k=k):
            tm, r = CLK["code"](t), ROUND["code"](t)
            P = CODE_ROUNDS[r % len(CODE_ROUNDS)]
            s = cell_on(k, tm, r)
            w = P["w"][k] / 0.040 if k < len(P["w"]) else 0.0
            return [max(0.06, s * max(0.35, w)), s, s]
        anim.append(track(f"typed{k}", "scale", _typed_scale, duration,
                          steps=STEPS, interp="LINEAR"))
        def _lit_scale(f, t, k=k):
            tm, r = CLK["code"](t), ROUND["code"](t)
            P = CODE_ROUNDS[r % len(CODE_ROUNDS)]
            n = len(P["w"])
            if k >= n:
                return [0.06, 0.06, 0.06]
            pr, sn = code_plan(r)
            v = 0.06
            for i, (tt, c, _w) in enumerate(pr):
                if c != k:
                    continue
                ln = i // n
                on = smoothstep(tt - 0.02, tt + 0.10, tm)
                on *= 1.0 - smoothstep(sn[ln] - 0.04, sn[ln] + 0.14, tm)
                v = max(v, on)
            return [v, v, v]
        anim.append(track(f"keyLit{k}", "scale", _lit_scale, duration,
                          steps=STEPS, interp="LINEAR"))
    def cell_lum(ci):
        """One cell of the table: dark until its line is committed, then lit."""
        def fn(f, t):
            tm, r = CLK["code"](t), ROUND["code"](t)
            _pr, sn = code_plan(r)
            k = r * LINES_PER_ROUND
            v = 1.0 if ci < k else 0.0
            ln = ci - k
            if 0 <= ln < len(sn):
                v = max(v, smoothstep(sn[ln] - 0.02, sn[ln] + 0.20, tm))
            return 0.75 + 1.15 * v
        return fn
    for _nm, _ci in BIT_CELL_MATS:
        anim.append(track_mat(_nm, cell_lum(_ci), duration, steps=STEPS,
                              interp="LINEAR"))
    code["children"].append(rbox("cursor", [0.044, 0.044, 0.006],
                                 [CELL_X0, IN_Y, PZ + 0.012], BIT_HOT,
                                 radius=0.005, segments=3))
    def cursor_pos(f, t):
        tm, r = CLK["code"](t), ROUND["code"](t)
        return [CELL_X0 + cursor_x(tm, r) * CELL_PITCH, IN_Y, PZ + 0.012]
    anim.append(track("cursor", "translation", cursor_pos, duration, steps=STEPS,
                      interp="LINEAR"))
    def cursor_pop(f, t):
        tm, r = CLK["code"](t), ROUND["code"](t)
        s = 1.0 + 0.22 * press(tm, r)
        return [s, s, s]
    anim.append(track("cursor", "scale", cursor_pop, duration, steps=STEPS,
                      interp="LINEAR"))
    def code_world(p):
        r = rot_y(p, CODE_YAW)
        return [-0.585 + r[0], BENCH_TOP + r[1], 0.10 + r[2]]
    def code_right(t, r=0):
        cx = cursor_x(t, r)
        i0 = int(math.floor(cx))
        k0 = key_pt(max(0, min(N_CELLS - 1, i0)))
        k1 = key_pt(max(0, min(N_CELLS - 1, i0 + 1)))
        u = cx - i0
        u = u * u * (3.0 - 2.0 * u)   # dwell on the key, quick step to the next
        return code_world([k0[0] + (k1[0] - k0[0]) * u,
                           k0[1] + (k1[1] - k0[1]) * u
                           + 0.042 + 0.030 * (1.0 - press(t, r)),
                           k0[2] + (k1[2] - k0[2]) * u + 0.004])
    def code_left(t, r=0):
        """The left hand commits each line on the send key at the deck's end.

        It used to rest on one point for the whole plate - 177 px of travel
        over forty seconds and a 7.7 s standstill inside the film - which is a
        statue with a hand on it. It now works the send key once per line, so
        it has as many moves as the typing does, and the line leaves the glass
        on a real press.
        """
        rest = code_world([SEND_X - 0.048, 0.052, 0.198])
        key = code_world(send_pt())
        hit = [key[0], key[1] + 0.003, key[2]]
        _pr, sn = code_plan(r)
        mid_in = [hit[0] + (rest[0] - hit[0]) * 0.45, hit[1] + 0.014,
                  hit[2] + (rest[2] - hit[2]) * 0.45]
        mid_out = [hit[0] + (rest[0] - hit[0]) * 0.55, hit[1] + 0.012,
                   hit[2] + (rest[2] - hit[2]) * 0.55]
        keys = [(0.00, rest)]
        for tt in sn:
            keys += [(tt - 0.54, rest),
                     (tt - 0.36, mid_in),
                     (tt - 0.06, hit), (tt + 0.10, hit),
                     (tt + 0.32, mid_out),
                     (tt + 0.58, [rest[0], rest[1] + 0.010, rest[2]]),
                     (tt + 0.74, rest)]
        keys = [k for k in keys if k[0] < MOD - 0.05]
        keys.append((MOD, rest))
        keys.sort(key=lambda k: k[0])
        return kf_c1(t, keys, duration=MOD)
    def code_grip_r(t, r=0):
        return 0.25 + 0.60 * press(t, r)
    def code_grip_l(t, r=0):
        return 0.30 + 0.62 * send(t, r)
    def code_body(t, r=0):
        p_ = press(t, r)
        s_ = send(t, r)
        bob = (0.009 * math.sin(2 * math.pi * t / MOD + 0.4)
               - 0.007 * p_ - 0.004 * s_ + idle(t, 7.3, 1.3))
        pitch = 0.03 + 0.04 * p_ + 0.02 * s_
        yaw = (math.radians(2.0) * math.sin(2 * math.pi * t / MOD)
               - math.radians(2.6) * s_)
        roll = 0.010 * math.sin(2 * math.pi * t / MOD + 1.7) + 0.6 * idle(t, 7.3, 1.3)
        return bob, pitch, yaw, roll
    def code_look(t, r=0):
        p = code_world([CELL_X0 + cursor_x(t, r) * CELL_PITCH, IN_Y, PZ + 0.02])
        if send(t, r) > 0.02:
            p = blend_dir(p, code_world(send_pt()), 0.55 * send(t, r),
                          [bases["code"][0], bases["code"][1] + HEAD_Y,
                           bases["code"][2]])
        return p
    BODY["code"], LOOK["code"] = wtr("code", code_body), wtr("code", code_look)
    LOOK["code"] = with_glance("code", LOOK["code"])
    BODY["code"] = head_follow("code", BODY["code"], LOOK["code"])
    rig_code_r = ArmRig("code", bases["code"], CODE_YAW, 1, duration, steps=STEPS)
    rig_code_l = ArmRig("code", bases["code"], CODE_YAW, -1, duration, steps=STEPS)
    def sendlit(f, t):
        tm, r = CLK["code"](t), ROUND["code"](t)
        v = max(0.06, send(tm, r))
        return [v, v, v]
    anim.append(track("keySendLit", "scale", sendlit, duration, steps=STEPS,
                      interp="LINEAR"))
    def code_wrist(t, r=0):
        # the palm rolls a few degrees into each key press and out of it
        return math.radians(90.0) + 0.16 * press(t, r) - 0.05
    rig_code_r.run(wtr("code", code_right), BODY["code"],
                   wtr("code", code_grip_r), code_wrist)
    rig_code_l.run(wtr("code", code_left), BODY["code"],
                   wtr("code", code_grip_l))
    nodes.append(rig_code_r.node)
    nodes.append(rig_code_l.node)
    anim.extend(rig_code_r.tracks)
    anim.extend(rig_code_l.tracks)
    place("code", code_start)
    media_start = mark()
    MEDIA_YAW = yaws["media"]
    media = {"type": "node", "name": "mediaProp",
             "translation": [0.585, BENCH_TOP, 0.10],
             "rotation": {"euler": [0.0, round(math.radians(MEDIA_YAW), 5), 0.0]},
             "children": []}
    def media_world(p):
        r = rot_y(p, MEDIA_YAW)
        return [0.585 + r[0], BENCH_TOP + r[1], 0.10 + r[2]]
    CANV_X, CANV_Y, CANV_Z = -0.325, 0.315, 0.200
    CANV_W, CANV_H = 0.290, 0.240
    # IN THE VERTICAL CUT THE CANVAS SITS LOWER. The two stations are on the
    # same bench and the portrait frame is narrow, so the media worker's canvas
    # stood in front of the coder's terminal and hid the entry row - the whole
    # visible result of the typing. The canvas is a tablet on a low stand here
    # instead of a board on a tall one, so its top edge passes under the
    # terminal's bottom edge. Nothing else about the station moves.
    CANV_DY = LAY.get("canvas_dy", 0.0)
    CANV_H = LAY.get("canvas_h", 0.240)
    CANV_Y = CANV_Y + CANV_DY
    media["children"].append(rbox("canvas", [CANV_W, CANV_H, 0.014],
                                  [CANV_X, CANV_Y, CANV_Z], CANVAS,
                                  radius=0.008, segments=4))
    media["children"].append(rbox("canvasEdge", [CANV_W + 0.014, CANV_H + 0.014, 0.008],
                                  [CANV_X, CANV_Y, CANV_Z - 0.006], CANVAS_EDGE,
                                  radius=0.007, segments=4))
    media["children"].append(rbox("canvasConsole", [0.320, 0.200 + CANV_DY, 0.170],
                                  [CANV_X, 0.100 + 0.5 * CANV_DY, CANV_Z - 0.030],
                                  SHELL_DARK, radius=0.014, segments=4))
    media["children"].append(rbox("canvasLedge", [0.320, 0.016, 0.060],
                                  [CANV_X, 0.205 + CANV_DY, CANV_Z + 0.010],
                                  CANVAS_EDGE, radius=0.005, segments=3))
    GATE_X, STRIP_Y, STRIP_Z = 0.315, 0.150, 0.235
    STRIP_HALF = 0.150
    STRIP_H = 0.058
    for sd in (-1, 1):
        media["children"].append(rbox(
            f"stripPiece{sd}", [STRIP_HALF, STRIP_H, 0.012],
            [GATE_X + 0.5 * STRIP_HALF * sd, STRIP_Y, STRIP_Z], STRIP,
            radius=0.004, segments=3))
        for k in range(3):
            media["children"].append(rbox(
                f"stripMark{sd}_{k}", [0.042, STRIP_H * 0.74, 0.005],
                [GATE_X + 0.5 * STRIP_HALF * sd + (k - 1) * 0.047, STRIP_Y,
                 STRIP_Z + 0.008],
                STRIP_EDGE, radius=0.004, segments=2))
    media["children"].append(rbox("gateAnvil", [0.088, 0.032, 0.044],
                                  [GATE_X, STRIP_Y - 0.042, STRIP_Z], TRIM,
                                  radius=0.008, segments=3))
    media["children"].append(rbox("gateConsole", [0.360, 0.100, 0.150],
                                  [GATE_X, 0.050, STRIP_Z - 0.020], SHELL_DARK,
                                  radius=0.012, segments=4))
    media["children"].append(rbox("cutFlash", [0.018, STRIP_H + 0.028, 0.018],
                                  [GATE_X, STRIP_Y, STRIP_Z + 0.004], CUTFLASH,
                                  radius=0.006, segments=3))
    media["children"].append(rbox("cutBar", [0.058, 0.086, 0.026],
                                  [GATE_X, 0.252, STRIP_Z], CUTBAR,
                                  radius=0.009, segments=3))
    media["children"].append(rbox("cutBlade", [0.080, 0.012, 0.030],
                                  [GATE_X, 0.212, STRIP_Z], TRIM,
                                  radius=0.004, segments=3))
    media["children"].append(sphere("cutHandle", 0.022, [GATE_X, 0.299, STRIP_Z],
                                    TRIM, segments=14, rings=10))
    contact_under(media, "contactCanvas", CANV_X, CANV_Z - 0.030, 0.185)
    contact_under(media, "contactGate", GATE_X, STRIP_Z - 0.020, 0.215)
    nodes.append(media)
    # THE CANVAS IS REDRAWN DIFFERENTLY EVERY ROUND, and the wipe is a contact.
    # The module used to lay out the same slide three times and then clear it
    # with a single horizontal sweep at y=-0.020, so the title 100 mm above the
    # hand's line vanished while the hand was a hand's width away from it. The
    # wipe is now four passes over the canvas and a stroke goes when the hand is
    # over it, not when a clock says so.
    STROKE_GEOM = {
        "title": [(-0.020, 0.078), (-0.120, 0.078)],
        "copy1": [(-0.040, 0.040), (-0.120, 0.040)],
        "copy2": [(-0.062, 0.004), (-0.120, 0.004)],
        "copy3": [(-0.048, -0.032), (-0.120, -0.032)],
        "copy4": [(-0.070, -0.068), (-0.120, -0.068)],
        "axis": [(0.108, -0.074), (-0.010, -0.074)],
        "bar4": [(0.100, -0.074), (0.100, -0.020)],
        "bar3": [(0.070, -0.074), (0.070, -0.046)],
        "bar2": [(0.040, -0.074), (0.040, 0.004)],
        "bar1": [(0.010, -0.074), (0.010, -0.038)],
    }
    MEDIA_ROUNDS = [
        # 0  a slide: title, four lines, then the chart, left to right
        [("title", 1.00, 1.26), ("copy1", 1.46, 1.66), ("copy2", 1.84, 2.02),
         ("copy3", 2.20, 2.38), ("copy4", 2.56, 2.70), ("axis", 3.10, 3.40),
         ("bar4", 3.58, 3.72), ("bar3", 3.90, 4.02), ("bar2", 4.20, 4.38),
         ("bar1", 4.56, 4.70)],
        # 1  a page of copy: no title, no chart, a slower hand
        [("copy1", 1.30, 1.62), ("copy2", 1.86, 2.12), ("copy3", 2.36, 2.58),
         ("copy4", 2.86, 3.06)],
        # 2  a chart: the chart first, then two lines of copy
        [("title", 0.95, 1.18), ("axis", 1.66, 1.94), ("bar1", 2.16, 2.30),
         ("bar2", 2.52, 2.68), ("bar3", 2.88, 3.00), ("bar4", 3.18, 3.34),
         ("copy1", 3.64, 3.84), ("copy2", 4.04, 4.20)],
        # 3  three lines and one long bar
        [("copy1", 1.60, 1.90), ("copy2", 2.16, 2.40), ("copy3", 2.70, 2.92),
         ("axis", 3.30, 3.56), ("bar2", 3.80, 3.98)],
    ]
    # THE WIPE IS A CONTACT, NOT A PROXIMITY. A stroke went when the hand came
    # within 46 mm of the segment's midpoint, so a stroke vanished with the pen
    # up to 43 mm away - 14 px at 1080p, a canvas erasing itself. The radius is
    # now 25 mm, measured from the palm's SURFACE (its own 62 x 34 x 24 mm box,
    # turned with the wrist) to the piece that goes, and the hand sweeps five
    # passes 40 mm apart, so 25 mm of surface gap means the hand is over the
    # piece - a couple of pixels at 1080p, where the hand is twenty-odd pixels
    # wide. The pieces are 20 mm long, so the vanish travels along the stroke
    # with the hand.
    WIPE_START, WIPE_END = 5.10, 7.75
    WIPE_R = 0.025
    WIPE_PATH = [(-0.132, 0.086), (0.132, 0.086), (0.132, 0.045),
                 (-0.132, 0.045), (-0.132, 0.004), (0.132, 0.004),
                 (0.132, -0.038), (-0.132, -0.038), (-0.132, -0.079),
                 (0.132, -0.079)]
    _WLEN = [math.dist(WIPE_PATH[i], WIPE_PATH[i + 1])
             for i in range(len(WIPE_PATH) - 1)]
    _WTOT = sum(_WLEN) or 1e-9
    def wipe_path(t):
        if t <= WIPE_START:
            return list(WIPE_PATH[0])
        if t >= WIPE_END:
            return list(WIPE_PATH[-1])
        want = (t - WIPE_START) / (WIPE_END - WIPE_START) * _WTOT
        for i, ln in enumerate(_WLEN):
            if want <= ln:
                u = want / ln
                u = u - math.sin(2.0 * math.pi * u) / (2.0 * math.pi)
                a, b = WIPE_PATH[i], WIPE_PATH[i + 1]
                return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]
            want -= ln
        return list(WIPE_PATH[-1])
    HOLD_END = 4.85      # must stay below WIPE_START: a zero-length ramp is a jump
    REST_C = (-0.120, -0.100)
    def densify(points, max_len=0.020):
        out = []
        for a, b in zip(points, points[1:]):
            n = max(1, int(math.ceil(math.dist(a, b) / max_len)))
            for k in range(n):
                u0, u1 = k / n, (k + 1) / n
                out.append(([a[0] + (b[0] - a[0]) * u0, a[1] + (b[1] - a[1]) * u0],
                            [a[0] + (b[0] - a[0]) * u1, a[1] + (b[1] - a[1]) * u1]))
        return out
    STROKE_R = 0.010
    SEGMENTS = []
    for _nm, _pts in STROKE_GEOM.items():
        _segs = densify(_pts)
        _n = len(_segs)
        for k, (a, b) in enumerate(_segs):
            _nm2 = f"stk_{_nm}_{k}"
            seg = rod(_nm2,
                      [CANV_X + a[0], CANV_Y + a[1], CANV_Z + 0.020],
                      [CANV_X + b[0], CANV_Y + b[1], CANV_Z + 0.020],
                      STROKE_R, STROKE, 8)
            seg["scale"] = [1.0, 1.0, 1.0]
            media["children"].append(seg)
            _mid = ((a[0] + b[0]) * 0.5, (a[1] + b[1]) * 0.5)
            SEGMENTS.append({"name": _nm2, "mid": _mid, "stroke": _nm, "k": k,
                             "n": _n})
    # WHEN A PIECE GOES IS DECIDED BY THE HAND OF THAT ROUND, NOT BY THE CLOCK.
    # The authored path says where the hand should be; the arm that actually
    # plays it is eased, and on a sweep it lags the path by up to 200 mm. A
    # single table of erase times read off one round's solved hand was wrong in
    # every other round: the rounds draw different things, so the hand arrives
    # at the canvas from a different place and the whole sweep sits somewhere
    # else. In the third round - the night window of the film - strokes went
    # with the palm up to 154 mm away, which is the "work with no contact" this
    # station is supposed to have none of. The erase moment is now read off the
    # solved arm PER ROUND, below, after the arm runs.
    WIPE_T = {}
    WIPE_MISS = []
    def seg_scale(t, r):
        R = {nm: (a, b) for (nm, a, b) in MEDIA_ROUNDS[r % len(MEDIA_ROUNDS)]}
        erase = WIPE_T.get(r, {})
        out = []
        for k, s in enumerate(SEGMENTS):
            tm = R.get(s["stroke"])
            if tm is None:
                out.append(0.05)
                continue
            on = tm[0] + (tm[1] - tm[0]) * (s["k"] / max(1, s["n"] - 1))
            up = smoothstep(on - 0.02, on + 0.05, t)
            wt = erase.get(k)
            # The fade is centred on the contact, not started by it: a stroke
            # that begins to go when the palm is over it and is gone 40 ms later
            # (1.2 frames) is a vanish under the hand. A fade that *starts* at
            # the contact frame is still half visible two frames on, when the
            # hand has swept 20-40 mm past it - which is how a contact reads as
            # a proximity again.
            off = smoothstep(wt - 0.02, wt + 0.02, t) if wt is not None else 0.0
            out.append(max(0.05, up * (1.0 - off)))
        return out
    def tip_point(points, p):
        """Point at fraction p of a polyline's length."""
        segs = list(zip(points, points[1:]))
        lens = [math.dist(a, b) for a, b in segs]
        total = sum(lens) or 1e-9
        want = p * total
        for (a, b), ln in zip(segs, lens):
            if want <= ln or ln == lens[-1]:
                u = 0.0 if ln == 0 else max(0.0, min(1.0, want / ln))
                return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]
            want -= ln
        return list(points[-1])
    def draw_p(t, t0, t1):
        if t <= t0:
            return 0.0
        if t >= t1:
            return 1.0
        u = (t - t0) / (t1 - t0)
        return u - math.sin(2.0 * math.pi * u) / (2.0 * math.pi)
    def tip_at(t, r=0):
        """The hand's point on the canvas: drawing, waiting, or wiping."""
        ST = MEDIA_ROUNDS[r % len(MEDIA_ROUNDS)]
        first = STROKE_GEOM[ST[0][0]][0]
        if t <= 0.0:
            return list(REST_C)
        if t < ST[0][1]:
            # The hand waits at its rest point between rounds, so the module
            # wraps with the hand where it started, and comes to the canvas
            # instead of appearing on it.
            u = smoothstep(0.0, ST[0][1], t)
            return [REST_C[0] + (first[0] - REST_C[0]) * u,
                    REST_C[1] + (first[1] - REST_C[1]) * u]
        for si, (nm, t0, t1) in enumerate(ST):
            pts = STROKE_GEOM[nm]
            if t0 <= t <= t1:
                return tip_point(pts, draw_p(t, t0, t1))
            nxt = ST[si + 1] if si + 1 < len(ST) else None
            if nxt is not None and t1 < t < nxt[1]:
                u = smoothstep(t1, nxt[1], t)
                a, b = pts[-1], STROKE_GEOM[nxt[0]][0]
                return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]
        last = STROKE_GEOM[ST[-1][0]][-1]
        if t < HOLD_END:
            u = smoothstep(ST[-1][2], min(HOLD_END, ST[-1][2] + 0.50), t)
            return [last[0] + (REST_C[0] - last[0]) * u,
                    last[1] + (REST_C[1] - last[1]) * u]
        if t < WIPE_START:
            u = smoothstep(HOLD_END, WIPE_START, t)
            return [REST_C[0] + (WIPE_PATH[0][0] - REST_C[0]) * u,
                    REST_C[1] + (WIPE_PATH[0][1] - REST_C[1]) * u]
        if t <= WIPE_END:
            return wipe_path(t)
        p_end = wipe_path(WIPE_END)
        u = smoothstep(WIPE_END, 7.96, t)
        return [p_end[0] + (REST_C[0] - p_end[0]) * u,
                p_end[1] + (REST_C[1] - p_end[1]) * u]
    media["children"].append(sphere("penTip", 0.010, [CANV_X, CANV_Y, CANV_Z + 0.022],
                                    STROKE_TIP, segments=10, rings=7))
    # The cut moves round to round too: same blade, a different moment in the
    # round and a different number of test presses before it.
    CUT_AT = [5.05, 3.35, 5.60, 4.30]
    TEST_AT = [[1.70, 3.50], [2.60], [1.90, 3.20], [2.40, 3.60]]
    def bar_down(t, r=0):
        # The cut is a firm press, not a flick: at 0.16 s the handle covered its
        # 85 mm in five frames and the hand peaked at 0.93 m/s against a
        # neighbourhood of 0.12 - the loudest single-frame hand speed left in
        # the plate, and the one the probe kept reporting. Spread over 0.48 s
        # the blade still comes down decisively and the hand no longer spikes.
        c = CUT_AT[r % len(CUT_AT)]
        return kf(t, [(0.00, 0.0), (c - 0.07, 0.0), (c + 0.09, 0.55, "in"),
                      (c + 0.41, 1.04, "out3"), (c + 0.53, 0.99),
                      (c + 0.77, 1.00), (c + 1.05, 0.0, "out"), (8.00, 0.0)])
    def bar_test(t, r=0):
        """0..1: the shallow presses before the cut.

        A raised cosine, not a parabola: a parabola that is cut off at its
        window ends at zero with a non-zero slope, so the blade started and
        stopped inside a single frame - the hand jumped from 0.003 m/s to
        0.56 m/s between two frames. A cosine arrives and leaves at rest.
        """
        v = 0.0
        for tc in TEST_AT[r % len(TEST_AT)]:
            d = abs(t - tc)
            if d < 0.34:
                v = max(v, 0.11 * (1.0 + math.cos(math.pi * d / 0.34)))
        return v
    def bar_total(t, r=0):
        # NOT CLIPPED AT 1.0. The handle's press overshoots to 1.04 and settles
        # back - that overshoot is the follow-through - and clamping it cut the
        # move off at the top, so the hand arrived and stopped dead inside a
        # frame. The clamp only guards against the two gestures summing.
        return min(1.12, bar_down(t, r) + bar_test(t, r))
    BAR_TOP, BAR_THROW = 0.252, 0.082
    def bar_pos(f, t):
        d = bar_total(CLK["media"](t), ROUND["media"](t))
        return [GATE_X, BAR_TOP - BAR_THROW * d, STRIP_Z]
    anim.append(track("cutBar", "translation", bar_pos, duration,
                      steps=STEPS, interp="LINEAR"))
    def blade_pos(f, t):
        d = bar_total(CLK["media"](t), ROUND["media"](t))
        return [GATE_X, 0.212 - BAR_THROW * d, STRIP_Z]
    anim.append(track("cutBlade", "translation", blade_pos, duration,
                      steps=STEPS, interp="LINEAR"))
    def handle_pos(f, t):
        d = bar_total(CLK["media"](t), ROUND["media"](t))
        return [GATE_X, 0.299 - BAR_THROW * d, STRIP_Z]
    anim.append(track("cutHandle", "translation", handle_pos, duration,
                      steps=STEPS, interp="LINEAR"))
    def strip_gap(t, r=0):
        c = CUT_AT[r % len(CUT_AT)]
        return kf(t, [(0.00, 0.0), (c + 0.27, 0.0), (c + 0.67, 0.115, "out"),
                      (c + 1.55, 0.115), (c + 2.00, 0.0, "settle2"),
                      (8.00, 0.0)])
    def piece_pos(sd):
        def fn(f, t):
            return [GATE_X + 0.5 * STRIP_HALF * sd
                    + sd * strip_gap(CLK["media"](t), ROUND["media"](t)),
                    STRIP_Y, STRIP_Z]
        return fn
    for sd in (-1, 1):
        anim.append(track(f"stripPiece{sd}", "translation",
                          piece_pos(sd), duration, steps=STEPS, interp="LINEAR"))
        for k in range(3):
            def mark_fn(f, t, sd=sd, k=k):
                return [GATE_X + 0.5 * STRIP_HALF * sd + (k - 1) * 0.047
                        + sd * strip_gap(CLK["media"](t), ROUND["media"](t)),
                        STRIP_Y, STRIP_Z + 0.008]
            anim.append(track(f"stripMark{sd}_{k}", "translation",
                              mark_fn, duration, steps=STEPS, interp="LINEAR"))
    def flash_lum(f, t):
        d = bar_down(CLK["media"](t), ROUND["media"](t))
        v = 6.5 * smoothstep(0.45, 0.90, d) * (1.0 - smoothstep(0.96, 1.0, d))
        return v * (0.12 if state == "night" else 1.0)
    anim.append(track_mat("CUTFLASH", flash_lum, duration,
                          steps=STEPS, interp="LINEAR"))
    def media_left(t, r=0):
        p = tip_at(t, r)
        return media_world([CANV_X + p[0], CANV_Y + p[1], CANV_Z + 0.040])
    def media_right(t, r=0):
        d = bar_total(t, r)
        return media_world([GATE_X, 0.299 - BAR_THROW * d + 0.011,
                            STRIP_Z + 0.014])
    def media_grip_l(t, r=0):
        return 0.90
    def media_grip_r(t, r=0):
        return 0.92
    def media_body(t, r=0):
        draw = smoothstep(1.00, 1.40, t) * (1.0 - smoothstep(4.40, 4.90, t))
        sweep = smoothstep(WIPE_START - 0.06, WIPE_START + 0.22, t) \
            * (1.0 - smoothstep(WIPE_END - 0.06, WIPE_END + 0.10, t))
        c = CUT_AT[r % len(CUT_AT)]
        cut = smoothstep(c - 0.05, c + 0.20, t) * (1.0 - smoothstep(c + 0.90,
                                                                   c + 1.25, t))
        lean = draw + sweep
        bob = (0.010 * math.sin(2 * math.pi * t / MOD + 2.6)
               - 0.012 * lean - 0.014 * cut + idle(t, 11.7, 2.6))
        pitch = 0.05 * lean + 0.03 * cut
        yaw = (math.radians(-5.0) * lean + math.radians(5.0) * cut)
        roll = 0.012 * math.sin(2 * math.pi * t / MOD + 0.3) + 0.6 * idle(t, 11.7, 2.6)
        return bob, pitch, yaw, roll
    def media_look(t, r=0):
        c = CUT_AT[r % len(CUT_AT)]
        cut = (smoothstep(c - 0.33, c + 0.43, t)
               * (1.0 - smoothstep(c + 0.87, c + 1.53, t)))
        origin = [bases["media"][0], bases["media"][1] + HEAD_Y, bases["media"][2]]
        p = tip_at(t, r)
        a = media_world([CANV_X + p[0], CANV_Y + p[1], CANV_Z + 0.02])
        b = media_world([GATE_X, STRIP_Y, STRIP_Z + 0.02])
        if cut <= 0.0:
            return a
        return blend_dir(a, b, cut, origin)
    BODY["media"], LOOK["media"] = wtr("media", media_body), wtr("media", media_look)
    LOOK["media"] = with_glance("media", LOOK["media"])
    BODY["media"] = head_follow("media", BODY["media"], LOOK["media"])
    rig_media_r = ArmRig("media", bases["media"], MEDIA_YAW, 1, duration, steps=STEPS)
    rig_media_l = ArmRig("media", bases["media"], MEDIA_YAW, -1, duration, steps=STEPS)
    def media_wrist_r(t, r=0):
        return math.radians(90.0) + 0.34 * bar_total(t, r)
    def media_wrist_l(t, r=0):
        p = tip_at(t, r)
        return math.radians(90.0) + 1.1 * (p[0] - p[1])
    rig_media_r.run(wtr("media", media_right), BODY["media"],
                    wtr("media", media_grip_r), media_wrist_r)
    rig_media_l.run(wtr("media", media_left), BODY["media"],
                    wtr("media", media_grip_l), media_wrist_l)
    # THE HAND IS THE PEN AND THE HAND IS THE ERASER. Both are read off the
    # solved arm here, so what the viewer sees and what the canvas does cannot
    # disagree: the marker rides the palm, and a piece of a stroke goes on the
    # first frame THE PALM OF ITS OWN ROUND is over it. The table is per round
    # because the rounds draw different drawings and the hand therefore reaches
    # the canvas on a different path each time; one table for all four rounds
    # put the third round's erasures up to 174 mm away from the palm. These
    # times are module times read off the full-length samples, before any
    # --window shift, so the night clip - a 4.9 s window of this same
    # performance - erases exactly where the day plate does.
    def media_local(p):
        d = [p[0] - 0.585, p[1] - BENCH_TOP, p[2] - 0.10]
        return rot_y(d, -MEDIA_YAW)
    _hand = [media_local(s[1]) for s in rig_media_l.samples]
    _cm = [CLK["media"](s[0]) for s in rig_media_l.samples]
    _cr = [ROUND["media"](s[0]) for s in rig_media_l.samples]
    WIPE_HOLD = WIPE_END + 0.12
    # THE PALM'S SURFACE, NOT ITS CENTRE. The palm is a 62 x 34 mm box, so a
    # stroke 28 mm from its centre is under the hand - and in the vertical cut
    # that is exactly where the bottom-left corner of the canvas sits, 3 mm
    # outside a centre-to-midpoint radius of 25 mm. The contact is measured the
    # way a viewer reads it: the distance from the palm's surface to the piece
    # that goes.
    # The palm's WORLD orientation is a yaw - the rig authors it that way (see
    # the wrist track in ArmRig.run), so the box is axis-aligned apart from
    # that turn and its half-extents are the geometry's.
    PALM_HALF = (0.031, 0.017, 0.012)
    def palm_gap(pw, hp, yaw):
        d = [pw[i] - hp[i] for i in range(3)]
        c, s = math.cos(-yaw), math.sin(-yaw)
        l = [d[0] * c + d[2] * s, d[1], -d[0] * s + d[2] * c]
        out = [max(abs(l[i]) - PALM_HALF[i], 0.0) for i in range(3)]
        return math.sqrt(sum(c * c for c in out))
    _best = {}
    _seen = set()
    for i in range(len(rig_media_l.samples)):
        # the wipe is a window of MODULE time; the samples are the plate's
        if not (WIPE_START - 0.02 <= _cm[i] <= WIPE_END + 0.02):
            continue
        _seen.add(_cr[i])
        have = WIPE_T.setdefault(_cr[i], {})
        if len(have) >= len(SEGMENTS):
            continue
        _t, lp, _lq, _sh = rig_media_l.samples[i]
        _yaw = media_wrist_l(_t, _cr[i])
        for k, s in enumerate(SEGMENTS):
            if k in have:
                continue
            pw = media_world([CANV_X + s["mid"][0], CANV_Y + s["mid"][1],
                              CANV_Z + 0.020])
            d = palm_gap(pw, lp, _yaw)
            if d < _best.get((_cr[i], k), (9e9, 0.0))[0]:
                _best[(_cr[i], k)] = (d, _cm[i])
            if d <= WIPE_R:
                have[k] = _cm[i]
    # A ROUND THAT NEVER PASSES OVER A PIECE DOES NOT ERASE IT. If the hand of a
    # round never comes within reach of some stroke, that stroke stays for the
    # rest of the round and clears with the canvas at the round's end - it is
    # not deleted in front of the viewer while the hand is elsewhere. Measured
    # on the emitted scenes every drawn stroke is reached in every round, so
    # this net does not fire; it exists so that a staging change cannot quietly
    # bring the old defect back.
    for _r in sorted(_seen):
        have = WIPE_T.setdefault(_r, {})
        for k in range(len(SEGMENTS)):
            if k not in have:
                have[k] = WIPE_HOLD
                WIPE_MISS.append((_r, SEGMENTS[k]["name"], _best.get((_r, k), (0, 0))))
    if WIPE_MISS and os.environ.get("MEDIADEBUG"):
        for _r, _nm, _bd in WIPE_MISS:
            print(f"  canvas: round {_r} never reaches {_nm} "
                  f"(closest {_bd[0] * 1000:.0f} mm at clk {_bd[1]:.2f})",
                  file=sys.stderr)
    for k, s in enumerate(SEGMENTS):
        anim.append(track(s["name"], "scale",
                          (lambda f, t, k=k: [seg_scale(CLK["media"](t),
                                                        ROUND["media"](t))[k]] * 3),
                          duration, steps=STEPS, interp="LINEAR"))
    def pen_pos(f, t):
        i = max(0, min(STEPS, int(round(t / duration * STEPS))))
        lp = _hand[i]
        return [lp[0], lp[1], CANV_Z + 0.010]
    anim.append(track("penTip", "translation", pen_pos, duration,
                      steps=STEPS, interp="LINEAR"))
    nodes.append(rig_media_r.node)
    nodes.append(rig_media_l.node)
    anim.extend(rig_media_r.tracks)
    anim.extend(rig_media_l.tracks)
    place("media", media_start)
    net_start = mark()
    NET_X, NET_YAW = 1.75, yaws["net"]
    net = {"type": "node", "name": "netProp",
           "translation": [NET_X, BENCH_TOP, 0.10],
           "rotation": {"euler": [0.0, round(math.radians(NET_YAW), 5), 0.0]},
           "children": []}
    NET_PANEL = [0.0, 0.0425, 0.195]
    NET_PORT_X = (0.100, 0.033, -0.033, -0.100)
    NET_PORT_Z = 0.205
    NET_PORT_TOP = 0.099
    NET_PLUG_Y = 0.115
    NET_PALM_UP = 0.052
    NET_PLUG_S = [0.026, 0.032, 0.030]
    net["children"].append(rbox("netPanel", [0.280, 0.085, 0.100], NET_PANEL,
                                SHELL_DARK, radius=0.010, segments=4))
    net["children"].append(rbox("netSeam", [0.270, 0.005, 0.004],
                                [0.0, 0.058, 0.2435], "NET_SEAM",
                                radius=0.0015, segments=2))
    for _i, _x in enumerate(NET_PORT_X):
        net["children"].append(disc(f"netCollar{_i}", 0.024, 0.014,
                                    [_x, 0.092, NET_PORT_Z], SHELL,
                                    axis="y", segments=18))
        net["children"].append(disc(f"netPort{_i}", 0.026, 0.009,
                                    [_x, 0.097, NET_PORT_Z], f"NET_PORT{_i}",
                                    axis="y", segments=20))
    NET_POST = {}
    for _sd, _nm in ((-1, "L"), (1, "R")):
        NET_POST[_nm] = [0.155 * _sd, 0.060, 0.195]
        net["children"].append(rbox(f"netPost{_nm}", [0.020, 0.120, 0.100],
                                    NET_POST[_nm], SHELL_DARK, radius=0.006,
                                    segments=3))
    NET_CORD_N = 6
    NET_CORD_R = 0.013
    NET_CORDS = [
        (1, [0.155, 0.118, 0.165], [0.185, 0.070, 0.165], 0, 16.55, 17.30),
        (-1, [-0.155, 0.118, 0.165], [-0.185, 0.070, 0.165], 2, 17.85, 18.60),
        (1, [0.155, 0.118, 0.225], [0.185, 0.070, 0.225], 1, 19.15, 19.90),
        (-1, [-0.155, 0.118, 0.225], [-0.185, 0.070, 0.225], 3, 23.45, 24.20),
    ]
    # THE BOARD IS WORKED, NOT WATCHED - AND NOT METRONOMICALLY. The station
    # used to press a socket thirteen times at a fixed 1.8 s interval with the
    # same two presses in the same 1.75 s every time, and it went on pressing
    # sockets that had nothing left to give after the fourth cord was seated at
    # 24.20 s. A round is now one of four gestures - a single press, a double
    # press, a held press, a slide across two sockets - on a socket of its own,
    # at its own interval; and once every cord is home the worker checks the
    # connections it has made and then rests.
    NET_SERVICE = [
        (1, 1, 1.35, "tap"), (-1, 2, 3.05, "double"), (1, 3, 5.25, "hold"),
        (-1, 0, 7.55, "tap"), (1, 0, 9.60, "slide"), (-1, 3, 12.10, "double"),
        (1, 2, 14.35, "hold"),
    ]
    NET_CHECK = [(1, 0, 25.35, "double"), (-1, 3, 27.35, "tap")]
    # Gesture shape: (length, [(time, port offset, what)]). A press is a hand
    # that arrives over the socket, goes down onto it and comes back up.
    NET_GESTURE = {
        "tap": (1.45, [(0.20, 0, "approach"), (0.44, 0, "over"),
                       (0.62, 0, "press"), (0.80, 0, "lift"),
                       (1.08, 0, "back"), (1.45, 0, "rest")]),
        "double": (1.75, [(0.18, 0, "approach"), (0.40, 0, "over"),
                          (0.58, 0, "press"), (0.72, 0, "lift"),
                          (0.80, 0, "over"), (0.96, 0, "press"),
                          (1.10, 0, "over"), (1.30, 0, "back"),
                          (1.62, 0, "rest"), (1.75, 0, "rest")]),
        "hold": (1.95, [(0.20, 0, "approach"), (0.44, 0, "over"),
                        (0.66, 0, "press"), (1.16, 0, "press"),
                        (1.32, 0, "lift"), (1.60, 0, "back"),
                        (1.95, 0, "rest")]),
        "slide": (2.35, [(0.18, 0, "approach"), (0.40, 0, "over"),
                         (0.60, 0, "press"), (0.76, 0, "lift"),
                         (1.02, 1, "over"), (1.24, 1, "press"),
                         (1.40, 1, "lift"), (1.70, 0, "back"),
                         (2.35, 0, "rest")]),
    }
    def net_ports_of(port, kind):
        """The sockets a gesture touches, in order."""
        return [max(0, min(len(NET_PORT_X) - 1, port + off))
                for (_u, off, _w) in NET_GESTURE[kind][1]]
    def net_press_events(gest):
        """(plate time, socket) for every press in a gesture - the sockets'
        lamps and the head's look both read this, so they cannot disagree with
        the hand."""
        _sd, port, t0, kind = gest
        _L, keys = NET_GESTURE[kind]
        out = []
        for (u, off, what) in keys:
            if what == "press":
                out.append((t0 + u, max(0, min(len(NET_PORT_X) - 1, port + off))))
        return out
    def net_service(u, port, side, kind):
        """Local hand point during one service gesture, u in seconds from its start."""
        L, keys = NET_GESTURE[kind]
        rest = REST_NET[side]
        out = []
        for (ut, off, what) in keys:
            pi = max(0, min(len(NET_PORT_X) - 1, port + off))
            px = NET_PORT_X[pi]
            if what == "rest":
                p = rest
            elif what == "approach":
                p = [rest[0] + (px - rest[0]) * 0.12, rest[1] + 0.013,
                     rest[2] + 0.002]
            elif what == "over":
                p = [px, NET_PLUG_Y + NET_PALM_UP + 0.034, NET_PORT_Z]
            elif what == "press":
                p = [px, NET_PLUG_Y + NET_PALM_UP - 0.009, NET_PORT_Z]
            elif what == "lift":
                p = [px, NET_PLUG_Y + NET_PALM_UP + 0.017, NET_PORT_Z]
            else:   # back
                p = [rest[0] + (px - rest[0]) * 0.30, rest[1] + 0.028,
                     rest[2] + 0.003]
            out.append((ut, p))
        return kf_c1(max(0.0, min(L, u)), out, loop=False)
    def net_check(u, ci, side, kind):
        """Local hand point while the worker presses a seated plug home."""
        L, keys = NET_GESTURE[kind]
        _sd, _anch, _park, _pi, _take, seat = NET_CORDS[ci]
        plug = cord_plug(ci, seat)
        rest = REST_NET[side]
        out = []
        for (ut, _off, what) in keys:
            if what == "rest":
                p = rest
            elif what == "approach":
                p = [rest[0] + (plug[0] - rest[0]) * 0.12, rest[1] + 0.014,
                     rest[2] + 0.002]
            elif what == "over":
                p = [plug[0], plug[1] + NET_PALM_UP + 0.040, plug[2]]
            elif what == "press":
                p = [plug[0], plug[1] + NET_PALM_UP + 0.001, plug[2]]
            elif what == "lift":
                p = [plug[0], plug[1] + NET_PALM_UP + 0.022, plug[2]]
            else:
                p = [rest[0] + (plug[0] - rest[0]) * 0.30, rest[1] + 0.026,
                     rest[2] + 0.003]
            out.append((ut, p))
        return kf_c1(max(0.0, min(L, u)), out, loop=False)
    def _srv_env(d, L):
        """0 -> 1 -> 0 across one service gesture, with no corner at either end."""
        if d <= 0.0 or d >= L:
            return 0.0
        return (smoothstep(0.0, 0.32, d)
                * (1.0 - smoothstep(L - 0.32, L, d)))
    def net_service_env(t):
        """How far into a service press the worker is, and which way it leans.

        The lean follows the hand that is working, so it is the *weighted mean*
        of the gestures in flight and not the sign of whichever is largest: an
        argmax flips the sign inside one frame when one gesture hands over to
        the next, which yawed the whole body 4 deg in a frame at 21.8 s and
        moved the head and both shoulders 16 mm.
        """
        w_sum, s_sum = 0.0, 0.0
        for (sd, _port, t0, kind) in NET_SERVICE + NET_CHECK:
            w = _srv_env(t - t0, NET_GESTURE[kind][0])
            if w > 0.0:
                w_sum += w
                s_sum += w * sd
        if w_sum <= 1e-9:
            return 0.0, 0.0
        return min(1.0, w_sum), s_sum / w_sum
    def net_port_pos(i):
        return [NET_PORT_X[i], NET_PLUG_Y, NET_PORT_Z]
    def cord_plug(ci, t):
        _side, _anch, park, pi, take, seat = NET_CORDS[ci]
        port = net_port_pos(pi)
        if t <= take:
            return list(park)
        if t >= seat:
            return list(port)
        lift = [park[0], park[1] + 0.075, park[2]]
        mid = [(park[0] + port[0]) * 0.5, 0.255,
               (park[2] + port[2]) * 0.5]
        over = [port[0], port[1] + 0.030, port[2]]
        return kf_c1(t, [(take, park), (take + 0.20, lift),
                         (take + 0.46, mid), (seat - 0.09, over),
                         (seat, port)], loop=False, duration=duration)
    def cord_pts(ci, t):
        """The cord's polyline: from its anchor on the post to its plug."""
        side, anch, park, pi, take, seat = NET_CORDS[ci]
        P = cord_plug(ci, t)
        end = [P[0] - 0.013 * side, P[1], P[2] - 0.008]
        A = list(anch)
        c1 = [A[0] + (end[0] - A[0]) * 0.30, A[1] - 0.022,
              A[2] + (end[2] - A[2]) * 0.30]
        c2 = [A[0] + (end[0] - A[0]) * 0.72,
              A[1] + (end[1] - A[1]) * 0.55,
              A[2] + (end[2] - A[2]) * 0.72]
        out = []
        for j in range(NET_CORD_N + 1):
            u = j / NET_CORD_N
            w = [(1 - u) ** 3, 3 * (1 - u) ** 2 * u,
                 3 * (1 - u) * u * u, u ** 3]
            out.append([w[0] * A[k] + w[1] * c1[k] + w[2] * c2[k] + w[3] * end[k]
                        for k in range(3)])
        return out
    def net_rod(ci, j, t):
        pts = cord_pts(ci, t)
        a, b = pts[j], pts[j + 1]
        L = math.dist(a, b)
        mid = [(a[k] + b[k]) * 0.5 for k in range(3)]
        return mid, quat_aim_y([b[k] - a[k] for k in range(3)]), max(1e-4, L)
    for _ci in range(len(NET_CORDS)):
        _side, _anch, _park, _pi, _take, _seat = NET_CORDS[_ci]
        _plug = {"type": "node", "name": f"netPlug{_ci}",
                 "translation": [round(c, 5) for c in _park], "children": []}
        _plug["children"].append(rbox(f"netPlug{_ci}Body", NET_PLUG_S,
                                      [0.0, 0.0, 0.0], SHELL,
                                      radius=0.006, segments=3))
        _plug["children"].append(disc(f"netPlug{_ci}Lamp", 0.009, 0.006,
                                      [0.0, 0.017, 0.0], "NET_SEAM",
                                      axis="y", segments=12))
        net["children"].append(_plug)
        anim.append(track(f"netPlug{_ci}", "translation",
                          (lambda f, t, ci=_ci: cord_plug(ci, t)),
                          duration, steps=STEPS, interp="LINEAR"))
        for _j in range(NET_CORD_N):
            _nm = f"netCord{_ci}_{_j}"
            _mid, _q, _L = net_rod(_ci, _j, 0.0)
            net["children"].append({
                "type": "mesh", "name": _nm,
                "translation": [round(c, 5) for c in _mid],
                "rotation": [round(c, 6) for c in _q],
                "geometry": {"std": "cylinder", "radius": NET_CORD_R,
                             "height": 0.033, "segments": 8},
                "materials": ["NET_CABLE"],
                "scale": [1.0, round(_L / 0.033, 4), 1.0]})
            anim.append(track(_nm, "translation",
                              (lambda f, t, ci=_ci, j=_j: net_rod(ci, j, t)[0]),
                              duration, steps=STEPS, interp="LINEAR"))
            anim.append(track(_nm, "rotation",
                              (lambda f, t, ci=_ci, j=_j: net_rod(ci, j, t)[1]),
                              duration, steps=STEPS, interp="LINEAR"))
            anim.append(track(_nm, "scale",
                              (lambda f, t, ci=_ci, j=_j:
                               [1.0, net_rod(ci, j, t)[2] / 0.033, 1.0]),
                              duration, steps=STEPS, interp="LINEAR"))
    contact_under(net, "contactBay", 0.0, 0.195, 0.185)
    nodes.append(net)
    def net_port_lum(i):
        """A socket comes on when its plug is seated, and stays on: the panel
        records what the bot has connected, the way the stars do. A service
        press flashes it, so the gesture has a result on screen.

        The lamp is also the station's readable result in the film: at 1080p the
        panel is about 110 px wide, so a socket is a 20 px disc, and it goes
        from a dark rim to a bright teal lamp and stays lit. That is the trace
        the viewer can actually see, in both cuts and in the night window.
        """
        _t0 = [c[5] for c in NET_CORDS if c[3] == i][0]
        _press = [pt for g in NET_SERVICE + NET_CHECK
                  for pt in net_press_events(g) if pt[1] == i]
        def fn(f, t):
            v = 0.10 + 2.10 * smoothstep(_t0 - 0.04, _t0 + 0.16, t)
            for (tp, _pi) in _press:
                d = t - tp
                if -0.03 < d < 0.55:
                    v += 0.80 * math.exp(-max(0.0, d) / 0.22) * smoothstep(
                        -0.03, 0.03, d)
            return v
        return fn
    NET_SEAT = [c[5] for c in NET_CORDS]
    NET_STAR = (2, 0, 4, 6)
    REST_NET = {1: [0.125, 0.165, 0.195], -1: [-0.125, 0.165, 0.195]}
    def net_world(loc):
        """Station-local point -> world, the same mapping net_world_rest uses."""
        r = rot_y([loc[0], loc[1], loc[2]], NET_YAW)
        return [NET_X + r[0], BENCH_TOP + loc[1], 0.10 + r[2]]
    def net_world_rest(side):
        return [NET_X + rot_y([REST_NET[side][0], REST_NET[side][1],
                               REST_NET[side][2]], NET_YAW)[0],
                BENCH_TOP + REST_NET[side][1],
                0.10 + rot_y([REST_NET[side][0], REST_NET[side][1],
                              REST_NET[side][2]], NET_YAW)[2]]
    def net_shoulder(side, body):
        bob, pitch, yaw_extra, roll = body
        e_body = [pitch, math.radians(NET_YAW) + yaw_extra, roll]
        off = euler_rot(e_body, [SHOULDER[0] * side, SHOULDER[1], SHOULDER[2]])
        return [NET_X + off[0], BENCH_TOP + bob + off[1], 0.10 + off[2]]
    def net_body(t):
        live = 0.0
        for (_side, _anch, _park, _pi, take, seat) in NET_CORDS:
            live = max(live, smoothstep(take - 0.45, take - 0.05, t)
                       * (1.0 - smoothstep(seat + 0.05, seat + 0.55, t)))
        # The body follows the hand that is working: it leans a degree and a
        # half toward the socket being pressed and settles back. Without it the
        # station's only motion between gestures was a 0.4 mm breath, which is
        # a tenth of a pixel - the bot read as a statue with moving arms.
        srv, sgn = net_service_env(t)
        bob = (0.010 * math.sin(2 * math.pi * t / 12.9 + 1.9) - 0.016 * live
               + idle(t, 8.3, 3.9)
               + 0.004 * math.sin(2 * math.pi * t / 3.4 + 0.7) - 0.011 * srv)
        pitch = 0.07 * live + 0.030 * srv
        yaw = math.radians(3.0) * live + math.radians(2.2) * srv * sgn
        roll = (0.012 * math.sin(2 * math.pi * t / 15.1 + 0.9)
                + 0.6 * idle(t, 8.3, 3.9) + 0.020 * srv * sgn)
        return bob, pitch, yaw, roll
    def arc_path(side, p_from, p_to, t_from, t_to, n=4, bulge=0.05):
        sh = net_shoulder(side, net_body(0.5 * (t_from + t_to)))
        v1 = [p_from[k] - sh[k] for k in range(3)]
        v2 = [p_to[k] - sh[k] for k in range(3)]
        r1 = math.sqrt(sum(c * c for c in v1)) or 1e-9
        r2 = math.sqrt(sum(c * c for c in v2)) or 1e-9
        u1 = [c / r1 for c in v1]
        u2 = [c / r2 for c in v2]
        dot = max(-1.0, min(1.0, sum(u1[k] * u2[k] for k in range(3))))
        ang = math.acos(dot)
        if ang < 0.30:
            return []
        out = []
        for k in range(1, n):
            s = k / float(n)
            if ang < 1e-3:
                d = u1
            else:
                sa, sb = math.sin((1.0 - s) * ang), math.sin(s * ang)
                d = [(sa * u1[j] + sb * u2[j]) / math.sin(ang) for j in range(3)]
            dn = math.sqrt(sum(c * c for c in d)) or 1e-9
            d = [c / dn for c in d]
            r = min((r1 + (r2 - r1) * s) + bulge * math.sin(math.pi * s),
                    0.395)
            out.append((t_from + (t_to - t_from) * s,
                        [sh[j] + d[j] * r for j in range(3)]))
        return out
    def net_hand_path(side):
        rest = net_world_rest(side)
        keys = [(0.0, rest)]
        def up(p):
            return [p[0], p[1] + NET_PALM_UP, p[2]]
        for (sd, port, t0, kind) in NET_SERVICE:
            if sd != side:
                continue
            _L, _keys = NET_GESTURE[kind]
            for (u, _off, _what) in _keys:
                keys.append((t0 + u, net_world(net_service(u, port, side, kind))))
        for (sd, ci, t0, kind) in NET_CHECK:
            if sd != side:
                continue
            _L, _keys = NET_GESTURE[kind]
            for (u, _off, _what) in _keys:
                keys.append((t0 + u, net_world(net_check(u, ci, side, kind))))
        for ci, (sd, _anch, _park, _pi, take, seat) in enumerate(NET_CORDS):
            if sd != side:
                continue
            park_w = net_world(up(cord_plug(ci, take)))
            lift_w = net_world(up(cord_plug(ci, take + 0.20)))
            mid_w = net_world(up(cord_plug(ci, take + 0.46)))
            over_w = net_world(up(cord_plug(ci, seat - 0.09)))
            seat_w = net_world(up(cord_plug(ci, seat)))
            keys.append((take - 0.70, rest))
            keys.append((take - 0.50, [rest[0], rest[1] + 0.022, rest[2]]))
            keys.append((take - 0.12, [park_w[0], park_w[1] + 0.028, park_w[2]]))
            keys.append((take, park_w))
            keys.append((take + 0.20, lift_w))
            keys.append((take + 0.46, mid_w))
            keys.append((seat - 0.09, over_w))
            keys.append((seat, seat_w))
            rel = [rest[i] - seat_w[i] for i in range(3)]
            keys.append((seat + 0.18, [seat_w[0], seat_w[1] + 0.034,
                                       seat_w[2] - 0.010]))
            keys.append((seat + 0.50, [rest[i] + rel[i] * 0.06 for i in range(3)]))
            keys.append((seat + 0.72, rest))
        keys.append((duration, rest))
        keys.sort(key=lambda k: k[0])
        return keys
    def net_target_hand(t):
        base = [NET_X - 0.05, BENCH_TOP + 0.62, 0.10 + 0.55]
        origin = [bases["net"][0], bases["net"][1] + HEAD_Y, bases["net"][2]]
        # A service press is looked at: the head turns down onto the socket the
        # hand is working, which is most of what makes the gesture read as work
        # rather than as an arm waving at a board. Two gestures in flight are
        # blended as points, not picked between: returning the first match made
        # the look jump from one socket to the other inside a frame.
        acc, w_sum = [0.0, 0.0, 0.0], 0.0
        for g in NET_SERVICE + NET_CHECK:
            _sd, port, t0, kind = g
            L = NET_GESTURE[kind][0]
            d = t - t0
            if -0.22 < d < L + 0.30:
                w = (smoothstep(-0.22, 0.16, d)
                     * (1.0 - smoothstep(L - 0.30, L + 0.30, d)))
                if w > 0.0:
                    if kind == "slide":
                        _ev = net_press_events(g)
                        _pi = _ev[-1][1] if d > 0.95 else _ev[0][1]
                    else:
                        _pi = port
                    p = net_world([NET_PORT_X[_pi], NET_PLUG_Y + 0.030,
                                   NET_PORT_Z])
                    for k in range(3):
                        acc[k] += p[k] * w
                    w_sum += w
        if w_sum > 0.0:
            p = [acc[k] / w_sum for k in range(3)]
            return blend_dir(base, p, 0.92 * min(1.0, w_sum), origin)
        for ci, (side, _anch, _park, _pi, take, seat) in enumerate(NET_CORDS):
            if take - 0.45 <= t <= seat + 0.45:
                p = blend_dir(base, net_world(cord_plug(ci, t)),
                              smoothstep(take - 0.45, take - 0.02, t), origin)
                p = blend_dir(p, base,
                              smoothstep(seat + 0.05, seat + 0.45, t), origin)
                return p
        return base
    BODY["net"], LOOK["net"] = net_body, net_target_hand
    BODY["net"] = head_follow("net", BODY["net"], LOOK["net"])
    rig_net = {}
    for side in (-1, 1):
        keys = net_hand_path(side)
        def tgt_fn(t, keys=keys):
            return kf_c1(t, keys, duration=duration)
        def grip_fn(t, side=side):
            g = 0.20
            for sd, _anch, _park, _pi, take, seat in NET_CORDS:
                if sd != side:
                    continue
                if take - 0.10 <= t <= seat + 0.22:
                    g = 0.90
            for (sd, _p, t0, kind) in NET_SERVICE + NET_CHECK:
                if sd == side and t0 + 0.34 <= t <= t0 + NET_GESTURE[kind][0] - 0.30:
                    g = max(g, 0.55)
            return g
        rig = ArmRig("net", bases["net"], NET_YAW, side, duration, steps=STEPS)
        rig.run(tgt_fn, BODY["net"], grip_fn)
        rig_net[side] = rig
        nodes.append(rig.node)
        anim.extend(rig.tracks)
    def star_lum(ni):
        deps = [NET_SEAT[i] for i, s in enumerate(NET_STAR) if s == ni]
        def fn(f, t):
            v = 0.55 + 0.10 * math.sin(2 * math.pi * t / (6.7 + 0.9 * ni) + ni * 1.7)
            for a in deps:
                d = t - a
                if d > -0.04:
                    v += 0.80 * smoothstep(-0.04, 0.10, d)
                    v += 0.60 * math.exp(-max(0.0, d) / 0.38)
            return v
        return fn
    for ni in range(len(STARS)):
        anim.append(track_mat(f"STAR{ni}", star_lum(ni), duration, steps=STEPS,
                              interp="LINEAR"))
    for _i in range(len(NET_PORT_X)):
        anim.append(track_mat(f"NET_PORT{_i}", net_port_lum(_i), duration,
                              steps=STEPS, interp="LINEAR"))
    place("net", net_start)
    STAR_MATS = []
    for i, tp in enumerate(STARS):
        m = emissive([1.0, 0.84, 0.58], 2.4, base=[0.05, 0.04, 0.02],
                     roughness=0.25)
        STAR_MATS.append(m)
        dist = math.dist([LAY["camera"]["pos"][0], LAY["camera"]["pos"][1],
                          LAY["camera"]["pos"][2]], tp)
        # 1.7 mm of radius per metre of distance: 19 px at the far wall, where
        # 1.08 mm read as 12 px and vanished among the dust.
        nodes.append(sphere(f"star{i}", round(0.00170 * dist, 5),
                            tp, f"STAR{i}", 14, 10))
    MB_TUBE = MARK_TUBE_R
    MB_XH = 0.235
    MB_ASC = 0.330
    MB_Y0 = mark_y - 0.165
    def arc_pts(cx, cy, r, a0, a1, n=18):
        return [(cx + r * math.cos(a0 + (a1 - a0) * k / n),
                 cy + r * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
    def tube(name, pts, x0):
        """A bent neon tube: a polyline of short thick rods in the mark's plane."""
        g = {"type": "node", "name": name, "children": []}
        clean = [pts[0]]
        for p in pts[1:]:
            if math.dist(p, clean[-1]) > 1e-6:
                clean.append(p)
        segs = densify(clean, 0.026)
        for k, (a, b) in enumerate(segs):
            g["children"].append(rod(
                f"{name}_{k}",
                [x0 + a[0], MB_Y0 + a[1], MARK_Z],
                [x0 + b[0], MB_Y0 + b[1], MARK_Z],
                MB_TUBE, HUB_MARK, 10))
        return g
    m_r = 0.060
    m_shoulder = MB_XH - MB_TUBE - m_r
    m_left = MB_TUBE
    m_mid = m_left + 2 * m_r
    m_right = m_left + 4 * m_r
    m_run = ([(m_left, 0.0), (m_left, m_shoulder)]
             + arc_pts(m_left + m_r, m_shoulder, m_r, math.pi, 0.0)
             + arc_pts(m_mid + m_r, m_shoulder, m_r, math.pi, 0.0)
             + [(m_right, 0.0)])
    m_stem_mid = [(m_mid, m_shoulder), (m_mid, 0.0)]
    b_r = 0.095
    b_x = m_right + 0.042
    b_stem_x = b_x + MB_TUBE
    b_bowl_cy = MB_XH - MB_TUBE - b_r
    b_run = [(b_stem_x, 0.0), (b_stem_x, MB_ASC)]
    MB_X0 = MARK_X - (b_x + 2 * b_r + MB_TUBE) * 0.5 + 0.010
    if MARK_STYLE == "slab":
        sw = MB_TUBE * 2.0
        for k, cx in enumerate((m_left + sw / 2, m_mid, m_right - sw / 2)):
            nodes.append(rbox(f"mb_m_stem{k}", [sw, MB_XH, sw],
                              [MB_X0 + cx, MB_Y0 + MB_XH / 2, MARK_Z],
                              HUB_MARK, radius=sw * 0.34, segments=3))
        nodes.append(rbox("mb_m_bar", [m_right - m_left, sw, sw],
                          [MB_X0 + (m_left + m_right) / 2, MB_Y0 + MB_XH - sw / 2,
                           MARK_Z], HUB_MARK, radius=sw * 0.34, segments=3))
        nodes.append(rbox("mb_b_stem", [sw, MB_ASC, sw],
                          [MB_X0 + b_stem_x, MB_Y0 + MB_ASC / 2, MARK_Z],
                          HUB_MARK, radius=sw * 0.34, segments=3))
        nodes.append({
            "type": "mesh", "name": "mb_b_bowl",
            "translation": [round(MB_X0 + b_stem_x + b_r, 5),
                            round(MB_Y0 + b_bowl_cy, 5), round(MARK_Z, 5)],
            "rotation": {"euler": [round(math.pi / 2, 5), 0.0, 0.0]},
            "geometry": {"std": "torus", "radius": round(b_r, 5),
                         "tube": round(MB_TUBE, 5), "segments": 48, "rings": 10},
            "materials": [HUB_MARK],
        })
    else:
        nodes.append(tube("mb_m_run", m_run, MB_X0))
        nodes.append(tube("mb_m_mid", m_stem_mid, MB_X0))
        nodes.append(tube("mb_b_stem", b_run, MB_X0))
        nodes.append({
            "type": "mesh", "name": "mb_b_bowl",
            "translation": [round(MB_X0 + b_stem_x + b_r, 5),
                            round(MB_Y0 + b_bowl_cy, 5), round(MARK_Z, 5)],
            "rotation": {"euler": [round(math.pi / 2, 5), 0.0, 0.0]},
            "geometry": {"std": "torus", "radius": round(b_r, 5),
                         "tube": round(MB_TUBE, 5), "segments": 48, "rings": 10},
            "materials": [HUB_MARK],
        })
    if MARK_STYLE == "none":
        nodes[:] = [n for n in nodes if not n.get("name", "").startswith("mb_")]
    if MARK_STYLE == "core":
        nodes[:] = [n for n in nodes if not n.get("name", "").startswith("mb_")]
        nodes.append(sphere("coreLamp", 0.044, [MARK_X, mark_y, MARK_Z],
                            CORE_LAMP, 24, 16))
        nodes.append({
            "type": "mesh", "name": "coreRing",
            "translation": [MARK_X, mark_y, MARK_Z],
            "rotation": {"euler": [round(math.radians(72.0), 5), 0.0,
                                   round(math.radians(-16.0), 5)]},
            "geometry": {"std": "torus", "radius": 0.105, "tube": 0.0048,
                         "segments": 64, "rings": 8},
            "materials": [CORE_LAMP],
        })
        nodes.append({
            "type": "mesh", "name": "coreRing2",
            "translation": [MARK_X, mark_y, MARK_Z],
            "rotation": {"euler": [round(math.radians(96.0), 5),
                                   round(math.radians(28.0), 5),
                                   round(math.radians(12.0), 5)]},
            "geometry": {"std": "torus", "radius": 0.148, "tube": 0.0032,
                         "segments": 64, "rings": 8},
            "materials": [RING_DIM],
        })
    if MARK_STYLE != "none":
        nodes.append({"type": "light", "name": "markGlow", "shape": "rectangle",
                      "translation": [MARK_X, mark_y, MARK_Z - 0.10],
                      "target": [MARK_X, mark_y - 0.05, MARK_Z - 3.0],
                      "energy": 70.0, "size": 0.55,
                      "color": VIOLET if MARK_STYLE == "core" else TEAL})
    else:
        nodes.append({"type": "light", "name": "backWash", "shape": "rectangle",
                      "translation": [0.0, 1.85, -5.05],
                      "target": [0.0, 1.80, -7.20],
                      "energy": 62.0, "size": 2.90, "color": VIOLET})
    FLIGHT_STEPS = STEPS
    def flight(name, p0, p1, t0, t1, arc=0.0):
        nodes.append(signal(name, p0, p1))
        def pos(f, t, p0=p0, p1=p1, t0=t0, t1=t1, arc=arc):
            if t <= t0 or t >= t1 + 0.05:
                u = 0.0
            else:
                u = min(1.0, (t - t0) / (t1 - t0))
            u = 0.35 * u + 0.65 * (u * u * (3.0 - 2.0 * u))
            p = [p0[i] + (p1[i] - p0[i]) * u for i in range(3)]
            p[1] += arc * math.sin(math.pi * u)
            return p
        def scl(f, t, t0=t0, t1=t1):
            v = (smoothstep(t0 - 0.02, t0 + 0.07, t)
                 * (1.0 - smoothstep(t1 - 0.07, t1 + 0.02, t)))
            return [max(0.001, v)] * 3
        anim.append(track(name, "translation", pos, duration, steps=FLIGHT_STEPS,
                          interp="LINEAR"))
        anim.append(track(name, "scale", scl, duration, steps=FLIGHT_STEPS,
                          interp="LINEAR"))
    HUB_P = LAY["assist"]["pos"]
    def hub_point(kind):
        px = PLACED[kind][0]
        side = -1.0 if px < HUB_P[0] else 1.0
        return [HUB_P[0] + side * 0.30, BENCH_TOP + 0.78, HUB_P[2] + 0.02]
    def station_point(kind):
        px, py, pz = PLACED[kind]
        return [px, py + 0.30, pz + 0.22]
    FEED_PLAN = [("media", 6.30, 6.75),
                 ("docs", 7.20, 7.65),
                 ("code", 9.10, 9.55),
                 ("net", 28.05, 28.50),
                 ("docs", 31.05, 31.50)]
    for i, (kind, u0, u1) in enumerate(FEED_PLAN):
        _arcu = LAY.get("feed_arc_up", 0.075)
        flight(f"feedUp_{i}", station_point(kind), hub_point(kind),
               u0, u1, arc=_arcu)
    dust = {"type": "node", "name": "dust", "children": []}
    for i in range(30):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(1.2, 7.5)
        y = rnd.uniform(BENCH_TOP + 0.1, 2.9)
        dust["children"].append(sphere(
            f"du{i}", rnd.uniform(0.004, 0.008),
            [r * math.cos(a), y, 0.5 + r * math.sin(a) * 0.55],
            DUST, segments=8, rings=5))
    for i in range(22):
        x = rnd.uniform(-6.5, 6.5)
        y = rnd.uniform(BENCH_TOP + 0.2, 2.6)
        dust["children"].append(sphere(
            f"dm{i}", rnd.uniform(0.005, 0.010), [x, y, rnd.uniform(-2.4, -0.6)],
            DUST, segments=8, rings=5))
    nodes.append(dust)
    anim.append(bob("dust", [0.0, 0.0, 0.0], 0.06, 0.0, duration, steps=32))
    specks = {"type": "node", "name": "specks", "children": []}
    for i in range(18):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(5.0, 9.0)
        y = rnd.uniform(0.4, 2.9)
        specks["children"].append(sphere(
            f"sp{i}", rnd.uniform(0.006, 0.013),
            [r * math.cos(a), y, -2.6 + r * math.sin(a) * 0.5],
            emissive(VIOLET if i % 5 == 0 else TEAL, 0.46 if i % 5 == 0 else 0.30,
                     roughness=0.3),
            segments=8, rings=5))
    nodes.append(specks)
    nodes.append(rbox("wall", [26.0, 12.0, 0.30], [0.0, 1.60, -6.60],
                      WALL, radius=0.05, segments=4))
    nodes.append({"type": "light", "name": "world", "shape": "environment",
                  "energy": 1.0, "color": [0.026, 0.040, 0.056]})
    nodes.append({"type": "light", "name": "key", "shape": "rectangle",
                  "translation": [-3.6, 2.9, 4.0], "target": [0, 0.1, 0],
                  "energy": 1900.0, "size": 4.4,
                  "color": [1.00, 0.60, 0.30]})
    for side in (1, -1):
        nodes.append({"type": "light", "name": "rim" if side > 0 else "rimR",
                      "shape": "rectangle",
                      "translation": [2.4 * side, 2.4, -4.8],
                      "target": [0, 0.4, 0],
                      "energy": 450.0, "size": 2.8, "color": VIOLET})
    fill = LAY.get("fill", {"translation": [0.0, 5.8, 3.2], "target": [0, 0.3, 0],
                            "energy": 340.0, "size": 2.0})
    nodes.append({"type": "light", "name": "fill", "shape": "rectangle",
                  "translation": list(fill["translation"]),
                  "target": list(fill["target"]),
                  "energy": fill["energy"], "size": fill["size"], "color": INK})
    for side in (-1, 1):
        nodes.append({"type": "light", "name": "rimLeft" if side < 0 else "rimLeftR",
                      "shape": "rectangle",
                      "translation": [6.6 * side, 1.45, -4.8], "target": [0, 0.3, 0],
                      "energy": 430.0, "size": 1.8, "color": TEAL})
    practicals = {"docs": ([1.00, 0.62, 0.34], 52.0), "code": (TEAL, 46.0),
                  "media": (VIOLET, 34.0), "net": (TEAL, 40.0)}
    gain = LAY.get("practical_gain", 1.0)
    for x, kind in stations:
        color, energy = practicals[kind]
        energy *= gain
        px, py, pz = PLACED[kind]
        nodes.append({"type": "light", "name": f"lamp_{kind}", "shape": "rectangle",
                      "translation": [round(px, 5), round(py + 1.95, 5),
                                      round(pz + 0.35, 5)],
                      "target": [round(px, 5), round(py, 5), round(pz, 5)],
                      "energy": energy, "size": 0.55, "color": color})
    for extra in LAY.get("extra_lights", []):
        nodes.append(extra)
    pool_gain = LAY.get("pool_gain", 1.0)
    for x, kind in stations:
        px, py, pz = PLACED[kind]
        nodes.append({"type": "light", "name": f"pool_{kind}",
                      "shape": "rectangle",
                      "translation": [round(px, 5), round(py + 0.55, 5),
                                      round(pz + 0.45, 5)],
                      "target": [round(px, 5), round(py, 5),
                                 round(pz + 0.02, 5)],
                      "energy": round(12.0 * pool_gain, 3), "size": 0.9,
                      "color": TEAL})
    for side in (-1, 1):
        nodes.append({"type": "light", "name": "wallWarm" if side < 0 else "wallWarmR",
                      "shape": "rectangle",
                      "translation": [2.3 * side, 0.62, -4.0],
                      "target": [2.3 * side, 0.55, -6.6],
                      "energy": 60.0, "size": 1.7, "color": [1.00, 0.56, 0.28]})
    for name, over in LAY.get("light_overrides", {}).items():
        for nd in nodes:
            if nd.get("type") == "light" and nd.get("name") == name:
                nd.update(over)
    _rim = next((nd for nd in nodes if nd.get("name") == "rim"), None)
    if _rim is not None:
        for nd in nodes:
            if nd.get("name") == "rimR":
                nd["energy"] = _rim["energy"]
                nd["size"] = _rim.get("size", nd["size"])
    NIGHT_SCALE = {"key": 0.30, "rim": 0.045, "rimR": 0.045, "rimLeft": 0.17,
                   "rimLeftR": 0.17,
                   "fill": 0.19,
                   "world": 0.55,
                   "wallWarm": 0.0, "wallWarmR": 0.0, "backGlow": 0.30,
                   "benchWash": 0.43, "benchWash2": 0.36, "benchStreak": 0.38,
                   "frontKey": 0.40,
                   "pool_docs": 0.02, "pool_code": 0.02,
                   "pool_media": 0.02, "pool_net": 0.02}
    # The night is the same performance under one lamp: the bench pools and the
    # portrait's mirror-only lights are deleted, the ambient drops, and the
    # practicals come up. It is rendered only for the film's night window.
    if state == "night":
        nodes[:] = [nd for nd in nodes
                    if not str(nd.get("name", "")).startswith("pool_")]
        if layout == "portrait":
            nodes[:] = [nd for nd in nodes
                        if nd.get("name") not in ("rimR", "wallWarmR")]
        for nd in nodes:
            if nd.get("type") != "light":
                continue
            nm = nd.get("name", "")
            if nm == "markGlow":
                continue
            if nm.startswith("lamp_"):
                if nm == "lamp_docs":
                    nd["energy"] = round(nd["energy"] * 1.6, 2)
                    nd["size"] = 0.85
                    nd["translation"][1] = round(nd["translation"][1] - 0.95, 4)
                    nd["target"][1] = round(nd["target"][1] + 0.22, 4)
                else:
                    nd["energy"] = 0.6
            else:
                nd["energy"] = round(nd["energy"] * NIGHT_SCALE.get(nm, 0.85), 2)
        if layout == "portrait":
            for nd in nodes:
                if nd.get("name") == "rim":
                    nd["energy"] = 41.0
        SHEET["inputs"]["emission_luminance"] = 0.006
        paper = 0.046 if layout == "portrait" else 0.10
        SHEET["inputs"]["base_color"] = [paper, paper * 1.1, paper]
        PAPER_EDGE["inputs"]["emission_luminance"] = 0.012
        PAPER_EDGE["inputs"]["base_color"] = [0.16, 0.18, 0.17]
        LINK_WIRE_NEAR["inputs"]["emission_luminance"] = 1.05
        LINK_WIRE_FAR["inputs"]["emission_luminance"] = 0.48
        for mat in NODE_LINK:
            mat["inputs"]["emission_luminance"] = 0.10
        for tr in anim:
            for tk in tr["tracks"]:
                p = tk["path"]
                if (len(p) == 4 and p[0] == "materials" and p[3] == "emission_luminance"
                        and str(p[1]).startswith("NODE_LINK")):
                    tk["keys"] = [[k[0], round(k[1] * 0.26, 4)] for k in tk["keys"]]
    A = LAY["assist"]
    ak = A["scale"]
    # The hero's hand is modelled 2.05x the stations' and then the cut's own
    # scale on top: a hand that reads at 7.9 m in a 1920 frame. Every dimension
    # below is in the hand's local units, so the scale is applied here once.
    HAND_K = 2.05
    HAND_W = HAND_K * LAY["assist"]["scale"]
    agrp = {"type": "node", "name": "assist",
            "translation": [round(c, 4) for c in A["pos"]],
            "rotation": {"euler": [0.0, 0.0, 0.0]},
            "scale": [ak, ak, ak], "children": []}
    for j, (rr, cc) in enumerate(zip((0.27, 0.22, 0.17, 0.125, 0.080),
                                     CONTACT_RAMP)):
        nodes.append(disc(f"contact_assist_{j}", rr * ak * 0.72, 0.0012,
                          [A["pos"][0], BENCH_TOP + 0.0006 + j * 0.0004,
                           A["pos"][2]], cc, axis="y", segments=44))
    agrp["children"].append(bot_body("assistBody", [0.0, 0.0, 0.0], 0,
                                     bare_chest=True))
    abody = agrp["children"][-1]
    abody["children"] += chest_wordmark("assistMb", 0.0, 0.212, 0.1335, 0.047,
                                        CHEST_MB)
    agrp["children"].append(bot_head("assistHead", [0.0, HEAD_Y, 0.0], 0,
                                     tip_mat="ASSIST_TIP", ant=ANT_ASSIST,
                                     face=hero_face))
    aarms = {}
    for side in (-1, 1):
        n, parts = bot_arm(f"arm_assist_{side}",
                           [SHOULDER[0] * side, SHOULDER[1], SHOULDER[2]],
                           0, None, duration, side, hand_scale=HAND_K)
        agrp["children"].append(n)
        aarms[side] = (n["name"], parts)
    nodes.append(agrp)
    # A SOFT FILL ON THE HERO'S FACE, and on nothing else. The key is a warm
    # rectangle 4 m up and behind the camera and the fill sits over his head, so
    # the front of his skull falls into its own shade: the face read as a dull
    # olive sphere with a highlight on the crown, which is the wrong side of the
    # head for a face. This light is 0.95 m in front of him, just above the top
    # of his head, 0.5 m across and neutral; its falloff spends almost all of it
    # on his head and shoulders and dies before the bench behind him, so the
    # frame's exposure does not move (mean 0.24 in both cuts before and after).
    # It is dimmed with the rest of the day at night, where his face is the one
    # thing the film's s5 stats sit over.
    face_y = A["pos"][1] + HEAD_Y * ak
    # At night the fill keeps its day energy: halving it left the hero's right
    # brow at 62-80 luma against an 85-90 luma skull (~15 of contrast) while the
    # lit brow had ~57, so the face carried one eyebrow through the whole night
    # window. The fill is his own light and reaches nothing behind him, so the
    # frame's exposure does not move with it.
    _ff = LAY.get("face_fill", 14.0) * (1.0 if state == "day" else 1.0)
    if _ff > 0.0:
        nodes.append({"type": "light", "name": "faceFill", "shape": "rectangle",
                      "translation": [round(A["pos"][0] + 0.22, 4),
                                      round(face_y + 0.30, 4),
                                      round(A["pos"][2] + 0.95, 4)],
                      "target": [round(A["pos"][0], 4), round(face_y, 4),
                                 round(A["pos"][2], 4)],
                      "energy": round(_ff, 2), "size": 0.5,
                      "color": INK})
    PALM_L = LAY.get("palm_l", (-0.57, 0.16, -0.61))
    PALM_R = LAY.get("palm_r", (-0.76, -0.08, -0.36))
    S6_DROP = 29.95 if layout == "landscape" else 31.10
    REST = (-0.72, 0.00, -0.50)
    OPEN_L, OPEN_R = (-0.58, -0.42, -0.20), (-0.58, 0.40, -0.22)
    SWEEP_L, SWEEP_R = (-0.50, -0.63, -0.02), (-0.52, 0.58, -0.08)
    A_POSE = {
        1: [(0.00, REST), (2.35, REST),
            (7.40, REST),
            (8.10, (-1.05, 0.05, -0.45)), (8.80, (-1.02, 0.06, -0.48)),
            (9.58, (-0.84, 0.03, -0.54)), (9.98, (-0.84, 0.03, -0.54)),
            (10.14, REST),
            (15.60, REST),
            (16.30, PALM_R), (18.30, PALM_R),
            (18.52, (-0.88, -0.02, -0.22)),
            (18.85, SWEEP_R),
            (19.20, (-0.62, 0.40, -0.24)),
            (19.55, (-0.70, 0.12, -0.42)),
            (19.90, (-0.72, 0.30, -0.30)),
            (20.15, SWEEP_R),
            (20.50, (-0.68, 0.24, -0.38)),
            (21.10, REST),
            # THE HERO IS NOT A STATUE WHILE HE WAITS. Between the last card he
            # collects and the page he is handed there are 4.8 s in which the
            # hands used to hold one exact pose: the longest still stretch in
            # the film, and it sits under the whole s5 beat. He now re-grips
            # twice and comes up off the pose before the page arrives, which is
            # also the anticipation the hand-over never had.
            (21.80, (-0.700, 0.150, -0.400)),
            (22.20, (-0.706, 0.140, -0.410)),
            (22.95, (-0.730, 0.035, -0.490)),
            (23.35, (-0.742, 0.062, -0.468)),
            (24.05, (-0.735, 0.050, -0.478)),
            (24.85, (-0.752, 0.085, -0.460)),
            (25.90, REST),
            # THE RIGHT HAND PRESENTS NOTHING. It used to come up into an open
            # palm beside the left one, which was the sheet's partner; with no
            # sheet it would be a hand held out for nothing. It settles a touch
            # lower than rest and hangs, alive.
            (26.55, (-0.745, 0.030, -0.515)),
            (27.45, (-0.770, -0.025, -0.470)),
            (40.00, (-0.770, -0.025, -0.470))],
        -1: [(0.00, REST), (2.52, REST),
             (2.78, (-0.74, -0.20, -0.48)),
             (3.24, (-0.80, -0.06, -0.55)),
             (3.88, (-0.80, -0.04, -0.56)),
             (4.14, (-0.86, -0.01, -0.53)),
             (4.44, (-1.25, -0.12, -0.58)),
             (4.78, (-1.16, -0.14, -0.62)),
             (5.40, (-0.90, -0.26, -0.56)),
             (5.95, REST),
             (9.96, REST),
             (10.08, (-0.86, -0.04, -0.60)),
             (10.20, (-0.90, -0.10, -0.66)),
             (11.00, (-0.45, 0.00, -1.30)),
             (11.34, (-0.450, 0.00, -1.30)),
             (12.22, (-0.640, 0.01, -1.30)),
             (13.10, (-0.780, 0.02, -1.29)),
             (13.90, (-0.86, -0.02, -0.62)), (14.50, REST),
             (15.60, REST),
             (16.30, PALM_L), (18.30, PALM_L),
             (19.00, (-0.88, 0.04, -0.20)),
             (19.55, SWEEP_L),
             (19.95, (-0.62, -0.40, -0.26)),
             (20.40, (-0.66, -0.30, -0.34)),
             (21.10, REST),
             (22.40, (-0.742, -0.040, -0.487)),
             (23.15, (-0.706, -0.075, -0.470)),
             (23.90, (-0.735, -0.025, -0.492)),
             (24.60, (-0.728, -0.038, -0.486)),
             (25.90, REST),
             # THE SHEET STAYS ON THE PILE, and the hand that used to catch it
             # points at the address instead. Its path is the screen-space
             # `point` table in LAYOUTS, solved into these keys above; nothing
             # here waits for the film.
             ],
    }
    A_POSE = {sd: [(k[0],) + tuple(k[1]) if len(k) == 2 else k for k in ks]
              for sd, ks in A_POSE.items()}
    # S4_PLAN lives near the top of the build (see the block above the stations)
    # because the glance at the core is composed onto the look before the body
    # follows it, and that happens station by station.
    S4_SIZE = {"check": (0.22, 0.30), "code": (0.28, 0.21),
               "research": (0.22, 0.30)}
    def s4_side(station):
        """Which hand a station may deliver to: the one on its own side."""
        return -1 if PLACED[station][0] < LAY["assist"]["pos"][0] else 1
    S4_RECV = {sd: tuple(v) for sd, v in LAY["s4_recv"].items()}
    S4_LIFT = {sd: tuple(v) for sd, v in LAY["s4_lift"].items()}
    # THE TWO HANDS RECEIVE THREE CARDS IN 1.8 s, and two of them arrive 0.5 s
    # apart. Keying every event independently put a "back to the waiting pose"
    # key 0.01 s before the next card's catch key, and the hand covered 26 cm in
    # a single frame - the portrait cut's worst teleport, at 18.57 s. The keys
    # are one monotone schedule with a minimum gap now, and a card that arrives
    # while the hand is still holding the previous one makes the hand dip and
    # come back rather than flick out and in.
    for _side in (-1, 1):
        _ev = [(l, r, g) for (k, st, a, l, r, g) in S4_PLAN
               if s4_side(st) == _side]
        _keys = [k for k in A_POSE[_side] if not (15.30 <= k[0] <= 21.20)]
        _rest = tuple(REST)
        _recv = tuple(S4_RECV[_side])
        _lift = tuple(S4_LIFT[_side])
        _dip = tuple(0.25 * _recv[k] + 0.75 * _lift[k] for k in range(3))
        _add, _last = [(15.60,) + _rest], [15.60]

        def _push(t, pose, force=False):
            if t - _last[0] < 0.12:
                if not force:
                    return
                t = _last[0] + 0.12
            _add.append((t,) + pose)
            _last[0] = t
        for _i, (_l, _r, _g) in enumerate(_ev):
            if _l - _last[0] > 0.85:
                _push(_l - 0.30, _recv)
            else:
                _push(_last[0] + 0.14, _dip)
            _push(_l + 0.06, _lift, True)
            _push(min(_g, _l + 0.30), _lift)
        _push(_ev[-1][2] + 0.45, _rest, True)
        _push(21.10, _rest)
        A_POSE[_side] = sorted(_keys + _add, key=lambda k: k[0])
    # THE POINT IN s6 IS AUTHORED IN SCREEN SPACE, because what it has to do is
    # a screen fact: the hand sits beside the head and the line of the hand runs
    # at the address the film prints above it. The path below is pixels; the
    # angles that put the hand on it are solved here, per cut, so neither cut
    # borrows the other's staging. Two screen equations and one on the elbow fix
    # the three unknowns, so a nearly locked-out arm is never asked for a point
    # it can only reach by straightening.
    #
    # The address is NOT here. Its ink box - the rectangle the glyphs occupy on
    # screen - lives in timings.json, because the film lays the glyphs on it and
    # this cut aims at it, and two copies of one rectangle is how the hand ends
    # up pointing at where the address used to be.
    ADDR = tuple(TIMINGS["s6"]["addr"][layout])
    ADDR_C = ((ADDR[0] + ADDR[2]) / 2.0, (ADDR[1] + ADDR[3]) / 2.0)
    def hand_of(pitch, yaw, elb, side=-1):
        """The hand's world position for one pose - a_hand without the life and
        the take pulse, so a solve sees only what it is solving."""
        sh = [SHOULDER[0] * side, SHOULDER[1], SHOULDER[2]]
        d_up = euler_rot([pitch, yaw, 0.0], upper_arm_vec(side))
        elb_p = [sh[i] + d_up[i] for i in range(3)]
        d_fo = euler_rot([pitch + elb, yaw, 0.0], forearm_vec(side))
        hnd = [elb_p[i] + d_fo[i] for i in range(3)]
        return [A["pos"][i] + ak * hnd[i] for i in range(3)]
    def solve_point(t, sx, sy, elb_pref, guess):
        """(pitch, yaw, elbow) putting the left hand on (sx, sy) at time t with
        the elbow bent `elb_pref` radians. Damped least squares, warm-started,
        and the residual comes back so a target out of reach cannot pass
        silently."""
        p = list(guess)
        for _ in range(60):
            v = s6_view(hand_of(p[0], p[1], p[2]), t)
            r = [v[0] - sx, v[1] - sy, (p[2] - elb_pref) * 2000.0]
            if max(abs(c) for c in r) < 0.3:
                break
            cols = []
            for k in range(3):
                q = list(p)
                q[k] += 1e-5
                w = s6_view(hand_of(q[0], q[1], q[2]), t)
                cols.append([(w[0] - v[0]) / 1e-5, (w[1] - v[1]) / 1e-5,
                             2000.0 if k == 2 else 0.0])
            m = [[sum(cols[i][a] * cols[j][a] for a in range(3))
                  + (1e-3 if i == j else 0.0) for j in range(3)] for i in range(3)]
            b = [-sum(cols[i][a] * r[a] for a in range(3)) for i in range(3)]
            det = (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                   - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                   + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
            if abs(det) < 1e-14:
                break
            inv = [[(m[(j + 1) % 3][(i + 1) % 3] * m[(j + 2) % 3][(i + 2) % 3]
                     - m[(j + 1) % 3][(i + 2) % 3] * m[(j + 2) % 3][(i + 1) % 3])
                    / det for j in range(3)] for i in range(3)]
            step = [sum(inv[i][j] * b[j] for j in range(3)) for i in range(3)]
            for k in range(3):
                p[k] += max(-0.20, min(0.20, step[k]))
        v = s6_view(hand_of(p[0], p[1], p[2]), t)
        return p, (v[0], v[1], v[2])
    SETTLE = float(TIMINGS["settle"])
    # THE AIM IS THE ADDRESS, and the aim is the index's. Both are solved from
    # the ink box in timings.json rather than authored, so a change to the box
    # moves the hand with it: the hand's own axis takes the angle `point_aim_deg`
    # reads off the box, and the index lies on that line. The solve needs the
    # settled pose, which is what the loop below produces, so it runs later.
    _settle = LAY["point"]["settle"]
    _rise = LAY["point"]["rise"]
    _path = [(t, sx, sy, ed) for (t, sx, sy, ed) in _rise]
    _path += [(SETTLE,) + tuple(_settle), (duration,) + tuple(_settle)]
    _guess = [-0.90, 0.0, -0.55]
    for (_t, _sx, _sy, _ed) in _path:
        _guess, _got = solve_point(_t, _sx, _sy, math.radians(_ed), _guess)
        if abs(_got[0] - _sx) > 2.0 or abs(_got[1] - _sy) > 2.0:
            print(f"  point: the pose at {_t:.2f}s misses "
                  f"({_sx:.0f},{_sy:.0f}) by "
                  f"({_got[0] - _sx:+.0f},{_got[1] - _sy:+.0f}) px")
        A_POSE[-1].append((_t,) + tuple(_guess))
    A_POSE[-1] = sorted(A_POSE[-1], key=lambda k: k[0])
    # The head watches the cards arrive. Two cards half a second apart are one
    # look, not two: keyed separately they turned the head 24 deg in three
    # frames at 18.70 s.
    _groups = []
    for (_k, _st, _launch, _land, _rel, _gone) in S4_PLAN:
        _sd = s4_side(_st)
        if _groups and _land - _groups[-1][0] < 0.60:
            _groups[-1][1].append((_land, _rel, _sd))
        else:
            _groups.append([_land, [(_land, _rel, _sd)]])
    S4_HEAD = [(S4_PLAN[0][2] - 0.22, 0.02, 0.20 * s4_side(S4_PLAN[0][1]))]
    for _land0, _evs in _groups:
        _sdm = sum(e[2] for e in _evs) / float(len(_evs))
        _relm = max(e[1] for e in _evs)
        S4_HEAD += [(_land0 + 0.10, 0.20, 0.16 * _sdm),
                    (_relm + 0.10, -0.14, 0.04 * _sdm)]
    S4_HEAD += [(20.10, 0.00, 0.00)]
    TAKE = tuple((land + 0.02, s4_side(st))
                 for (kind, st, launch, land, rel, gone) in S4_PLAN)
    TAKE_RISE, TAKE_HOLD, TAKE_FALL = 4 / 30.0, 4 / 30.0, 8 / 30.0
    TAKE_ELBOW, TAKE_SHOULDER = 0.10, 0.045
    def take_env(u):
        """0 -> 1 over 4 frames, hold 4, back over 8, and zero outside."""
        if u <= 0.0 or u >= TAKE_RISE + TAKE_HOLD + TAKE_FALL:
            return 0.0
        if u < TAKE_RISE:
            return 0.5 - 0.5 * math.cos(math.pi * u / TAKE_RISE)
        if u < TAKE_RISE + TAKE_HOLD:
            return 1.0
        x = (u - TAKE_RISE - TAKE_HOLD) / TAKE_FALL
        return 0.5 + 0.5 * math.cos(math.pi * x)
    def take(t, side):
        """The forearm's lift, and the upper arm's 3 frames behind it."""
        e = s = 0.0
        for t0, sd in TAKE:
            if sd != side:
                continue
            e = max(e, take_env(t - t0))
            s = max(s, take_env(t - t0 - 3 / 30.0))
        return e, s
    HEAD_KEYS = [(0.00, -0.06, 0.00), (2.10, -0.02, 0.10),
                 (2.70, -0.22, 0.00), (3.00, -0.20, 0.02),
                 (3.12, -0.16, 0.04),
                 (3.32, -0.34, 0.00),
                 (3.62, -0.30, 0.02),
                 (3.92, 0.04, -0.06), (4.90, 0.00, 0.10),
                 (5.55, 0.02, 0.26), (6.20, 0.02, -0.12),
                 (6.40, 0.02, -0.30),
                 (6.56, 0.20, -0.26),
                 (6.80, 0.08, -0.16), (7.10, 0.06, -0.04),
                 (8.10, -0.10, 0.06), (8.80, -0.18, 0.02),
                 (9.40, -0.04, 0.00),
                 (9.72, 0.06, 0.10), (9.95, 0.09, 0.15),
                 (10.05, -0.03, -0.15),
                 (10.18, -0.02, -0.12),
                 (10.60, 0.10, -0.22), (11.20, 0.16, -0.26),
                 (12.30, 0.18, -0.20), (13.20, 0.12, -0.16),
                 (14.00, 0.00, -0.06), (14.60, -0.02, 0.00),
                 *S4_HEAD,
                 # The wait has a look in it: up to the core, across to the
                 # documents worker who is bringing the page, then front. A
                 # head that holds one angle for 3.7 s is the thing that made
                 # the hero read as switched off in the middle of the film.
                 (21.90, 0.02, 0.00),
                 (22.55, 0.10, 0.17), (23.05, 0.06, 0.21),
                 (23.66, 0.00, 0.05),
                 (24.30, 0.06, -0.19), (24.86, 0.04, -0.13),
                 (25.36, -0.06, 0.02),
                 (25.60, 0.02, 0.00),
                 # THE GAZE GOES WITH THE GESTURE. It used to drop onto the
                 # palm the sheet landed in and stay there, which is a head
                 # looking at a hand that holds nothing. The address is straight
                 # above him and out of the rig's reach at this rate limit, so
                 # the target is a chin lifted as far as the follower will take
                 # it inside the beat, with a small turn toward the hand as it
                 # comes up: he looks up the line he is pointing along.
                 (26.40, 0.04, 0.05), (27.30, 0.12, 0.04),
                 (28.60, 0.20, 0.01), (30.20, 0.17, 0.02),
                 (31.60, 0.21, 0.03), (40.00, 0.19, 0.02)]
    HEAD_ROLL = [(0.00, 0.0), (3.06, 0.0), (3.32, 0.055), (3.62, 0.02),
                 (3.92, 0.0), (6.32, 0.0), (6.56, -0.045), (6.80, 0.0),
                 (7.10, 0.0), (40.00, 0.0)]
    def head_pose_raw(t):
        """(pitch, yaw, roll) of the hero's head at time t, drag included."""
        tl = max(0.0, t - 0.10)
        p = kf_c1(tl, [(k[0], k[1]) for k in HEAD_KEYS], loop=False)
        y = kf_c1(tl, [(k[0], k[2]) for k in HEAD_KEYS], loop=False)
        r = kf_c1(tl, HEAD_ROLL, loop=False)
        for t0, sd in TAKE:
            r += (-0.075 if sd == 1 else 0.075) * take_env(tl - t0 - 2 / 30.0)
        return p, y, r
    # The hero's head obeys the same rule as the stations': the keyed poses are
    # a target, and the head reaches them through the accel-limited follower, so
    # a glance cannot start or stop inside a frame. Its keys are spaced 0.1 s
    # apart where two cards arrive together, which used to turn the head 24 deg
    # in three frames at 18.70 s. The table is built once and sampled linearly,
    # so bead_pt() and the emitted track agree frame for frame.
    _head_tab = []
    def _head_build():
        n = STEPS
        raw = [head_pose_raw(duration * i / float(n)) for i in range(n + 1)]
        return list(zip(
            follow_rate([r[0] for r in raw], HEAD_VMAX_PITCH,
                        HEAD_AMAX_PITCH, HEAD_FOLLOW_K),
            follow_rate(unwrap_series([r[1] for r in raw]), HEAD_VMAX_YAW,
                        HEAD_AMAX_YAW, HEAD_FOLLOW_K),
            follow_rate([r[2] for r in raw], HEAD_VMAX_YAW, HEAD_AMAX_YAW,
                        HEAD_FOLLOW_K)))
    def head_pose(t):
        if not _head_tab:
            _head_tab.extend(_head_build())
        n = STEPS
        x = max(0.0, min(float(n), t * n / duration))
        i = min(n - 1, int(x))
        u = x - i
        a, b = _head_tab[i], _head_tab[i + 1]
        return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u,
                a[2] + (b[2] - a[2]) * u)
    HEAD_ORIGIN = [LAY["assist"]["pos"][0],
                   BENCH_TOP + HEAD_Y * LAY["assist"]["scale"],
                   LAY["assist"]["pos"][2]]
    def bead_pt(t):
        """World position of the hero's antenna bead at time t."""
        p, y, r = head_pose(t)
        v = euler_rot([p, y, r], [0.0, 0.252 * LAY["assist"]["scale"], 0.0])
        return [HEAD_ORIGIN[i] + v[i] for i in range(3)]
    # THE HERO'S HANDS ARE NEVER STATUES. His arms are keyed poses, not solved
    # targets, so they never went through enliven(): his right hand held one
    # pose for 7.4 s at the start of the plate and for another 5.5 s from 10.1,
    # and his left for 4 s. A hand that is waiting is not a hand that is off: it
    # lifts a few millimetres, shifts and settles. The overlay goes on the pose,
    # so the palm and everything it carries (the report, the page) move with it
    # and no contact is broken. The windows are authored, not inferred, so a
    # gesture can never land inside a take.
    # (when, which way, how much). The third number is the size: a hand that is
    # waiting can shift a couple of centimetres, a hand that is holding a
    # gesture must not - 4 cm on a pointing hand reads as a pulse, not as life.
    HERO_LIFE = {
        1: [(1.20, 1), (3.40, -1), (5.60, 1), (7.00, -1),
            (11.30, 1), (12.70, -1), (14.20, 1),
            # the right hand hangs for the whole finale; it breathes and shifts
            (25.10, 1, 0.55), (26.90, -1, 0.55), (28.60, 1, 0.55),
            (30.30, -1, 0.55), (31.90, 1, 0.55)],
        -1: [(6.80, -1), (8.20, 1), (14.95, -1), (21.60, 1),
             # and the point holds: two small re-grips under the film's pulses
             (29.55, 1, 0.30), (31.25, -1, 0.30)],
    }
    LIFE_LEN = 0.70
    def hero_life(t, side):
        dp = dy = de = 0.0
        for ev in HERO_LIFE.get(side, ()):
            t0, sd = ev[0], ev[1]
            k = ev[2] if len(ev) > 2 else 1.0
            u = (t - t0) / LIFE_LEN
            if 0.0 < u < 1.0:
                w = math.sin(math.pi * u) ** 2
                dp += 0.042 * k * w
                dy += 0.026 * sd * k * w
                de -= 0.030 * k * w
        ph = 0.7 if side > 0 else 2.3
        dp += 0.0045 * math.sin(2 * math.pi * t / 5.3 + ph)
        dy += 0.0035 * math.sin(2 * math.pi * t / 7.1 + 1.7 * ph)
        return dp, dy, de
    def a_pose(t, side):
        """The hero's hand pose at t: the authored keys, the take pulse and the
        waiting hand's life. Everything that needs the hand goes through here,
        so the arm, the palm and the props it carries cannot disagree."""
        keys = A_POSE[side]
        p_ = kf_c1(t, [(k[0], k[1]) for k in keys], loop=False)
        y_ = kf_c1(t, [(k[0], k[2]) for k in keys], loop=False)
        e_ = kf_c1(t, [(k[0], k[3]) for k in keys], loop=False)
        tk, ts = take(t, side)
        p_ -= TAKE_SHOULDER * ts
        e_ -= TAKE_ELBOW * tk
        lp, ly, le = hero_life(t, side)
        return p_ + lp, y_ + ly, e_ + le
    def a_hand(t, side):
        """World position of the assistant's hand, from the same pose the arm
        node is animated with. A prop that is meant to sit in the hand is keyed
        to this, so it cannot drift off the palm - the same rule the stations
        follow with their solved rigs."""
        p_, y_, e_ = a_pose(t, side)
        sh = [SHOULDER[0] * side, SHOULDER[1], SHOULDER[2]]
        d_up = euler_rot([p_, y_, 0.0], upper_arm_vec(side))
        elb = [sh[i] + d_up[i] for i in range(3)]
        d_fo = euler_rot([p_ + e_, y_, 0.0], forearm_vec(side))
        hnd = [elb[i] + d_fo[i] for i in range(3)]
        return [A["pos"][i] + ak * hnd[i] for i in range(3)]
    WRIST_AIM = {
        -1: [(0.00, 0.0), (2.60, 0.0), (3.10, 0.95), (3.95, 0.95),
             (4.35, 0.0), (15.94, 0.0), (16.06, -0.10), (16.54, 1.0),
             (18.42, 1.0), (18.56, 0.92), (18.96, 0.0),
             (40.00, 0.0)],
        1:  [(0.00, 0.0), (15.94, 0.0), (16.06, -0.10), (16.54, 1.0),
             (18.42, 1.0), (18.56, 0.92), (18.96, 0.0),
             (40.00, 0.0)],
    }
    # THE POINT'S OWN WRIST. No combination of WRIST_AIM (a twist about the
    # forearm), WRIST_UP (fingers up, palm to the lens) and WRIST_ROLL can say
    # "pointing": the rig can only present a palm. So the hand's WORLD
    # orientation is authored - the fingers along the line to the address - and
    # the local track is whatever compensation that takes. `POINT_W` is how much
    # of it the hand carries: it comes in as the arm rises and stays.
    POINT_W = [(0.00, 0.0), (26.30, 0.0), (26.55, -0.06), (27.85, 1.0),
               (40.00, 1.0)]
    # THE PALM'S ROLL. It used to be turned down and away, which showed the
    # camera the back of the hand on its edge: a slab with a bar in front of it.
    # POINT_ROLL is how far the palm's face comes out of the screen plane: 0 is
    # that edge-on slab, and pi/2 is the palm square to the lens - the stop-sign
    # read. 1.05 rad (60 deg) is three-quarter, and it is also the number that
    # makes the pair read as two: the pair's separation is the palm's own width
    # axis, and at 60 deg that axis keeps 87 % of its length in the screen plane,
    # so the fingers stand 35 px apart across the point line at the settle
    # instead of one behind the other. The two cannot be had separately - a palm
    # that shows its face is a palm whose fingers stand apart - so this is the
    # one angle that gives both, and it is measured on the delivered plates.
    POINT_ROLL = 1.05
    # THE HAND'S OWN FRAME, for a point line at screen angle `a`: the fingers run
    # along d, the palm's face is rolled POINT_ROLL away from the line's upper
    # perpendicular toward the lens. Leaning the line out of the screen plane
    # would buy a narrower palm at the cost of shorter fingers: measured, the
    # fingers lost a fifth of their length on screen and the hand read smaller,
    # so the line stays in the plane and the fingers keep their length.
    def point_q_at(a, t):
        f, r, u = cam_basis(cam_at(t), CAM["target"])
        d = norm([math.sin(a) * r[i] + math.cos(a) * u[i] for i in range(3)])
        sd = norm([-math.cos(a) * r[i] + math.sin(a) * u[i] for i in range(3)])
        n = [math.cos(POINT_ROLL) * sd[i] - math.sin(POINT_ROLL) * f[i]
             for i in range(3)]
        return quat_from_basis([-c for c in d], n)
    def point_w(t):
        return kf_c1(t, POINT_W, loop=False)
    def spread_of(t, side, g):
        """How far apart the two fingers stand. The rig's one arrangement: the
        palm's two edges, a little closer together while a hand grips something.
        Nothing here depends on the pose, so no scene can narrow the pair or
        bring it to the palm's centre line."""
        return FINGER_X - 0.003 * g
    # WHICH FINGER POINTS. The pair is symmetric about the palm's centre line,
    # and at the point's roll the hand's +X axis - jaw1, keyed at +spread - is
    # the one that lands on the screen's UPPER side, 35 px above the centre line
    # at the settle. That is the index: the finger a viewer reads as pointing is
    # the upper one, so the aim is solved from that jaw's base and the other one
    # stays visible below it, off the line.
    POINT_JAW_X = FINGER_X
    POINT_BOX = 2          # the index in hero_hand_boxes' list (see below)
    _aim_cache = []
    def point_aim_deg():
        """The screen angle the hand's own axis must take for the INDEX - the
        pair's upper finger, POINT_JAW_X off the palm's centre line - to lie on
        the line to the address's ink box.

        The palm's centre is not the thing that points. Aimed from the centre,
        the index's own line passes 18 px from the ink box's centre in the
        landscape cut and 29 px in the portrait one - a hand held up near an
        address, not a hand pointing at it. The correction is 3.9 deg of tilt in
        the landscape cut and 3.7 in the portrait, and the hand's position in
        frame does not move with it: solved from the jaw, the index's line passes
        0 px from the box's centre.

        Solved, not authored, and solved against the cut's own camera: the angle
        is read off the ink box in timings.json seen from where the hand settles,
        so moving the address moves the aim. Cached, because it depends on the
        solved settle pose, which is only complete after A_POSE is."""
        if not _aim_cache:
            a = math.atan2(ADDR_C[0] - _settle[0], _settle[1] - ADDR_C[1])
            for _ in range(8):
                q = point_q_at(a, SETTLE)
                h = a_hand(SETTLE, -1)
                base = [h[i] + HAND_W * quat_rot(q, [POINT_JAW_X, 0.0, 0.0])[i]
                        for i in range(3)]
                bv = s6_view(base, SETTLE)
                a = math.atan2(ADDR_C[0] - bv[0], bv[1] - ADDR_C[1])
            _aim_cache.append(math.degrees(a))
        return _aim_cache[0]
    def point_q(t):
        """The hand's world orientation for the point at time t: the index along
        the screen line to the address, the palm rolled up and a little toward
        the lens so the pair stands across that line and both fingers read."""
        return point_q_at(math.radians(point_aim_deg()), t)
    WRIST_ROLL = {
        -1: [(0.00, 0.0), (40.00, 0.0)],
        1:  [(0.00, 0.0), (9.62, 0.0), (9.88, 0.21), (10.06, 0.21),
             (10.34, 0.0), (40.00, 0.0)],
    }
    WRIST_TURN = {
        -1: [(0.00, 0.0), (40.00, 0.0)],
        1:  [(0.00, 0.0), (40.00, 0.0)],
    }
    S3_HOLD = [(10.20, 0.0), (10.85, 1.0), (13.30, 1.0), (13.88, 0.0)]
    S3_TILT = math.radians(-20.0)
    S3_TURN_DEG = 65.0
    S3_TURN = [(0.00, 0.0), (11.24, 0.0), (11.42, -0.090), (11.72, 0.42),
               (12.04, 0.92), (12.14, 1.0), (12.24, 0.92), (12.60, 0.36),
               (12.92, 0.0), (13.08, -0.030), (13.30, 0.0), (40.00, 0.0)]
    S3_AIM_PT = a_hand(12.00, -1)
    def s3_hold_axes(t):
        """(page's up, page's normal) in world, for the hold at time t."""
        eye = cam_at(t)
        c = norm([eye[k] - S3_AIM_PT[k] for k in range(3)])
        n = norm([math.cos(S3_TILT) * c[k]
                  + (math.sin(S3_TILT) if k == 1 else 0.0) for k in range(3)])
        up = [0.0, 1.0, 0.0]
        d = sum(up[k] * n[k] for k in range(3))
        u = norm([up[k] - n[k] * d for k in range(3)])
        return u, n
    def s3_hold_q(t):
        """The hand's world orientation while the report is in it."""
        u, n = s3_hold_axes(t)
        q = quat_from_basis(u, n)
        turn = math.radians(S3_TURN_DEG) * kf_c1(t, S3_TURN, loop=False)
        if abs(turn) > 1e-9:
            q = quat_mul(q, quat_from_euler([0.0, turn, 0.0]))
        return q
    def s3_hold_w(t):
        return kf_c1(t, S3_HOLD, loop=False)
    S3_GRIP_Z = 0.0240 if layout == "landscape" else 0.0243
    S3_GRIP_Y = -0.0078 if layout == "landscape" else -0.0106
    S3_GRIP_DY = 0.0 if layout == "landscape" else 0.0010
    S3_GRIP_CLOSE = (10.70, 11.12)
    S3_GRIP_OPEN = (12.86, 13.16)
    S4_OFF_Z = {"landscape": {"check": 0.0434, "code": 0.0434,
                         "research": 0.0375},
                "portrait": {"check": 0.0434, "code": 0.0434,
                             "research": 0.0395}}[layout]
    S4_GRIP_DY = {"landscape": {"research": -0.0063},
                  "portrait": {"research": -0.0074}}
    S4_GRIP_Y = {k: S3_GRIP_Y + S4_GRIP_DY[layout].get(k, 0.0)
                 for k in ("check", "code", "research")}
    def s3_hook(t):
        if t <= S3_GRIP_CLOSE[0] or t >= S3_GRIP_OPEN[1]:
            return 0.0, 0.0, 0.0
        if t < S3_GRIP_CLOSE[1]:
            u = (t - S3_GRIP_CLOSE[0]) / (S3_GRIP_CLOSE[1] - S3_GRIP_CLOSE[0])
            s = u * u * u * (u * (6.0 * u - 15.0) + 10.0)
        elif t <= S3_GRIP_OPEN[0]:
            s = 1.0
        else:
            u = (t - S3_GRIP_OPEN[0]) / (S3_GRIP_OPEN[1] - S3_GRIP_OPEN[0])
            s = 1.0 - u * u * u * (u * (6.0 * u - 15.0) + 10.0)
        ay, cy1, cy2, ey = -0.014, -0.0260, -0.0185, S3_GRIP_Y + S3_GRIP_DY
        az, cz1, cz2, ez = 0.0, 0.0025, 0.0265, S3_GRIP_Z
        v = 1.0 - s
        y = v * v * v * ay + 3.0 * v * v * s * cy1 + 3.0 * v * s * s * cy2 + s * s * s * ey
        z = v * v * v * az + 3.0 * v * v * s * cz1 + 3.0 * v * s * s * cz2 + s * s * s * ez
        return s, y, z
    def s4_hook(t, side):
        ev = [(kind, land + 0.01, land + 0.19, rel - 0.08, rel + 0.06)
              for (kind, st, launch, land, rel, gone) in S4_PLAN
              if s4_side(st) == side]
        for (kind, c0, c1, o0, o1) in ev:
            if c0 < t < o1:
                break
        else:
            return 0.0, 0.0, 0.0
        if t < c1:
            u = (t - c0) / (c1 - c0)
            s = u * u * u * (u * (6.0 * u - 15.0) + 10.0)
        elif t <= o0:
            s = 1.0
        else:
            u = (t - o0) / (o1 - o0)
            s = 1.0 - u * u * u * (u * (6.0 * u - 15.0) + 10.0)
        ay, cy1, cy2 = -0.014, -0.0260, -0.0185
        ey = S4_GRIP_Y[kind]
        ez = S3_GRIP_Z - (0.0434 - S4_OFF_Z[kind])
        az, cz1, cz2 = 0.0, 0.0025, ez + 0.0025
        v = 1.0 - s
        y = (v * v * v * ay + 3.0 * v * v * s * cy1 + 3.0 * v * s * s * cy2
             + s * s * s * ey)
        z = (v * v * v * az + 3.0 * v * v * s * cz1 + 3.0 * v * s * s * cz2
             + s * s * s * ez)
        return s, y, z
    def a_solve(t, side):
        pitch, yaw, elb = a_pose(t, side)
        qa = quat_mul(quat_from_euler([pitch, yaw, 0.0]),
                      quat_from_euler([elb, 0.0, 0.0]))
        qt = quat_from_basis([0.0, 1.0, 0.0], [0.0, 0.0, 1.0])
        roll = kf_c1(t, WRIST_ROLL[side], loop=False)
        if abs(roll) > 1e-9:
            qt = quat_mul(qt, quat_from_euler([0.0, roll, 0.0]))
        wq = quat_mul(quat_conj(qa), qt)
        # Do NOT force wq[3] >= 0 here. That normalisation picks the short way
        # round, so the moment the needed twist passes 180 deg the axis flips
        # sign and a fractional twist (wq^w) jumps by 2*pi*w - the hand turned
        # over 97 deg in one frame at 31.2 s. wq is continuous in t as it is;
        # taking the long way round is continuous too, and it is slow.
        ang = 2.0 * math.acos(max(-1.0, min(1.0, wq[3])))
        w = kf_c1(t, WRIST_AIM[side], loop=False)
        if ang > 1e-6:
            hw = 0.5 * ang * w
            sn = math.sin(hw) / math.sin(0.5 * ang)
            wq = [wq[0] * sn, wq[1] * sn, wq[2] * sn, math.cos(hw)]
        else:
            wq = [0.0, 0.0, 0.0, 1.0]
        qw = quat_mul(qa, wq)
        turn = math.pi * kf_c1(t, WRIST_TURN[side], loop=False)
        if abs(turn) > 1e-9:
            qw = quat_mul(quat_from_euler([0.0, turn, 0.0]), qw)
        if side == -1:
            _w = s3_hold_w(t)
            if _w > 1e-6:
                _qh = s3_hold_q(t)
                qw = _qh if _w >= 1.0 - 1e-9 else _slerp(qw, _qh, _w)
            _pw = point_w(t)
            if _pw > 1e-6:
                _pq = point_q(t)
                qw = _pq if _pw >= 1.0 - 1e-9 else _slerp(qw, _pq, _pw)
        return pitch, yaw, elb, qa, qw
    def a_frame(t, side):
        """World orientation of the assistant's hand - what a prop rides."""
        return a_solve(t, side)[4]
    for side, keys in A_POSE.items():
        arm_name, parts = aarms[side]
        kp, ky, ke, kw = [], [], [], []
        prev_wr = None
        for i in range(STEPS + 1):
            t = duration * i / float(STEPS)
            pitch, yaw, elb, qa, qw = a_solve(t, side)
            kp.append([round(t, 4), {"euler": [round(pitch, 5), round(yaw, 5), 0.0]}])
            ke.append([round(t, 4), {"euler": [round(elb, 5), 0.0, 0.0]}])
            wr = euler_from_quat(quat_mul(quat_conj(qa), qw))
            wr = [(c + math.pi) % (2.0 * math.pi) - math.pi for c in wr]
            if prev_wr is not None:
                wr = [c + 2.0 * math.pi * round((prev_wr[k] - c) / (2.0 * math.pi))
                      for k, c in enumerate(wr)]
            prev_wr = wr
            kw.append([round(t, 4), {"euler": [round(c, 5) for c in wr]}])
        anim.append({"tracks": [{"path": ["nodes", arm_name, "rotation"],
                                 "keys": kp, "interpolation": "LINEAR"}]})
        anim.append({"tracks": [{"path": ["nodes", parts["elbow"], "rotation"],
                                 "keys": ke, "interpolation": "LINEAR"}]})
        anim.append({"tracks": [{"path": ["nodes", parts["wrist"], "rotation"],
                                 "keys": limit_rot(kw, MAX_HEAD_STEP),
                                 "interpolation": "LINEAR"}]})
    GRIP_EVENTS = tuple(
        (land + 0.02, s4_side(st), 0.10, rel - land - 0.19, 0.14)
        for (kind, st, launch, land, rel, gone) in S4_PLAN) + (
                   (11.05, -1, 0.14, 1.85, 0.20),
                   (3.94, -1, 0.10, 0.24, 0.16),
                   (9.72, 1, 0.10, 0.20, 0.16))
    # The 30.40 s grip that closed the left hand on the sheet is gone with the
    # sheet: the pointing hand holds nothing and must not clench.
    def grip(t, side):
        g = 0.0
        for t0, sd, rise, hold, fall in GRIP_EVENTS:
            if sd != side:
                continue
            d = t - t0
            if d <= 0.0:
                continue
            if d < rise:
                g = max(g, 0.5 - 0.5 * math.cos(math.pi * d / rise))
            elif d < rise + hold:
                g = max(g, 1.0)
            elif d < rise + hold + fall:
                u = (d - rise - hold) / fall
                g = max(g, 0.5 + 0.5 * math.cos(math.pi * u))
        return g
    # NO OPEN PALM, AND NO CLOSED ONE EITHER. open_extra() used to spread the
    # left hand's fingers wide for the whole of s6 and hold it flat to the lens -
    # the stop-sign read - and the round that removed it then narrowed the pair
    # into a single digit, which read as an obscene gesture. The hand keeps the
    # two fingers it has everywhere else and points with the upper one (see
    # point_aim_deg); spread_of() is the only thing that decides how far apart
    # they stand, and it does not know about the pose.
    def _box_corners(centre, half, q):
        out = []
        for sx in (-1.0, 1.0):
            for sy in (-1.0, 1.0):
                for sz in (-1.0, 1.0):
                    v = quat_rot(q, [sx * half[0], sy * half[1], sz * half[2]])
                    out.append([centre[k] + v[k] for k in range(3)])
        return out
    def a_elbow(t, side):
        """World position of the hero's elbow - the near end of the forearm.
        The clearance needs it: a sheet held at the wrist is 0.04 m from a limb
        37 mm in radius that the palm's own box does not cover."""
        p_, y_, _e = a_pose(t, side)
        sh = [SHOULDER[0] * side, SHOULDER[1], SHOULDER[2]]
        d_up = euler_rot([p_, y_, 0.0], upper_arm_vec(side))
        elb = [sh[i] + d_up[i] for i in range(3)]
        return [A["pos"][i] + ak * elb[i] for i in range(3)]
    def hero_hand_boxes(t, side):
        """The palm and the two fingers at t: (centre, half extents, the hand's
        own quaternion). Same solve the arm nodes are keyed from, and the same
        constants the meshes are built from, so the boxes cannot disagree with
        what is rendered - there is no pose-dependent finger size in here because
        there is none in the rig."""
        h = a_hand(t, side)
        q = a_frame(t, side)
        g = grip(t, side)
        spread = spread_of(t, side, g)
        hs, hy, hz = s3_hook(t) if side < 0 else (0.0, 0.0, 0.0)
        jy = -0.014 - 0.003 * g
        if hs > 0.0:
            jy = (1.0 - hs) * jy + hs * hy
        fw, fl, ft = FINGER_W / 2.0, FINGER_L / 2.0, FINGER_T / 2.0
        loc = [((0.0, 0.0, 0.0), (0.031, 0.017, 0.012)),
               ((-spread, jy - fl, hz), (fw, fl, ft)),
               ((spread, jy - fl, hz), (fw, fl, ft))]
        out = []
        for c, half in loc:
            v = quat_rot(q, [HAND_W * c[k] for k in range(3)])
            out.append(([h[k] + v[k] for k in range(3)],
                        [HAND_W * half[k] for k in range(3)], q))
        elb = a_elbow(t, side)
        for i in range(0, 9):
            u = i / 8.0
            c = [elb[k] + (h[k] - elb[k]) * u for k in range(3)]
            out.append((c, [0.037, 0.037, 0.037], q))
        return out
    def _box_gap(p0, h0, q0, p1, h1, q1):
        """Signed gap between two oriented boxes: positive = apart, negative =
        overlapping. The 15-axis test, the same one the round's own sweep uses,
        so the generator and the check agree about what touching means."""
        axes = []
        for i in range(3):
            for q in (q0, q1):
                v = quat_rot(q, [1.0 if k == i else 0.0 for k in range(3)])
                axes.append(v)
        for i in range(3):
            for j in range(3):
                a = quat_rot(q0, [1.0 if k == i else 0.0 for k in range(3)])
                b = quat_rot(q1, [1.0 if k == j else 0.0 for k in range(3)])
                c = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2],
                     a[0] * b[1] - a[1] * b[0]]
                n = math.sqrt(sum(x * x for x in c))
                if n > 1e-9:
                    axes.append([x / n for x in c])
        d = [p1[k] - p0[k] for k in range(3)]
        best = -1e9
        for ax in axes:
            ra = sum(abs(sum(quat_rot(q0, [1.0 if k == i else 0.0 for k in range(3)])[k]
                             * ax[k] for k in range(3))) * h0[i] for i in range(3))
            rb = sum(abs(sum(quat_rot(q1, [1.0 if k == i else 0.0 for k in range(3)])[k]
                             * ax[k] for k in range(3))) * h1[i] for i in range(3))
            sep = abs(sum(d[k] * ax[k] for k in range(3))) - (ra + rb)
            if sep > best:
                best = sep
        return best
    def clear_of_hand(p, half, q, t, side, gap=0.004, reach=0.30, w=1.0):
        """Push a prop along the view ray until it sits in front of the hero's
        hand. Returns p untouched when the two do not overlap along the ray, or
        when the prop is nowhere near the hand. `side` may be a tuple: a sheet
        thrown from the left hand passes the right one on its way out. `w`
        fades the push: a sheet that ENDS in the hand must not be pushed out of
        it, so the weight goes to zero as the sheet lands."""
        sides = (side,) if isinstance(side, int) else tuple(side)
        eye = cam_at(t)
        f = norm([CAM["target"][k] - eye[k] for k in range(3)])
        near = 0.0
        # The ramp is the width of the approach: a prop that crosses the hand's
        # box in two frames turns the push on in two frames.
        _hi = 0.15
        for sd in sides:
            for c, hh, hq in hero_hand_boxes(t, sd):
                near = max(near, 1.0 - smoothstep(0.03, _hi,
                                                  _box_gap(p, half, q, c, hh, hq)))
        if near <= 0.0:
            return p
        s_page = max(sum(c[k] * f[k] for k in range(3))
                     for c in _box_corners(p, half, q))
        s_hand = None
        for sd in sides:
            for c, hh, hq in hero_hand_boxes(t, sd):
                for v in _box_corners(c, hh, hq):
                    s = sum(v[k] * f[k] for k in range(3))
                    if s_hand is None or s < s_hand:
                        s_hand = s
        if s_page <= s_hand - gap:
            return p
        shift = (s_page - (s_hand - gap)) * near * w
        return [p[k] - f[k] * shift for k in range(3)]
    WINDOW_PT = [0.02, 0.62, 0.36]
    flight("ansUp", a_hand(8.20, 1), WINDOW_PT, 8.16, 8.74, arc=0.05)
    if os.environ.get("POINT_PROBE"):
        # Where the point lands, frame by frame, against the film's own boxes,
        # and how the hand itself reads there: the two fingers' projected boxes,
        # each one's width across the point line, the separation between their
        # centre lines and the clear gap between their silhouettes, and the
        # perpendicular distance from the ink box's centre to the index's own
        # axis - the number that says whether the hand points or merely stands
        # next to the address. Build-time only: nothing is printed unless the
        # variable is set. Read from the same boxes the rig is keyed from.
        for _t in (float(c) for c in os.environ["POINT_PROBE"].split(",")):
            _hb = hero_hand_boxes(_t, -1)
            (_ci, _hi, _qi) = _hb[POINT_BOX]
            (_cm, _hm, _qm) = _hb[3 - POINT_BOX]
            _h = a_hand(_t, -1)
            _v = s6_view(_h, _t)
            _ev = s6_view(a_elbow(_t, -1), _t)
            _hc = s6_view(HEAD_ORIGIN, _t)
            _hr = HEAD_R * LAY["assist"]["scale"] * CAM["lens"] * max(res) / 36.0 / _hc[2]
            _bv = s6_view(bead_pt(_t), _t)
            _vi, _vm = s6_view(_ci, _t), s6_view(_cm, _t)
            # The screen frame of the index's own axis, read off the finger:
            # along it, and across it. Everything below is measured in it, so
            # the widths are widths and the aim is the box's distance from the
            # finger's centre line rather than from anything I chose.
            _ax = quat_rot(_qi, [0.0, -1.0, 0.0])
            _av = s6_view([_ci[i] + _ax[i] for i in range(3)], _t)
            _dx, _dy = _av[0] - _vi[0], _av[1] - _vi[1]
            _nn = math.hypot(_dx, _dy) or 1.0
            _px, _py = -_dy / _nn, _dx / _nn

            def _corners(c, half, q):
                return [s6_view(v, _t) for v in _box_corners(c, half, q)]

            def _across(c, half, q):
                s = [v[0] * _px + v[1] * _py for v in _corners(c, half, q)]
                return max(s) - min(s)

            def _pbox(c, half, q):
                cs = _corners(c, half, q)
                return (min(v[0] for v in cs), min(v[1] for v in cs),
                        max(v[0] for v in cs), max(v[1] for v in cs))

            _wi = _across(_ci, _hi, _qi)
            _wm = _across(_cm, _hm, _qm)
            _sep = abs((_vm[0] - _vi[0]) * _px + (_vm[1] - _vi[1]) * _py)
            _aimpx = abs((ADDR_C[0] - _vi[0]) * _px + (ADDR_C[1] - _vi[1]) * _py)
            # and what the same box is from the PALM's centre line: the
            # correction the index costs, and the reason the aim is solved from
            # the jaw rather than from the hand
            _paimpx = abs((ADDR_C[0] - _v[0]) * _px + (ADDR_C[1] - _v[1]) * _py)
            _tip = [_ci[i] - _hi[1] * quat_rot(_qi, [0.0, 1.0, 0.0])[i]
                    for i in range(3)]
            _tv = s6_view(_tip, _t)
            _dh = (math.hypot(_tv[0] - _hc[0], _tv[1] - _hc[1]) - _hr)

            def _gap(box, x, y):
                return math.hypot(max(box[0] - x, 0, x - box[2]),
                                  max(box[1] - y, 0, y - box[3]))
            _da = _gap(ADDR, _tv[0], _tv[1])
            _bi, _bm = _pbox(_ci, _hi, _qi), _pbox(_cm, _hm, _qm)
            print("t=%.2f hand=(%.0f,%.0f) d=%.2f idx=(%.0f,%.0f,%.0f,%.0f) w=%.1f"
                  "  mid=(%.0f,%.0f,%.0f,%.0f) w=%.1f  sep=%.1f gap=%.1f"
                  "  aim=%.1f palm=%.1f  tip=(%.0f,%.0f) tip->ink=%.0f head=%.0f"
                  "  elbow=(%.0f,%.0f) bead=(%.0f,%.0f)"
                  % (_t, _v[0], _v[1], _v[2],
                     _bi[0], _bi[1], _bi[2], _bi[3], _wi,
                     _bm[0], _bm[1], _bm[2], _bm[3], _wm,
                     _sep, _sep - 0.5 * (_wi + _wm), _aimpx, _paimpx,
                     _tv[0], _tv[1], _da, _dh,
                     _ev[0], _ev[1], _bv[0], _bv[1]),
                  file=sys.stderr)
        sys.exit(0)
    if os.environ.get("POINT_SOLVE"):
        _g = [-0.90, 0.0, -0.55]
        for _spec in os.environ["POINT_SOLVE"].split(";"):
            _t, _sx, _sy, _ed = (float(c) for c in _spec.split(","))
            _g, _v = solve_point(_t, _sx, _sy, math.radians(_ed), _g)
            print("solve t=%.2f target=(%.0f,%.0f) -> pitch=%.4f yaw=%.4f "
                  "elb=%.4f (deg %.1f %.1f %.1f) got=(%.1f,%.1f) d=%.2f"
                  % (_t, _sx, _sy, _g[0], _g[1], _g[2],
                     math.degrees(_g[0]), math.degrees(_g[1]),
                     math.degrees(_g[2]), _v[0], _v[1], _v[2]),
                  file=sys.stderr)
        sys.exit(0)
    LINK_W, LINK_W1 = 0.0085, 0.0046
    LINK_LUM = 2.10
    LINK_THREAD = 0.22
    LINK_DRAW = 3.04
    LINK_FIRINGS = ((3.40, 4.75), (6.36, 7.55))
    LINK_END = 7.72
    LINK_RETRACT = 0.28
    LINK_RISE, LINK_FALL = 0.18, 0.20
    LINK_PACKETS = ((3.04, 3.42), (6.24, 6.62))
    LINK_PACKET_R = 0.010
    def panel_link(name, mat, bead_fn, bow):
        """Two filaments between the hero's antenna bead and the film's chat window.

        The window is DOM and does not move with the plate, so its bottom-left
        corner is turned into a world point through screen_world at every frame
        the link is live; the bead end is the hero's own bead. The link is a
        screen-space object resolved into the room, not a wire drawn in 2D.
        """
        p0 = corner_world(LINK_FIRINGS[0][0])
        p1 = bead_fn(LINK_FIRINGS[0][0])
        length_ref = math.dist(p0, p1)
        n = grow_arc(name, p0, p1, bow, LINK_W, mat,
                     cam=cam_at(LINK_FIRINGS[0][0]), seg=0.05,
                     width_end=LINK_W1)
        n["scale"] = [1.0, 1.0, 1.0]
        nodes.append(n)
        nodes.append(sphere(f"{name}Spark", LINK_PACKET_R, p0, LINK_PACKET,
                            segments=12, rings=8))
        def presence(t):
            """0..1 - how much of the line exists."""
            if t <= LINK_DRAW:
                return 0.0
            if t < LINK_FIRINGS[0][0]:
                u = (t - LINK_DRAW) / (LINK_FIRINGS[0][0] - LINK_DRAW)
                return 0.5 - 0.5 * math.cos(math.pi * u)
            if t < LINK_END:
                return 1.0
            if t >= LINK_END + LINK_RETRACT:
                return 0.0
            u = (t - LINK_END) / LINK_RETRACT
            return 1.0 - u * u * (3.0 - 2.0 * u)
        def travel(t):
            """Where the spark is along the arc, 0..1, and its own fade."""
            for a, b in LINK_PACKETS:
                if a <= t <= b:
                    u = (t - a) / (b - a)
                    e = 0.5 - 0.5 * math.cos(math.pi * u)
                    g = min(smoothstep(0.0, 0.10, t - a),
                            smoothstep(0.0, 0.06, b - t))
                    return e, g
            return None, 0.0
        kp, kr, ks, ksp, kss = [], [], [], [], []
        for i in range(STEPS + 1):
            t = duration * i / float(STEPS)
            q0 = corner_world(t)
            q1 = bead_fn(t)
            d = [q1[k] - q0[k] for k in range(3)]
            L = math.sqrt(sum(c * c for c in d)) or 1e-9
            kp.append([round(t, 4), [round(c, 5) for c in q0]])
            q = quat_from_basis(d, [cam_at(t)[k] - q0[k] for k in range(3)])
            kr.append([round(t, 4), [round(c, 6) for c in q]])
            p = presence(t)
            w = max(0.001, min(1.0, p * L / 0.05))
            s = max(0.001, p * L / length_ref)
            ks.append([round(t, 4), [round(w, 5), round(s, 5), round(w, 5)]])
            u, g = travel(t)
            if u is None:
                ksp.append([round(t, 4), [round(c, 5) for c in q0]])
                kss.append([round(t, 4), [0.001, 0.001, 0.001]])
            else:
                loc = [bow * math.sin(math.pi * u), L * u, 0.0]
                wd = quat_rot(q, loc)
                ksp.append([round(t, 4), [round(q0[k] + wd[k], 5)
                                          for k in range(3)]])
                kss.append([round(t, 4), [round(g, 4)] * 3])
        anim.append({"tracks": [{"path": ["nodes", name, "translation"],
                                 "keys": kp, "interpolation": "LINEAR"}]})
        anim.append({"tracks": [{"path": ["nodes", name, "rotation"],
                                 "keys": kr, "interpolation": "LINEAR"}]})
        anim.append({"tracks": [{"path": ["nodes", name, "scale"],
                                 "keys": ks, "interpolation": "LINEAR"}]})
        anim.append({"tracks": [{"path": ["nodes", f"{name}Spark", "translation"],
                                 "keys": ksp, "interpolation": "LINEAR"}]})
        anim.append({"tracks": [{"path": ["nodes", f"{name}Spark", "scale"],
                                 "keys": kss, "interpolation": "LINEAR"}]})
        def level(t):
            lv = LINK_THREAD if t >= LINK_DRAW else 0.0
            for a, b in LINK_FIRINGS:
                if a - LINK_RISE <= t <= b + LINK_FALL:
                    up = smoothstep(a - LINK_RISE, a, t)
                    dn = 1.0 - smoothstep(b, b + LINK_FALL, t)
                    lv = max(lv, LINK_THREAD
                             + (1.0 - LINK_THREAD) * min(up, dn))
            return lv
        def lum(f, t):
            if t < LINK_DRAW or t > LINK_END + LINK_RETRACT + 0.02:
                return 0.0
            d = smoothstep(LINK_DRAW, LINK_DRAW + 0.10, t)
            e = 1.0 - smoothstep(LINK_END, LINK_END + 0.30, t)
            return LINK_LUM * level(t) * d * e
        anim.append(track_mat(mat, lum, duration, steps=STEPS, interp="LINEAR"))
    BEAD_Y = BENCH_TOP + (HEAD_Y + 0.252) * LAY["assist"]["scale"]
    def link_pt(t):
        return bead_pt(t)
    def tip_lum(f, t):
        v = 3.60
        for t0 in (3.42, 6.62):
            d = t - t0
            if -0.06 < d < 0.90:
                v += 2.55 * (smoothstep(-0.06, 0.06, d)
                             * (1.0 - smoothstep(0.24, 0.86, d)))
        return v
    anim.append(track_mat("ASSIST_TIP", tip_lum, duration, steps=STEPS,
                          interp="LINEAR"))
    BLINKS = {
        "assistHead": (1.32, 4.58, 7.04, 10.92, 14.26, 17.86, 20.34, 27.94, 31.42),
        "head_docs":  (0.94, 3.24, 5.86, 8.72, 12.14, 15.78, 19.36, 27.62, 30.58),
        "head_code":  (1.66, 4.34, 7.58, 11.44, 14.88, 18.62, 20.88, 28.12, 31.86),
        "head_media": (2.08, 5.12, 8.14, 11.92, 15.16, 19.92, 27.34, 30.12),
        "head_net":   (1.12, 3.88, 6.92, 10.42, 13.94, 17.44, 20.66, 27.68, 31.08),
    }
    # The hero's face moves by its own numbers, read off the face spec so the rig
    # and the tracks cannot drift apart: his smile is nearly twice the lift of a
    # station's and starts from a mouth that is already curved, his brows lift
    # twice as far and more slowly, and his blink closes for two frames out of
    # five instead of two out of four, which is the difference between a blink
    # and a flicker at 30 fps.
    _ms = hero_face["mouth_side"]
    _mc = hero_face["mouth"]
    HERO_SMILE = dict(lift=0.006, ang=0.32, rise=0.30, hold=0.60, fall=0.40,
                      rest=(_ms[1][1], _ms[1][2]), x=_ms[1][0], z=_ms[1][2],
                      rest_ang=_ms[4], half=_ms[0][0] * 0.5, hinge=True,
                      skull=_ms[0][2],
                      centre=(_mc[1][0], _mc[1][1], _mc[0][2]))
    _br = hero_face["brow"]
    HERO_BROW = dict(lift=0.009, ang=-0.16, rise=0.16, hold=0.44, fall=0.32,
                     at=_br[1], yaw=_br[4], skull=_br[0][2])
    HERO_BLINK = dict(dur=0.18, closed=0.10)
    for head_name, times in BLINKS.items():
        hero = head_name == "assistHead"
        # The parts a blink scales: the hero has ONE node per eye, the assembly
        # that carries the ring and the lens; a station has three (eye, pupil,
        # spark).
        parts = ("Eye",) if (hero and hero_face.get("eye_parts")) \
            else ("Eye", "Pupil", "Spark")
        for side in (-1, 1):
            for part in parts:
                kw = HERO_BLINK if hero else {}
                if hero and part == "Spark":
                    # A closed eye does not carry a catchlight: the spark is
                    # squashed to 2 % of its height, not removed - it still shows
                    # as a bright dash on the shut lid, which is one of the
                    # reasons the hero has no spark at all.
                    kw = dict(kw, closed=0.02)
                anim.append(blink(f"{head_name}{part}{side}", times, **kw))
    SMILES = {
        "assistHead": (3.52, 6.70, 28.42),
        "head_docs": (4.60, 13.20),
        "head_code": (9.70, 19.00),
        "head_media": (6.00, 15.60),
        "head_net": (3.90, 18.00),
    }
    for head_name, events in SMILES.items():
        kw = HERO_SMILE if head_name == "assistHead" else {}
        anim.extend(smile_bend(head_name, events, duration=duration,
                               steps=STEPS, **kw))
    BROW_EVENTS = {
        "assistHead": (2.10, 3.56, 6.74, 28.46),
        "head_docs":  (4.64, 13.24),
        "head_code":  (9.74, 19.04),
        "head_media": (6.04, 15.64),
        "head_net":   (3.94, 18.04),
    }
    for head_name, events in BROW_EVENTS.items():
        kind = head_name.replace("head_", "").replace("assistHead", "assist")
        kw = HERO_BROW if head_name == "assistHead" else {}
        anim.extend(brow_raise(head_name, events,
                               tilt=BROW_TILT.get(kind, 0.0),
                               duration=duration, steps=STEPS, **kw))
    for side in (-1, 1):
        arm_name, parts = aarms[side]
        ja, jb = [], []
        for i in range(STEPS + 1):
            t = duration * i / float(STEPS)
            g = grip(t, side)
            spread = spread_of(t, side, g)
            hs, hy, hz = s3_hook(t) if side < 0 else (0.0, 0.0, 0.0)
            h4s, h4y, h4z = s4_hook(t, side)
            if h4s > hs:
                hs, hy, hz = h4s, h4y, h4z
            jy = -0.014 - 0.003 * g
            if hs > 0.0:
                jy = (1.0 - hs) * jy + hs * hy
            # Two fingers, always: the pair slides along the palm (x) and closes
            # over what the hand holds (y, z). No scale track, because no pose
            # has the right to resize a finger, and no retraction, because a
            # hand that hides one of its two fingers is not a hand in this film.
            ja.append([round(t, 4), [round(-spread, 5), round(jy, 5), round(hz, 5)]])
            jb.append([round(t, 4), [round(spread, 5), round(jy, 5), round(hz, 5)]])
        anim.append({"tracks": [{"path": ["nodes", parts["jaw"][0], "translation"],
                                 "keys": ja, "interpolation": "LINEAR"}]})
        anim.append({"tracks": [{"path": ["nodes", parts["jaw"][1], "translation"],
                                 "keys": jb, "interpolation": "LINEAR"}]})
    DOCS_HAND = [LAY["place"]["docs"][0] + 0.16, BENCH_TOP + 0.46,
                 LAY["place"]["docs"][2] + 0.08]
    back = sheet("assistBack", [0.135, 0.175], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0],
                 title=True)
    brand_sheet(back, [0.135, 0.175])
    back["rotation"] = {"euler": [round(1.15, 5), round(-0.12, 5), 0.0]}
    nodes.append(back)
    S3_PX = (816, 590) if layout == "landscape" else (420, 880)
    S3_LEG = 0.58 if layout == "landscape" else 1.00
    S3_END = 14.30 if layout == "landscape" else 14.70
    S3_CARD_PT = screen_world(S3_PX[0], S3_PX[1], cam_at(13.5), CAM["target"],
                              CAM["lens"], res[0], res[1], 6.6)
    S3_T0 = 11.00
    S3_RISE0 = 13.22
    S3_PAGE_OFF = [0.0, 0.0455, 0.0434]
    S3_PAGE_Q = quat_from_euler([math.pi / 2.0, 0.0, 0.0])
    S3_R0 = [1.15, -0.12, 0.0]
    _r0q = quat_from_euler(S3_R0)
    def s3_held(t):
        """World position and quaternion of the report while it is in the
        hand: the hand's own frame plus one constant."""
        h = a_hand(t, -1)
        q = a_frame(t, -1)
        off = quat_rot(q, S3_PAGE_OFF)
        return [h[k] + off[k] for k in range(3)], quat_mul(q, S3_PAGE_Q)
    _held_end, _q_end = s3_held(S3_RISE0)
    kb2, ks2, kr2 = [], [], []
    _prev_e = None
    for i in range(STEPS + 1):
        t = duration * i / float(STEPS)
        h = a_hand(t, -1)
        held, held_q = s3_held(t)
        if t < 10.05:
            p = list(DOCS_HAND)
            sc = 0.001
        elif t <= 11.00:
            u = (t - 10.05) / 0.95
            u = u * u * (3 - 2 * u)
            _v = 1.0 - u
            _c1 = [DOCS_HAND[j] + 0.34 * (held[j] - DOCS_HAND[j])
                   + (0.0, 0.10, 0.10)[j] for j in range(3)]
            _c2 = [DOCS_HAND[j] + 0.86 * (held[j] - DOCS_HAND[j])
                   + (0.0, 0.05, 0.12)[j] for j in range(3)]
            if layout == "portrait":
                _c1[0] = -0.45
                _c2[0] = -0.95
            p = [(_v ** 3) * DOCS_HAND[j] + 3 * (_v ** 2) * u * _c1[j]
                 + 3 * _v * (u ** 2) * _c2[j] + (u ** 3) * held[j]
                 for j in range(3)]
            _n = quat_rot(a_frame(t, -1), [0.0, 0.0, 1.0])
            _bow = (0.40 if layout == "portrait" else 0.34) * math.sin(math.pi * u)
            p = [p[j] + _n[j] * _bow for j in range(3)]
            u = min(1.0, (t - 10.05) / 0.95)
            sc = max(0.001, min(1.0, u * 3.0))
        elif t <= S3_RISE0:
            p = held
            sc = 1.0
        elif t <= S3_RISE0 + S3_LEG:
            u = (t - S3_RISE0) / S3_LEG
            u = u * u * (3 - 2 * u)
            _c3 = [_held_end[0], _held_end[1] + 0.30, _held_end[2] + 0.22]
            _v3 = 1.0 - u
            p = [(_v3 ** 2) * _held_end[j] + 2 * _v3 * u * _c3[j]
                 + (u ** 2) * S3_CARD_PT[j] for j in range(3)]
            p[2] += (0.16 if layout == "landscape" else 0.30) * math.sin(math.pi * u)
            p[1] += 0.030 * math.sin(math.pi * u)
            if layout == "portrait":
                p[0] -= 0.11 * math.sin(math.pi * u)
            _uu = (t - S3_RISE0) / S3_LEG
            p[1] -= 0.030 * math.sin(math.pi * min(1.0, _uu * 2.2))
            sc = 1.0
        elif t <= S3_END:
            p = list(S3_CARD_PT)
            u = (t - S3_RISE0 - S3_LEG) / (S3_END - S3_RISE0 - S3_LEG)
            sc = 1.0 - 0.999 * (u * u * (3 - 2 * u))
        else:
            p = list(DOCS_HAND)
            sc = 0.001
        kb2.append([round(t, 4), [round(c, 5) for c in p]])
        ks2.append([round(t, 4), [round(sc, 4)] * 3])
        if t <= 11.00:
            w = 0.0 if t <= 10.05 else smoothstep(10.05, 11.00, t)
            q = _slerp(_r0q, held_q, w)
        elif t <= S3_RISE0:
            q = held_q
        else:
            q = _q_end
        e = euler_from_quat(q)
        e = [(c + math.pi) % (2.0 * math.pi) - math.pi for c in e]
        if _prev_e is not None:
            e = [c + 2.0 * math.pi * round((_prev_e[k] - c) / (2.0 * math.pi))
                 for k, c in enumerate(e)]
        _prev_e = e
        kr2.append([round(t, 4), {"euler": [round(c, 5) for c in e]}])
    anim.append({"tracks": [{"path": ["nodes", "assistBack", "translation"],
                             "keys": kb2, "interpolation": "LINEAR"}]})
    anim.append({"tracks": [{"path": ["nodes", "assistBack", "scale"],
                             "keys": ks2, "interpolation": "LINEAR"}]})
    anim.append({"tracks": [{"path": ["nodes", "assistBack", "rotation"],
                             "keys": kr2, "interpolation": "LINEAR"}]})
    # The top sheet sits on the pile at PILE_TOP, the same place the documents
    # station's stack has always had, and it is where the s6 beat is now
    # authored from (see below).
    if layout == "portrait":
        DOCS_TRAY = [PLACED["docs"][i] +
                     rot_y([0.100, 0.075, 0.225], yaws["docs"])[i]
                     for i in range(3)]
        S6_PARK = [PLACED["docs"][i] +
                   rot_y([PILE_X, PILE_TOP + 0.009, PILE_Z], yaws["docs"])[i]
                   for i in range(3)]
    else:
        DOCS_TRAY = docs_world([0.100, 0.075, 0.225])
        S6_PARK = [PLACED["docs"][i] +
                   rot_y([PILE_X, PILE_TOP + 0.009, PILE_Z], yaws["docs"])[i]
                   for i in range(3)]
    s6_page = sheet("s6Page", [0.160, 0.210], S6_PARK,
                    [0.0, 0.0, 0.0])
    s6_page["rotation"] = [0.0, 0.0, 0.0, 1.0]
    brand_sheet(s6_page, [0.160, 0.210], seal=True)
    if layout == "portrait":
        _swap = (("SealF", S6_SEAL_P), ("SealB", S6_SEAL_P),
                 ("HeadTF", S6_HEAD_P), ("HeadTB", S6_HEAD_P),
                 ("EdgeTF", S6_EDGE_P), ("EdgeTB", S6_EDGE_P),
                 ("Plate", S6_PAPER_P), ("HeadB", S6_TEXT_P),
                 ("Head", S6_TEXT_P))
        for _ch in s6_page["children"]:
            for _suf, _mat in _swap:
                if _ch["name"].endswith(_suf):
                    _ch["materials"] = [_mat]
                    break
            else:
                if "Line" in _ch["name"]:
                    _ch["materials"] = [S6_TEXT_P]
    s6_page["scale"] = [1.0, 1.0, 1.0]
    nodes.append(s6_page)
    # THE SHEET STAYS ON THE PILE. It is the documents station's top sheet from
    # the first frame to the last: it is never gripped, never thrown, never in
    # the hero's hands, and nothing about it waits for the film. It keeps the
    # exact pose it has always had on the pile - the same 8 degrees of tilt and
    # the same slow turn with the drifting camera - so the station's silhouette
    # before the hand-over is untouched. The hero points at the address instead.
    def s6_pile_q(t):
        """The top sheet's pose on the pile: the pile's own 8 degrees of tilt,
        facing the camera as it drifts. The same expression the sheet used
        before it was ever lifted, so the stack looks exactly as it did."""
        cd = norm([cam_at(t)[k] - S6_PARK[k] for k in range(3)])
        n = norm([cd[0], cd[1] + 8.0, cd[2]])
        _cup = cam_basis(cam_at(t), CAM["target"])[2]
        return quat_from_basis(n, [-_cup[0], -_cup[1], -_cup[2]])
    kp, kr = [], []
    for i in range(STEPS + 1):
        t = duration * i / float(STEPS)
        kp.append([round(t, 4), [round(c, 5) for c in S6_PARK]])
        kr.append([round(t, 4), [round(c, 6) for c in s6_pile_q(t)]])
    anim.append({"tracks": [{"path": ["nodes", "s6Page", "translation"],
                             "keys": kp, "interpolation": "LINEAR"}]})
    anim.append({"tracks": [{"path": ["nodes", "s6Page", "rotation"],
                             "keys": kr, "interpolation": "LINEAR"}]})
    anim.append({"tracks": [{"path": ["nodes", "s6Page", "scale"],
                             "keys": [[round(duration * i / float(STEPS), 4),
                                       [1.0, 1.0, 1.0]]
                                      for i in range(STEPS + 1)],
                             "interpolation": "LINEAR"}]})
    S2_LIFT = (2.86, 3.10)
    S2_FLY = (3.10, 3.90)
    S2_REL = 4.44
    S2_ARR = 5.02
    S2_SC0, S2_SC1 = 4.90, 5.02
    S2_TRAY_LOCAL = [0.300, 0.1540, 0.150]
    S2_TRAY = [PLACED["docs"][i] + rot_y(S2_TRAY_LOCAL, yaws["docs"])[i]
               for i in range(3)]
    s2_slip = sheet("s2Slip", [0.128, 0.092], S2_TRAY, [0.0, 0.0, 0.0])
    s2_slip["rotation"] = [0.0, 0.0, 0.0, 1.0]
    for ch in s2_slip["children"]:
        if ch["name"].endswith("Edge"):
            ch["materials"] = [PAGE_EDGE_TEAL]
    nodes.append(s2_slip)
    def s2_palm(t):
        """Where the slip sits while it is held: on the open left palm."""
        h = a_hand(t, -1)
        return [h[0], h[1] + 0.018, h[2] + 0.320]
    _s2p = s2_palm(S2_FLY[1])
    _s2a = LAY.get("s2_slip_arc", 1.0)
    _s2z = 0.30 * _s2a if layout == "landscape" else 0.62 * _s2a
    _s2m = [_s2p[0] + (S2_TRAY[0] - _s2p[0]) * 0.5,
            max(_s2p[1], S2_TRAY[1]) + 0.14 * _s2a,
            max(_s2p[2], S2_TRAY[2]) + _s2z]
    _s2P0 = project_px(s2_palm(S2_REL), cam_at(S2_REL), CAM["target"],
                       CAM["lens"], res[0], res[1])
    _s2D0 = _s2P0[2]
    _s2D1 = 7.54 if layout == "landscape" else 5.24
    _s2PATH = ([(S2_REL, _s2P0[0], _s2P0[1]), (4.58, 790.0, 750.0),
                (4.72, 806.0, 640.0), (4.86, 850.0, 556.0),
                (S2_ARR, 890.0, 480.0)] if layout == "landscape" else
               [(S2_REL, _s2P0[0], _s2P0[1]), (4.58, 248.0, 1290.0),
                (4.72, 320.0, 1170.0), (4.86, 470.0, 1080.0),
                (S2_ARR, 549.0, 985.0)])
    _s2IN = screen_world(_s2PATH[-1][1], _s2PATH[-1][2], cam_at(S2_ARR),
                         CAM["target"], CAM["lens"], res[0], res[1], _s2D1)
    kp, kr, ks, k_s6s = [], [], [], []
    for i in range(STEPS + 1):
        t = duration * i / float(STEPS)
        yaw = 0.0
        if t <= S2_LIFT[0]:
            p = list(S2_TRAY)
            tilt = 0.28
        elif t <= S2_LIFT[1]:
            u = (t - S2_LIFT[0]) / (S2_LIFT[1] - S2_LIFT[0])
            e = math.sin(0.5 * math.pi * u) ** 2
            p = [S2_TRAY[0], S2_TRAY[1] + 0.006 * e, S2_TRAY[2]]
            yaw = 0.07 * e
            tilt = 0.28 - 0.10 * e
        elif t <= S2_FLY[1]:
            u = (t - S2_FLY[0]) / (S2_FLY[1] - S2_FLY[0])
            u = u * u * (3.0 - 2.0 * u)
            b = s2_palm(t)
            p = [(1 - u) ** 2 * S2_TRAY[k] + 2 * (1 - u) * u * _s2m[k]
                 + u ** 2 * b[k] for k in range(3)]
            yaw = 0.07 * (1.0 - u)
            tilt = 0.18 + 0.20 * u
        elif t <= S2_REL:
            p = s2_palm(t)
            tilt = 0.38
        elif t <= S2_ARR:
            du = (t - S2_REL) / (S2_ARR - S2_REL)
            _ta, _tb = 0.16, 0.24
            _den = 1.0 - 0.5 * (_ta + _tb)
            if du < _ta:
                dv = 0.5 * du * du / _ta / _den
            elif du <= 1.0 - _tb:
                dv = (du - 0.5 * _ta) / _den
            else:
                _e = 1.0 - du
                dv = 1.0 - 0.5 * _e * _e / _tb / _den
            tv = S2_REL + (S2_ARR - S2_REL) * dv
            sx = kf_c1(tv, [(k[0], k[1]) for k in _s2PATH], loop=False)
            sy = kf_c1(tv, [(k[0], k[2]) for k in _s2PATH], loop=False)
            p = screen_world(sx, sy, cam_at(t), CAM["target"], CAM["lens"],
                             res[0], res[1], _s2D0 + (_s2D1 - _s2D0) * dv)
            tilt = 0.38 - 0.12 * dv
        else:
            p = list(_s2IN)
            tilt = 0.26
        if t <= S2_SC0:
            _s2c = 1.0
        else:
            _su = min(1.0, (t - S2_SC0) / (S2_SC1 - S2_SC0))
            _s2c = max(0.001, 1.0 - _su * _su * (3.0 - 2.0 * _su))
        cd = norm([cam_at(t)[k] - p[k] for k in range(3)])
        n = norm([cd[0] + yaw * cd[2], cd[1] + tilt, cd[2] - yaw * cd[0]])
        kr.append([round(t, 4), [round(c, 6) for c in
                                 quat_from_basis(n, [0.0, -1.0, 0.0])]])
        # NO clear_of_hand ON THE SLIP. The push exists to keep a held prop in
        # front of the hand, but this slip sits a fixed 0.32 m in front of the
        # palm for the whole time it is held, so the push never fired there. It
        # fired only twice, in the two flights, where it shoved the slip 0.36 m
        # sideways inside one frame (at 3.47 s) and 0.26 m inside another (at
        # 4.60 s) and let go again - a stutter in both cuts.
        kp.append([round(t, 4), [round(c, 5) for c in p]])
        ks.append([round(t, 4), [round(_s2c, 5)] * 3])
    anim.append({"tracks": [{"path": ["nodes", "s2Slip", "translation"],
                             "keys": kp, "interpolation": "LINEAR"}]})
    anim.append({"tracks": [{"path": ["nodes", "s2Slip", "rotation"],
                             "keys": kr, "interpolation": "LINEAR"}]})
    anim.append({"tracks": [{"path": ["nodes", "s2Slip", "scale"],
                             "keys": ks, "interpolation": "LINEAR"}]})
    S4_Q_PAGE = quat_from_euler([math.pi / 2.0, 0.0, 0.0])
    S4_RISE = {"landscape": 0.62, "portrait": 0.67}[layout]
    # THE ARC EACH OBJECT FLIES, in the station's own frame: the first control
    # point off the launch (dx per side, dy, dz) and the second one before the
    # palm. The first control point decides where the object leaves its station,
    # and the check page used to leave it *outward* (+0.06 side) - straight into
    # the sheet the documents worker is holding up and through the worker's own
    # head. It leaves inward now, toward the hero it is going to, which is both
    # the shorter way and the only one with air in it: the page swings past the
    # worker's left shoulder instead of through its face.
    S4_ARC = {
        "check":    (-0.74, 0.26, 0.30, 0.26, 0.10, 0.34),
        "code":     (0.06, 0.28, 0.22, 0.16, 0.10, 0.34),
        "research": (0.06, 0.28, 0.22, 0.16, 0.10, 0.34),
    }
    S4_OBJ = {}
    for (kind, st, t_launch, t_land, t_rel, t_gone) in S4_PLAN:
        side = s4_side(st)
        size = S4_SIZE[kind]
        off = [0.0, -0.042 + 0.5 * size[1], S4_OFF_Z[kind]]
        nm = "s4" + kind.capitalize()
        P0 = [PLACED[st][0], BENCH_TOP + 0.10, PLACED[st][2] - 0.50]
        if kind == "code":
            nodes.append(code_window(nm, size, P0))
        else:
            nodes.append(work_document(nm, size, P0, kind))
        def held(t, side=side, off=off):
            """World position and quaternion while it is in the hand: the hand's
            own frame plus one constant - the same rule the s3 page and the s6
            report follow, so the object cannot drift off the palm."""
            h = a_hand(t, side)
            q = a_frame(t, side)
            o = quat_rot(q, off)
            return [h[i] + o[i] for i in range(3)], quat_mul(q, S4_Q_PAGE)
        P3, q3 = held(t_land)
        P4, q4 = held(t_rel)
        _arc = S4_ARC[kind]
        P1 = [P0[0] + _arc[0] * side, P0[1] + _arc[1], P0[2] + _arc[2]]
        P2 = [P3[0] + _arc[3] * side, P3[1] + _arc[4], P3[2] + _arc[5]]
        PU = [P4[0] + 0.05 * side, P4[1] + S4_RISE, P4[2] - 0.02]
        U1 = [P4[0] + 0.02 * side, P4[1] + 0.17, P4[2]]
        U2 = [PU[0], PU[1] - 0.15, PU[2]]
        q_up = quat_from_euler([math.pi / 2.0, 0.10 * side, 0.0])
        S4_OBJ[kind] = (P0, P3, P4, PU)
        kp, kr, ks = [], [], []
        for i in range(STEPS + 1):
            t = duration * i / float(STEPS)
            if t <= t_launch:
                p = list(P0)
                q = S4_Q_PAGE
            elif t <= t_land:
                u = (t - t_launch) / (t_land - t_launch)
                u = u * u * (3.0 - 2.0 * u)
                v = 1.0 - u
                p = [v * v * v * P0[k] + 3.0 * v * v * u * P1[k]
                     + 3.0 * v * u * u * P2[k] + u * u * u * P3[k]
                     for k in range(3)]
                q = _slerp(S4_Q_PAGE, q3, u)
            elif t <= t_rel:
                p, q = held(t)
            elif t <= t_gone:
                u = (t - t_rel) / (t_gone - t_rel)
                u = 1.0 - (1.0 - u) ** 2
                v = 1.0 - u
                p = [v * v * v * P4[k] + 3.0 * v * v * u * U1[k]
                     + 3.0 * v * u * u * U2[k] + u * u * u * PU[k]
                     for k in range(3)]
                q = _slerp(q4, q_up, min(1.0, u * 1.6))
            else:
                p = list(PU)
                q = q_up
            kp.append([round(t, 4), [round(c, 5) for c in p]])
            kr.append([round(t, 4), [round(c, 6) for c in q]])
            sc = (smoothstep(t_launch - 0.06, t_launch + 0.14, t)
                  * (1.0 - smoothstep(t_gone - 0.30, t_gone, t)))
            ks.append([round(t, 4), [max(0.001, sc)] * 3])
        anim.append({"tracks": [{"path": ["nodes", nm, "translation"],
                                 "keys": kp, "interpolation": "LINEAR"}]})
        anim.append({"tracks": [{"path": ["nodes", nm, "rotation"],
                                 "keys": limit_rot(kr, 0.20),
                                 "interpolation": "LINEAR"}]})
        anim.append({"tracks": [{"path": ["nodes", nm, "scale"],
                                 "keys": ks, "interpolation": "LINEAR"}]})
    _net_links_look = LOOK["net"]
    # THE INTEGRATIONS WORKER NO LONGER TURNS TO THE PAGE. Its head turn in s6
    # existed only to follow the sheet across the row; with the sheet on the
    # pile there is nothing crossing to watch, and a head that turns to nothing
    # is worse than a head that keeps its own work in view.
    LOOK["net"] = _net_links_look
    kh = []
    for i in range(STEPS + 1):
        t = duration * i / float(STEPS)
        p, y, r = head_pose(t)
        kh.append([round(t, 4), {"euler": [round(p, 5), round(y, 5),
                                           round(r, 5)]}])
    # The hero's head is keyed straight from his look poses, so it needs the
    # same speed guard the stations' heads get: at 18.77 s it turned 12.8 deg
    # in one frame while taking a new target.
    kh = limit_rot(kh, MAX_HEAD_STEP)
    anim.append({"tracks": [{"path": ["nodes", "assistHead", "rotation"],
                             "keys": kh, "interpolation": "LINEAR"}]})
    kb, kr2 = [], []
    # Sampled at the frame rate, not a quarter of it: a body keyed at 10 fps
    # steps once every three frames, which is a stair, not a weight shift.
    for i in range(STEPS + 1):
        t = duration * i / float(STEPS)
        bobv = (0.006 * math.sin(2 * math.pi * t / 9.7)
                + 0.0035 * math.sin(2 * math.pi * t / 3.6 + 1.1)
                - 0.004 * math.sin(2 * math.pi * t / 6.1 + 0.3))
        leanv = (0.035 * math.sin(2 * math.pi * t / 13.3 + 0.4)
                 + 0.026 * math.sin(2 * math.pi * t / 6.4 + 2.2))
        kb.append([round(t, 4), [0.0, round(bobv, 5), 0.0]])
        kr2.append([round(t, 4), {"euler": [0.0, 0.0, round(leanv, 5)]}])
    anim.append({"tracks": [{"path": ["nodes", "assistBody", "translation"],
                             "keys": kb, "interpolation": "LINEAR"}]})
    anim.append({"tracks": [{"path": ["nodes", "assistBody", "rotation"],
                             "keys": kr2, "interpolation": "LINEAR"}]})
    # The glance is already in every LOOK: it is composed station by station,
    # before that station's body follows it (see with_glance above).
    for kind_, u0, u1 in FEED_PLAN:
        ARRIVALS[kind_].extend((u0, u1))
    for x, kind in stations:
        m = mark()
        emit_body(kind, BODY[kind])
        emit_head(kind, BODY[kind], LOOK[kind])
        place(kind, m)
    rigs = [("docs", 1, rig_docs_r), ("docs", -1, rig_docs_l),
            ("code", 1, rig_code_r), ("code", -1, rig_code_l),
            ("media", 1, rig_media_r), ("media", -1, rig_media_l),
            ("net", 1, rig_net[1]), ("net", -1, rig_net[-1])]
    for kind, side, rig in rigs:
        if rig.clip > 0.004:
            print(f"  reach: {kind} arm {side:+d} falls short by "
                  f"{rig.clip * 1000:.0f} mm at t={rig.clip_t:.2f}")
        if rig.err > 0.0015:
            print(f"  aim: {kind} arm {side:+d} misses its target by "
                  f"{rig.err * 1000:.1f} mm at t={rig.err_t:.2f}")
    CAM = LAY["camera"]
    nodes.append({
        "type": "camera", "name": "cam",
        "translation": list(CAM["pos"]), "target": list(CAM["target"]),
        "rotation": {"euler": [0.0, 0.0, 0.0]},
        "material": {"program": "std/camera", "inputs": {
            "lens": CAM["lens"], "use_dof": True,
            "aperture_fstop": CAM.get("fstop", 2.0),
            "focus_distance": CAM["focus"]}},
    })
    cam_keys, roll_keys = [], []
    steps = STEPS
    for i in range(steps + 1):
        t = duration * i / steps
        cam_keys.append([round(t, 4), [round(c, 4) for c in cam_at(t)]])
        roll_keys.append([round(t, 4), {"euler": [0.0, 0.0, round(
            math.radians(0.22) * (0.6 * cam_layer(t, 10.7, 1.1)
                                  + 0.4 * cam_layer(t, 13.1, 0.2)),
            6)]}])
    anim.append({"tracks": [{"path": ["nodes", "cam", "translation"], "keys": cam_keys,
                             "interpolation": "LINEAR"}]})
    anim.append({"tracks": [{"path": ["nodes", "cam", "rotation"], "keys": roll_keys,
                             "interpolation": "LINEAR"}]})
    for tr in anim:
        for tk in tr["tracks"]:
            if tk["path"][-1] != "rotation":
                continue
            keys = tk["keys"]
            prev = None
            for k in keys:
                if isinstance(k[1], list) and len(k[1]) == 4:
                    if prev is not None and sum(k[1][c] * prev[c]
                                               for c in range(4)) < 0.0:
                        k[1] = [-c for c in k[1]]
                    prev = list(k[1])
                    continue
                e = k[1]["euler"] if isinstance(k[1], dict) else k[1]
                if prev is None:
                    prev = list(e)
                    continue
                for c in range(len(e)):
                    while e[c] - prev[c] > math.pi:
                        e[c] -= 2.0 * math.pi
                    while e[c] - prev[c] < -math.pi:
                        e[c] += 2.0 * math.pi
                if isinstance(k[1], dict):
                    k[1]["euler"] = e
                else:
                    k[1] = e
                prev = list(e)
    mats = {"HUB_MARK": HUB_MARK, "CORE_LAMP": CORE_LAMP,
            "CUTFLASH": CUTFLASH, "STROKE": STROKE,
            "SIGNAL_HEAD": SIGNAL_HEAD, "SIGNAL_TAIL": SIGNAL_TAIL,
            "LINK_WIRE_NEAR": LINK_WIRE_NEAR, "LINK_WIRE_FAR": LINK_WIRE_FAR,
            "LINK_UP": LINK_UP, "LINK_PACKET": LINK_PACKET,
            "S6_FILAMENT": S6_FILAMENT, "PAGE_EDGE_TEAL": PAGE_EDGE_TEAL,
            "PAGE_HEAD_TEAL": PAGE_HEAD_TEAL, "PAGE_SEAL": PAGE_SEAL,
            "S6_PAPER_P": S6_PAPER_P, "S6_TEXT_P": S6_TEXT_P,
            "S6_HEAD_P": S6_HEAD_P, "S6_EDGE_P": S6_EDGE_P,
            "S6_SEAL_P": S6_SEAL_P,
            "ASSIST_TIP": ASSIST_TIP,
            "NET_CABLE": NET_CABLE, "NET_SEAM": NET_SEAM}
    for _nm, _m in CODE_CELL_MAT.items():
        mats[_nm] = _m
    for i in range(4):
        mats[f"NET_PORT{i}"] = NET_PORT[i]
    for i in range(3):
        mats[f"NODE_LINK{i}"] = NODE_LINK[i]
    for i, m in enumerate(STAR_MATS):
        mats[f"STAR{i}"] = m
    return {
        "version": 2,
        "materials": mats,
        "nodes": nodes,
        "animation": anim,
        "composition": {
            "space": "3d",
            "view": {"program": "std/agx", "inputs": {"exposure": 0.40, "look": "punchy"}},
            "compositor": bloom_graph(res, LAY["haze"],
                                      design=LAY.get("bloom_design"),
                                      matte=(LAY.get("night_matte")
                                             if state == "night" else None)),
        },
        "render": {
            "resolution": list(res),
            "fps": fps,
            "duration": duration,
            "background": BG,
            "camera": "cam",
        },
    }
def selftest():
    import itertools
    worst = 0.0
    worst_at = None
    for side in (-1, 1):
        for sx, sy, sz in itertools.product((-2.4, 0.0, 2.4), (-0.27,), (0.07, 0.13)):
            sh = [sx, sy, sz]
            for tx, ty, tz in itertools.product(
                    (-0.30, -0.10, 0.10, 0.30), (-0.36, -0.12, 0.12), (0.16, 0.34, 0.50)):
                tgt = [sx + tx, sy + ty, sz + tz]
                e_arm, e_elbow, hand = arm_solve(sh, tgt, side)
                err = math.dist(hand, tgt)
                reach = math.dist(sh, tgt)
                if reach <= LEN_UPPER + LEN_FORE - 1e-3 and reach >= abs(LEN_UPPER - LEN_FORE) + 1e-3:
                    if err > worst:
                        worst, worst_at = err, (side, sh, tgt)
    print(f"IK worst error on reachable targets: {worst * 1000:.3f} mm")
    if worst_at:
        print(f"  at side={worst_at[0]} shoulder={worst_at[1]} target={worst_at[2]}")
    print(f"reach range: {abs(LEN_UPPER - LEN_FORE):.3f} .. {LEN_UPPER + LEN_FORE:.3f} m")
    for e, v in (([0.4, 0.3, 0.2], [1.0, 0.0, 0.0]), ([0.0, 0.9, 0.0], [0.0, 0.0, 1.0])):
        back = euler_rot_inv(e, euler_rot(e, v))
        print(f"euler round-trip err {max(abs(back[i] - v[i]) for i in range(3)):.2e}")
    return 0 if worst < 1e-4 else 1
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="shot1080.json")
    ap.add_argument("--res", default="1920x1080")
    ap.add_argument("--duration", type=float, default=None,
                    help="plate length; timings.json's plate.duration by default")
    ap.add_argument("--fps", type=int, default=None,
                    help="timings.json's fps by default")
    ap.add_argument("--layout", default="landscape",
                    choices=sorted(LAYOUTS))
    ap.add_argument("--state", default="day", choices=("day", "night"),
                    help="day: the plate as the film uses it everywhere; night: "
                         "one lamp lit and 15%% less ambient, for the s5 beat")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--window", nargs=2, type=float, default=None,
                    metavar=("START", "END"))
    args = ap.parse_args()
    if args.selftest:
        raise SystemExit(selftest())
    w, h = (int(v) for v in args.res.lower().split("x"))
    duration = (float(TIMINGS["plate"]["duration"]) if args.duration is None
                else args.duration)
    fps = TIMINGS["fps"] if args.fps is None else args.fps
    scene = build(res=(w, h), duration=duration, fps=fps,
                  layout=args.layout, state=args.state)
    if args.window:
        s0, s1 = args.window
        def _lerp(a, b, u):
            if isinstance(a, dict):
                if "euler" in a:
                    return {"euler": [a["euler"][i] + (b["euler"][i] - a["euler"][i]) * u
                                      for i in range(3)]}
                q0, q1 = a["quaternion"], b["quaternion"]
                return {"quaternion": _slerp_list(q0, q1, u)}
            if isinstance(a, list) and len(a) == 4:
                return _slerp_list(a, b, u)
            if isinstance(a, list):
                return [a[i] + (b[i] - a[i]) * u for i in range(len(a))]
            return a + (b - a) * u
        def _slerp_list(q0, q1, u):
            d = sum(q0[i] * q1[i] for i in range(4))
            if d < 0:
                q1 = [-v for v in q1]
                d = -d
            if d > 0.9995:
                out = [q0[i] + (q1[i] - q0[i]) * u for i in range(4)]
            else:
                th = math.acos(max(-1.0, min(1.0, d)))
                s0_, s1_ = math.sin((1 - u) * th), math.sin(u * th)
                out = [q0[i] * s0_ / math.sin(th) + q1[i] * s1_ / math.sin(th)
                       for i in range(4)]
            n = math.sqrt(sum(v * v for v in out)) or 1.0
            return [v / n for v in out]
        def _value_at(keys, t):
            """The track's own value at t, so the cut frame is exact.

            track() drops keys whose value repeats, so the first key at or after
            the window start is not always at the window start; the value at the
            cut is interpolated here with the engine's own rule and becomes the
            first key.
            """
            if t <= keys[0][0]:
                return keys[0][1]
            for i in range(len(keys) - 1):
                t0, v0 = keys[i]
                t1, v1 = keys[i + 1]
                if t0 <= t <= t1:
                    if t1 == t0:
                        return v0
                    return _lerp(v0, v1, (t - t0) / (t1 - t0))
            return keys[-1][1]
        kept = 0
        for clip in scene["animation"]:
            for tr in clip["tracks"]:
                keys = tr["keys"]
                head = _value_at(keys, s0)
                body = [k for k in keys if s0 + 1e-6 < k[0] <= s1 + 1e-6]
                tr["keys"] = [[0.0, head]] + [[round(k[0] - s0, 4), k[1]]
                                              for k in body]
                kept += len(tr["keys"])
        scene["render"]["duration"] = round(s1 - s0, 4)
        print(f"window {s0}..{s1}: kept {kept} keys")
    with open(args.out, "w") as fh:
        json.dump(scene, fh, indent=1)
    print(f"wrote {args.out}: {len(scene['nodes'])} nodes, "
          f"{len(scene['animation'])} tracks, layout {args.layout}")
if __name__ == "__main__":
    main()

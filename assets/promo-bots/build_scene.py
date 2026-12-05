#!/usr/bin/env python3
"""Builds the vork scene for the MahBot promo: a row of small bots at work.

One generator, two cuts. `--layout landscape` emits the v10 horizontal cut and
`--layout portrait` emits the vertical one for the 9:16 edit; everything that
follows about the acting, the props and the mark is common to both, and only
the staging, the camera, the mark's height and a few light levels differ. See
TWO CUTS below for what a re-frame means here and what it cost to find.

The row sits in the lower third of the frame and the upper half stays empty and
dark, because this clip is a background: titles and graphics are laid over it.
Four stations stand on a dark, faintly reflective bench. The brief for v6 was
that each station must read as *a specific job* at 1080p - if the motion is too
small to read as "drawing" or "cutting" it has to be made bigger, not explained:

  documents  a rack holds the sheet being worked and a real stack of paper sits
             beside the bot. Both hands take the front sheet out, stand it up
             and turn it, the right hand lets go and taps the page twice while
             the left holds it, then it is turned back and filed into the rack.
             Between beats the right hand comes to rest on the stack. A second
             sheet is lifted out of the tray, held up to be read and set back
             down (v47 - no sheet is ever in the air unheld; the three that
             used to circle above this station are gone).
  code       a terminal: a display on a foot and, in front of it, a key deck.
             The screen carries a ruled grid - a header row and three rows of
             four cells, each cell one short bar standing in for a number - and
             under it an entry row the bot types into: four cells at a time,
             three times a clip, after a prompt mark. v23 replaced the v6 grid
             of zeros and ones, which read at 1:1 as a barcode; a ruled grid
             reads as a table at any distance, and the bar's length is the
             number's width. v47: the typing happens on the deck, not on the
             glass - a hand cannot touch a vertical panel in front of its own
             chest without the forearm passing through it, and v46's did. The
             right hand rides the four keys and each press leaves a lit bar on
             the cap it pressed and a character on the row above.
  media      an editing desk split into two jobs, one on each side of the bot,
             because in v7 both sat in front of it and the bot read as having
             three arms. On its LEFT, a canvas the bot lays a slide out on with
             the left hand: a title bar, four lines of copy and a four-bar
             chart, one stroke at a time, each stroke appearing behind the
             fingertip, then wiped off by the same hand so the canvas is empty
             at t=0 and at t=8. (v23: it was a landscape - a horizon, two peaks
             and a sun - and the critic's note was "a lit box with a triangle on
             it".) On its RIGHT,
             a film gate with a cutter over it, worked by the right hand, which
             rides the handle, tests the blade twice and brings it down at
             5.2 s: the strip parts, the far piece slides away, then the blade
             lifts and the pieces are pulled back together. The two hands never
             cross and never share a prop.
  services   a patch bay, and the cords are in the bot's hands. A console
             stands in front of it with four sockets and a post at each end
             carrying two cords; each hand takes a cord, carries it across the
             console and seats it, and each seating lights its socket for good
             and brings up one of the six stars on the far wall. By the end of
             the plate four cords hang across the panel: the picture of a
             system that is patched in. Through v53 this worker raised an arm
             at stars 9-15 m away and the only cable on him ran from his own
             chest to the bench - v54 replaced that with the patch bay and v55
             moved his slot 0.23 m outboard in the portrait, where the console
             was hidden behind the documents worker. Nothing is drawn across
             the sky: every millimetre of cable is inside the station's own
             0.4 m.

THE TOP OF THE FRAME IS EMPTY. Through v31 a violet lamp hung above the row and
everything radiated from it. v32 removed it: the owner's note is that the point
the connections came from no longer means anything, and the top of the frame is
where the film puts its titles. What is left up there is the back wall, the
stars the integrations bot connects to, and nothing else. The junction is now a
BODY - the fifth worker - and every packet in the scene starts or ends at him.

What crosses the frame is of three kinds, and all of it is transient:

  - packets, from the four stations to the fifth worker: a bright head with a
    short tapering tail, thrown along the bench and caught, 0.5 s each, five a
    clip. v60 removed the other half of every round trip (the hero sending work
    down to a worker): the agents send to him, not the reverse. They never leave
    the row's own band, so the upper half stays empty without the trimming v23
    had to do.
  - the three OBJECTS of the list beat, s4: a document, a code window and a
    findings sheet, each from the station that does that work, each taken in the
    hero's hand and sent up. This is the one thing in the plate that rises out
    of the row's band, and it rises only under the film's own task cards - see
    WHAT v60 CHANGED.
  - the panel link: two hairline filaments between his ANTENNA BEAD and the
    film's chat window - the window is wired to the part of him that receives.
    His answer runs UP at 3.35 (the bubble lands with it) and the file comes
    DOWN at 6.30, and he nods on it. v33 drew this to his hand and crossed a
    background worker's eye; v35 moved it to the bead and lost the line; v36
    anchors its top end to the PANEL'S BOTTOM-LEFT CORNER, in screen space, so
    the film's window and the plate's wire stay one object while the camera
    drifts under both (570 px in the landscape, 420 in the portrait). Same
    primitive as the integrations bot's wire, a third of its width, and it
    dissolves rather than being reeled back. This is the film's only connection
    grammar now.
  - the drawn wire, for the integrations bot only: it grows out of its hand to
    a star on the far wall, bowed, holds, and is reeled back. Five single
    connections over forty seconds, and in s4 a BUNDLE of three that stands for
    the whole beat - connections are a condition of the room, not an event. A
    star stays lit once it is connected, so by the end the bot has wired most of
    them.

TWO CUTS, ONE GENERATOR.
`--layout landscape` is the v10 cut: four stations in one row on one bench,
camera 7.9 m back at 52 mm, the row across the lower third. `--layout portrait`
is the vertical cut: 1080x1920, 24 fps, 8 s, same final profile.

A row of four cannot read at 1080 px wide - one station is about 1.2 m of bench,
so four of them plus their props is 4.2 m - so the portrait cut stands the four
in two ranks on the same bench: media and documents in front, code and services
2.3 m behind. The back rank is not raised. A riser was built first (0.30 and
0.48 m) and rejected on the still: a plinth under two workers reads as a stage,
and its top caught a broad sheen that split the frame in half. It is not needed,
because the camera looks *down* at the scene: at 2.3 m of depth the front rank's
heads project below the back rank's feet, so nothing of the back rank hides
behind the front one, and both ranks stand on the one bench the brief asks for.
The core hangs at 2.35 m, and the air under it - roughly the middle third of the
frame - carries nothing but motes, a few passing packets and the drawn wire.

The lens is the finding that made the portrait cut work. vork maps the 36 mm
sensor to the frame's LONGER side, so 52 mm in a 1080x1920 frame is a 22-degree
horizontal field, not the 38 degrees the landscape cut gets - a portrait frame
at the landscape lens is a telephoto, and the first still was a macro shot of
one bot's head. The portrait cut is therefore shot at 52 mm from 5.0 m, which
puts the same pixels-per-metre on the workers as v10 has, and the four of them
fill the width from 0.05 to 0.95 of it.

A re-frame is not a crop. `place()` moves a station's whole block - its nodes
and their world translation tracks - onto its slot, so the acting, the hands and
the grips are authored once and are exact in both cuts: a pure translation
cannot change a pose. Child nodes are deliberately not shifted, because their
local offsets already ride on their parent; the first version shifted them too
and left the film strip lying a metre to the left of its own editing desk, which
looked like a paper strip floating at the edge of frame until it was found.

The portrait cut also re-balances light rather than re-authoring it: the bench is
seen from above instead of along, so the grazing specular streaks that light the
landscape bench are gone. A closer fill, one wash over the near bench, a light
close to the camera at the front rank's height, a soft pool on the far wall
behind the back rank, and a rougher riser material (kept for the record, no
longer used) put the depth back without lighting the air the titles go in.

WHAT WAS TRIED AND REJECTED.
v7 - four marks and five connections, rendered side by side at the real camera:
  mark  (a) v6's plate with a violet rim - rejected: a frame round a logo.
        (b) the letters alone over a dim underglow bar - rejected: no block, and
            the bar read as an underline crossing the letters.
        (c) a dark glossy orb behind the letters - rejected: it reads as a
            planet with text on it, the same complaint the faceted ball got.
        (d) a deep block with no rim - KEPT for v7, then rejected by the owner
            in v8: he does not want a rectangle of any kind behind the mark.
  link  (a) v6's bead chain - rejected: dotted, and the owner said so.
        (b) a solid stepped cone, three nested layers - rejected: the wide halo
            read as a pale drinking straw, far too heavy.
        (c) a flat ribbon of constant width - rejected: too plain, and it read
            as a strip of tape rather than a beam.
        (d) a solid thin bar with a bright core - close, but rigid and stringy.
        (e) a tapering ribbon with a bright core - KEPT for v7, then dropped in
            v8 with the owner's "no standing connections at all".
v8 - the letters and the signals, again as stills at the real camera first:
  mark  (a) v7's slab letterform with the block deleted - rendered and
            rejected: flat extruded plastic. Three stems under a bar with
            square counters is a stencil, not a lamp, and the stems' flat tops
            make it read as cut vinyl.
        (b) the same tubing at a 19 mm radius - rendered and rejected: the
            counters open up, the strokes look weak, and at 1080p the "b" bowl
            gets thin enough to break up.
        (c) tubing at a 28 mm radius - rendered and rejected: the "m" arches
            close up and the counters shrink to slits.
        (d) tubing at a 23 mm radius - KEPT. The "m" is one polyline bent into
            two arches, the "b" a tube stem and a torus bowl. A round
            cross-section is what makes it read as a lamp rather than as cut
            vinyl, and it is much closer to the real logo than v7's three stems
            under a bar. `MARK_STYLE` / `MARK_TUBE_R` still switch between them,
            so the comparison can be repeated.
  signal(a) a bare sphere - rejected: a firefly, no direction and no tail.
        (b) a sphere with a long thin trail - rejected: the trail is exactly the
            standing line the owner just had removed.
        (c) a head with a short tapering tail about three head-widths long -
            KEPT: it reads as something travelling, and it is gone in half a
            second, so nothing is left hanging between flights.
v9 - the drawn connection, rendered at every beat of its four-beat shape:
  wire  (a) one ribbon, one width, one brightness, near-white - rejected on the
            still: at three metres across an empty frame it reads as a laser
            pointer, which is a toy. The first render of it is why this list
            exists.
        (b) the same ribbon dimmed and narrowed to 6 mm - rejected: still a
            hard, uniform, perfectly straight line, because what the eye sees is
            the bloom halo, and it does not care how bright the core is.
        (c) two pieces, two materials, tapered, saturated teal, the long piece
            dimmer than the short one - KEPT. The short piece is the bot's own
            act and is the only one close to camera; the long piece is the
            system carrying the connection on, and it is faint enough that a
            title can sit over the upper half. A constant-width line reads as a
            beam; a line that narrows as it runs reads as light being drawn out
            of the hand and taken up by the mark.
        (d) a sagging cable - not built: a curve cannot be grown by a single
            axis scale (see the engine notes), and a hanging cable is a
            different idea from a data link anyway.
v10 - the far wire's weight, as stills at t=4 (link 1 standing) plus a 2x crop
      of the same region, so the comparison is of pixels and not of impressions:
  wire  (a) v9's 6 mm at lum 1.00 - shipped in v9, rejected on re-inspection: at
            1080p its core is under two pixels, so the frame shows a scratch on
            the lens rather than a line a bot drew.
        (b) 13 mm at lum 0.55 - rendered and rejected: the core has body but the
            line goes dull and ghostly, closer to a smudge than to a link.
        (c) 13 mm at lum 1.00 - rendered and rejected: the bloom takes over and
            it becomes exactly the light beam that (a) of v9 was rejected for.
        (d) 10 mm tapering to 7 mm at lum 0.80 - KEPT. Wider AND dimmer at the
            same time, which is the only combination that has not been tried:
            the core gains body while the halo stays soft, and a title can still
            sit over the upper half.

v12 - the brief (assets/promo-film/notes/ad-brief.md) turned the v11 plate into
      v13's background. Seven changes, all measurable, all in this file:
  1. motion  `kf` eases every segment on its own, so every intermediate key is a
             dead stop in mid-air. `kf_c1` samples the same authored points
             through a monotone C1 spline: continuous velocity, zero tangent
             only where a value repeats (a declared hold). It is used for the
             hands and for the sheet the documents bot handles.
  2. the tap re-timed to the brief's beat: 0.20 s down, 2 frames of contact
             with the page 2 mm deep, 0.13 s up, twice, with a 3-frame wind
             back before the reach.
  3. euler wrap - the real jerk. The rig stores a solved pose as euler angles,
             so a pose crossing +/-180 deg came out as a ~2pi jump between two
             neighbouring samples: v11 had 58 of them across the four arms and
             the film shows them as twitches. Every rotation track is now
             unwrapped against its previous sample: 0 wraps. A looping track may
             end 2pi away from where it starts; the pose is identical, so the
             loop still closes.
  4. camera  portrait y 2.14 -> 1.30, target 1.02, pulled back to 5.62 so the
             front rank is not cut by the frame bottom. Faces, not scalps.
  5. contact R15: five concentric opaque discs under each bot, lightest and
             widest first - the engine has no AO pass and the lights leave no
             shadow, so this is the honest way to darken the bench at a contact.
  6. materials three families (brushed shell 0.40, rubber 0.75, glass 0.05) with
             the breakup between parts, a glass brow band on each head, DOF
             f/4.0 -> f/2.8 (it holds: the earlier f/2.8 refusal was at 1080p
             with a different focus), and a final compositor stage: warm key,
             cool fill, blacks lifted to 0.02, 3.5% grain. Grain had to be
             scaled by luminance - at a flat 3.5% the dark teal background
             turned to speckle, which is what 3.5% of 0.03 means.
  7. the mark  the baked "mb" letterform is gone (R10: the HTML wordmark is in
             every scene, so the plate must not carry a second logo, and the
             letters sat inside the caption band). What is left is the core the
             copy talks about: a lamp with two orbit rings. `MARK_STYLE` still
             selects "tube"/"slab" so the v8-v11 stills can be reproduced.
  Still wrong, and named rather than hidden: the services bot's two arms keep
  48 single-frame speed spikes (3.58 m/s peak against a 0.25 m/s median) - the
  elbow solve switches branch for one sample. The euler unwrap removed 58 hard
  jumps; the branch switch is a different defect and needs a smoothed pole, not
  another filter.

v13 - the owner's notes on the v12 film ("arms still jerk sharply", "the bots
      look too plain", "generally it should be prettier"), plus the three items
      v12 left open. Measured with `hand_speed.py`, which samples the emitted
      tracks at the render's own frame rate and reports the worst frame against
      the median of its neighbours: a jerk is a frame that is fast for its own
      neighbourhood, not for the whole loop.
  1. the jerk, properly  two defects, not one. (a) `aim_euler` picks between two
             closed-form candidates per sample, so when they score within a hair
             of each other the branch flips for one frame and the elbow crosses
             the arm: it now takes the candidate nearer the previous sample
             (`prev_pitch`). (b) the elbow's *side* is the same binary choice and
             the two answers put the hand up to 20 cm apart; the side is now
             chosen by continuity with the previous elbow (`prev_elbow`), and the
             pole it bends around is carried forward from the previous sample
             (`POLE_BLEND`). Documents right arm, the one that taps: worst frame
             6.18 -> 1.28 m/s. Local jerks across all eight arms: 4 -> 0. The
             remaining fast frames are genuine fast moves (the services arm
             drawing a link peaks at 3.9 m/s over 9 frames) - legal under R11,
             but the fastest thing in the frame.
  2. R9 met      portrait stage top y 1368 -> 1305 (camera target 1.02 -> 0.88,
                 measured with frame_probe: 5 px off the brief instead of 68).
  3. the core    violet, not teal (`CORE_LAMP`), and its glow light with it, so
                 the far wall carries the second brand colour. It was teal only
                 because it inherited the letterform's material.
  4. the bench   roughness 0.58 -> 0.30, metalness 0.08 -> 0.55. At 0.58 every
                 light smeared into one broad sheen and the bench read as a pale
                 band across the frame; at 0.30 the same lights resolve into
                 pools with dark bench between them.
  5. the sheets  the circulating sheets lay flat, and this camera looks down at
                 the bench at under five degrees, so the frame only ever saw
                 them edge-on and they read as bright slivers. They are turned up
                 75 deg towards the lens and tumble around that. Paper also
                 dimmed (base 0.56 -> 0.34, emission 0.24 -> 0.10): it was
                 clipping against the key.
   Still wrong: the media station is the weakest - its canvas reads as a dark
   monitor rather than as a drawing being made; the bots are still smooth toys
   rather than assembled machines; the wire is still a straight uniform ribbon
   and the services arm still points along it; and in portrait the circulating
   sheets occupy y 1051-1298, above the stage top and therefore inside the band
   the film's titles use.

v14 - the critic's v14d notes (assets/promo-film/notes/critique-v14d.md), whose
      "single biggest improvement" was the light and the albedo, plus the motion
      faults it measured frame by frame. Six changes:
  1. the reach  the services hand's aim key carried easeOutBack ("settle2"),
             whose slope at the *start* of the segment is 4.35x the average: the
             throw left the wind-up at 5.9 m/s and decelerated into the node.
             That is the critic's "peak on the second frame, zero anticipation",
             and it was a curve, not a solve. A plain smoothstep throw and a
             6 cm pull-back instead of a 0.55 m wind-up: services arm peak
             4.46 -> 2.85 m/s. Across all eight arms the worst frame in the clip
             is now 2.85 m/s and the number of frames that are local jerks is
             **0** (hand_speed.py at 30 fps).
  2. the blade  the cutter fell 0..1 in 0.20 s and then held - a hand that
             arrives at full speed and stops in one frame. It now falls over
             0.30 s, overshoots 4% and settles.
  3. the light  R18 as a light, not a grade. The key was teal, so the frame had
             0.0% warm pixels (measured) and the "warm key" was a red gain in the
             compositor. It is now amber, low and in front, 1900 W, with the cool
             fill and violet rim against it: 3.1% warm pixels in the landscape.
             The portrait takes a 950 W override - the same light at the portrait
             camera's distance went bone-white.
  4. the shell  a *neutral* metal, not a teal one. At metal 0.72 with a teal
             emissive term the bots could not take the colour of any light, which
             is why three roughness families read as one albedo on screen.
             Neutral base, metal 0.35, almost no emission.
  5. a second albedo  PANEL, a warm bone-grey at roughness 0.55: the chest plate
             the strip is set into, the shoulder pads and the ear discs. The
             largest surface the camera sees is no longer the same material as
             the head.
  6. the eyes  pupil and catchlight inside each eye, and the eye sphere at 24x16
             segments: the critic saw a heptagon at 15.7.
   Also: the plate is now rendered at **30 fps** with the arms keyed at 30 Hz
   (they were 20 Hz), because the film comps at 30 and every third frame used to
   fall between two LINEAR keys; and paper is 11 mm thick instead of 5, so a held
   sheet has an edge.
   Still wrong: the media station's canvas is still a dark monitor; the bots are
   smooth primitives with no neck; the held paper has no curl; the wire is still
   a straight ribbon.

v15 - the critic's v15e notes and the owner's "красивее". The motion work is
      measured by a new tool, `move_profile.py`, which segments every arm's
      speed series into moves and reports, per move, whether it anticipates
      (R11), where its peak sits, and whether it stops dead.
  1. the release  the services hand's *return* key still carried easeOut, so the
             hand left the aim pose at full speed: 0.91 -> 2.85 -> 2.54 m/s,
             peak on the second frame of an eleven-frame move. It is now a
             symmetric throw over 0.62 s with a 12 mm push first (anticipation)
             and a 6% overshoot past the rest pose that settles back (follow-
             through). Peak 2.19 m/s, mid-move.
  2. the typing hand  the cursor was sampled with `kf(..., "out")`, so all
             thirteen slides started at full speed and arrived slowly. Default
             smoothstep: peak moves from 0.00-0.14 to 0.43-0.57.
  3. the drawing hand  `draw_p` was 0.55*u + 0.45*smoothstep - a linear term, so
             the fingertip began every stroke at 55% of its average speed. It is
             a cycloid now (leaves and arrives at rest, flat through the body of
             the stroke). The strokes were also re-ordered right to left: the
             0.26 m flight back across the canvas between two strokes was the
             2.53 m/s peak the critic measured, not the stroke itself.
  4. the wipe and the handover  the sweep off the canvas was linear (constant
             speed, instant start and stop) and the hand's drop into the corner
             was 3 frames. Both now ease; the drop gets 6. And where the right
             hand's authored spline hands over to the sheet's own pose it arrived
             at 1.0 m/s and stopped - a 12 mm settle key 0.1 s before the join
             fixes the landing.
  5. the bench  it was the brightest thing in the frame: a broad specular wash
             from the fill read as a pale grey floor. Roughness 0.26, metalness
             0.20, specular 0.90 - sharp reflections with dark bench between
             them, which is what "glossy" means. The fill is half the size so its
             reflection is a streak, not a band.
  6. the shell  base 0.052 -> 0.092, metal 0.35 -> 0.24. At 0.052 the bots were
             silhouettes against the wall; the critic could not see the albedo
             families at all.
  7. the room's warm half  a small amber pool low on the far wall behind the
             documents end, so the warm/cool split exists in the room and not
             only on the bots. Warm pixels 2.9% -> 4.9% (landscape) and
             0.7% -> 2.3% (portrait).
  8. head lag  the head now looks at what its target was 3 frames ago (R13),
             applied *circularly* so the clip still closes on itself.
  9. depth  f/2.8 -> f/2.3 (R17).
   Still wrong: the media station's canvas is still a lit box with a triangle on
   it, not a drawing being made; the bots have no neck and their fingers do not
   read at 1080p; the wire is still a straight ribbon; the whole-frame R-B is
   still negative (-9 landscape, -13 portrait) because bench and wall are cool by
   design - the warm is 4.9% / 2.3% of pixels, not the 4:1 the brief asks for.

v53 - the owner's first item on the delivered v51, and it is one item: the front
      worker's chest carries nothing at all.
    1. A BARE CHEST.  "On the chest not only the flashes are unneeded but also
              these fucking little bulbs - this extra detail on the chest is no
              use at all."  v51 answered the flash and left the furniture: QA v51
              measured "no socket, no cable, no hub, a plate with a teal strip"
              on the hero's chest at 17.0-21.0, and that plate is what he is
              pointing at now.
              bot_body() takes bare_chest=True for the hero and emits none of the
              three chest nodes it gives the station workers: assistBodyPlate
              (170 x 105 x 14 mm, PANEL), assistBodyChest (the 130 x 28 mm teal
              strip, TRIM) and assistBodyLamp-1 / assistBodyLamp1 (the two 14 mm
              violet bulbs).  ASSIST_BADGE and ASSIST_LAMP go with them - v51 had
              already removed their emission tracks, so both were static copies
              of TRIM / ACCENT_V with nothing left to drive, and with the nodes
              gone they are unused materials.
              What is left on his trunk is the shell itself: assistBodyBody, the
              back pack and the two shoulder pads.  The four station workers keep
              their chests exactly as they were - the integrations worker's
              socket is set into ITS plate (netChestPort), and that station was
              accepted in v51.
              Two consequences checked rather than assumed:
                - the result page's landing at 31.55: its back face sits 11 mm in
                  front of the trunk's own face (z 0.935) and was flush with the
                  front of the 8 mm the strip stood proud of it.  With the strip
                  gone the page has 11 mm of air behind it instead of contact.
                  Checked at 1:1: the page still reads as lying on the chest under
                  the palm - the palm is 11 mm in front of the page, so the sheet
                  sits in the middle of the 30 mm of air between the hand and the
                  trunk, which is where it was.
                - nothing addresses the removed nodes: no track names
                  assistBodyChest, assistBodyPlate or assistBodyLamp*, and no
                  material track survives on ASSIST_BADGE / ASSIST_LAMP.
      Still wrong, named rather than hidden: the media canvas is 98 x 81 px at
      1080p; the integrations jumper is ~5 px wide; the s6 page's flight to the
      chest crosses the palm's plane for three frames (2 px).

v52 - the owner's two items on the delivered v50, plus QA v50's one blocking
      fault. The front worker's link comes off him, the sheet in his hand stops
      being a separate object, and the flash on his chest is the editor's.
   1. THE CONNECTION IS THE INTEGRATIONS WORKER'S, AND ONLY HIS.  "What is that
              fucking hub doing on the front bot? The connections are the far
              right bot's job, he is the one throwing his arms out; the front
              one never needed that cable or that hub."
              He is right, and v50's answer to QA v48 was the wrong answer: it
              hung the link on the one bot the window talks to because that is
              where a reviewer looks. Everything v50 added to the hero is gone
              - assistSocket, its rim and boot, linkHub with its three ports
              and inlet, linkCable0..21 with their knuckles, and the four
              LINK_JACKET zones, LINK_SOCKET, LINK_HUB and LINK_PORT materials
              with their eight emission tracks. His chest is now the four
              station workers' chest: a plate, a strip, two rivets.
              The link lives where the job is - the integrations station, which
              has carried a socket, a 0.30 m jumper and a bench panel since v49
              and seats three plugs into it one at a time at 17.30 / 18.05 /
              18.80 - and the reason nobody could see it there is measured in
              the v49 note: 12 mm of near-black hose at 8 m is 4 px on a dark
              bench. The jacket is now a lit violet (0.18, against the ports'
              0.45), 15.5 mm thick, it swings out to the bot's right so the
              forearm that works the panel does not cover it, the panel is
              190 x 36 x 86 mm with a lit seam and three 24 mm ports, and the
              socket on the bot's own chest has a violet rim. At 1:1 the jumper
              is ~5 px wide and 90 px long on the darkest bench in the frame,
              which is the most a 0.30 m cable can be at that distance.
   2. THE SHEET AND THE PALM NO LONGER PASS THROUGH EACH OTHER.  "The front one
              can still turn his palm while the document is in it and they pass
              through each other; that shit must not happen. In no frame, in
              either cut - if the palm turns, the thing in it turns with it."
              Two mechanisms did it, and both are gone:
                s3 (11.35-11.85) the report was spun 180 deg about its own
                   vertical axis inside a hand that stood still. A 135 mm sheet
                   cannot turn inside a 181 mm palm without an intersection -
                   the palm is always inside the swept disc - and on the
                   delivered file the sheet's edge crosses the palm and both
                   fingers (measured -9.2 mm on the rounded palm, frame 348).
                s6 (29.64-30.62) the palm rolled 150 deg back while the result
                   page was still in it (-11 mm at 30.97 landscape).
              What is there now: the sheet is WELDED to the hand (its offset is
              carried in the hand's own frame and rotated by the hand's own
              quaternion every sample, so it cannot leave the grip), and the
              s3 turn is the WRIST's own yaw - palm, fingers and paper go round
              together, which is what the owner asked for in words. The s6 roll
              waits for the release. Measured with a box/rounded-box distance
              test over both cuts: s3 is +5.4 mm (landscape) / +5.6 (portrait)
              at its closest, against -9.2 before; s6's hold is +7..+9 against
              -11. Two residuals are named rather than hidden: the sheet's
              flight into the s3 card grazes the palm by 7 mm for two frames
              (1.3 px) as it climbs behind the card's bottom edge, and the
              result page rests 4 mm into the palm's rounded corner at the end,
              which is contact and not a pass-through.
   3. THE CHEST FLASH IS THE EDITOR'S OVERLAY, NOT A LIGHT IN THE SCENE.
              QA v50 measured a 320 x 150 spot on the hero's chest at 19.83-
              20.00, and the numbers are identical to v49's. They are: #pulse
              in index.html is a 320 x 150 radial gradient, screen-blended, at
              (956, 992), fired at 19.80 for 0.22 s (portrait: 380 x 180 at
              (524, 1642), fired twice, 19.14 and 19.80). Nothing in the scene
              changes on the hero's chest at 19.8 - his materials are static
              since v51. With item 1 the socket the breath was answering is
              gone as well, so the element has nothing left to answer.
    Still wrong, named rather than hidden: the media canvas is still 98 x 81 px
    at 1080p; the jumpers's violet is pale at 0.18; and the s6 page's flight to
    the chest still crosses the palm's plane for three frames (2 px).

v51 - the owner's three items on the delivered v49. Two are mine, one is the
      editor's (audio). Nothing else in the accepted pair was touched.
   1. THE DRAWING ROBOT DRAWS.  "Most of the time the robot that draws has an
              empty screen and he just rubs his hand over it; what he draws has
              to appear on the screen as he draws it - the line follows the hand,
              the screen is not empty while he is moving."
              It never drew at all. seg_scale() is authored in MODULE time (a
              stroke is on at m 1.00-4.70, the wipe at m 7.16-7.66) and the
              track was sampled with FILM time, so on the delivered v49 scene
              every stk_* scale key reads 0.05 from 0.0 to 40.0: the slide was
              erased from film 7.7 s on and drawn during the opening title, when
              the media station is frozen at its seam. The canvas was full while
              nobody worked at it and empty for the whole 18.50-26.20 window -
              which is exactly what the owner saw. The pen tip and the arm were
              always on CLK["media"]; the strokes now are too, and they are
              sampled at the render's own 30 Hz (was 5.5 Hz, which grew the line
              in four-piece steps). Measured on the delivered file: canvas at
              1080p is 97 x 81 px at (1092, 898); with the fix the strokes are
              drawn behind the fingertip from 19.7 s and the finished slide
              stands from 24.1 s. The window was also lengthened 26.20 -> 28.00
              (see WORK): with the clock fix alone the canvas would still be
              empty for 26 of the film's 33 seconds, and the owner would have
              said the same thing again. At 9.5 s the module runs 0.84x, and the
              slide is drawn right through the night plate, standing finished at
              its end. Outside the window the canvas is empty only because the
              hand is frozen there too.
   2. NO INDICATOR ON THE FRONT WORKER.  "What is that thing glowing on this
              teletubby for - pointless; messages should not go somewhere into
              his belly, no indicator needed there."  It was ASSIST_BADGE, a
              status light on his chest strip, flashing 0.55 -> 2.60 on each of
              seven arrivals. Tracks removed; both materials keep their rest
              values, which are TRIM / ACCENT_V exactly, so his chest is now as
              lit as the four station workers' and nothing on his body changes
              brightness for any reason. The packets were the other half of the
              reading: they left and landed 0.30 m off his centre line on a
              1.42x body - 6 cm off the shell, at the chest plate's own height.
              hub_point() now puts them beside his shoulder (0.50 m out, 0.26 m
              of clear air, at neck height), so nothing crosses the body on the
              way in or out.
   3. THE BACKGROUND NOISE IS AUDIO AND IS THE EDITOR'S.  The renders carry no
              sound; measured on the delivered v49 pair, the noise is a
              broadband bed at -41 dB RMS across 6-20 kHz, continuous from 0 to
              32.8 s and present under speech. It has to be deleted, not turned
              down - the previous pass lowered it.
   Still wrong, named rather than hidden: the media canvas is 97 x 81 px at
   1080p, so the slide is a small bright sketch rather than a readable slide;
   the wipe at 25.4-25.9 still erases the work before the film ends.

v50 - QA v48's single blocking fault (notes/qa-v48.md) and the owner's standing
      item behind it: "the robot builds integrations, the connection has to stay
      in a plausible form: a jumper attached at both ends, you can see what
      connects to what." QA measured s4 as frame-identical to v47b: no cable, no
      socket, no patch panel in either cut; on the hero's chest only the teal
      strip and two rivets; open floor between him and the panel bot.
    1. THE CONNECTION IS IN THE FRAME, ON THE HERO, 190-230 px LONG.  v49 put a
              jumper on the integrations station itself: 0.30 m at the far right
              of the row, 12 mm of near-black hose, 4-8 px on screen and
              invisible in the day plate - which is why QA, looking at the
              hero, found nothing. It is still there (the station's own act),
              but the connection the film needs is now on the one bot the
              window talks to:
                assistSocket  a 40 mm port on the chest plate, under the status
                              strip, with a violet rim - QA's "only the strip and
                              two rivets" is answered on the chest itself.
                linkHub       a standing unit on the bench 0.55 m to his right,
                              0.17 x 0.15 x 0.09 m, three violet ports on its
                              face and a lit seam.
                linkCable0-21 a 22-segment jumper, 12.5 mm, that leaves the
                              socket, swings wide of the trunk and comes into the
                              hub's inlet. Both ends are attached and both are in
                              frame for the whole forty seconds.
              The cable is a cubic from the mouth to the inlet, sampled into
              short rods with a joint sphere at every knuckle (the engine
              refuses long thin cylinders). Its control points were chosen by
              search, not by eye: the trunk is 0.34 m wide and its corner radius
              is 0.075, so a cable from the chest to a hub behind the shoulder
              cuts through the rounded corner unless it bows forward first.
              Measured clearance from the body's surface: 40 mm landscape, 41 mm
              portrait, against a 12.5 mm radius.
    2. THE BEAT HAS A CAUSE AND A RECORD.  The hub's three ports come on one at
              a time at the integrations worker's three clamps (17.30 / 18.05 /
              18.80) and a pulse travels down the cable 0.20 s ahead of each,
              four zones lighting in turn. Every edge is a smoothstep, so a pulse
              starts and stops at zero speed. In the night plate the chest port,
              the cable and the three lit ports are the clearest read in the
              frame.
    Still wrong: the cable is 12.5 mm on a bot with a 60 mm forearm, so it reads
    as a hose rather than a patch lead; in the portrait it passes behind the
    hero's own fingers between the socket and the hub; and the hub stands in the
    open where the hero's gesturing right hand crosses it at 19.6 and 20.8.

v49 - QA v47's two blocking faults (notes/qa-v47.md), plus the owner's one scene
      item from the round's message: "the thread is not just to be removed - the
      robot builds integrations, the connection has to stay in a plausible form:
      a replacement attached at both ends, you can see what connects to what."
   1. THE PAGE LEAVES FROM A HAND THAT IS ON IT.  QA measured the card lifting
              off the pile at 26.65 with "no hands at the stack - the bot stands
              with its arms folded", already 30-40 px clear of the paper at
              26.73, then 840 px/s to the right with no wind-up and no rotation.
              The v48 throw was timed to "module 2.55", the beat where the
              documents worker's own module puts its right hand over the pile -
              but that station's clock is GATED (WORK["docs"] ends at 26.20), so
              from 26.20 the module sits on its seam and the hand is 0.52 m from
              the pile, on its own sheet in the rack. The page left a stack
              nobody was touching.
              The hand-over is now authored in PLATE time (ho_target/ho_grip in
              the documents block): the hand leaves the seam at 26.20, lifts
              35 mm and pulls back (anticipation), comes down onto the page at
              26.62 with its fingertips 3 mm off the paper, closes at 26.70 -
              the frames QA named - and lifts the sheet out in one accelerating
              sweep, releasing it at 26.98. The page rides that hand from 26.70
              (the s6 loop reads the rig's own samples, so paper and fingers
              cannot disagree) and flies to the hero's open palm on a Bezier,
              arriving at 28.22. It turns as it goes: 8 deg flat -> 0.62 hanging
              -> 0.16 face-on, plus a 0.5 rad flutter that returns to zero, which
              is the rotation QA asked for.
   2. THE PORTRAIT'S WEDGE WAS A SECOND SHEET, NOT THE PALM.  QA read the pale
              hard-edged triangle across the page (90 x 36 px at 504-596 x
              1590-1626, 20-30 luma over the paper) as "the palm's plane cutting
              the sheet's plane". It was not: the v48 edit that pins the s6 page
              to the hero's palm after S6_LAND was pasted into the s2 SLIP's
              loop as well, so in the portrait only, the slip left the documents
              tray at 31.75, crossed the frame in 0.30 s and landed exactly ON
              the page - same point, same size, two coplanar sheets. The
              landscape was clean because that branch is portrait-only, which is
              the clue QA's own report contained. The slip now stays in the tray
              where it has been since 4.9; the page's offset is unchanged from
              v48 and the hand lies across its top edge exactly as it does in the
              landscape.
   3. THE CONNECTION IS BACK, 0.30 m LONG AND ATTACHED AT BOTH ENDS.  v48
              removed every wire this station had (1.6-3.9 m of cable across
              empty sky) and left the act with nothing to hold. There is now a
              socket on the bot's own chest plate, a six-segment jumper with a
              12 mm section sagging 55 mm, and a patch panel on the bench with
              three violet ports. The left hand - free from 14.2 to 23.6 - comes
              down at 16.6 and seats the three ports one at a time at 17.30 /
              18.05 / 18.80, the same three frames the right hand clamps the
              bundle, and each port lights as its plug goes home. Both ends are
              in frame for the whole film and both are nameable: this bot, that
              panel. The stars keep their flare as the result of a contact, not
              as the cable.

v48 - the four geometry faults of QA v46 (notes/qa-v46.md). Two of the six were
      the editor's (text timing on the cards, the double wordmark in the
      portrait) and are not touched here.
   1. NO WIRE LEAVES THE INTEGRATIONS BOT.  QA measured a hair from its hand to
              a droplet in the sky "in every frame 3.0-32.0", 1066 px of
              near-vertical line down the portrait's right edge and 54-93
              levels brighter than the sky. The near piece of every link was
              1.6-3.9 m long (v32 moved its far end to the stars on the far
              wall and the "0.4-0.9 m" in the v22 note was never true again),
              and the s4 bundle was three more of the same. All of them are
              gone, with the spark that rode each one. What is left is the act
              and its result: the hand winds back and reaches, and the star it
              reaches for comes on in the same frame (star_lum). The bundle's
              three stars now come up one at a time at its three clamps.
   2. THE PAGE HANGS FROM THE FINGERS.  The hero's s3 sheet had its centre 10 mm
              under the wrist, so the palm crossed its middle, paper stuck out
              above the hand and below it, and the sheet read as floating in the
              plane behind a palm that held nothing. The page now hangs 98 mm
              under the wrist: top edge just under the palm, fingers across its
              top strip, the rest of the sheet below them.
   3. THE RESULT LEAVES THE PILE, NOT THE TABLE.  The s6 page used to travel
              2.2 s and 0.9 m across the bench at table height with no hand
              within 68 px - QA's "a sheet slides across the table by itself".
              It now lies flat on the documents worker's paper pile for the
              first 26 s (in a stack), leaves at 26.55 - the frame his own right
              hand is on that pile - and is thrown into the hero's open palm by
              27.20, one arc, 1.35 m, peak 4.5 m/s. Both ends are hands.
   4. THE HORIZONTAL ENDS LIKE THE VERTICAL.  Through v47 the landscape grew the
              page to 2.0x and wiped it through the lens: "it shrinks from
              285 px to nothing and the last 0.5 s the hero stands with an empty
              chest". The wipe is gone. The page rides his own left hand down
              onto his chest at 31.55 and stays there, under his palm, to the
              last frame of BOTH cuts - the same pose the portrait got in v47.
              The landscape's palm is at (955, 903) at 6.71 m; the page sits
              30 mm in front of the chest face (z 0.935) and 20 mm behind the
              palm, which is all the air there is between them.

v47 - the owner's four scene items, and the first round run without a critic.
      The notes folder was emptied; only tasks.md and the round's message count.
   1. HANDS: TWO FLAT FINGERS.  Everything v24-v43 added to make a hand read at
              20 px - knuckle spheres, distal joints with a fixed 22 deg bend,
              trim beads on the tips, the opposed thumb, a second digit riding
              each jaw, the thenar bump, the dark grip pad - is gone. What is
              left is one flat palm (62 x 34 x 24 mm) and two flat fingers
              (24 x 38 x 14 mm) that slide together, closed gap 4 mm. The first
              cut of this (55 mm fingers 44 mm apart on a 30 mm palm) read as a
              two-tined fork on the still; shorter, wider and closer fixed it.
              HAND_K 2.45 -> 2.05 on the hero, because the prongs, not the palm,
              were what made the hand look big.
   2. THE ROW MOVES BACK AND APART.  Landscape: all four stations 0.50 m further
              from the lens (z 0.05 -> -0.45) and 0.10 m wider each side.
              Portrait: front rank 0.40 m and back rank 0.70 m further back, the
              back pair 0.05 m inward - v46 was cut by both side edges (the code
              panel and the net worker's reach ran off frame). The hero does not
              move: he is the character at the bench.
   3. THE PANEL PRODUCES SOMETHING.  The code station is a terminal now: the
              display stands where it was, and the typing happens on a tilted
              key deck on the desk in front of it. That is not decoration - on
              v46 the entry row sat 0.262 m in front of the bot at shoulder
              height, so the forearm had to cross the screen's plane 25 mm
              behind the wrist: the hand grew out of the glass and 8 px of
              sleeve lay on the display. No tilt fixes a panel the arm reaches
              through; a deck the arm reaches from above does. Each press lights
              a bar on the cap it pressed and a character on the row above, and
              both persist to the end of the line - the mark the owner asked for
              in the place the hand works.
   4. NO PAPER IN ORBIT.  The three sheets that circled above the documents
              station for forty seconds are gone, and the tray sheet no longer
              rides their loop: it is lifted out, held up to read, and set back
              in the tray, so both ends of its path are the same stack and the
              module still closes on itself. The rack holds eight sheets, not
              five.
   5. THE PORTRAIT'S RESULT COMES DOWN ONTO HIS CHEST.  It used to rise to
              2.6 m and hang in the upper left, in front of the code worker's
              head, held by nobody. It now leaves the raised left hand at 30.90,
              crosses to the chest and rests there with his palm across its top
              edge until the last frame. His arm's pose on the chest (-10, 70,
              -90 deg) was solved by scanning the arm's own forward kinematics:
              palm at (534, 1515) at 4.01 m. The page keeps a 4.2 -> 4.0 m
              depth, so it does not grow: 1.16 of node scale is the whole of it.
   6. THE ANTENNA THREAD IS GONE.  The panel link from the window's corner to
              the hero's bead (s2, 3.04-8.00) is not emitted. It meant nothing
              and read as a tether; the bead still flares when the answer lands,
              which is a tell and not a line.

v41 - vork 0.6.3, the owner's grammar of exchange (brief-v41-interaction.md) and
      the 3D tail of critique-v40.
   0. VORK 0.6.3 / API v2. `render.display` is `composition.view` and
              `render.compositor` is `composition.compositor`, both beside a
              `composition` that states `"space": "3d"`; a compositor binding
              names a `step`, not a `node`. Nothing else in this scene moved.
              The frame is the same picture; the bloom pyramid, the haze, the
              matte, the vignette and the grade are the same programs.
   1. THE EXCHANGE DRIVES THE ROW. Every station used to play its 8 s module on
              its own wobbling clock for the whole forty seconds - four workers
              doing their pantomime whether or not anything was happening to
              them, which is what the owner calls a slide show with robots
              behind it. Each station now works in WINDOWS (WORK, next to the
              clock) and holds its module's seam pose - hands on the prop, the
              prop in its tray - outside them; the seam is the pose the module
              was authored to close on, so a stopped station is a worker
              waiting, not a freeze-frame. The module is sampled on
              8 * (t - a) / (b - a), so it starts and ends at the seam and the
              velocity is zero at both edges: the stop has no jerk. The head
              keeps its own ungated clock, because a head frozen at one angle
              for thirty seconds is a statue.
   2. s6 IS A RESULT, NOT A CABLE. The v40 cable from the net bot's hand to the
              CTA plate - and the fifth link that aimed the arm at it - are
              gone. A page lifts out of the documents station's tray at 26.70,
              crosses the row in front of it, lands in the hero's open left palm
              at 28.90, is held up to the lens, and at 30.60 leaves his hand and
              rises into the plate's bottom-left corner at 31.70. Both ends are
              nameable, nothing shrinks to nothing, and the net bot turns its
              head to watch it go (the only head turn in s6, and it has its
              cause in frame). See THE RESULT LEAVES BY ITSELF.
   3. NOTHING VANISHES. The s2 task card that flew to the media station and was
              "absorbed" in 0.35 s is removed - the media desk is 100 px from the
              bottom of the frame and behind its own bot, so there was nowhere
              for it to land that a viewer would see. The s3 report no longer
              shrinks in the hero's hand either: it rises into the s3 card at
              13.0-13.58, exactly as the row «сводка.pdf 6 стр.» lands, and is
              hidden behind the card's own fill (the shrink happens where
              nothing can see it, so nothing pops when the card leaves).
   4. THE BUNDLE IS ONE CABLE. The critique's count at 18.60 was four to five
              filaments from one hand; three were the bundle, one was the s6
              cable. One is the motif.
   Still wrong: the workers' *heads* still move on their own clock (a look is
   life, not pantomime, but it is motion without a shown cause); the s6 page
   crosses the documents station's floating sheets on its way out; the four
   windows give the media and code stations one work burst each, so their
   stations read quieter than the documents station's three.

v46 - the critique's three faults from v44 (critique-v44.md). The round is the
      portrait's payoff: it was the round's loss (vertical 8.4 -> 8.2) and it is
      rebuilt in one pass, to the critique's own clock.
   1. THE PORTRAIT'S PAYOFF.  Release 30.90, 2.0x by 31.60, hold to 32.05,
              gone by 32.35 - the four times the critique named. Through v45 it
              grew 1.18x, was still on screen at 32.70 and left the film 0.1 s
              of end card. The 2.0x is SPLIT between perspective (4.20 -> 2.60
              m) and 1.24 of node scale: perspective alone needs 2.1 m against
              a 6.6 m focus, which is twice the shelf's blur and would make the
              payoff the softest object in its own frame - the standing
              complaint about this asset. Measured on the still: 220 x 286 px at
              31.60, x 200-421, y 887-1171.
   2. THE PAGE IS PAPER, NOT A GLOWING PANEL.  Same asset, two objects: the
              landscape's page delivers 109 in the film, the portrait's 64 -
              "the darkest large object in its own frame", mean (65,69,65),
              "rust, not paper". Cause: the portrait build is self-lit (base
              0.005, emission 0.28) so it has no magnitude once it leaves the
              bench lights. Emission is now 1.00 with a warm-neutral colour
              (1.00, 0.62, 0.45); the header, the edge rule and the seal are
              PRINTED (dark saturated teal and violet at 0.05/0.04/0.30 of
              emission) instead of glowing, because at 0.22 the teal bar
              rendered near-white and the card read as a screen. Measured fill
              on the render: (178,166,155) against (157,134,123) in v45.
   3. THE LANDSCAPE'S EXIT IS A WIPE.  The shelf is kept (it is the best
              denouement in five rounds) and moved 25 px right - at 920 the
              sheet's left edge was 856 and the hero's resting fingertips reach
              860-870, the critique's "8 px overlap at 32.05". From 31.90 the
              sheet closes on the lens: depth 3.16 -> 1.90 m, which is 3.4x by
              perspective (145 x 190 -> 243 x 318), so the bottom edge cuts
              across a sheet wider than the gap it leaves through, and at 1.9 m
              against a 6.6 m focus the last frames are soft for free. The arm
              reaches REST at 32.10 (was 32.45), so it is out of the sheet's box
              for the whole exit.
   4. THE RELEASE NO LONGER POPS.  The first key of S6_FLY carried a constant
              depth of 6.40 while the palm actually sits at 5.2, so on the
              release frame the page jumped 0.61 m away from the camera in one
              frame (z 0.837 -> 1.446 between 30.900 and 30.933 on the emitted
              track) - a 10 % pop in apparent size. The key is now None (the
              palm's own depth) and the approach to the lens is spread over
              three keys: measured 0.0, 1.4, 1.8, 2.9, 3.8, 4.6, 5.1, 6.4, 8.0,
              8.9, 9.1 m/s to the peak, then down to 2.6 and 0.1 at the shelf.
   5. THE HERO TAKES THE RESULT.  "His hands stay open at his sides the whole
              way" - a grip event at 30.40 closes the left hand on the page for
              0.30 s and lets go on the release frame. The page had ridden an
              open palm for 2.0 s before.
   6. WHAT THE FILM DOES TO THIS ASSET, MEASURED AND HANDED BACK.  The grade is
              not one curve: the same page measures 124.6 -> 102.7 in the
              landscape (0.82) and 137.5 -> 66.3 in the portrait (0.48), on
              frames cut from the same clip. The portrait's grade darkens the
              frame's middle by half where the landscape's keeps it. Reaching
              the critique's 115-130 in the portrait by brightness alone would
              need the page clipped white; the emission is set to the strongest
              value that keeps the print readable.
    Build (the defaults are 8 s at 24 fps - the deliverable needs all four):
      python3 build_scene.py --layout landscape --res 1920x1080 --duration 40 \
          --fps 30 --state day   --out shot1080.json
      python3 build_scene.py --layout landscape --res 1920x1080 --duration 40 \
          --fps 30 --state night --out shot1080-night.json
      python3 build_scene.py --layout portrait  --res 1080x1920 --duration 40 \
          --fps 30 --state day   --out shot1080-vertical.json
      python3 build_scene.py --layout portrait  --res 1080x1920 --duration 40 \
          --fps 30 --state night --out shot1080-vertical-night.json
    S6DEBUG=1 prints the hero's left wrist in screen space from 30.6 to 32.4.

v45 - the critique's 3D items from v43 (critique-v43.md). One scene change, one
      material change, one measurement handed back.
   1. THE SHELF.  Through v44 the flight spent its whole scale on the exit: the
              page grew 1.0 -> 1.6x and was gone by 32.25, so the 2.6x peak fell
              on frames where nothing was in the picture, and the last 0.3 s was
              a sliver sliding out of the bottom edge. The path now climbs to
              2.0x (156 x 200 px) by 31.50 with its top edge at 870 IN THE FILM,
              holds the whole sheet for 0.55 s and leaves in 0.25 s. Authored 24
              px high on purpose - see 4.
   2. THE PORTRAIT'S PAGE CARRIES ITS OWN LIGHT.  Same asset, two objects: the
              landscape's page measured fill 131 and warm (149,134,119) with
              4.5 % teal; the portrait's measured fill 108 and cool (97,112,111)
              with 0.0 % teal - a grey panel that glows. The portrait build now
              swaps five materials (S6_PAPER_P, S6_TEXT_P, S6_HEAD_P,
              S6_EDGE_P, S6_SEAL_P): warm paper with an emissive lift, and ink
              strong enough to survive the grade. The landscape's page is left
              exactly as measured, because it measures correctly.
   3. THE RELEASE IS VISIBLE.  The hero's left hand used to drift from the
              release pose to REST over 1.7 s, so at 31.60 its fingertips were
              12 px from the page's corner and the sheet read as held half a
              second after it was let go. The hand now starts down at once and
              is clear by 31.30. The portrait's page is lifted 28 px so its
              bottom stops merging with the hero's crown at 2x.
   4. THE BACKGROUND OFFSET, MEASURED AND HANDED BACK.  The delivered film's
              background sits 10 px left and 24 px down from the same frame of
              the clip it was cut from (row and column profile correlation at
              32.0, best fit over 800 rows and 1500 columns, RMSE 13 and 9.6).
              That is a compositing offset, not a scene one: every screen
              position the critique measures is in the film, so the s6 plateau
              is authored 24 px high to land where the film needs it. It also
              means the whole background is 24 px low in both cuts.
   5. THE GRAIN, RETURNED.  Cannot be reproduced in the scene or in the clip.
              At 17.70 the delivered film oscillates with a 3-ROW period, not a
              1-row dither (rows 43,41,41,43,41,41 at x 600-1000, y 20-50), and
              the clip it was cut from is flat 43,43,43 there. Measured over 130
              patches of sky: film 0.2-2.4 luma even/odd, clip 0.0-0.4. The
              scanlines are added downstream of this render.
    Build (the defaults are 8 s at 24 fps - the deliverable needs all four):
      python3 build_scene.py --layout landscape --res 1920x1080 --duration 40 \
          --fps 30 --state day   --out shot1080.json
      python3 build_scene.py --layout landscape --res 1920x1080 --duration 40 \
          --fps 30 --state night --out shot1080-night.json
      python3 build_scene.py --layout portrait  --res 1080x1920 --duration 40 \
          --fps 30 --state day   --out shot1080-vertical.json
      python3 build_scene.py --layout portrait  --res 1080x1920 --duration 40 \
          --fps 30 --state night --out shot1080-vertical-night.json
    S6DEBUG=1 prints the hero's left wrist in screen space from 30.6 to 32.4 -
    the probe that found the hand still sitting on the page's corner at 31.5.

v44 - the critique's three faults from v42 (critique-v42.md), plus the 3D items
      of its smaller list. The round's spine is its correction of its own v41
      note: the result must come AT THE VIEWER, not into the one free hole in
      the frame.
   1. s6 GOES TO THE LENS.  Released at 30.90 (was 29.70), face squared by
              31.10, and it travels at the camera: the depth closes 5.95 -> 2.35
              m so its apparent size grows 2.6x by perspective, and it leaves
              through the bottom edge by 32.30. Authored in screen space plus
              depth (S6_FLY), not as a 3D chord, so the exit point is chosen and
              the page never crosses the plate or the hero's face. The portrait
              releases at 30.70 and is at its final presentation by 31.20, 1.2 s
              before the fade. The hand LIFTS the page to the release (A_POSE
              carries the ask up to 30.90); through v43 it was already lowering,
              so the film's last object left a hand that had stopped holding it.
   2. THE HAND NO LONGER GOES THROUGH THE SHOULDER.  The 5.13 m/s spike the
              critique named three rounds running is a path defect, not a solve
              defect: the aim pose of every link is on the far side of the body
              from the rest pose, and the straight line between them passes
              23 mm from the shoulder, where the arm folds double and the euler
              that aims the upper arm is singular. arc_path() swings the hand
              around the shoulder at a constant radius, sampled evenly in time.
              Measured: worst net hand 5.13 -> 3.61 m/s, no fold closer than
              0.284 m, no euler flip above 0.44 rad (was 3.0).
   3. THE RESULT IS NOT ONE OF THE SHEETS.  A violet seal on both faces
              (PAGE_SEAL) - the brand's second colour, which appears nowhere
              else on paper - plus the teal rule and letterhead that v43 added.
              The teal's emission drops 0.90 -> 0.50: at 3 m the edge was a
              lightbox, and the seal now carries the identification.
   4. THE s6 PAGE RISES FROM THIS CUT'S OWN STATION.  DOCS_TRAY came from
              docs_world(), which is nailed to the landscape slot; in the
              portrait that point is 361 px outside the left edge, so the page
              entered from off-frame with no origin. It now comes from PLACED,
              and in the portrait it crosses the frame from the documents worker
              to the hero's palm - the return leg of the s2 request.
   5. THE GRAIN IS NO LONGER A 1-ROW HASH.  Two decorrelated sin-hashes summed.
              (The critique's 3.6-luma even/odd offset does not reproduce on the
              delivered v43 frames - measured 0.02 luma in four sky patches - but
              a hash whose rows correlate is a defect waiting for a gradient.)
   Still wrong: the page passes in front of the code worker's jaw for ~0.2 s on
   its way out (there is a 23-px gap between his head and the hero's, so no exit
   path clears both); the portrait's page can only reach 1.7x before the hero's
   head stops it; the row still repeats its module; DOF is still a weak cue.

v43 - the critique's three faults from v41 (critique-v41.md), plus the 3D items
      of its smaller list. The round's spine is one sentence from the brief's
      «Грамматика обмена», step 2 - "принимает, поворачивает, читает, разбирает
      на части" - which the hero had never been seen to do in any of the four
      beats.
   1. THE HERO HANDLES THE REQUEST, ONCE PER BEAT, IN THE HAND.
              s2  the digest lands in the right palm at 9.66; the hand now holds
                  still from 9.58 to 9.98 (it was on its way down to REST, so
                  the card rode a moving hand - the critique measured 2.06 /
                  2.31 / 0.81 px a frame and called it "the card drifting, not a
                  grip"), the fingers close at 9.72 and the wrist rolls 12 deg
                  by 9.88 about the palm's own normal.
              s3  the report is turned over in the hand at 11.6: 180 deg about
                  the room's vertical axis over 0.5 s, so it reads face, edge,
                  back. It used to be held dead still for 2.6 s.
              s4  the head turns to the worker each chip leaves for, 0.3 s after
                  it leaves: 17.58 to the documents station, 18.02 to the code
                  station, 18.46 to the media station, 0.22-0.26 rad each.
              s6  the page is turned over in the palm at 29.30-29.70 and released
                  at 29.70 (it used to be held from 28.90 to 30.60 - the film's
                  stillest 2.9 s, in its payoff).
   2. s4's CAUSALITY, the 3D half. The media station's window moves 18.20 ->
              18.50: the research chip leaves the palm at 18.16 and lands on that
              station at 18.52, and the worker used to start 0.32 s before
              anything reached it. (The card's half - the header held to 19.28,
              the tick moved there, the 19.58 tick deleted - is the editor's.)
   3. THE RESULT ENDS ON THE INVITATION, FACING THE LENS. The page's top edge
              is at 649 in the landscape - the plate's bottom border, measured
              on the render, not computed - and at 896 in the portrait, 3 px
              under the border at 893. Over the last 0.3 s of the flight it
              squares up to the camera, so the 76 x 98 px face reads at rest
              instead of arriving foreshortened (the critique measured 74 x 34,
              39 % of its height). The portrait releases at 31.0 and lands at
              31.5, as ordered, so the last second of the cut is not dead.
              Its teal rule is now VISIBLE: `sheet()` builds its edge 6.2 mm
              thick inside an 11 mm plate, i.e. buried, and the v42 "teal edge"
              rendered as nothing - measured, not one pixel of the s6 page had
              green over red. brand_sheet() puts a 13 mm rule and a letterhead
              bar ON each face, on both sides, because the page turns over.
   4. THE PAGE WAS UPSIDE DOWN. `sheet()` puts its heading bar at local -Z, and
              the s6 page's basis had +Z on the room's up axis, so every frame
              of it since v41 has shown the heading at the bottom and the lines
              above it. z_hint is now DOWN. Same for the s2 carrier.
   5. THE PALM IS NOT A MITT ANY MORE, it is a hand: a second, thinner digit
              rides each jaw 12.5 mm inboard, so the open hand shows four
              fingers and a thumb (45 px of palm at 92 px carries 4 x 8 px of
              finger). The hero only - the station workers' hands are 20 px.
   6. THE PORTRAIT'S 10.0 CUT IS NOT A MATCH CUT. The head looks down at the
              digest in his hand at 9.72-9.92 and lifts toward the documents
              station by 10.18 (0.28 rad through the cut), and the left arm
              leaves the palm at 9.94 and reaches for the report at 10.20.
   Measured and NOT fixed: the services bot's hand still spikes to 5.13 m/s for
   one frame at 25.90 (4.32 at 24 fps). It is not the module's tempo - the
   window change had no effect - it is a branch flip in the link-arm solve where
   the hand pulls back to 0.216 m from the shoulder and the upper arm passes
   vertical, so its yaw is undefined. Named in the notes; the fix is in
   arm_solve, not in the timing.
   Still wrong: the row repeats its module; 166 of 179 arm moves have no
   anticipation; the s6 page still rises from docs_world() (361 px outside the
   portrait frame, so there it enters from the left edge); DOF is still a weak
   cue over 0.75 m of stage.
v41b - the editor's two findings on the delivered v41b film. Nothing else in
       the scene is touched.
   1. s2 HAS ITS THIRD STEP. The beat stopped at "the hero receives": the
              panel's request drew at 3.04, the documents station was already
              working at 3.30 and the digest arrived in the hand at 9.18, so the
              worker worked before anything reached it, and the two dispatch
              gestures (his right hand at 5.55, his left at 6.45) swept through
              empty air - the card they used to throw was removed in v41. The
              carrier is back as an OBJECT: a 0.128 x 0.092 m page with the
              brand's teal edge drops out of the window into his open LEFT palm
              at 3.02 (seen in flight and seen to arrive), he lifts and turns it
              for a second, and at 4.05-4.85 it crosses the row - 540 px in the
              landscape, 670 in the portrait - and comes to rest standing on the
              documents worker's paper pile. The documents station's window
              opens at 4.90, 0.05 s after it lands, and the media window that
              opened at 5.40 for the removed card is gone: a worker that moves
              without a shown cause is what the brief forbids. See S2'S CARRIER.
   2. THE s6 PAGE LANDS ON THE INVITATION, NOT THROUGH IT. The plate moved up
              and shortened (716-1203 x 578-650 landscape, 264-815 x 830-893
              portrait) and the page, centred on its bottom edge, was 45 px
              below it and 26 px inside it - a sheet cut in half by the card.
              The anchor now puts the page's TOP edge 6 px behind the plate's
              bottom edge, so it hangs under the invitation, tucked beneath its
              edge, and the plate's own fill never crosses it. "Entirely inside
              the card" is not possible: the plate is DOM and its fill is
              opaque (measured on the delivered film: the page's face reads
              230 outside the plate and 11 inside it - 5% of itself), so an
              object behind the plate is an object nobody sees.
   Still wrong: with the media station out of s2 the row is quieter in the
   first ten seconds - one worker and the hero; the s2 landing is on the paper
   pile rather than in the tray, because in the portrait the tray sits behind
   the hero's own hand; the s6 page still rises from docs_world(), which is
   pinned to the AUTHORED documents station and is 361 px outside the portrait
   frame, so in the portrait the page enters from the left edge instead of out
   of the tray (a v41 fault, not fixed here).

v40 - the critique's 3D list from v39 (critique-v39.md, section 1 and the 3D
      part of section 2).
   1. THE LAST LINK LANDS ON THE INVITATION, NOT IN THE SKY. The critique, in
              its own numbers: at 31.5 a stroke left the right worker's hand at
              (1732, 861) and ran to a 12-px bead at (1352, 533) - empty sky
              above the CTA plate - "core 4 px, colour (81,101,112), uniform
              width, no taper, no bloom", standing to the last frame in front of
              the only call to action. It was the fifth link's near piece, and
              the sixth star it ended on was a documented fact that no frame
              showed.
              Now link 4 ends on the CTA PLATE: its top edge in the landscape
              (1160, 640, 20 px inside the edge), its right edge in the portrait
              (798, 890). The far end is a SCREEN point re-solved every sample
              from the camera's own path, exactly like the s2 filament's corner
              (the sway is 0.26 m = 15 px across the two seconds it stands), and
              the tip sits inside the plate so the plate's own fill covers it.
              The line is built the way the s2 filament is: 8.5 mm tapering to
              3.5 mm, the filament's material and level (2.10) in its own
              material object (S6_FILAMENT - two tracks on one material fight
              over emission_luminance), a 90 mm sag, and a landing flare that
              settles to 1.45. Measured on the render at 31.8: core 3 px, peak
              luma 196 on a 53 base, colour (178,207,202) against the s2
              filament's 212 on 60 on the same plate - the same light.
              The arm aims at the same point, so the hand points at what it is
              connecting to (it was aiming at the star: the wrist moves from
              (1688, 890) to (1660, 897)), and star 5 goes back to being a
              background star - it no longer flares at 30.60, because a light
              coming on with no cable to it is the fault v38 named.
   2. THE PALM AT THE CARD'S ROW IS 92 px, NOT 60. The critique measured the
              silhouette at the card's own row: 60 px against a 66 px chip,
              "flush on the left, 5 px over on the right ... a card resting on a
              mitt". The row sits on the HEEL block, which was the narrow one
              (48 mm), so the ratio was right at the palm's widest and wrong
              where the card is. HAND_K 2.20 -> 2.45 and the heel 48 -> 56 mm:
              the palm is 92 px at the knuckles and 83 at the heel, the fingers'
              outer edge 95 px, and with the chip back at 0.55 (77 px) the ratio
              at the card's row is 1.20. The card's centre is now the knuckle
              line, not the palm's centre, so its bottom edge sits 12 px into
              the fingers - the digits show beside the card instead of only
              under it. Portrait: palm 159 px against a 104 px chip, 1.53.
   3. THE ANTENNA IN s3 IS NOT A 3D FAULT AND IS NOT FIXED HERE. Measured on the
              delivered frame at 13.9: the s3 card is x 360-1560, y 486-739, the
              hero's antenna bead is at (945, 669) - 70 px inside the card - and
              his crown at 769, 30 px below the card's edge. The bead is on a
              0.36 m mast: no geometry change puts a 6-px ball that far inside a
              card without either shortening the antenna to a stub (the bead
              would sit on the crown) or moving the hero 60 px down, which
              re-frames every beat and every chip target. It is the card's
              height: to leave the bead visible its bottom edge must sit at or
              above 655, so at 240 px tall the card must grow UPWARD (415-655)
              instead of down from 486. That is one number in index.html.
     Still wrong: at 92 px the hand is still two blocks, a thenar and two prongs
     - a finger can never be drawn in front of a DOM card, so the grip is the
     palm's edges, the fingers beside the card and the thumb at its corner; the
     s6 cable is still a straight-ish diagonal across the lower right in the
     landscape (16 deg at the plate, 62 in the portrait) and it is long, because
     the bot stands at the frame's edge and the plate is at its centre; the DOF
     cue stays weak (0.75 m of stage); f/2.2 still refuses a few frames; four
     workers still repeat their module; 166 of 179 arm moves measure no
     anticipation.

v39 - the critique's 3D list from v38, and one number the owner asked for twice.
   1. THE PALM IS 1.19x THE CARD, AND IT READS AS A HAND. The critique's rule:
              palm >= 1.15 x chip. v38's palm was 58 px against a 77 px chip, so
              the card still covered the hand edge to edge and the take could not
              be seen - the owner's note for the third time. HAND_K 1.60 -> 2.20
              (a body proportion, so it is the same in both cuts; the chip is
              CSS-scaled, which is why the two cuts need different numbers).
              Measured on the emitted scene: the palm is 80.1 px wide in the
              landscape and 138.6 px in the portrait. With the chip at 0.48
              (67 px) the landscape is 1.19x and 6.5 px of palm shows on each
              side of the card; the portrait needs NO chip change - its palm was
              already 101 px, not the 58 the critique assumed, so at 0.55 its
              ratio is 1.33.
              The palm is also no longer a box: two stacked blocks, 62 mm at the
              knuckles and 48 mm at the heel, so the outline steps in above the
              fingers; a thenar bump on the thumb side, so it is asymmetric; and
              the dark grip pad is a flattened ellipsoid instead of a rectangle,
              because at 80 px a rectangular pad is a printed label.
   2. THE LAST LINK IS NOT REELED IN. s6's cable at 30.7 has been in both cuts
              for two rounds with nothing explaining it. It is the fifth of the
              five single connections and the sixth and LAST star - the moment
              the room is fully wired - and it now stays up to the last frame
              instead of retracting at 31.9 (LINK_HOLD). The act is unchanged and
              still has its wind-up, its draw and its spark; what changed is that
              it leaves the state the film is selling. It is NOT lit from 25.8:
              a permanent bright wire in the payoff beat is what v22 removed.
   3. THE PORTRAIT'S CABLE MOVED OUT OF THE STACK'S SHADOW. Star (930, 330) ->
              (990, 300), so the cable runs 76-146 px right of the cards' edge
              (910) instead of 15-20, and the bow is flipped to -0.060 so it
              bulges AWAY from the stack. Measured on the rendered frame: the
              cable occupies x 986-1056, y 300-1100.
   4. THE REPORT'S CONTACT SHADOW (R15). The paper was uniformly bright under
              the hand. Two authored ellipsoids on its face - a band where the
              palm's silhouette cuts it and one under the thumb - fade in with the
              grip and out as the sheet lifts. Measured: 63 levels off a 205
              paper (31 %, R15 asks 15 %) with the rim held to +15. This is the
              one contact in the scene that has to be DRAWN rather than lit: the
              paper carries a 0.10 emission, so a real shadow cannot darken it.
     Still wrong: at 80 px the hand is still a mitt - the palm is two blocks and a
    bump, not a modelled hand, and in s6 both palms are open to the camera for
    three seconds; a finger can still never be drawn in front of a DOM card, so
    the grip is the thumb at its edge and the fingers under its bottom edge; the
    DOF cue stays weak (0.75 m of stage); f/2.2 still refuses four frames, spliced
    from f/2.8; four workers still repeat their module; 166 of 179 arm moves still
    measure no anticipation.

v38 - the owner's third note (the hero's hands) and the critique's two 3D items.
  1. THE FIFTH BOT CAN NOW HOLD WHAT THE FILM HANDS HIM. The owner: "the fifth
              bot still interacts very crookedly with the scenes' content, and he
              is the assistant the user talks to." Measured, he was right, and
              the cause is one joint plus one size:
                - the wrist was identity for the whole film, so the hand always
                  followed the arm. At 17.28 the forearm is horizontal, so the
                  palm faced UP AND FORWARD while the task card is a vertical
                  rectangle: a vertical card cannot be held by an upward palm,
                  so it was pinned across the hand instead.
                - the hand was 33 x 34 px and the card 77 x 25 px, so the card
                  covered it completely and read as a label on the wrist.
              Now: HAND_K 1.80 -> 1.60 on the hero's hand only (the wrist node's
              scale, so every coordinate the DOM is aimed at is untouched), the
              palm is 0.060 x 0.042 x 0.030 instead of a 0.054 x 0.042 x 0.040
              cube, the wrist is KEYED to turn the palm at the camera whenever
              he receives, holds or presents (solved per sample: the target is a
              world orientation, divided by the arm's own), and the fingers
              CURL 0.85 rad toward the camera as the grip closes. The turn has
              a 2-frame dip the other way and 12-14 frames to arrive; the
              fingers-down/fingers-up target flips while the aim's weight is
              zero, so no frame shows a spin. Nothing rolls in the night.
  2. THE PORTRAIT HAS ONE CABLE. v37's two left the same hand 30 px apart and
              shared 80 % of their path - "one cable with a 210 px spur". One
              cable to one star at (930, 330), 790 px, up the empty right column.
  3. THE LINK'S THREAD IS 0.22, NOT 0.38. The critique measured the v37 thread
              at luma 190 against the flare's 213 (89 %, because the emissive
              saturates), so the two firings did not land. At 0.22 the thread
              renders at 178 against 213 on a rendered draft frame: still a line,
              and now a step you can see.
     Still wrong: the hero's palm, face-on at 60 px, is a flat rounded box and
    reads as a slab; the DOF cue stays weak (0.75 m of stage); f/2.2 still
    refuses four frames, spliced from f/2.8; the four workers still repeat their
    module; 166 of 179 arm moves still measure no anticipation.

  1. THE LINK IS ON SCREEN 73 % OF THE BEAT INSTEAD OF 23 %, AND IT EASES.
             The geometry is v36's, untouched (corner, bead, 8 mm bow, width).
             What was wrong was time: the line was fully lit only at 3.40-3.83
             and 6.53-6.97 and both ends were a single-frame pop (276 of 276
             samples lit -> 12 in one frame at 3.87). Now one node, alive from
             3.07 to 8.19: drawn out of the corner at 3.04, two firings held
             1.35 s each (3.40-4.75, 6.36-7.60), a 38 % thread between them and
             after the second, every edge eased over 5-6 frames, and pulled back
             into the corner at 7.95 - 0.07 s before the film's panel leaves at
             8.02, so the line goes with the window it belongs to.
             A spark leads each firing along the same arc (3.04-3.42, 6.24-6.62)
             and the antenna bead flares when it lands, not when the line starts
             drawing: the direction the two-event version had is back.
  2. THE THREE s4 CABLES FAN 38 deg, NOT 11. v36's anchors sat in x 1770-1858,
             a 167 px column, so three wires from one hand read as a tassel. The
             column cannot widen sideways, so they are separated VERTICALLY:
             y 706 / 408 / 152 against a hand at 869 - lengths 194 / 471 / 721 px
             and 37 / 11 / 4 deg off vertical. In the portrait it is TWO cables,
             not three: the hand is 29 px from the frame's edge and every cable
             must run up-left into the same 170 px column, where three can only
             differ by 8 deg; two are 399 and 976 px long, 2.4:1. The third star
             still lights - it is connected, it just has no cable drawn to it.
  3. EVERY STAR A WIRE CAN END ON IS 6 px. v36 enlarged the six it touched and
             left five at 2-3 px, so the wires at 3.40 / 7.60 / 24.20 / 30.60
             still ended on nothing. Radius is now 0.00108 x the star's distance
             from the camera, so all nine read at 5.5-6 px; a star is a fixed
             apparent size, not a fixed radius in a room.
  4. THE BROW'S GAP IS 25 mm, NOT 10. 10 mm is 3 px at 1080p and the two halves
             merged into one heavy bar again; 25 mm is 12-13 px, and the lift
             now reads on both halves.
  5. the spark that leads the link was 16 mm at 2.4 on the first still of this
             pass and measured 25 px across on the frame - the v35 "a dot bigger
             than any star in the frame" fault at a new address. 10 mm at 1.9 is
             a 3-4 px core and about 8 px with bloom.
    Still wrong: the chip is still 77 x 23 px against a 20 px hand and the grip
   reads as contact, not as "he took it" (a real pinch needs a two-jaw rig, and
   the chip is DOM); the DOF cue stays weak because the stage behind the hero is
   0.75 m deep - deepening it means restaging the bench and re-tuning the rim,
   which is a new scene, not a fix; f/2.2 still refuses four frames (247, 349,
   646, 657), re-rendered at f/2.8 and spliced; the four workers still repeat
   their module four or five times in forty seconds; the hands are 20 px; 166 of
   179 arm moves still measure no anticipation.

v36 - the critic's v35 faults, all eight of the 3D ones, and one engine finding.
  1. THE LINK IS 570 px LONG AND ANCHORED TO THE PANEL'S CORNER. v35's thread
             was 10 px of 1-2 px line between the panel's bottom edge (y 640) and
             the bead's top (654) - "a speck you cannot read as 'the answer comes
             through him'". The top end is now the panel's bottom-left corner:
             (397, 632) landscape, (130, 1058) portrait, both on the corner's
             own radius so the line's end is covered by 1-2 px. It runs to the
             bead at (965, 668) - over the hero's crown at 684 with 16 px to
             spare and clear of every face.
             The end is anchored in SCREEN space, and that is the work: the
             panel is DOM and fixed to the frame, while the plate's camera sways
             across s2 and the panel itself scales 1.00 -> 1.02, so a fixed room
             point and the corner drift apart by ~24 px over the beat - measured:
             (410, 629) at 3.0 against the corner's (400, 640), (397, 632) at
             6.5 against (389, 651). The node's translation, rotation and length
             are re-keyed every sample: the top end follows the corner, the
             bottom end stays on the bead (which swings on the mast), the bow
             sags 8 mm away from the panel's edge so the line is a wire and not
             a border.
  2. THE BUNDLE'S ANCHORS MOVED TO STARS THE CARDS DO NOT COVER. In v35 two of
             the three cables ended on the "deck" card's bottom edge and were
             hidden from 15.4 to 20.9. Stars 3, 0 and 1 project to (1782, 629),
             (1629, 493) and (1660, 378) while the cards cover x 165-1753, y
             291-553. Stars 6-8 are new and are placed by SCREEN position - in
             the sky right of the stack (1830/1895/1770 x 205/440/615) and, in
             the portrait, right of the cards and above R8's rail at 840.
  3. THE s3 HAIR ENDS ON A STAR. Star 2 stood behind the report card, so the
             link was cut at the card's corner and read as a scratch. It is
             moved to (1690, 268) landscape / (950, 800) portrait, clear of the
             card in both cuts. Star 5 was BEHIND THE BACK WALL (z -6.8 against
             the wall's -6.6) and had been invisible since v32, so the last link
             of the plate ended on nothing; it is moved in front.
  4. THE GRIP. The fingers travel 21 mm instead of 17 and drop 3 mm as they
             close, and the thumb comes down 0.42 rad on what they have taken -
             v35's hand closed on air above the chip, 13 px of gap change.
  5. THE NIGHT IS DARKER. Two light bugs: rimLeftR was missing from NIGHT_SCALE
             (365 W at night against its twin's 73) and "world" fell to the 0.85
             default. With both fixed and the ambient 13 % down the night is
             38.1 against the day's 60.9 - ratio 0.63, was 0.66.
  6. THE BROW MOVES. The band is two pieces now, 4.8 mm of lift and 0.11 rad of
             inner-end tilt per event, 1-2 frames after the mouth - the critique:
             "the owner's 'livelier' is carried by the brow, not the mouth".
  7. DEPTH OF FIELD IS ON, and v32's engine finding is now only half true. The
             frames v32 named as refusals (28.1, 28.2, 34.4, 34.5) render with
             this drifting camera, and so do 80 sampled frames. But the path is
             still fragile at wide apertures: f/2.0 refuses frame 315, f/2.2
             refuses 247, 349, 646, 657 and 717 - one frame each, always the
             same ones, at the delivery resolution - while f/2.8 renders them.
             Landscape ships at f/2.2, focus 6.6: the hero's hands are 0.67 px
             soft, the row behind him 1.6, the wall 5. Portrait f/2.8 at 4.9:
             the hero 1.0 px, the back rank 3.4 px. The five refused frames are re-rendered from
             the same scene at f/2.8 and spliced in (see scene-v36.md §9).
  8. THE RIGHT EDGE'S TEAL BAND IS GONE. Not the compositor: rimLeftR at 0 W
             drops it from RGB (172,216,205) to (26,31,38). The cool rim pair is
             a one-sided rectangle at x +-5.2, z -4.2, where the frame's edge is
             x 4.34 - its near corner sat inside the picture. The pair is at
             +-6.6 now, 1.45 m up, energy 330 -> 430, size 2.2 -> 1.8.
    Still wrong: the four workers still repeat their module four or five times;
   the hands are 20 px; the bench patches are a disc trick, not a texture; 166
   of 179 arm moves still measure no anticipation on move_profile (unchanged
   from v35 - the station choreography is cyclic and blends its moves); the
   portrait's cables still start inside R8's rail zone because the hand does.

v35 - the critic's three faults from v33, plus the four smaller 3D items.
  1. THE LINK ENDS ON THE ANTENNA BEAD, IN BOTH CUTS, BOTH EVENTS. v34 moved
             only the portrait and the landscape kept the palm; measured on the
             delivered film at 6.5, that leg crossed the media worker's face at
             x 1138 for y 883 - 20 px from his left eye's centre, 12 px from its
             edge, with the bloom of a 6 mm hairline on his cheek. There is no
             long clean leg to be had: the window point is 100 px above the
             hero's crown and his head is 180 px across, so every line from the
             window to a point on him either crosses his own face or has to pass
             x 1100 at eye height, which is the media worker. The bead is the one
             point under the window with clear air. Cost, named: the landscape's
             visible thread is 26 px instead of 600, so ASSIST_TIP flares on
             both events and the packets (reqDown 2.98, ansUp 8.16) carry the
             hand traffic. The bead is a MOVING target - it is on a 0.25 m mast
             and the head pitches 0.20 rad during the nod - so bead_pt() asks
             the same head sampler that emits the track, and the link follows it.
  2. THE TAKE. `arm_assist_-1` was byte-identical from 16.40 to 18.30: the palm
             hold that v31 built to catch the chips was a static pose. A take is
             now layered on top of the hold, once per arrival, on the receiving
             hand: forearm 0.10 rad up over 4 frames, fingers close over 3
             starting 2 frames after the chip stops, upper arm 0.045 rad 3 frames
             behind, head tips 0.075 rad toward the hand, both back over 8. The
             hand rises 24 px and returns; it is zero at every arrival, so the
             three protected palm coordinates do not move.
  3. THE BUNDLE. The integrations bot's connection to the stars was one bright
             rod, on screen 0.6 s of a 6.4 s beat. s4 is now the beat where it is
             PLUGGED IN: three bowed cables from a raised hand to three stars,
             standing for the whole beat, twitching 3 frames at each clamp. The
             stars are 2-4 px and have no bead of their own (0.022-0.030 m ->
             0.0055-0.0079, and the contact flash is a third of what it was). The
             five single connections in the other beats are bowed too.
  4. faces, materials, floor. The mouth is three pieces and the two ends roll up
             (a box cannot bend; a wider slot never read as a smile). One brow
             angle per worker. Three shell roughnesses on head, torso and arm
             instead of one on everything. Eight rough patches on the bench so
             the floor is not a mirror. The cool rim is a mirrored pair and sits
             3.2 m up: as a single light at 1.1 m it pooled at the bottom-left
             corner - measured, (79,153,138) there against (26,30,38) at the
             other corner - which is the "light leak" the critique found.
       Still wrong: the landscape has lost its one long connection line (see 1);
       the four workers still repeat their 8 s module; the hands are 20 px and a
       grip is a 13 px change; the depth of field is still off (the engine refuses
       frames on the DOF path with this camera drift).

v33 - the copy's round: the words moved, the objects did not, and three pictures
      were asked of the plate. Two of them are here; the third is HTML.
  1. THE HEAD WAS FROZEN FROM 8.10 s TO THE END OF THE FILM. Not a taste call -
             a bug, and the largest single reason the hero read as "a serious
             dummy". The v31 head table had a second block of keys appended
             after the (40.00) key - the s2 nod, the lift at 6.40, the s3
             look-down - and kf_c1 both walks its list in order and returns
             keys[-1] for any t past ts[-1]. ts[-1] was 8.00, so from 8.10 on
             the head held one pose: no look down at the three chips arriving in
             his palms, no lift for the CTA, no nod, for 32.7 s. Measured on the
             v32 JSON: the pitch is -0.06 at 8.10 and -0.06 at 39.9. The block
             is deleted, the two moves it was meant to carry are in the sorted
             list, and the head is live for the whole clip.
  2. the two reactions the copy asks for, authored at last: a six-frame flick
             up to the panel as his answer lands (0.18 rad, ~15 px of eye
             travel, displayed peak 3.43) and the nod 0.06 s after the file
             reaches his palm (displayed peak 6.67). Plus a 3 deg head tilt on
             each - a head that only pitches is a mount on a hinge.
  3. the panel link. Two hairline filaments, drawn, held, dissolved: his answer
             UP from his hand to the window at 3.35 and the file DOWN into his
             palm at 6.30. grow_line, the integrations bot's own primitive, a
             third of its width. Measured clearance from the hero's own head:
             12 px (landscape 3.35) and 12 px (landscape 6.30); in the portrait
             the 6.30 leg crosses the documents worker's head by about 20 px for
             0.4 s - the portrait has no corridor between the hero's head (r
             147 px) and the two workers either side of it (r 128 px, gaps of
             2 px and -12 px), and it is named rather than hidden.
  4. the request lands at 2.98, not 3.62. The copy puts the question on screen
             at 3.00 and the answer at 3.35, so the packet was landing after the
             answer it caused.
       Still wrong: the portrait's link crosses the documents worker (see 3).
       The line is still a straight chord, so it is a filament and not a drawn
       curve. The four workers still repeat their 8 s module four or five times.

v32 - the owner's round on v31 and the critic's three faults. The largest change
       since v12 is structural: THE PLATE IS NO LONGER A LOOP.
  1. one continuous performance. Through v31 the plate was 8 s replayed five
             times at five offsets. Every cut therefore landed on a pose the
             viewer had already seen, and the row restarted its pantomime five
             times in 33 s - which is what the owner hears as "jerking at the
             cuts". The scene is 40 s long and the film plays it straight
             through: plate time = film time, no offsets, no rotation, no mod 8.
             A cut now changes the graphics and nothing else. Measured on
             draft renders, the frame at t against the frame at t+8 differs by
             5.4-8.0 mean luma (v31: 0.24-0.33, i.e. grain).
  2. four clocks. Rewriting every station for 40 s would have been a new
             choreography per worker; instead each keeps the 8 s module it was
             authored on and gets its own PERIOD (docs 7.40, code 8.90, media
             9.70, net 11.30) plus a slow +-3 % wobble of that period. The map
             is continuous and lands on the module's own seam, so nothing
             jumps; the four are never in lockstep; and no station's cycle is
             the same length twice. The hero, the packets, the wires and the
             camera are authored on the plate clock and never repeat at all.
  3. the top node is gone. Not "the lamp looks bad" - the point the connections
             radiated from has no meaning now. coreLamp, both rings, markGlow
             and the four feeds from the sky are removed, and the upper half is
             left empty. The light they threw is replaced by `backWash`, a wide
             soft violet wash on the far wall with no source in frame, so the
             room does not go dark (mean luma 0.23, unchanged from v31).
  4. the fifth worker is the junction. Packets start at his hand and come back
             to it; two of them are the request and the answer going to and
             from the window; his chest strip and shoulder lamps pulse on the
             six moments a result comes back to him (7 pulses in 40 s, not the
             15 a loop produced). The row glances at HIM - three heads, at 4.1,
             9.3 and 13.7 - instead of at a mark that no longer exists.
  5. the integrations bot connects to the STARS. Its three service nodes are
             gone; six small emissive spheres sit on the far wall (per layout,
             so they stay inside both frames) and six wires grow out to them at
             3.4 / 7.6 / 12.2 / 17.8 / 24.2 / 30.6. A connected star stays lit.
             This is the one worker whose silhouette is its connections, so the
             destination had to be real geometry.
  6. mime. The critique's note was that "shoulders, elbows and trunk hold one
             pose for 33 s". Each body now carries an idle layer with its own
             period (bob 1.2 cm, roll 0.7 deg - 4-8 px at delivery) and each
             head gets a slow wobble plus a 0.9 s lift-and-tilt when a packet
             lands on it. The head is emitted from the same body function the
             arms are solved from, so a swaying trunk carries its arms.
  7. the palms, 120 px inward. The critique's fault 1: CH_PALM[0] sat 3.6 px
             from the media worker's chest, so "in his hand" and "pinned to a
             worker" were the same rectangle. The landscape palms are now at
             (847, 978) and (1097, 975) - 130 px and 88 px from the nearest
             station's chest, still 35 px below the chin. The portrait pair is
             solved separately, to (427, 1659) and (650, 1660), either side of
             the chest at (544, 1645) the critique asked for, and 250 px clear
             of the rail. Both were solved numerically against each cut's own
             camera at 17.30 s, not eyeballed.
       Still wrong: the palms-inward pose tucks the elbows against the body, so
       the "open hands" reading is weaker than v31's wide arms - the chip has to
       carry it. The four workers still repeat their own 8 s module four or five
       times; only their period, their body and their head differ. The stars sit
       inside the title band in the portrait (y 668-1098). The hero's hands are
       20 px and a grip is a 13 px change. No contact shadows beyond the five
       discs (R15), and 14 of 15 hand contacts are still silent (R20).

v31 - the owner's second half: the scenes must act THROUGH the hero. The critic's
      fault 1 is that the plate has no gesture at all in 33 s, and fault 2 is
      that every task chip crosses his face on the way to his chest.
  1. the open palm  the fix for both faults is one pose. Scene 3.05-3.95 holds
             both hands open at (710, 975) left and (1200, 975) right in
             1920x1080 - 244 px either side of his centre line, 35 px BELOW the
             chin (940) and outside the face box (x 830-1090, y 680-940) in both
             axes. A chip descending from the s4 card (bottom y 600, x ~960) to
             (710, 975) crosses y 940 at x 733: 97 px clear. To (1200, 975) it
             crosses at 1178: 88 px clear. The pose was solved numerically
             against the plate's own camera (not eyeballed), and the hands are
             held in WORLD space, so the drifting camera moves them ~23 px
             across the 0.9 s handover - the measured position at each of the
             three protected arrivals is in the delivery note, and each chip
             should be aimed at the palm at ITS OWN arrival.
  2. the grip  the assistant's two fingers were never keyed - they hung open for
             the whole loop, which is why "the palm closes" could not be
             answered from the plate. bot_arm already had the jaw nodes and
             ArmRig already closed them by translating them together; the same
             channel is used here (0.026 m apart open, 0.009 closed, the rest
             position the hand was built with, so the open hand is unchanged).
             Four closes, each starting 2 frames AFTER the thing it grips
             arrives (R13): 3.07 left (chip 1), 3.51 right (chip 2), 3.95 left
             (chip 3), 6.88 left (the s3 report card, film 12.4). No two hands
             close together.
  3. the nod and the lift  the head now has two gestures. A nod into the first
             chip (3.03 -> peak 3.18 -> settled 3.42, ~11 px of eye travel) and
             a lift at 6.90 (~13 px up) which is s2's "the answer arrived" AND
             s3's "he looks up at his own card" - because film 3.35 and film
             12.4 both map to scene 6.95. That collision is a property of the
             six offsets, not a choice; one gesture serves both readings.
  4. kf -> kf_c1  the arms and the head were sampled with per-segment easing,
             which stops a limb dead at every key. The C1 sampler already in
             the file (continuous tangents, a stop allowed only at a declared
             hold) is used instead: the palm hold is still exactly still, and
             the approach to it is one arc. Measured on the emitted tracks, the
             largest change in hand speed between adjacent frames fell from
             6.9 mm to 6.7 mm and the head's from 0.055 to 0.042 rad/frame; the
             real gain is that no key is a dead stop any more.
  5. the palm is emptied  the violet task card used to come back into the right
             hand at 2.85 and stay there, so the right palm was full of card at
             exactly the moment the chips land in it (measured on a still at
             3.60: the card is larger than the hand and covers the fingers). It
             is now absorbed by the media station at 2.05-2.35, like the chips
             are absorbed. The sheet in the left hand leaves 0.4 s earlier
             (6.10-6.70) so the hand is empty when it closes on the s3 card.
  6. the badge that never pulsed  v29 gave the assistant's chest strip and its
             shoulder lamps their own named materials so a track could animate
             them, and both v29 and v30 reported the badge answering on each
             arrival. It never rendered. bot_body was handed the material
             OBJECT, so rbox() copied it inline onto the mesh and the named
             material - the one the track drives - was used by nothing. Proof:
             setting that material's emission from 0 to 8 changed 0 pixels on
             the plate. It is now passed as a name; the same test moves 4003 px,
             and the chest strip measures 134.7 luma at rest against 151.4 /
             153.7 at the first two pulses, +17 to +19 where the v29 note claimed
             +21 on the strength of a still that was measuring the head's
             shadow.
      Still wrong: the hands are 20 px and the grip is a 13 px change in a
      13 px gap - it reads as a silhouette, not as fingers. The wide palm pose
      is symmetric, which is what the critic asked for and what makes it read
      as a hold rather than as a gesture; the asymmetry is carried by the head
      and the two hands' timing instead. In the portrait the same world pose
      puts the palms at (142, 1637) and (966, 1639) - wide, near the frame
      edges, and 190 px below the code station's chest, so the v30 accident
      ("the media station lands where his hand already is") is now a gap the
      editor has to close with a path. The antenna bead is still inside the
      portrait's text band: that is the card stack's to fix, not the plate's.

v30 - the owner's composition round and the critic's vertical fix, done in one
      pass because they point the same way: a fifth worker that reads as the
      hero, and a portrait whose task objects land on chests rather than faces.
  1. the seam  the 3-px dark line down the hero's trunk - carried as "the
             designer's, unmoved" for three rounds - was neither shading nor a
             shadow. disc()'s default axis is "x", which lays the cylinder on
             its side, and the five contact patches under every worker were
             emitted with that default: a 0.84 m disc standing upright inside
             the body, seen edge-on as a 2-px black line from the neck to the
             floor. The ablation is unambiguous: deleting the body made it
             vanish (against dark bench there is nothing to see), deleting the
             head, the arms, the two props, or any single light did not.
             axis="y" on all nine patches. Measured on the landscape frame,
             y 860-1020: the column at x 971 sat 31 luma below its neighbours,
             now 7. It is also the first time R15 is actually met - the patches
             lie on the bench instead of standing on it - which is why
             CONTACT_RAMP had to be re-tuned: an opaque black disc lying flat
             reads as a hole (outer ring 0.0017 -> 0.020, radii 0.335 -> 0.27).
  2. the hero  landscape: 1.25 -> 1.42 at z 0.75 (was 0.42), so it stands 0.70 m
             in front of the row instead of 0.32 and is 1.57x its height on
             screen. Head top 743 -> 713 against the row's 784-791: the hero is
             the only thing above them and the only thing in front. The row is
             splayed 0.20 m wider each side (0.585/1.75 -> 0.70/1.95) so dark
             bench shows either side of the hero instead of the code screen and
             the media strip. It is NOT pushed back: this camera looks down
             2.7 deg, so depth reads as height, and pushing the four back would
             have raised them toward him. The ceiling on his size is the
             antenna bead - ~50 px above the head top, and the film's card
             block ends at y 660; at 1.42 the bead sits at 666.
  3. the lift  portrait: the camera drops from 1.30 m to 0.62 m and aims at 0.80
             instead of 0.88 - a 144 px lift in 1080x1920. The hub's chest goes
             1760 -> 1617 (91.7 % -> 84.2 % of the frame), 111 px clear of the
             caption strip it sat in. Lowering the camera rather than only
             pitching it down is what also makes the hero the HIGHEST head in
             the frame: at 1.30 m the near worker falls 165 px below the front
             rank, at 0.62 m it rises 83 px above it, because a lower camera
             moves near things up faster than far ones. R9 survives as a side
             effect: the bench/wall junction goes 1305 -> 1386, so the stage's
             top edge moves DOWN, not into the title band.
             The back rank moves from 2.45 m behind the front one to 1.60: at
             this lift the old depth put their head tops at 1046, behind the
             chat window's lower edge (measured 1090 in the v29 film). At
             1.60 m they land at 1112 - 22 px clear.
  4. the four, splayed  portrait front rank +-0.60 at z -0.45, back rank +-1.05
             at z -1.60: four distinct columns (x 264/816 front, 135/945 back)
             instead of two stacked ones. Landscape 0.70/1.95 at z 0.05.
      Still wrong: the hands, seventeenth pass. The landscape hero is at the
      size ceiling - any bigger and the antenna bead enters the film's card
      block. In portrait he is the highest head but not the brightest thing:
      he is 1.40x a worker and the four are still lit at his exposure, so the
      separation is size and place rather than light. The portrait night is
      7.5 luma above the landscape's (45.5 against 37.8 at 24.0 s): the hero
      now stands between the camera and the one lamp the night keeps, and at
      1.40x he catches more of it. The landscape night is unchanged (37.8
      against v29's 37.3). The media strip still reads as two rows of cards,
      the blade as a pane, and the plate cannot fill the title band.

v29 - the critic's three faults: the hub that never answers, the room that turns
      around at every cut, and a night where all five workers are lit alike.
  1. the hub answers  the assistant's chest badge and its two shoulder lamps now
             have their OWN materials (ASSIST_BADGE / ASSIST_LAMP, identical to
             TRIM / ACCENT_V to the last decimal) because a material track
             addresses a material by name, and sharing TRIM would have lit every
             station's chest at once. Three arrivals in s4 pulse both: film
             17.28 / 17.72 / 18.16 is plate 7.03 / 7.47 / 7.91 (offset 5.15) and
             scene = (plate + 4) mod 8 = 3.03 / 3.47 / 3.91. Each hit is a 0.08 s
             rise, a 0.10 s hold (three frames at 30 fps) and a 0.34 s fall, from
             0.55 to 2.60 on the badge and 2.20 to 5.40 on the lamps - measured
             on a still at 1920x1080, the strip goes from luma 114 to 135, which
             is the +20 the critique asked for. The head goes down at the chest
             once for the whole handover (3.20-3.95), not three times: three dips
             in 1.2 s is a twitch, and the badge is what answers each arrival.
  2. the room stops turning around  the film flips the plate at every cut
             (scaleX(-1), protected), so anything not left-right symmetric
             teleports at each cut, and the two floor pools did: violet
             (77,84,103) in one bottom corner against (75,86,84) in the other,
             swapping sides four times in 33 s. Three changes make the light
             field symmetric: the violet rim is a MIRRORED PAIR at 450 W each
             (was one at 1450), the two asymmetric bench pools became FOUR in
             two mirrored pairs, one colour (teal) and one energy (12), and the
             far wall's warm glow is a pair at 60 W each (was one at 85). The
             portrait override halves with it (rim 820 -> 410, so the pair is
             820 total). Measured at 960x540 draft, same frame: the two bottom
             corners differ by 31.0 luma before and 12.3 after, and the hue
             difference is gone - both corners are now violet. The residual 12
             is the warm key, which is the room's warm half (R18) and the one
             asymmetry the brief asks for.
  3. the portrait assistant, +25%  scale 1.05 -> 1.31. The other half of that
             note - "chest at y 1500 instead of 1730" - is not reachable, and the
             arithmetic is in LAYOUTS: the chest is 0.30 m above the bench, one
             metre is 500 px at this distance and lens, so +25% of body buys
             40 px, not 230. Reaching 1500 needs k 2.8 (a 2.7x worker) or
             z 0.10 with k 1.62, which puts its head at y 832 - inside the band
             the film's titles occupy. At 1.31 the chest lands at 1727 and the
             head top at ~1353, which is 50 px below the title band's edge.
     Still wrong: the hands, sixteenth pass. Contact shadows still 53 luma at the
     contact against 78. The night is unchanged in its light (the pools are
     deleted at night, the rims are at 5%) but the portrait's day mean rose from
     66 to 72 because a 25% bigger worker is 25% more lit surface. The media
     strip still reads as two rows of cards and the blade as a pane. And there
     is a 3-px dark seam down the assistant's centre (luma 73 in a 126 field at
     1920x1080, y 880-1000). It is NOT this pass: the same column in v28's
     delivered clip reads 74.3 against v29's 73.6, and it survives deleting the
     antenna, doubling the fill's size and killing the core's light. Cause
     found in v30: the contact patches were standing on edge - see v30 item 1.
  4. the engine refused the night portrait  four attempts at 1458x2592 died with
             "non-finite scene-linear radiance" and the cause was not the one
             v24 found: it is not the bench pools (deleted at night since v24),
             not a low-energy light (rim and rimR at 0 W still failed), not the
             badge animation (tracks removed, still failed) and not the
             assistant's bigger contact discs (removed, still failed). What
             renders is the portrait night with the TWO mirror-only lights
             DELETED rather than set to 0 - rimR and wallWarmR - and the
             surviving rim at v28's 41 W. A light node at exactly 0 W is not
             free. The landscape night keeps the pair and rendered fine, so the
             rule is portrait-only and is commented where it is applied.

v28 - the owner's round: a FIFTH worker, in front, that the film talks to. The four
      behind it do the work; this one takes the task and hands back the result.
  1. the assistant  built from the same parts as the others (bot_body, bot_head,
             bot_arm) inside one group node with a scale, so it keeps every
             material and every silhouette rule the scene already had. Two
             differences: it is bigger (1.25x landscape, 1.05x portrait) and it
             stands on the near edge of the bench in FRONT of the row. Its arms
             are NOT solved with ArmRig - it grips nothing, it gestures, so the
             shoulders and elbows are keyed directly (pitch negative raises the
             arm forward, yaw positive swings it to screen right, a negative
             elbow curls the hand forward) and there is no IK to clip.
             Placement was measured, not eyeballed: landscape the group stands
             at x 0, z 0.42 with its head at screen (968, 819) between the code
             and media stations (756 / 1169), so it covers neither; portrait it
             stands at x 0, z 1.15 with its head at (729, 2160), below the front
             rank's eyes at 1923, so the four faces stay clear above it.
  2. objects that travel  two props, both keyed against the hand position the
             arm keys produce (a_hand), so they cannot drift off the palm:
               assistTask  a violet card. In the right hand, released at 1.55 s
                           toward the media station, parked, and back in the
                           hand by 2.85 - out and back.
               assistBack  a sheet. It leaves the documents station at 4.35,
                           arrives in the left hand at 5.0, is held up and
                           looked at until 6.5, then lifts and shrinks away.
             Screen positions, projected from the scene's own camera, for the
             film's DOM objects to land on (see the hand-off): the receiving
             left hand is at (867, 848) landscape and (523, 2260) portrait, and
             it is open and steady from scene 4.4 to 6.0.
  3. the night's paper, again  0.055/0.12 -> 0.046/0.10 albedo and 0.008 ->
             0.006 emission, because the critic still measures the sheets as the
             brightest thing in the darkest beat. Small on purpose: the beat is
             already at 39.6 / 41.6 and the last two passes have shown that a
             material knob does little on a surface this far up the display
             curve - the light is the lever, and the light is also the beat.
    Still wrong: the hands are unchanged for a fifteenth pass. The assistant
    stands between the code and media stations and the middle of the row is
    crowded - it reads as "one in front" by size and occlusion, not by a clean
    silhouette gap. The media strip still reads as two rows of cards, the blade
    as a pane, and the plate still cannot fill the title band. Contact shadows
    unchanged (53 luma at the contact against 78 eight pixels away).

v27 - the round is TRANSITIONS again, and the critic found the structural one: the
      stage is ONE eight-second cycle played five times, and the film played it
      on a single clock, so every cut landed on the exact frame the previous
      beat had ended on. The bots never performed the beat they were under, and
      the stage never changed at a cut - by construction, not by accident.
  1. the plate cannot be re-phased by the plate  the critic's fix is a per-beat
             `data-media-start` into the same 40 s file, and the plate owes two
             things for it to work: (a) each offset must land on content that
             suits its beat, (b) the jump must be real. Both are measured here
             on the delivered 8 s loop (median frame difference 0.615 at
             480x270; a 0.25 s phase gap is already 5.7x that, so the pose
             changes the moment the phase does):
               s1  0.00  the documents cycle: blade cut, a sheet into the tray,
                         palm, re-grip, the filing - the busiest 3 s.
               s2  4.85  the cut lands 0.05 s BEFORE the first keystroke of a
                         line: the demo beat opens on the task being typed, and
                         the beat then carries two link completions and a
                         filing.
               s3  1.30  the cut lands as the report sheet touches the tray -
                         the beat's own words as a picture - then palm, filing
                         at 2.65, the sheet lifting 2.80-3.85.
               s4  5.15  the integrations bot reaches node 1 and the link
                         completes at 5.55 with the core flaring; the strip
                         parts 5.20-5.72; node 2 at 7.45, link 2 at 7.95.
               s5 21.80  pinned: the night window is baked at 21.8-25.8, so
                         this beat cannot be re-phased without moving the night.
               s6  3.10  opens on the sheet lifting out of the rack, then the
                         taps, the typing and one filing - calm, but not still.
             The five cuts then jump 8.42 / 4.58 / 8.39 / 5.24 / 7.37 in mean
             |d| (13.7 / 7.4 / 13.7 / 8.5 / 12.0 x the plate's median), against
             0.000 today. For scale, the film's own 10.0 cut measured 5.19.
  2. the night's paper was OVEREXPOSED, not bright  the critic charged it again
             (max 190 in the rail zone at 23.0). v26 had already taken the
             paper's albedo to 0.10 and its emission to 0.020, and it changed
             almost nothing, so I measured what the paper actually is: cutting
             a floating sheet's albedo 20x (to 0.005) moved it from 224 to 196
             luma, and cutting specular to 0.02/roughness 1.0 moved it to 217.
             On this display curve (AgX, exposure 0.4, punchy) the sheet is far
             up the shoulder, where no material knob does anything - only the
             light does. The one documents lamp was 3.4x its day energy standing
             0.5 m from the paper stream. At 1.6x, with the paper at 0.055
             (0.12 landscape) and emission 0.008, measured on the delivered
             portrait plate at 23.0: a floating sheet 220 -> 191, the worker's
             chest 98 -> 92, pixels over 150 luma 143 546 -> 92 331 (-36%). The
             beat does get darker with it - s5's mean 41.5 -> 38.2 - and that is
             the cost of the fix, not a side effect to hide: it is still the
             darkest beat by a wide margin (day 66) and the docs worker is still
             the one thing lit.
  3. the brand ring  the critic wants it out of the pushed layer or locked. It
             is baked into the plate, and it cannot be locked there: a uniform
             scale has exactly one fixed point, so a push that holds the ring
             throws the bots out of frame and a push that holds the bots moves
             the ring. The drift the critic measured (539 -> 394 -> 525) is
             mostly the push's 120 px subject offset, which the previous
             critique put on its "do not touch" list. Nothing in the scene can
             fix it; what can is a `transform-origin` on the ring (then the
             bots grow outward from it) or a smaller push. Both are the
             editor's call, and the numbers are in the hand-off.
    Still wrong: the hands are unchanged for a fourteenth pass - three pixels a
    finger at delivery, and what they need is a rig rebuild with an opposed
    thumb, not another tweak. Contact shadows are at the bench's limit (53 luma
    at the contact against 78 eight pixels away; the bench's visible brightness
    is all specular and the grade lifts blacks to 0.02). The media strip still
    reads as two rows of bright cards. The blade still reads as a pane. The
    plate still cannot fill the title band.

v26 - the round is TRANSITIONS again, and the critic measured the cut at 10.0
      as *removed* rather than fixed (frame difference 1.17 h / 1.38 v against
      6.52 / 5.88 in v24). Three of its items are mine; one of them turned out
      to be a light I had never counted.
  1. the night portrait  the critic's fault 3, and the biggest thing this pass
             did. s5 was the BRIGHTEST beat in the vertical (59.4 against
             54.3-58.8) where v24 had it the darkest (52.7), and the thumb
             zone (x > 900, y 840-1500) carried 14 208 px over 100 luma
             against 0. Cause: NIGHT_SCALE lists the lights it dims by name and
             falls back to 0.85 for anything else. The portrait cut's five
             extra lights (benchWash, benchWash2, benchStreak, frontKey,
             backGlow) were never named, so the night portrait kept 85% of the
             room the landscape night gave up - the horizontal's s5 was 45.0
             and the vertical's 59.4 with the same scene. They are named now
             (0.24-0.50) and the vertical's night lands at the horizontal's
             level: mean 33 against the day's 63, 0 px over 100 in the zone.
             Four more causes, all measured on stills at scene 3.0 / 4.0:
               - the one documents lamp was at +0.95 m, i.e. just under the
                 paper stream, and a sheet 0.25 m from a 10x softbox measured
                 203 luma. It now stands at the worker's own height (+1.00 m
                 from the bench, aimed at the chest, 3.4x) - a lamp ON the
                 bench cannot light the air above it.
               - paper carries a 0.10 emission of INK so it does not go black in
                 the dark room; at night that emission is a second lamp. 0.020,
                 albedo 0.34 -> 0.10 in the portrait (0.22 landscape), edge
                 material down with it.
               - the drawn wire and the three service nodes are the only
                 self-lit things in the scene, and a link standing at scene 4.0
                 was the brightest pixel in the zone (117 luma at x 968-1002).
                 Wire 1.80/0.80 -> 1.05/0.48; the nodes' brightness is ANIMATED
                 (they flash when a packet leaves), so their static value is
                 overridden - the track comes down too, by 0.26.
               - a screen-space MATTE over the upper right (new compositor
                 node, portrait night only), shaped so its lower edge dies
                 above the workers' heads: x 0.40-0.55, y 0.62-0.70, strength
                 0.85. It is not a vignette - it is the air over the right
                 half going dark, which is where the title band is anyway.
  2. the cut at 10.0  measured, and the answer is not in the plate. On the
             delivered v25 plate the mean frame difference (480x270) runs
             0.46-0.89 through 8.5-10.2 s with its peak 0.986 ON the cut
             frame, against a 0.641 median - the plate is at 1.54x its own
             median exactly where the film cuts, and it is 84% of the film's
             1.17. v24's 6.52 was the film's own window leaving in one frame;
             a plate cannot produce that, and the upper 55% of the frame is
             the title band by contract. So the arrival at 10.0 has to be built
             in the film's own layer; what the plate owes is that it is never
             still there, and it is not.
  3. the hands, thirteenth pass  each finger is now two segments with a
             knuckle and a fixed 22 deg inward bend at the tip, and the thumb
             is two segments that turn back toward the fingers. A single
             straight rod per finger is a prong, and two prongs under a slab
             are a fork - which is what "unchanged" kept measuring. The palm
             is 4 mm shallower and 8 mm shorter in y so the fingers emerge
             below it instead of being swallowed by it. The fingertip still
             ends 39 mm below the wrist (was 42), so every authored contact
             still lands where it did.
  4. the matte node's default  a compositor input that is not passed takes the
             shader's declared default, so the day cut was being matted with
             the night's numbers (mean 0.21 -> 0.22 when it was fixed). The
             node now always gets an explicit strength, 0.0 for the day.
    Still wrong: the plate cannot fill the title band, and at 10.0 that is the
    whole distance between 1.17 and 6.52. The arrived sheet still stands in
    front of the docs bot's chest for 1.4 s. The media strip still reads as two
    rows of bright cards. The blade still reads as a pane. The fingers are 3 px
    each at delivery - the knuckle breaks the silhouette, it does not make a
    hand. 5 px of the portrait's thumb zone sit at 91-94 luma (the wire's
    brightest core), against the critic's 90.

v25 - the round is about TRANSITIONS: no beat may end on an empty frame, every
      cut has to have something arriving at it. The critic measured the worst
      one: s2 ends with 1.18 s of still frame (plate 8.82-10.0) immediately
      before the hardest cut in the film (10.0). Three of its items are mine.
   1. the sheet that arrives  the film's window leaves at 8.02 carrying
              "12 моделей -> 3 новых" and the plate is left with nothing to look
              at. Copy cannot fill that - it has left with the window - so the
              beat's consequence does: a sheet comes down out of the paper
              stream, is caught by the palm and pressed into the rack, and the
              filing of the sheet the bot was already working runs ACROSS the
              cut at 10.0, so something is still moving when the film cuts.
              It is timed for the film and not for the loop: descent plate
              8.55-9.30, the palm lands at 9.45, the hand travels to the sheet
              it was working 9.55-9.95, and the filing runs 9.95-10.65 - across
              the cut at 10.0, so the cut has an action arriving at it. The same
              sheet leaves again at plate 10.80-11.85, which is the deadest
              stretch of s3 (10.3-12.4 at 0.1-0.4 % motion).
              Geometry: it cannot lie flat - this camera looks down on the bench
              at under 5 deg, so paper on the bench is a one-pixel line - and it
              rests in the rack's front slot at 75 deg, which is the shallowest
              angle that clears the stack behind it (62 deg overlaps by 28 mm,
              55 by 40, 45 by 55). The paper pile was tried first and rejected:
              its own height caps the lean at 34.5 deg and the sheet then has to
              stand 0.16 m in front of it, past the frame's bottom edge.
              It joins and leaves the circulating loop at points computed from
              loop_path, so both hand-offs are position- and rotation-continuous.
   2. the documents cycle  re-timed around it: the right hand re-grips at 5.95
              (was 5.20) and the filing lands at 6.65 (was 6.15). Everything the
              editor's foley map keys on those two contacts moves by 0.30-0.50 s,
              and the arrival adds two contacts of its own: the sheet touches
              the tray at 5.30 and the palm lands on it at 5.45.
   3. the typing hand  the press was 18 mm, about 6 px, and the critic's note
              was that twelve keyboard ticks sit under hands that do not move.
              The wrist now rides 34 mm above the row and comes down on every
              keystroke (12 px of travel), the cursor block swells 22 % on the
              frame the finger lands, and the cursor slides to the next cell
              over the whole gap between keys instead of in 0.30 s of it - so
              the hand glides instead of resting and flicking, which is what
              hand_speed.py was counting as a jerk. The press profile is a
              smoothstep in and out; the old 1-(d/L)^2 was zero-slope at the
              contact and fastest on its first frame, which is backwards.
   4. the cutter  "the film's biggest contact sound sits on its smallest
              visible action": the bar is 23 % taller, the handle bigger, the
              throw 62 -> 82 mm (22 -> 30 px), the strip parts 78 -> 115 mm, and
              the blade is now animated with the bar instead of being a static
              node the bar slid over. The cut flash is 30 % brighter and 2 frames
              longer.
   5. contact shadows, again  the v24 ramp was 0.0052 against a bench base of
              0.004 - BRIGHTER than the surface it was there to darken, so on a
              bench whose visible brightness is all specular it did nothing.
              It is 0.0017 -> 0.0005 now, i.e. 40 % down to 12 % of the bench's
              albedo. Measured under the docs bot: 44 luma against 57 on open
              bench, and the props now sit in a shadow instead of a reflection.
   6. the portrait plate is rendered at 1458x2592 (1.35x) so the editor can
              replace the 21.8 mirror with a 1.35x push and still be at native
              resolution at the peak. It is downscaled to 1080 wide for the
              non-pushed frames. The bloom pyramid is resolution-dependent, so
              its radius is 1.35x tighter in absolute pixels - see the note in
              bloom_graph.
   Measured on the delivered plate (480x270, changed-pixel share >8):
   whole-frame motion mean 0.622 -> 0.675 (+8.5 %); the loop seam 2.03x the
   median -> 1.93x; the title box (x 647-1275, y 366-516) holds at most 3 px
   over 150 luma in any sampled frame. The hole before the cut gains +0.6
   points in the lower band and nothing in the top band.
    Still wrong: the plate cannot fill the film's top 55 % - that is the title
    band by contract, and the only things in it are the core and the paper
    stream at the left edge. Measured, the arrival adds +0.6 points of motion in
    the lower band and ~0 in the title band, so the hole before the cut is now
    an EVENT in the lower frame and not a filled one in the upper. The arrived
    sheet is bright and stands in front of the docs bot's chest for 1.4 s; the
    media strip still reads as two rows of bright cards floating; the blade
    still reads as a translucent pane rather than a blade; the hands are
    unchanged again (twelfth pass) - no knuckles, no articulation.

v24 - the critic's v23 note, the two 3D items it names: the hands (tenth pass)
      and R15's contact shadows. Both turned out to be measurements, not
      opinions, and both had a cause the earlier passes had not found.
  1. the hand  through v23 it was a 30 mm dark sphere with two 9.5 mm teal
             fingers hanging off it. At the 14 px this frame gives a hand that
             resolves as a lollipop - a dark ball with a bright dot under it -
             which is what "hands unchanged for the tenth pass" was measuring.
             It is now a palm (56 x 50 x 42 mm rounded box in the shell, so it
             takes the key light and has a lit top face), two 11 mm fingers
             hanging at the palm's edges and a thumb crossing in front of them.
             Two intermediate versions were rendered and rejected on stills:
             an 82 mm palm with the fingers 48 mm apart read as a TABLE with
             two legs, and the same at 38 mm long still read as a stool. What
             reads as a hand at 20 px is a rounded mass with short digits and
             one asymmetry, not a wide bar with two prongs. Grip open 55 -> 30
             mm to match; the closed gap is unchanged at 6 mm.
  2. the wrist  the arm rig's target is the WRIST, and the fingertips hang a
             finger length below it. The code hand's target sat 12 mm above the
             entry row, so the tip pressed 28 mm under the row it was supposed
             to touch and the pair of hands hung past the panel's bottom edge -
             they read as the terminal's legs. The wrist is now 42 mm above the
             row (the tip lands on the cell) and the left hand, which braces the
             panel, is 35 mm higher for the same reason.
  3. the bench  the violet rim - 1.5 m at 1.6 m up - put a mirror image of
             itself on the bench at the media end: 244 luma, 0.61% of the frame
             clipped, and the brightest thing in the lower third was an empty
             patch of floor. Widened to 2.8 m and raised to 2.4 m at the same
             energy: the same light, the same silhouette separation, a wash
             instead of a hard specular. Measured <0.1% clipped, mean 0.22 ->
             0.21. Bench roughness 0.26 -> 0.22 and metalness 0.20 -> 0.26 so
             the bots and the props actually reflect in it.
  4. contact patches  the ramp was 0.021 at its outer ring against a bench
             whose own base is 0.004 - five times brighter than the surface it
             was there to darken. On a lit patch of bench the specular kill
             dominated and the shadow read; on an unlit patch the ring glowed,
             which is the faint disc that showed around props on the dark side.
             The ramp now sits at or under the bench's own base and does its
             work only by killing the reflection, which is where all of the
             bench's visible brightness comes from.
  5. bench pools  R15 needs something to darken. At the documents end the bench
             measured 40-60 luma before this pass, so the patch under the paper
             stack was killing a reflection that was not there and the props
             read as floating on black. Two low tight lights now sit over the
             bench at the documents and code stations - warm at documents
             (the room's warm half), brand teal at code and weaker, so the
             middle of the row stays the dark gap that keeps four stations
             reading as four rather than as a lit runway. Frame mean luma is
             unchanged at 0.21. They are DELETED in the night state, not
             dimmed: see the engine note above - a small source close to a
             glossy bench is what refused the night portrait's frames, and the
             night bench is lit by its one documents lamp anyway.
   Still wrong: a hand is 20 px and reads as a gripper, not as a hand, and the
   fingers do not articulate - two jaws and a fixed thumb, no knuckles; the
   media strip's six frames still read as a keyboard at 1:1; the chest plate
   still reads as a card stuck on (1 mm proud, and its own shadow edge says so);
   the wire is still a straight ribbon.

v23 - the owner's v22 note: "the sounds don't match what happens on screen, and
      there isn't enough going on; more creativity in how ordinary office tasks
      are shown". The words are promo_text's; the picture is mine. Three things:
      the two props that read as abstractions now read as the tasks the film
      names, the upper half is empty again, and every prop has a contact patch.
  1. the screen  twelve zeros and ones on a grid read at 1:1 as a barcode or a
              piano roll - the owner's "abstract code". It is a TABLE now: a
              ruled grid, a header row, one short bar per cell standing in for
              a number, and the row the hand types into as its entry line. The
              bar's length is the number's width, which is the one thing a
              viewer reads off a table from across a room, and the cursor the
              right hand rides is now the selected cell. Screen emissive 0.20 ->
              0.10, so the panel is ink on a dark screen and not a lit sign.
  2. the canvas  the landscape (horizon, two peaks, a sun) read as "a lit box
              with a triangle on it", which is exactly what the critic called
              it. The bot now lays out a SLIDE: title bar, four lines of copy
              and a four-bar chart, in the order a slide is built. Ten strokes
              instead of four, so the drawing hand has more to do; the one long
              travel (copy -> chart) gets 0.40 s, which is 1.1 m/s at its
              fastest against the old 2.5. Stroke radius 12 -> 10 mm so ten
              strokes do not close into one block.
  3. the feeds  the four station feeds were 3.4 m lines from the core to a point
              in the air above each bot, and they crossed the whole empty upper
              half; the critic read them twice - first as shooting stars, then
              as dirt on the lens - and the brief keeps that half empty for the
              titles. They are TRIMMED, not deleted: each now ignites just under
              the band (world y 0.05) and falls onto its worker, so the event,
              its direction and its sound survive and nothing crosses y 366-516.
              Eight a clip, same schedule, same core flares.
  4. contact patches  R15 for the props. The bot has had one since v9; the tray,
              the paper pile, the terminal's foot, the canvas console and the
              film gate had none, so they floated on a mirror. Five concentric
              discs each, radii hugging the footprint - a patch narrower than
              the thing standing on it is invisible. disc()'s default axis is
              "x", which lays the cylinder on its side: the first attempt
              emitted five dark FINS standing beside each prop.
  5. the ring  mark_y 2.17 -> 2.25. The critic still measured the halo 1 px from
              the panel's top edge; on the plate alone the bright ring stops at
              y 157, so what reaches 175 is bloom, and 0.08 m of height clears
              it at any threshold.
  6. the blade cut  at clip 5.2 it lands at film 25.2, inside s5 - the beat the
              film keeps for the room at night and for nothing else. The flash
              is a material track, so the night state now runs it at 12%: the
              two states stay geometry-identical and the crossfade is still a
              light fade, not a dissolve.
   Still wrong: the blade itself still moves in s5 (dimmed, not moved); the bots
   have no neck and no fingers that read at 1080p - ninth pass, and it needs a
   rig rebuild rather than a tune; the cutter still reads as a dark post in
   front of the media bot; the wire is still a straight ribbon; 0.6% of the
   landscape frame clips (the bench reflecting the media lamp).

v22 - the critic's v21 notes, the three items the chain assigned to the scene:
      the mark must leave the string, the payoff beat needs one action under the
      plate, and s5's floor must stop brightening before its cut. Plus two of the
      "smaller faults" that are mine: the ring's 1 px clearance and the dust.
  1. the string  the far half of the drawn wire - node to mark, 3.4 m in
             landscape - is DELETED. It was the longest straight line in the
             scene and it ran diagonally across the middle of the frame, which is
             where the film puts its wordmark from 25.8 s on; the critic measured
             it through the counters of "B" and "o" for the whole beat. A line
             between two fixed points cannot be routed around a title and the
             title is not mine to move, so the line goes. What still carries the
             connection is the spark that rode that wire (node -> mark in 0.34 s)
             and the mark's flare when it lands. The near piece - hand to node,
             0.4-0.9 m, in the lower right - stays: that is the bot's own act.
             `LINK_WIRE_FAR` is kept as a material so the v21 stills reproduce.
  2. the payoff action  the row looks up at the core, left to right, 0.09 s
             apart, from 6.15 s: rise 0.55 s, hold 0.20, settle 0.70, last head
             down by 7.78. On the film's clock that is 26.2-27.8, so it completes
             as the CTA reads. It is authored on the look targets only, which is
             the one channel that cannot break a grip.
             Two defects were found and fixed by measuring the emitted tracks,
             not by looking: (a) blending the *target point* between a sheet 0.3 m
             away and the core 3 m away swung the documents head 74 deg in 0.07 s,
             so the blend is angular now (`blend_dir`, yaw and pitch separately);
             (b) the services bot used to send its head from the node to the core,
             133 deg away - 85 deg outside its own clamp - and the shortest path
             runs behind the bot, where the clamp changes side: the emitted yaw
             flipped 97 deg in one sample, three times a loop. It now watches the
             node it is wiring and does not join the wave. Worst head step after
             both fixes, over 240 frames: 14/20/19 deg per 15 Hz sample (docs /
             code / media), 25 deg on the services bot.
  3. s5's floor  the night used to fade back up inside the beat, 0.5 s before the
             cut, and the critic measured the floor lifting 9 units in the beat's
             last second. `build_bg.sh` now holds the night to the cut and returns
             to day over 0.7 s AFTER it (8th argument), so the beat ends on its
             own state and the room comes back up as the payoff lands.
  4. the ring  landscape `mark_y` 2.10 -> 2.17: the ring's bottom was 1 px from
             the title panel's top edge (175 against 176). It now clears by ~20 px.
             The portrait cut keeps its own height, which already cleared by 24.
  5. the dust  the critic read the v21 field as dirt on the lens. Emission 0.50 ->
             0.32, the two layers thinned 46/34 -> 30/22, radii reduced, and the
             far specks 26 -> 18 at 0.30-0.46. A defocused emissive sphere in this
             engine is a smear, not a bokeh disc, so the count is what has to go.
   Still wrong, and named rather than hidden: the packets still cross the title
   band - they are the only thing that does now, four down and four up per loop,
   about 9% of the frames and never more than 4 frames at a time, but they are
   there and they are bright. The hands are unchanged for the ninth pass: no
   finger nodes, so R11-R13 cannot be met on the fingers. No contact shadow under
   any prop (R15) - only the bots have one.

v16 - the critic's v20 notes. Two jobs: the s5 beat needs a state, and the loop
      seam is mine to close.
  1. the night state  `--state night` emits the same scene with one lamp lit.
             The film's s5 ("24/7 ... пока вы спите") is the only beat that has
             to look like a different time of day, and the copy was deliberately
             cut to two words, so the plate carries it: ambient 15% down as the
             critique asks, the key at 35%, the rim at 5%, the room's warm wall
             pool out, and three of the four station lamps off. The documents
             lamp is turned up and brought closer - at its day height it made no
             visible pool at all, because a 0.55 m softbox 1.95 m above the bench
             at 250 W is weaker than the key's own reflection. Measured: mean
             luma 0.22 -> 0.17 (landscape), 0.27 -> 0.24 (portrait); the brightest
             thing in the frame is one warm pool at the documents end.
             The geometry, the acting and the camera are *identical* to the day
             state, which is what makes the film's crossfade a light change
             rather than a dissolve.
  2. the seam  two causes, both measured. (a) `loop_path` was a polyline, so
             every vertex was a velocity step - 0.47 m/s on a sheet travelling at
             0.4 m/s - and one vertex sat on the loop point. It is Catmull-Rom
             now, continuous through the wrap. (b) the camera was a 65-key
             CUBICSPLINE, and the engine gives the first and last key one-sided
             tangents, so the camera's velocity changed by 0.17 m/s across the
             seam: 5.7 mm in one frame. It is sampled at the render's own 30 Hz
             and played LINEAR, so every frame is exact.
   Still wrong: the media station's canvas is still a lit box with a triangle on
   it; the bots have no neck and their fingers do not read at 1080p; the wire is
   still a straight ribbon; and the station practicals are too weak to make pools
   on the bench in the day state - which is why the night state had to move one.

HOW THE ACTING IS AUTHORED - this is the part that makes it believable.
Every station is written the same way: a piece of matter has a pose over time
and the hands are solved *from* that pose, so the thing that is handled is the
thing that moves and a hand cannot drift off it. `ArmRig` solves a two-link arm
from a world-space hand target - shoulder euler, elbow euler, wrist counter-
rotation - and the wrist is then rolled so the two fingers close across the
object's thickness rather than along its width: a pinch that closes along a
sheet's width grips nothing and reads as nothing. `kf` samples authored control
points where each segment carries its own ease, so a lift can overshoot and
settle while the reach before it is a plain ease-in - nothing shares one curve;
`kf_c1` does the same through a C1 spline for anything a limb drives, because a
limb that stops dead at every authored point is the thing that reads as a jerk.
Every hand is given a continuous line of work (reach, grip, lift, hold, place,
release) and the trunk reacts: it dips under load, leans into a reach, and the
head looks at whatever the station is working on.
A hand target the arm cannot reach is silently pulled onto the reach sphere,
which is exactly how a grip turns into a hand waving near an object, so every
rig reports its worst shortfall at build time.

Detail is carried by parts rather than by polygon count: every bot is built from
many small pieces (hover rings, shoulder pads, ear discs, an elbow on each arm,
a mouth line, a bead antenna, a back pack), each station gets its own practical
light so the bench carries coloured pools instead of one flat wash, and the bench
is glossy enough to take reflections.

Depth comes from layered motes at three distances and from a screen-space haze
pass in the compositor - the renderer has no participating media (see below).

Engine limits found the hard way, do not repeat them:
  - dense point clouds are a dead end: the BLAS build either exceeds the
    install-time triangle limit or faults the Metal device;
  - long thin cylinders lose shading-normal precision and the frame is refused,
    so nothing long and thin is ever one rod. The drawing on the editing desk
    and the letters of the mark are both chains of short fat cylinders instead;
    the same rule is why v7's light shafts were built from short boxes. The same
    rule shapes the neon "m": its stem is not one 235 mm rod but several short
    ones, and the letter is a bent polyline rather than a set of straight slabs.
  - a thin *box* does not have the cylinder's precision problem (six flat
    normals), which is why the packets' tails are boxes and not tubes;
  - specular_weight 0.0 and specular_ior 1.0 divide by zero;
  - a rounded box's corner radius must stay at or under 40% of its thickness;
  - small emissive spheres near camera read as grey blobs, not bokeh, and a
    sphere used as a halo shows its own edge;
  - this release has no participating media at all (fog, smoke, volumes), so
    haze is a compositor pass, not geometry;
  - node euler rotations are Blender XYZ, i.e. R = Rz.Ry.Rx. `euler_rot` below
    reproduces that exactly, which is what lets a hand position be computed and
    a beam be aimed from it;
  - a node's `scale` is animatable; scaling a parent on one axis grows a child
    rod from its origin. A uniform scale from 0.001 to 1.0 is how a packet
    appears and vanishes without a visibility track - and never scale to
    exactly 0, which makes degenerate triangles rather than a hidden object;
  - that axis scale is also how a line is *drawn*: put every piece of the wire
    at a positive local y in a node whose +Y runs along the link, and animate
    only y. Scaling is linear, so the pieces stay contiguous at every point of
    the growth and the ribbon keeps its width. Scaling uniformly instead would
    thicken the wire as it extended, which reads as a cone being pushed out.
    The same trick cannot bend: a curve's x offsets are not scaled, so a curved
    ribbon squashes towards its chord instead of being drawn out of it. That is
    why the wire is straight.
  - the camera's 36 mm sensor is mapped to the frame's longer side, so `lens`
    means different fields of view in 16:9 and 9:16. Checked against the
    landscape render's own camera dump and against a probe of two lit spheres
    off axis; a portrait frame at the landscape lens is a telephoto.
  - a track on a property the node does not declare is silently dropped, so a
    track that does nothing looks exactly like a track that works. The packets
    declare `scale` in their node for that reason;
  - depth of field at a wide aperture is numerically fragile. At f/2.8 this
    scene refused frames somewhere between 5.0 s and 6.0 s with "non-finite
    scene-linear radiance", at 1920 and not at 1280, while every still at
    1920 rendered. Bisecting the clip by building it at shorter durations
    found the window; opening to f/4.0 fixed it. The camera is at f/4.0, and a
    full clip is test-rendered before it is committed to - a still cannot prove
    a clip will render.
  - v24: a light with almost no energy is its own overflow. Two 0.9 m bench
    pools 0.55 m above a glossy bench (roughness 0.26) made vork refuse frames
    of the night portrait with the same error, at f/2.3 and at f/3.2, with the
    pools at 22 W and again with them dimmed to 0.26 W - and the same 1.5 s
    slice rendered at final with the two lights deleted. So a very small source
    close to a specular surface is the trigger, not the aperture, and dimming a
    light is not a way to remove it: delete it. Six runs and every still passed
    while the clip failed, which is why the rule below is a clip test and not a
    still test.
  - a rounded box's corner radius over 40% of its thickness does not fail
    loudly, it produces degenerate triangles, so `rbox` clamps it rather than
    trusting every call site to get it right.
  - the arm's reach is only 0.108 .. 0.403 m from a shoulder that sits at
    y = +0.33 above the bench, so a hand cannot get to the far left of a
    panel, and cannot get low and forward at the same time. That single
    constraint decides where a station's controls can be: the terminal's input
    line starts at the middle of its screen because a cursor at the left edge
    is 120 mm out of reach.

THE LOOP AND THE STATE. The clip loops, so nothing may ratchet: every value has
to be the same at t=8 as at t=0. That rules out "what it connects stays
connected" being drawn as anything permanent, which is why the mark carries the
state instead - a lamp flares when a connection lands and settles back - and why
the wire is drawn and then reeled back in rather than left hanging. A ratchet
and a seamless loop are mutually exclusive; the owner asked for the loop, so
the state is a pulse and the wire is an act. The build checks the loop rather
than trusting it: every track's first and last key are compared and any
mismatch is printed.

Run: python3 build_scene.py [--out scene.json] [--res 1920x1080] [--duration 8]
     python3 build_scene.py --selftest    (checks the IK and the euler convention)

Brand colours are the promo film's teal (#46e3c0) and violet (#9b8cff) converted
to linear Rec.709, which is what vork expects for every colour value.

WHAT v54 CHANGED (the owner's two items, 2 Dec).
  1. COLLISIONS. He watched the film and saw "messages and documents pass
     through hands, and through the robots' bodies". Measured on the emitted
     scene with a per-frame sweep (every frame, OBB/capsule separation, from
     the JSON, not from the key poses), the real ones were:
       - the hero's hand at 3.2-4.0: WRIST_AIM was 0 before 15.94, so that hand
         hung rigid on the forearm and the forearm points AT THE CAMERA in the
         s2 pose - the two fingers went 30.5 mm through the slip he is holding.
         The aim now comes up with the card and goes down with the throw.
       - the documents worker's read pose (IN_READ) was 77 mm PAST the arm's
         reach: the solve pulls the hand onto the reach sphere, so the hand
         stopped 77 mm short of the corner it was holding - a sheet floating
         beside a hand. 100 mm closer and the hand is on the paper.
       - the held sheet and the sheet standing in the tray intersected for
         0.8 s of every documents window (-35 mm): the read beat now happens
         in the first second of the module, while the worked sheet is still
         down in the rack.
       - the s2 slip's park was 13 mm inside the paper pile and 16 mm inside
         the s6 page lying on it; it is 25 mm higher and 90 mm further back.
       - the media worker's forearm ended 9 mm inside its own canvas board: the
         hand now works 40 mm off the board instead of 24.
       - the integrations station's whole cable was 39 mm inside its own hand
         (see item 2).
     Still open, measured and named in the report: the palm is centred on the
     wrist in this rig, so a sheet gripped in the palm's plane is always cut by
     the palm's lower edge and by the forearm's end (14-33 mm on the documents
     sheets, 76 mm on the s6 page, all of them occluded from the film's
     camera); the media forearm crosses the canvas board's plane inside its
     rectangle (31 mm, ~3 px on screen) because a board standing beside the bot
     has to be reached around; and the cut handle sits inside the palm that
     holds it (38 mm, hidden by the hand).
  2. THE INTEGRATIONS BOT. "К заднему правому роботу добавили какой-то кабель
     но не в руки, он как слабоумный стоит сзади руками машет." Through v53 he
     stood with his back half to the lens, raised one arm at stars 9-15 m away
     for six seconds (the "bundle"), and the only cable on him ran from his own
     chest to a panel on the bench. He now works a PATCH BAY: a console in front
     of him with four sockets and a post at each end with two cords hanging off
     it. Each hand takes a cord, carries it across the console and seats it at
     17.30 / 18.60 / 19.90 / 24.20; each seating lights its socket (and it
     stays lit) and brings up the star that socket feeds. The cords are re-solved
     every frame between the post and the plug - the plug's position IS the
     hand's target minus the grip offset, so a cord cannot leave the hand that
     carries it. Nothing is drawn across the sky: every millimetre of cable is
     inside the station's own 0.4 m. The head looks at the socket in his hand,
     not at the sky.

WHAT v64 CHANGED (the owner's three edits of 4 Dec, second pass).

  v63b is the base and everything in it is accepted. Three items, and only the
  two that live in the plate are touched here.

  1. THE REPORT NOW FLIES FROM THE AGENTS INTO THE CHAT. The owner, verbatim:
     "документ летит от чата к агентам а не ровно наоборот ... было бы намного
     логичнее чтобы документ летел ровно в обратную сторону, как раз когда
     показывается сообщение про 12 моделей и 3 новые как результат
     работы/отчет". He is describing the s2 slip, and he is right: through v63
     the card appeared at the film's window point, dropped into the hero's
     palm and he threw it down the row to the documents worker at 3.98-4.88,
     so a document left the chat and landed on an agent's desk exactly as the
     digest came up. That is the request going out.
       * The same three points are now flown the other way. The card stands on
         the documents worker's pile from the first frame (it is that
         station's own paper - nothing pops into clear air), tips and lifts at
         2.86-3.10, crosses to the hero's open left palm at 3.10-3.90 on the
         arc the old throw used, rides the palm while he turns it to the lens
         and raises it (3.90-4.44), and leaves his hand at 4.44 - at the top
         of the hand's own move, where the hand is at rest - up a path keyed
         in PIXELS so it clears his head and goes in behind the chat panel's
         lower edge at 4.90-5.02, while the film's digest fades up at 4.80.
       * The speeds are the old throw's: 1.75 m to the hand in 0.80 s (the
         throw took 0.90 s for the same distance the other way), 22 px a frame
         at the send's cruise against 32 at the flight's peak. The send is a
         trapezoid, not a smoothstep: a symmetric ease spends five frames at
         2-3 px a frame between the raise and the send.
       * The hand no longer throws. A_POSE side -1 opens toward the documents
         station, takes the card at 3.88, turns it and raises it to
         (-1.25, -0.12, -0.58) at 4.44, and follows through to 4.78. A grip
         event closes the fingers at 3.94 and opens them by 4.44.

  2. THE s3 LIFT RAN THE WRONG WAY. The owner: "в последней сцене где передний
     бот крутит документ это выглядит странно, некоторые движения выглядят
     кривовато". The v63 "45 mm lift" was authored with the sign inverted - in
     this rig a LESS negative shoulder pitch is LOWER - so the arm SANK 20 px
     through the turn and came back: measured on the delivered v63b scene, the
     sheet's centre 883.2 at 11.80 -> 903.6 at 12.60 -> 884.5 at 13.20, i.e.
     the hand and the sheet fell a fifth of the sheet's own height and rose
     again while the sheet turned. That dip is the crooked motion.
       * The lift is now monotonic and upward: -0.450 -> -0.640 at the apex ->
         -0.780 at 13.10 (0.33 rad, 52 px), with the fastest part of the climb
         at 12.22 - the edge-on apex - so the second joint still carries the
         motion where the yaw has to stop. Measured with the same boxes on a
         final render of 363-374: the hand box 1.5-2.6 against the v63b base's
         2.3-3.5 in the same boxes, the page box 3.1-6.6 against 3.3-4.2.
       * Nothing else in the beat moves: S3_TURN, the grip, the release at
         13.22 and the rise into the card are the v63b values.

  3. "52 дела" -> "Работа идет" IS NOT IN THE PLATE. The plate carries no text
     anywhere in the film; that line is the film's own DOM stat
     (index.html:760 and index-vertical.html:749). Handed to the editor.

  Unchanged on purpose: every other beat, the camera, the lights, the night
  state, the s4 and s6 choreography, the wordmark on the chest.

WHAT v63 CHANGED (QA v62's one blocking defect, and the owner's three edits
of 4 Dec).

  v62 is the base. Nothing in it is re-opened: the grip audit of v62 stands
  (the page is welded to the hand, 0.00 deg between them), and the s4 beat,
  the night plate and the cuts are untouched.

  1. THE TURN NO LONGER STOPS AT THE EDGE. QA v62: "мёртвая пауза в середине
     поворота - лист и кисть стоят без движения 0.37-0.40 с ровно в тот
     момент, когда лист развёрнут ребром" (landscape 363-374, portrait
     364-374), per-frame difference down at the encoding noise.
       * The cause was a key table, not the easing: (12.10, 1.0) and
         (12.45, 1.0) are two keys with the same value, so the C1 curve was
         exactly flat between them for 0.35 s - a shelf, not a turning point.
       * S3_TURN is now one run: a 5.9 deg anticipation the other way at
         11.42, the turn, an apex at 12.14 whose neighbours are 0.10 s away
         and 0.08 short of 1.0 (0.2 s of parabola instead of 0.35 s of flat
         line), the return through a 1.9 deg follow-through at 13.08 and a
         settle at 13.30.
       * A yaw that reverses has to stop at its own extreme, so the life at
         the apex comes from a second joint: the hand LIFTS the sheet 45 mm
         through the turn, peaking at 12.45 - 0.3 s after the apex, so the
         two never stop on the same frame. Its fastest frame is the apex.
       * Measured on a final-profile render of 11.0-13.6, with QA's own
         metric (mean |d| per pixel in their two boxes): the page box reads
         8.4-9.3 through the apex (12.13-12.30) against 3.4-13.2 on the turn
         and 0.37-0.80 on the still frames either side; the hand box reads
         5.1-9.2 against 1.2-1.6 still. There is no frame anywhere in the
         beat at the noise floor.
       * QA's second point (not blocking) - the page thinner than 25 px for
         longer than 0.3 s - is answered by the same curve: it is inside the
         thin band for 0.17 s, not 1.2 s.
  2. THE RESULT GOES UP INTO THE CHAT, NOT SIDEWAYS TO A WORKER. The owner:
     "в той же сцене в момент ответа бота в чате улетает файл к переднему и от
     него к заднему боту, хотя логичнее было бы ровно наоборот". The hand is
     at x 802 and the rise's destination was 700 - a 100 px climb up and LEFT
     into the code worker's own column (his head spans 660-771), i.e. a
     hand-off to him. S3_PX is now (816, 590): the middle of the only gap on
     that row (the code worker's head ends at 771, the hero's begins at 854),
     so the 57 px page climbs 14 px and goes up into the card. The arrival
     still comes from the documents worker - an agent handing work IN, which
     is the half of the flow the owner kept.
  3. THE WORDMARK ON THE HERO'S CHEST. "на груди переднего бота нужно добавить
     буквы mb как в логотипе мабота. Строчные mb, бирюзовый по тёмному".
     chest_wordmark() builds the pair from the icon's own measurements (stroke
     26% of the x-height, "m" 1.47, "b" 0.97 with a 1.38 ascender, gap 0.26)
     as short rods and one torus, in the logo's teal #3aa99f. 63 px wide and a
     5.5 px stroke on the delivered landscape frame. It is the only thing that
     comes back to the chest: no plate, no strip, no bulbs (v53 stands).
  4. THE MESSAGE THE HERO RECEIVES IS THE EDITOR'S, NOT THE PLATE'S. The plate
     has no text: the card that lands in his palm at 9.66 is a card. What the
     owner reads as "12 моделей -> 3 новые" is the film's floating DOM line,
     and that is where the fix belongs - see the handoff in the round's report.


  v61 is the base and is not broken: the landscape scene is byte-identical in
  this round, and the portrait's differs in two tracks only (see 3).

  1. THE AUDIT, frame by frame over 325-400 in both cuts. Everything below is
     measured, not judged by eye.
       * Collisions, oriented boxes against oriented boxes, every frame 300-412:
         page -> palm +3.0 mm (constant), page -> each finger +0.6 mm (that IS
         the contact), page -> forearm +1.0 mm, page -> body +138 mm, page ->
         head +169 mm. One frame at 11.000 reads -0.7 mm on both fingers: the
         settle of the close, 0.3 px on screen. No intersection anywhere.
       * Rigidity: the page's offset in the wrist's own frame is constant to
         1e-6 over 10.0-13.4 s and its orientation relative to the palm is
         0.00 deg at every frame. The page cannot lag, lead or turn at another
         angle than the hand - it is one transform with it.
       * Visible grip, read off a two-colour render (page red, fingers blue,
         everything else green) with the page's bottom edge projected exactly
         and each finger's silhouette read per column: landscape holds 5.0-6.4 px
         through the whole turn, portrait 1.1-4.8 px. No column outside the slit
         between the fingers ever shows a gap.
       * No wrong occlusion: the page is never covered by anything but the
         fingers.
       * Motion: the wrist's angular speed peaks at 4.3 deg/frame (129 deg/s) in
         the turn and its position speed is under 0.25 mm/frame in the hold; the
         frame-to-frame difference of the rendered hand crop peaks at 11.1 at the
         catch, falls to 0.5 at the turn's peak and has no single-frame spike.
       * Pose: the elbow bends 94 deg, the wrist 34-35 deg and both are constant
         through the turn; the fingers are rigid plates that translate, they
         never stretch.
  2. WHAT WAS ACTUALLY WRONG: nothing in the landscape, and one number in the
     portrait. The page's stand-off is the same in both cuts but the hand's roll
     is not, so the same jaw height reads 2 px shallower in the vertical cut -
     the effect S4_GRIP_DY already handles on the s4 hands. The portrait's grip
     was 2-4 px against the landscape's 4-6.
  3. THE FIX is one constant, S3_GRIP_DY: +1.0 mm of jaw travel in the portrait
     only (2.9 mm of world height, 2.05 px at 1.42 mm/px). It is deliberately
     NOT a change to S3_GRIP_Y, because S4_GRIP_Y is derived from it and the s4
     grips QA signed off must not move. After it the portrait reads 4.7-6.3 px
     at the hold and 3.3-5.8 px through the turn - the landscape's band.
     Two tracks differ from v61 (both jaws, 10.867-13.033, by 1 mm), so the
     landscape plate and the portrait's second half are reused unchanged.

WHAT v61 CHANGED (QA v60: "the sheets are not taken, the window is").
  "The grip on the objects is uneven: the code window is taken correctly and the
  two sheets are not. In one frame two different ways of taking an object, and
  that must not happen."

  Their measurement, on the delivered v60: the code window's bottom edge sits
  5 px under the fingers at 18.37; both sheets read 0-1 px with 1-2 px of
  background showing between paper and fingers, at 17.10, 18.87 and portrait
  17.17.

  The grip was never the fault. Measured on the v60 scene, at those frames the
  jaw is still 48 mm BEHIND the paper's plane - the close had not started (it
  began at land+0.06 and took 0.16 s), so the object sat loose in the palm for
  eleven frames. A finger behind a sheet cannot cross its edge at any height;
  that is why raising the fingers did nothing in v60's first pass and buried the
  sheet when it was overdone. At full closure the same path crosses the paper's
  bottom edge by 6 px of projection on the left hand and 13 px on the right.

  What changed is WHEN and WHERE, never the shape of the close:

  1. TIMING. Each object now lands early enough that the close is complete on
     the frame QA measures, and the close starts one frame after contact and
     finishes in 0.18 s. Landings: check 17.15 -> 16.88, research 18.95 -> 18.66,
     code unchanged at 18.15. Flight DURATIONS are held (1.18 / 1.00 / 0.79 s),
     so no object moves faster than the speeds QA signed off; the launches move
     with the landings. Releases and disappearances are untouched - the film's
     card receipts do not move.
  2. THE GRIP HEIGHT IS PER DELIVERY (S4_GRIP_Y). The same jaw height is not the
     same overlap on screen, because each delivery's hand stands at its own
     pitch: the research hand is pitched about 10 deg further, so the jaw's
     forward travel - the 70 mm it must cover to get in front of the paper -
     projects into the screen's vertical almost twice as strongly. No jaw height
     takes that back (18 mm of jaw y buys 1.8 px there). So the research sheet
     is carried 18 mm closer to the palm (S4_OFF_Z) and its close is shortened
     by the same amount: the fingers still clamp its edge, with 50 mm of travel
     instead of 70.
  3. Measured after, on both cuts, at the frames QA used: check 6.0 / 4.5 px,
     code 6.0 / 4.2, research 5.7 / 5.4 (landscape / portrait) - one band
     instead of 0, 0 and 5. No frame of either cut has the object and the
     fingers intersecting (oriented-box test, every 1/30 s, 15.5-20.7 s).

WHAT v60 CHANGED (owner, 4 Dec: "the work should come UP the row").
  "Now black rectangles fly toward the bots, and they fly straight through the
  front one's body, which looks crooked and illogical. I want it the other way
  round and properly: the other agents send documents and code to the main one,
  and he sends them up, and that is how the tasks on the list get done. And not
  these small unreadable black rectangles but proper documents and something
  clearly like code."

  Three things were true at once, and only one of them was in the plate.

  1. The black rectangles are the FILM'S DOM chips - the film's overlay, not
     this scene. They left the three task cards at 16.30 / 17.14 / 17.58, fell
     into the hero's palms and were swept down the row to the stations, and
     because they are 2D they crossed his body on the way. They are gone with
     this round: the beat is now carried by objects this scene owns.
  2. The plate's own packets ran the same way: FEED_PLAN gave every station a
     round trip, so a dot flew AT a worker twice a beat. The hero->station leg
     is gone from the whole plate. What is left is the station->hero half, which
     is the direction the owner asks for.
  3. What crosses the row in s4 is now three OBJECTS (S4_PLAN), one per item of
     the film's list, each from the station that does that work:

       check     documents  a two-column reconciliation sheet with the brand's
                            teal tick - the list's "сверка"
       code      code       an editor window: a slate body that takes the key
                            light, a teal rim, a header strip, a gutter, and six
                            left-aligned monospace rows with a violet keyword
                            column, pale identifiers and teal strings
       research  media      a findings sheet: a heading, three lines, a four-bar
                            chart - the list's "исследование"

     Each is 0.22 x 0.30 m (0.28 x 0.21 for the window): 85 x 116 px in the
     landscape cut and 141 x 192 in the portrait, against the 77 x 25 px chip
     they replace.

  THE SIDE RULE, which is what keeps the flights out of the hero's body. A
  station on the frame's left delivers only to his left hand, a station on the
  right only to his right, because any path from the left of frame to his right
  hand crosses his trunk - measured on the straight line from the code station
  to the right palm: x -0.03 m at his own depth, dead centre of a body 0.48 m
  wide. The rule is computed from PLACED, not written down, so the portrait cut
  (where the documents station is on the RIGHT) obeys it too.

  Measured on the emitted scene, both cuts, every frame: the closest the object
  box comes to the hero's head is +0.108 m (landscape) and +0.089 m (portrait),
  to his trunk +0.092 / +0.007 m, and the objects' silhouettes never cross his
  head's (857-1053 px in the landscape, 385-681 in the portrait - the rise
  columns run at 767/1141 and 269/793).

  Each object: rises out of its own station from behind the worker's body,
  crosses to the hand on its own side, is taken (the same forward finger close
  the s3 sheet uses - s4_hook), raised, and let go upward; it climbs 0.62 m
  (landscape) / 0.67 m (portrait) and shrinks away under the film's list, at
  y 554-582 against the cards' bottom edge at 544. The worker's head turns to
  follow it to him (a second glance per station, S4_SEND).

  Speeds, per rendered frame, against the film's own objects: check 33 px,
  code 25, research 26 in the landscape (s6Page 27, s2Slip 33); the hero's
  wrists peak at 18 px (his s3 hand peaks at 21). The portrait is 1.5x the
  pixels per metre: 46 / 46 / 48 against s6Page 66 and s2Slip 98.

WHAT v59 CHANGED (QA v58, 3 Dec: "the sheet is not held").
  "The sheet is not held by the hand - it stands on the hand's upper face and
  both flat fingers hang down and do not reach it." Measured on the v58 scene
  at 11.17, frame by frame, and it is exact: the fingers' upper faces sit
  40.8 mm below the wrist and 69 mm BEHIND the page's front face, i.e. buried
  in the palm's depth, so what shows under the hand is their lower halves and
  the page's bottom edge is level with their tops. The page was balanced on the
  hand, not clamped in it.

  The hand cannot fix that by sliding. The jaw nodes translate along X only
  (the lateral grip), and the palm is 70 mm deep against a 41 mm finger, so the
  fingers' faces are 14.5 mm behind the palm's face - a sheet lying on the palm
  is ALWAYS in front of the fingers. The only way to clamp it is to bring the
  fingers forward, in front of the paper, and that cannot be a straight push:
  a straight push carries the fingers through the sheet.

  So each jaw rides a short path in its own (y, z) - s3_hook(), a cubic Bezier
  driven by a smootherstep - DOWN until its upper face is clear of the page's
  bottom edge, FORWARD past the page's plane while it is clear, then UP onto
  the page's near face. The page's bottom edge ends up clamped between the
  palm's face and the fingers' backs. The close runs 10.70-11.12 (the last
  quarter of the path, the rise, happens after the page has landed at 11.00;
  before that the fingers are 3 mm clear of its front face for the last 30 mm
  of the flight) and the release is the same path backwards over 12.86-13.16,
  so the fingers drop off the paper before it lifts at 13.22.

  Measured after, on the projection (the page is 56.2 px wide in the landscape
  and 95.3 px in the portrait, so 4-8 px is a different number of millimetres
  in each cut, and S3_GRIP_Y holds the SCREEN number):
    * hold, both fingers, both cuts: the fingers' upper faces cross the page's
      bottom edge by 7.5-8.0 px of projection, which renders as 4-5 px of
      visible overlap at frame 335 (measured on the half: the paper's edge at
      y 918, the topmost finger pixel at 914) - the finger's rounded upper edge
      catches the key light and its first ~3 px read as paper. QA's band is
      4-8 px and the visible number is the one that counts, so S3_GRIP_Y is set
      2 px above the projection-only value;
    * their backs are 0.6 / 0.8 mm off the page's front face - contact, no
      intersection, no gap in the silhouette;
    * the page's back face is 3.0 mm off the palm's face (v58's value: the
      forearm's rod is 37 mm in radius and already pokes 2.1 mm through the
      palm's face, so a 1 mm gap put the page 1.1 mm inside the rod);
    * the fingers' rounded surfaces never pass inside the page's box anywhere
      in 10.7-13.4: the closest approach is 0.58 mm (landscape) and 0.91 mm
      (portrait), and that IS the contact. The first version of the path
      clipped the page's bottom edge by 2.5 mm on the way up, because it rose
      while it was still inside the page's thickness; C2 now pulls the path
      forward first (z 0.0265 against a final 0.0240), so the fingers press on
      the paper and settle back instead of sliding up flush against it;
    * the fingers never touch the head, the body or the page's plate, and the
      page's own clearance to the palm and the forearm is v58's, unchanged.
  Through the 65 deg turn the projection drifts between 5.8 and 9.3 px
  (landscape) and 4.6 and 10.7 px (portrait): the fingers' upper-front corners
  are 20 mm in front of the page's plane, so a page seen at 65 deg foreshortens
  under them. The clamp itself does not move - the 3D gap is constant at
  0.6-0.8 mm on every frame, and the fingers never leave the paper.

  Two of 344 tracks differ from v58: the two jaw translations, 10.73-13.23.
  The page, the arm, the camera, the lights, the stations and the whole 20-40 s
  window are untouched (the 20-40 s window scenes build byte-identical to
  v58's, so the second halves of both clips are reused, not re-rendered).

WHAT v58 CHANGED (the owner's verdict on v57, 3 Dec).
  "The document still hangs somewhere on the forearm and not in the palm, and
  when he turns it with the document the palm ends up on the other side of the
  arm while the document stays with the same face. Rework this turn carefully."

  He is right, and both faults are ONE construction error, measured on the v57
  scene at 12.00:
    * the page's face was 87.8 deg to the palm's face - perpendicular to it, a
      fin standing in the palm's plane, not a sheet lying on it;
    * the palm's normal was (-0.09, 0.93, 0.37): it faced the CEILING for the
      whole hold, so no sheet could ever be on it;
    * the page's centre was 139 mm below the wrist and 331 mm in FRONT of it,
      and those 331 mm were not authored - they were clear_of_hand() pushing
      the sheet along the lens axis out of a hand it was intersecting, frame
      after frame. That push is the "hangs in the air beside the forearm".
    * the turn was quat_from_euler([0, turn, 0]) PRE-multiplied onto the hand's
      world quaternion: a rotation about the ROOM's vertical axis, not the
      hand's. The hand revolved like a hand on a turntable with its palm still
      face-up, and the page - printed on both faces - came round looking
      identical. That is exactly "the palm goes round, the document stays".

  The fix is one construction:
    * s3_hold_q() AUTHORS the hand's world orientation for the hold: the palm's
      face at the lens, tilted so the page's top leans 20 deg toward it (the
      camera stands 1.0 m above this hand), fingers down, blended in over
      10.20-10.85 and out over 13.30-13.88;
    * the page is placed in the HAND's frame at a constant offset measured from
      the hand's own geometry - back face 2 mm in front of the palm's front
      face, bottom edge on the fingers' upper edge (S3_PAGE_OFF) - and rotated
      by the hand's own quaternion every sample, so it cannot leave the grip;
    * the turn is a rotation about the HAND's own vertical axis, post-
      multiplied, which is the page's own up axis: the page and the palm go
      round together and the palm stays behind the page at every angle;
    * clear_of_hand() is not called for this sheet at all, and the arrival is
      one Bezier whose last control point sits in front of the palm, with a bow
      along the palm's normal that vanishes at both ends - so the sheet comes
      in from the front and lands on the palm without crossing the hand.
  Measured after: page-to-palm angle 0.0 deg and a 3.0 mm gap for the whole
  hold, both cuts; the nearest approach to the forearm 3.0 mm, to the fingers
  17.5 mm, and no intersection with the palm, either finger, the forearm, the
  upper arm, the body or the head at any frame of 10.0-13.7.

  80 deg was tried first and dropped to 65: at 80 the page is 15 px wide at the
  peak and the beat's subject is a line for half a second. A full 180 is not
  available at all - a rigid flip puts the hand on the far side of the sheet,
  and this palm is 180 mm wide against a 135 mm page, so it would cover it.

  The hand's pose for the hold is also 0.13 m lower than v57's (A_POSE -1,
  11.00-13.10): with the page in the palm instead of 0.33 m in front of it, the
  wrist itself has to be where the page must be seen. The page's box lands at
  x 775-831, y 850-921 (centre 803, 885) against v57's centre (835, 907) - the
  beat's composition is unchanged; the page is 22 px higher and 32 px left.

  Unchanged and verified by track diff against the v57 scenes: 5 of 331 tracks
  differ (the hero's arm rotation, his elbow, his wrist, and the report's
  translation and rotation), all inside 10.07-14.47 s. Every other station,
  every other prop, the camera, the lights and the night window are identical.

WHAT v57 CHANGED (the owner's screenshot, 3 Dec).
  "What the fuck is this near 12 seconds", with a still of the report at 12 s in
  which the hero's hand is visible ON the paper and the sheet reads as glass.
  The paper is opaque and always was: re-material the hero's palm, both fingers
  and the forearm as emissive magenta, re-render, and the arm behind the page
  stays completely hidden by it - no blending, no transmission anywhere in the
  scene (no material carries an alpha or a transmission input at all). What he
  is looking at is geometry: v39's fake contact shadow, four flattened
  ellipsoids (a soft one and a darker core per patch) placed 1.7 mm PROUD of the
  page's face so that the engine's missing AO pass would still darken the paper
  under the hand. Being in front of the page, they are drawn on it, and their
  silhouettes - a wide one plus a core offset down the page, twice - overlap
  into something that reads as fingers and a palm printed on the sheet.

  Measured on the delivered v56 scene, ray-picked at 12.00 at pixel (810,905):
  assistBackPlate 6.447 m, shadowHandCore and shadowHandSoft 6.459 m (12 mm
  behind the plate's front face, but their own surface 1.7 mm in front of it,
  which is what the eye gets), arm_assist_-1Fore 6.851 m. A per-frame sweep of
  all thirteen sheet plates against every node in both cuts finds no other
  object in front of a page's face anywhere in the film.

  So the two shadow nodes are DELETED, not dimmed: any shape lying on a white
  page reads as something seen through it, and a hand-shaped one reads as the
  hand. The grip is still legible - the hand's silhouette crosses the page's top
  edge - and the page is now uniformly lit paper, which is what it is. The price
  is R15's 15 % contact darkening, which was never a shadow on the page but an
  object in front of it. Both cuts lose the same six nodes and four tracks
  (shadowEdge/Soft/Core, shadowHand/Soft/Core); nothing else in either scene
  changes, track for track. The night plates (21.7-26.6) do not contain the
  window these lived in: rendered at 24.0 in both states the frames are
  identical to the pixel (max difference 0).

WHAT v56 CHANGED (the owner's own note, 3 Dec).
  "The front one still has several collisions with the sheets flying past and
  with the one he holds." He is right, and v55 could not see it: every clearance
  number this file carried from v44 to v55 was measured with a tool that read
  vork's euler angles as DEGREES. They are radians, so the hero's hand was
  modelled 57x too small and everything "measured clean" was measured against
  nothing. Re-measured frame by frame with oriented boxes against oriented
  boxes, both cuts, the v55 scene has thirteen intersections on the hero, the
  worst being the held page 76 mm inside his palm for the last 12 s of the
  landscape and 96 mm for the portrait's, and the portrait's page flying
  through his own head at 27.87.

  THE FIX is one rule, in clear_of_hand(): a sheet that faces the lens and
  moves along the VIEW RAY does not move on screen at all - it only changes
  size (1.7 % for 0.12 m at 7 m) and what it covers. So a prop that would
  overlap the hero's hand is pushed along the ray until it is in front of it,
  by exactly the overlap, against the palm's and both fingers' boxes plus five
  balls along the forearm (a sheet held at the wrist is 0.04 m from a limb
  37 mm in radius that the palm's box does not cover). The hand ends up behind
  the paper, which is what a hand holding a sheet looks like.

  The held offsets then had to move, or the push would have been a jump at the
  moment of the catch: s6_palm 0.102 -> 0.280 and s2_palm 0.045 -> 0.320 in
  front of the wrist. Three paths are re-routed where the push alone would
  have been a size pop - the portrait's report now comes round the FRONT of
  the hero's body instead of through it (-159 mm at 10.53), its rise to the
  card bows 0.52 m toward the lens and 0.11 m left of his ear, and the
  portrait's page carries round his left side instead of through his head.
  All four are per-cut constants; the landscape keeps the paths v55 shipped.

  Result, measured the same way: landscape clean on every frame; portrait
  clean except one frame (831, 27.70) where the flying page grazes the top of
  the hero's trunk by 2.7 mm, which is 1 px. The night window 21.7-26.6 is
  track-for-track identical to v55 in both cuts, so v55's night plates stand.

WHAT v55 CHANGED (QA v54's three faults, 2 Dec).
  1. THE SHEET IN THE AIR. QA v54 measured a card hanging over the documents
     station's stack from 17.90 to the end of the film, 20 px of background
     between its bottom edge and the paper in the landscape and 27 px in the
     portrait, with nothing holding it. That was mine: v54 lifted the s2 slip
     55 mm to clear the pile and the s6 page lying on it, and the lift is
     exactly the gap. The card now stands ON the stack - its bottom edge is at
     the top sheet's own surface, so it is in contact in every frame of both
     cuts. While the s6 page is parked under it (0-26.5) the page's top face
     swallows the card's lower 19 mm; the page is opaque and 90 mm nearer the
     lens, so nothing of it is visible, and after the page is lifted the card
     stands on the paper itself. A visible float is worse than an overlap
     nobody can see: that is the trade this round, and it is the reverse of the
     one v54 made.
     Also removed here: the v51 "the page goes under the hand" 55 mm dip had
     been pasted into the s2 slip's loop as well as the page's (the same
     copy-paste the v48 landing made, see the v49 note at the slip). It dipped
     the parked card 55 mm and brought it back over 30.93-31.57 with no hand
     anywhere near it.
  2. THE PATCH BAY IS INVISIBLE IN THE VERTICAL. QA v54: in the portrait the
     console sat directly behind the documents worker - 45 % of it hidden by
     his body, the socket row behind the s2 card, and the whole station 7.9 m
     out against a 4.9 m focus plane - so the owner's item 2 did not read in
     the 9:16 cut at all. The net worker's slot in the portrait moves 0.23 m
     outboard (0.92 -> 1.15): the console now runs clear of the documents
     worker's body, the four sockets sit above the card, and nothing is
     cropped (the bot ends 37 px inside the frame). The landscape slot is
     untouched - there the two workers are 1.4 m apart in the frame and never
     overlapped.
  3. THE CHIP ON THE BODY. QA v54, fault 3: the media task chip's delivery
     point (CH_ST[2] in the editor's HTML) put it on the media worker's torso.
     The chips are DOM, not geometry, so the fix is a number and it is in the
     report: the station's key deck is at screen x 1256-1362, y 955-978 in the
     landscape between 18.80 and 19.14, and the chip's box must be centred on
     it. Measured for the same fault in the portrait, where two of the three
     chips land on bodies - those numbers are in the report too.
"""
import argparse
import json
import math
import os
import random
import sys

TEAL = [0.061, 0.768, 0.527]
VIOLET = [0.328, 0.262, 1.0]
INK = [0.86, 0.84, 0.82]
BG = [0.0015, 0.0018, 0.003]
BENCH_TOP = -0.60
# The mark hangs high and far back, on the centre line: the upper half of the
# frame is where the titles go, so it is the only thing up there and it sits at
# the very top of the empty space.
MARK_X, MARK_Y, MARK_Z = 0.0, 2.10, -1.55

# The bots are small on purpose: they read as workers, not as characters
# competing with the titles that go over this clip.
BODY_W, BODY_H, BODY_D = 0.34, 0.36, 0.26
HEAD_R = 0.165
# v35: one brow angle per worker, 2-4 degrees, so five identical faces stop
# being five copies of one machine. Static: no track, no cost.
BROW_TILT = {"docs": -0.045, "code": 0.030, "media": 0.055,
             "net": -0.030, "assist": 0.0}
HEAD_Y = 0.52
SHOULDER = (0.175, 0.33, 0.0)


# R18: the grade and the grain, as the last stage of the compositor. A warm key
# against a cool fill (the top of the frame is where the practicals are, the
# bench side is teal), blacks lifted to 0.02 so the plate survives platform
# recompression, and 3.5% luminance-weighted grain - which is the cheapest
# defence against banding in the dark teal gradients this film is made of.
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

# v26: a shaped falloff over the upper right of the portrait plate. The film's
# thumb zone (x > 900 of 1458) carried 14 208 px over 100 luma in the s5 night
# beat, against 0 px in v24 - the beat that is supposed to be the darkest in
# the cut was the brightest frame in it. The bright pixels are paper and small
# props hanging in the air above the documents station, where nothing is
# supposed to be lit anyway: the title band is the top of the frame. So the
# matte is not a vignette - it is the *air* going dark over the right half,
# shaped so its lower edge dies above the workers' faces (y 0.46 -> 0.62) and
# it never reaches the bench, the paper pile or the docs worker's head.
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

# This build of the renderer has no participating media, so the air over the
# bench is faked in the compositor: a soft teal band hanging at bench height,
# a violet spill low in frame from the core, and a very small lift that keeps
# the upper half from reading as a flat cut-out. It is a screen-space effect -
# it adds atmosphere, it does not scatter light - which is honest for a plate
# that titles go over.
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
    """Blend two look targets in ANGLE, not in position.

    A head is aimed by the *direction* to its target, so interpolating the
    target's position swings the head far faster than the blend suggests: when
    one target is 0.3 m away (a sheet in a rack) and the other is 3 m away (the
    core), the near point dominates the first half and the head crosses its
    whole range in two frames. v22 hit exactly that - a 74 deg head flip in
    0.07 s on the documents bot, measured on the emitted track.

    The blend is done on yaw and pitch separately, not as a slerp: a slerp
    between two *high* targets (a node above the bench and the core above the
    row) goes over the top, where the yaw is undefined and flips sign - the
    net bot's head jumped 97 deg in one sample for exactly that reason. A head
    turns about its own vertical axis, so yaw and pitch are the right space.
    """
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
    # The engine requires a corner radius at or under 40% of the box's
    # thickness. Breaking that does not fail loudly - it produces degenerate
    # triangles and a frame comes back "non-finite scene-linear radiance", at
    # whatever resolution happens to land a sample on them. Clamping here is
    # the difference between a clip that renders and one that dies at frame 90.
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
    """A straight link between two points, as a rounded box rather than a rod.

    A cylinder this long and this thin is exactly the case that loses
    shading-normal precision and gets a frame refused; a box has six flat
    normals and no such problem, so the permanent links are boxes. The corner
    radius has to stay at or under 40% of the thickness, which is why the
    thickness is what sets it.
    """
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
    """Quaternion whose local +Y runs along y_dir and whose local +Z leans to z_hint.

    A ribbon has a width and a thickness, so unlike a rod it also needs a roll.
    Rolling it so its face looks at the camera is what makes a flat strip read
    as a beam of light instead of disappearing edge-on.
    """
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
    """A flying packet: a bright head with a short tapering tail behind it.

    The node's origin is the head and its local +Y runs along the flight, so the
    tail hangs at negative local y and the packet is aimed by its own rotation -
    no per-frame re-aiming, because every flight here is a straight line.

    The tail is four short boxes, not a tube: a box has six flat normals and no
    shading-normal precision problem, and a chain of shrinking boxes behind a
    bright sphere is what reads as something travelling. Three head-widths long,
    so it is a direction and not a line: a longer trail would be the standing
    connection the owner just had removed.
    """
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
    """A connection being drawn: a ribbon that grows out of p0 towards p1.

    The node's local +Y runs along the link and every piece of the ribbon sits
    at a positive local y, so animating the node's *y* scale from 0.001 to 1
    draws the line out of its origin while the ribbon keeps its width. A
    uniform scale would thicken it as it extended, which reads as a cone being
    pushed out rather than as a line being drawn.

    The pieces are short rounded boxes and not one long rod: a long thin
    cylinder loses shading-normal precision and the frame is refused (see the
    header). They tile the length exactly, and a scale is linear, so a partly
    drawn ribbon is contiguous at every point of its growth - no gaps open up
    as it extends.

    The ribbon is thin along local z and wide along local x, and z is aimed at
    the camera, so its broad face is the one you see; edge-on it would be a
    wire one pixel thick and disappear.

    `width_end` tapers the ribbon from `width` at p0 to `width_end` at p1. A
    line of constant width across three metres of empty frame reads as a laser
    pointer; a line that narrows as it runs reads as light being drawn out of
    the hand and taken up by the mark.
    """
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
    """A connection drawn as a BOWED ribbon, not a ruler.

    v35: the critique's fault 3 - "one rigid rod ... a 12-20 px bow so they are
    not ruler-straight". grow_line lays its pieces on the chord; this one lays
    them on a quadratic Bezier whose control point is pushed `bow` metres along
    the node's local x, i.e. across the screen, so the line reads as a cable
    hanging under its own weight rather than as a laser pointer.

    Same growth contract as grow_line: the node's local +Y runs along the chord
    and the y scale draws the ribbon out of its origin. A partly drawn arc is a
    vertically squashed arc, which is what a cable being paid out looks like.

    The pieces are short boxes tilted to the local tangent, so they tile without
    gaps; a 0.25 m step at 10 m is 0.4 deg of chord and the facets are invisible.
    """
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
        # the tangent of x(u) = bow*sin(pi*u) against y(u) = u*L, negated
        # because a positive z-roll tilts the box's +y axis toward -x: with the
        # sign the wrong way round every join showed a half-width notch and the
        # cable rendered as a dashed line (seen on the third still of v35)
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


def emissive(color, luminance, base=None, roughness=0.4, metal=0.0):
    return {"inputs": {
        "base_color": base if base is not None else color,
        "specular_roughness": roughness,
        "base_metalness": metal,
        "emission_color": color,
        "emission_luminance": luminance,
    }}


def bloom_graph(res, haze=None, design=None, matte=None):
    """Blender-arithmetic bloom pyramid, authored explicitly as std/bloom stages.

    `design` is the resolution the glow is *designed* at, which is not always the
    one being rendered: v25 renders the portrait cut at 1458x2592 so the edit's
    1.35x push stays at native resolution, and a pyramid built from that would
    be 1.35x tighter in absolute pixels and would come out 0.74x of its intended
    radius once the plate is placed at 1080 wide. Passing the 1080x1920 design
    keeps the glow identical to the cut the critic measured.
    """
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
            # an explicit neutral default: a shader's declared defaults are
            # applied when an input is missing, so passing nothing would matte
            # the day cut with the night's numbers.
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
    """An eye closing: the glowing lens squashes to a slit and comes back.

    v34, the owner's point 3 ("живее по мимике"). There is no lid to animate -
    the eye IS the light, a 31 mm sphere at 15-20 px on screen - so the lens
    itself collapses in y and the face goes dark for two frames. Sparse LINEAR
    keys, five per blink: the event is three frames long, and a 1200-key
    sample of a smooth function would either miss it or smear it into a
    squint. The squash is on the node's own origin, so the pupil and the
    catchlight inside the eye close with it.
    """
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
    """The mouth slot widening: the only expression the model's face can carry.

    A box cannot curve, but a 56 mm slot that goes to 68 mm and comes back
    reads as a smile at 1080p, and it is a *held* shape, not a twitch. Keys
    are sparse and LINEAR for the same reason as the blink.
    """
    keys = [[0.0, [1.0, 1.0, 1.0]]]
    for t0 in events:
        keys.append([round(t0, 4), [1.0, 1.0, 1.0]])
        keys.append([round(t0 + rise, 4), [wide, 1.0, 1.0]])
        keys.append([round(t0 + rise + hold, 4), [wide, 1.0, 1.0]])
        keys.append([round(t0 + rise + hold + fall, 4), [1.0, 1.0, 1.0]])
    keys.sort(key=lambda k: k[0])
    return {"tracks": [{"path": ["nodes", name, "scale"], "keys": keys,
                        "interpolation": "LINEAR"}]}


def smile_bend(prefix, events, lift=0.0052, ang=0.60, rise=0.12, hold=0.55,
               fall=0.30, duration=8.0, steps=48, rest=(-0.058, 0.1505)):
    """The mouth's two corners lift - a smile a box cannot be.

    v35, the critique's smaller fault: "v34's smile widens the slot by 24 % in x
    - that will not read as a smile; the ends have to lift (bend the slot, 2 px
    at each corner)". The mouth is now three pieces (bot_head); this rolls the
    two end pieces up about their inner ends and lifts them, which at 25 px wide
    is a 2 px corner rise - the number the critique asked for - and it holds for
    half a second, so it is a shape and not a twitch.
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
            rk.append([round(t, 4), {"euler": [0.0, 0.0, round(sgn * ang * e, 5)]}])
            tk.append([round(t, 4), [round(sgn * 0.020, 5),
                                     round(rest[0] + lift * e, 5),
                                     round(rest[1], 5)]])
        out.append({"tracks": [{"path": ["nodes", nm, "rotation"],
                                "keys": rk, "interpolation": "LINEAR"}]})
        out.append({"tracks": [{"path": ["nodes", nm, "translation"],
                                "keys": tk, "interpolation": "LINEAR"}]})
    return out


def brow_raise(prefix, events, tilt=0.0, lift=0.0048, ang=-0.11,
               rise=0.10, hold=0.40, fall=0.28, duration=8.0, steps=48):
    """The two brow halves lifting - the part of the face that says "alive".

    v36, the critique's smaller fault: on v35 every face carries the same static
    band, and on the hero it reads as a frown. A brow that moves is worth more
    than a brow that is shaped: both halves rise 4.8 mm (2 px on the hero at
    1080p) and their outer ends tilt up 0.11 rad, which is the shape of
    interest, and they do it with an ease in, a hold and an ease out - a shape,
    not a twitch.

    The halves are driven separately only in so far as they are separate
    objects: the same envelope, the mirrored tilt, so the pair reads as one
    face. Events are chosen by the caller, 1-2 frames after the mouth, because
    a brow that moves on the same frame as the mouth is one object moving.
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
            rk.append([round(t, 4), {"euler": [0.0, 0.0,
                                               round(tilt + sgn * ang * e, 5)]}])
            tk.append([round(t, 4), [round(0.049 * sgn, 5),
                                     round(0.072 + lift * e, 5),
                                     round(0.136, 5)]])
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
    """Position along a closed loop at fraction f: Catmull-Rom, not a polyline.

    A straight segment between two authored points changes direction in a single
    frame at every vertex. On a sheet travelling at 0.4 m/s that is a 0.5 m/s
    velocity step - measured at the plate's loop seam in v16, where a vertex
    happened to sit, and visible on screen as the sheet twitching. A spline
    through the same points is continuous in velocity everywhere, including the
    wrap, so the loop seam and the corners stop being special.
    """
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
    """Rotate v by a Blender XYZ euler, which is what vork node rotation uses.

    Blender's XYZ order composes as R = Rz . Ry . Rx, so the vector is turned
    about X first. This was verified against the engine with a marker sphere:
    a sibling placed at the returned point lands exactly on a node's child.
    """
    return rz(e[2], ry(e[1], rx(e[0], v)))


def smoothstep(a, b, t):
    if b == a:
        return 1.0 if t >= b else 0.0
    u = max(0.0, min(1.0, (t - a) / (b - a)))
    return u * u * (3.0 - 2.0 * u)


# ------------------------------------------------------------ the acting rig
# Everything a hand does here is authored as a *world point* the hand must be
# at, and the shoulder rotation is solved from that point. Without this, an arm
# can only wave: with it, a hand can arrive at the tray, close on the sheet,
# carry it and put it down, and the object can be pinned to the hand exactly.
#
# The arm has two degrees of freedom (pitch about X, swing about Y). A node
# rotation is a Blender XYZ euler, R = Rz.Ry.Rx, so the hand offset is
# Ry(swing).Rx(pitch).h and the solve is closed-form.

def euler_rot_inv(e, v):
    """Inverse of euler_rot: world vector back into a node's own frame."""
    return rx(-e[0], ry(-e[1], rz(-e[2], v)))


def quat_from_euler(e):
    """Quaternion for a Blender XYZ euler (R = Rz.Ry.Rx)."""
    hx, hy, hz = e[0] * 0.5, e[1] * 0.5, e[2] * 0.5
    cx, sx = math.cos(hx), math.sin(hx)
    cy, sy = math.cos(hy), math.sin(hy)
    cz, sz = math.cos(hz), math.sin(hz)
    # q = qz * qy * qx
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
    """Inverse of quat_from_euler: the XYZ euler (R = Rz.Ry.Rx) of a rotation.

    v38: needed because the hero's wrist is now authored as a *world* pose
    ("the palm faces the camera") and the node wants an euler in its parent's
    frame - so the pose is built as a quaternion, divided by the arm's own
    rotation, and turned back into the euler the node stores.
    """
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


def aim_euler(local_vec, world_dir, prev_pitch=None):
    """Euler [pitch, swing, 0] that turns a node's local vector onto a world one.

    A node rotation is Rz.Ry.Rx, so with roll at zero the vector is turned about
    X first and then about Y. The X turn fixes the height, which leaves the Y
    turn to fix the heading: two closed-form candidates, and the one that keeps
    the limb pointing forward is taken.

    Two candidates means a *choice*, and a choice made per sample with no memory
    flips whenever the two score within a hair of each other - one frame with
    the elbow on the wrong side of the arm, which is a hand that jumps 15 cm and
    comes back. That is the jerk the owner sees, and it survives any amount of
    curve smoothing because it is not a curve problem. Given `prev_pitch`, the
    candidate nearer the previous sample wins instead, so the branch is kept
    until it is genuinely worse.
    """
    ln = math.sqrt(sum(c * c for c in local_vec)) or 1e-9
    u = [c / ln for c in local_vec]
    tn = math.sqrt(sum(c * c for c in world_dir)) or 1e-9
    t = [c / tn for c in world_dir]
    A, B = u[1], -u[2]
    R = math.hypot(A, B)
    if R < 1e-6:
        pitch = 0.0
        got = u
        swing = math.atan2(got[2], got[0]) - math.atan2(t[2], t[0])
        return [pitch, swing, 0.0]
    phi = math.atan2(B, A)
    delta = math.acos(max(-1.0, min(1.0, t[1] / R)))
    cands = []
    for p in (phi + delta, phi - delta):
        got = rx(p, u)
        swing = math.atan2(got[2], got[0]) - math.atan2(t[2], t[0])
        res = euler_rot([p, swing, 0.0], u)
        err = max(abs(res[i] - t[i]) for i in range(3))
        cands.append((err, p, swing, got))
    if prev_pitch is None:
        # prefer the branch whose limb still points forward of the shoulder
        pick = min(cands, key=lambda c: c[0] + (0.0 if c[3][2] > 0.0 else 0.6))
    else:
        # continuity, but only among the candidates that actually aim: a
        # branch that misses the target by more than a millimetre is not a
        # branch, it is an error, and preferring it for being closer to the
        # previous sample would put the hand in the wrong place for a frame -
        # which is the pop this was meant to remove, moved rather than fixed.
        best_err = min(c[0] for c in cands)
        ok = [c for c in cands if c[0] <= best_err + 1e-3]
        pick = min(ok, key=lambda c: abs(math.atan2(math.sin(c[1] - prev_pitch),
                                                    math.cos(c[1] - prev_pitch))))
    return [pick[1], pick[2], 0.0]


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
    sensor (frame_probe.py carries the derivation). Used by the generator itself
    since v36: the panel link has to end where the film's HTML panel ends, and
    that is a screen coordinate, not a room coordinate."""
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


UPPER_ARM = (0.062, -0.130, 0.030)          # elbow in the shoulder's frame
# The hand, in the arm node's frame. The arm is long enough to actually reach
# the bench in front of the bot: v4's was 0.28 m, which is why no hand ever
# really arrived anywhere and every "pick" had to be faked.
HAND_LOCAL = (0.075, -0.340, 0.175)
LEN_UPPER = math.sqrt(sum(c * c for c in UPPER_ARM))
LEN_FORE = math.dist(HAND_LOCAL, UPPER_ARM)
# How much of the *previous* elbow direction the solve carries into the next
# sample. 0.0 is the old fixed-pole behaviour (kept as a knob so the two can be
# measured against each other); 0.75 is what ships - see Arm.run for why.
POLE_BLEND = 0.75


def upper_arm_vec(side):
    return [UPPER_ARM[0] * side, UPPER_ARM[1], UPPER_ARM[2]]


def forearm_vec(side):
    h = arm_hand_local(side)
    e = upper_arm_vec(side)
    return [h[i] - e[i] for i in range(3)]


def arm_solve(shoulder, target, side, pole=(0.0, -0.75, -0.66), prev=None,
              prev_elbow=None):
    """Two-link solve: shoulder euler, elbow euler, and the hand's real position.

    v4's arm was a single rigid rod, so the hand swept a sphere: it could never
    sit on a flat panel or reach into a stack, and every "pick" had to be faked.
    With an elbow the hand covers a range of distances, so it can actually be
    where the object is. The elbow is pushed towards `pole` (down and back), the
    way a real elbow hangs.
    """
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
    # Which side of the shoulder-target axis the elbow sits on is a binary
    # choice, and the two answers put the *hand* up to 20 cm apart. Choosing it
    # per sample with no memory flips it whenever the two score within a hair of
    # each other: one frame with the arm bent the wrong way, then back - a hand
    # that zigzags 10 cm between adjacent frames with nothing in the authored
    # path to explain it. That is the jerk the owner sees, and no amount of
    # curve smoothing removes it, because it is not a curve. Given the previous
    # hand position, the candidate that keeps the hand where it was wins.
    if prev_elbow is None:
        elbow, d_el, _ = elbow_side[0]
    else:
        elbow, d_el, _ = min(elbow_side,
                             key=lambda c: math.dist(c[0], prev_elbow))

    up = upper_arm_vec(side)
    e_arm = aim_euler(up, d_el, None if prev is None else prev[0])
    elbow_got = [shoulder[i] + c for i, c in enumerate(euler_rot(e_arm, up))]

    fore = forearm_vec(side)
    # the forearm's direction in world space, expressed in the arm node's frame
    want = [target[i] - elbow_got[i] for i in range(3)]
    want_local = euler_rot_inv(e_arm, want)
    e_elbow = aim_euler(fore, want_local, None if prev is None else prev[1])
    hand = [elbow_got[i] + c for i, c in enumerate(
        euler_rot(e_arm, euler_rot(e_elbow, fore)))]
    return e_arm, e_elbow, hand


def kf(t, keys, default="smooth"):
    """Sample authored control points, each segment with its own easing.

    `keys` is [(time, value), ...] or [(time, value, ease), ...] where the ease
    name describes the curve *arriving* at that key. Values may be floats or
    3-lists. This is what lets a lift overshoot and settle while the reach that
    precedes it is a plain ease-in: not everything shares one curve.
    """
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
    """C1 sample through authored keys: continuous velocity, no dead stops.

    `kf` eases every segment on its own, which means zero velocity at *both*
    ends of every segment - fine for a prop that lands, wrong for a limb
    passing through a pose. That is the jerk the owner sees in v12: the hand
    decelerates to a full stop in mid-air at every intermediate key, then
    accelerates again, five times a loop.

    Here the tangent at a key comes from its neighbours (non-uniform
    Catmull-Rom), so the velocity crossing a key is continuous. Tangents are
    clamped to the monotone range (Fritsch-Carlson), so the curve never
    overshoots past a key: a hand cannot punch through the prop it is aiming
    at. A component that turns around at a key - a local extremum, which is
    what a declared hold looks like in the key list - gets a zero tangent;
    that is the only place a limb is allowed to stop.

    Ease names in the key tuples are ignored on purpose: a per-segment curve
    and a continuous tangent cannot both be honoured, and R11 of the brief
    asks for the tangent.
    """
    ts = [float(k[0]) for k in keys]
    # v33: a guard, because this cost 32.7 s of a frozen head. The walk below
    # assumes the keys are in time order, and `t >= ts[-1]` then holds the LAST
    # key for the rest of the clip. A key appended out of order at the end of a
    # table therefore does not "add a beat" - it truncates the curve there.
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
    # an arrival that goes past its mark and comes back: weight settling
    # (easeOutBack; f(0)=0, f(1)=1, ~10% overshoot)
    "settle": lambda u: 1.0 + 2.70158 * (u - 1.0) ** 3 + 1.70158 * (u - 1.0) ** 2,
    # a heavier settle: same shape, half the overshoot
    "settle2": lambda u: 1.0 + 2.35 * (u - 1.0) ** 3 + 1.35 * (u - 1.0) ** 2,
    # a grip closing: slow to bite, then fast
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



# ---------------------------------------------------------------- materials

# R16 of the brief: at least three material families, and no two adjacent parts
# on the same roughness. v12 had one family - teal, roughness 0.22, metal 0.9 -
# on every part, which is why the bots read as one glossy toy rather than as an
# assembled object. Three families now: a brushed shell (0.40), a matte rubber
# for joints and grips (0.75), and a glass visor (0.05). The breakup between
# 0.34 and 0.46 across parts is deliberate: a shell that is one roughness over
# its whole surface is the signature of a cheap render.
# The shell is a *neutral* metal, not a teal one. At metal 0.72 with a teal
# emissive term the bots could not take the colour of any light: they stayed teal
# whatever shone on them, which is why the critic measured 0.0% warm pixels and
# "one albedo" on screen while the file carried three roughness families. Neutral
# base, less metal, almost no emission: the amber key and the teal fill now land
# on the same surface and separate.
SHELL = emissive(TEAL, 0.03, base=[0.092, 0.096, 0.100], roughness=0.40, metal=0.24)
SHELL_DARK = emissive(TEAL, 0.02, base=[0.052, 0.056, 0.060], roughness=0.46, metal=0.32)
# v35, R16. Through v34 every bot was built from two shells, so the head, the
# torso and both arm segments carried the SAME roughness and nothing but the
# visor glass ever caught a highlight - the critique's "one roughness on every
# part of every bot". Three shells now, same base colour to the last decimal so
# the design does not change, 0.30 / 0.44 / 0.34 across head, torso and arm:
# adjacent parts differ by at least 0.04 and the rim light breaks on the
# shoulder instead of sliding round one surface.
SHELL_HEAD = emissive(TEAL, 0.03, base=[0.092, 0.096, 0.100], roughness=0.30, metal=0.42)
SHELL_TORSO = emissive(TEAL, 0.03, base=[0.092, 0.096, 0.100], roughness=0.44, metal=0.20)
SHELL_ARM = emissive(TEAL, 0.03, base=[0.092, 0.096, 0.100], roughness=0.34, metal=0.34)
RUBBER = emissive(TEAL, 0.02, base=[0.010, 0.016, 0.017], roughness=0.75, metal=0.0)
GLASS = {"inputs": {"base_color": [0.020, 0.052, 0.052], "specular_roughness": 0.05,
                    "base_metalness": 0.0, "specular_weight": 0.9}}
# A contact patch: dark, rough, and almost no specular, so it kills the bench's
# reflection under a body the way a real contact shadow does. The engine has no
# AO pass, so this is the honest way to get R15 - three stacked discs of
# shrinking radius read as a soft falloff instead of as a decal.
CONTACT = {"inputs": {"base_color": [0.0035, 0.0050, 0.0055],
                      "specular_roughness": 0.88, "specular_weight": 0.05}}
# The falloff: five rings, outermost lightest. Opaque and stacked, so what the
# camera sees is a stepped ramp of five darknesses rather than a hard edge -
# at 1080p a bot's footprint is about 100 px and the steps disappear inside it.
# v24: the ramp was 0.0210 at its outer ring against a bench whose own base is
# 0.004 - five times brighter than the surface it was supposed to darken. On a
# lit patch of bench the specular kill dominated and the shadow read; on an
# unlit patch the ring glowed, which is the faint grey disc that showed up
# around props on the dark side of the row. The ramp now sits at or under the
# bench's own base and does its work only by killing the reflection, which is
# where all of the bench's visible brightness comes from.
CONTACT_RAMP = [{"inputs": {"base_color": [c, c * 1.15, c * 1.25],
                            "specular_roughness": 0.88,
                            "specular_weight": 0.05}}
                # v30: was (0.0017, 0.0013, 0.0010, 0.0007, 0.0005) - an opaque
                # black patch. It never showed because the patches stood on
                # edge (see the axis="y" note at the station contacts); lying
                # flat it reads as a hole in the bench, because the outer ring
                # is 20x darker than the bench it sits on and a flat disc has a
                # hard edge. The ramp now starts near the bench's own value and
                # falls, so the edge is a step of ~30% and the centre is still
                # far below R15's 15%.
                for c in (0.020, 0.013, 0.0075, 0.0040, 0.0022)]
RING_DIM = emissive(TEAL, 0.35, base=[0.010, 0.040, 0.036], roughness=0.35)
TRIM = emissive(TEAL, 0.55, base=[0.020, 0.055, 0.050], roughness=0.18, metal=0.70)
RING = emissive(TEAL, 1.40, base=[0.02, 0.06, 0.055], roughness=0.20, metal=0.60)
EYE = emissive(TEAL, 5.20, base=[0.03, 0.14, 0.12], roughness=0.10)
# The pupil and the catchlight: an eye is a sphere with a hot core and one
# specular point, and at 1080p that is the whole difference between a face and
# two holes punched in a ball. The critic called the flat disc a heptagon; these
# are two more spheres inside it, so the eye has depth even at 15 px across.
EYE_PUPIL = emissive([0.60, 1.00, 0.96], 9.0, base=[0.05, 0.20, 0.18],
                     roughness=0.06)
EYE_SPARK = emissive([1.00, 1.00, 1.00], 26.0, base=[0.6, 0.6, 0.6],
                     roughness=0.05)
# The second albedo family. Every part in v13 sat in the same dark-teal band, so
# the three roughness families were invisible on screen even though they existed
# in the file (critique v14d, "one albedo"). This is a warm bone-grey, brighter
# and rougher than the shell, and it goes on the parts that should read as a
# different piece of material: shoulder pads, ear discs and the chest plate.
PANEL = emissive([0.90, 0.80, 0.66], 0.05, base=[0.190, 0.172, 0.148],
                 roughness=0.55, metal=0.18)
MOUTH = emissive(TEAL, 1.10, base=[0.02, 0.07, 0.06], roughness=0.25)
ACCENT_V = emissive(VIOLET, 2.20, base=[0.05, 0.04, 0.14], roughness=0.18)
ANTENNA = emissive(VIOLET, 3.60, base=[0.06, 0.05, 0.16], roughness=0.2)
# v29: the assistant's chest badge and shoulder lamps got their OWN materials,
# identical to TRIM and ACCENT_V to the last decimal, so nothing about the
# look changed - but a material can only be animated by name, and the hub's
# badge had to answer each task that arrives (critique v28, fault 1: "a hub
# that does not react is a place, not an actor"). Sharing TRIM would have lit
# every station's chest strip at once.
# v53: ASSIST_BADGE and ASSIST_LAMP are gone with the nodes they dressed. v51
# removed their emission tracks, so both had been static copies of TRIM and
# ACCENT_V with nothing driving them; the hero's chest plate, strip and bulbs
# are removed too (bare_chest), so nothing is left to name.
# v35: the hero's antenna bead is the panel link's landing point in BOTH cuts,
# so it needs a material of its own - a track addresses a material by name, and
# sharing ANTENNA would flare all five beads at once. Same values as ANTENNA, so
# the look is unchanged until an event lights it.
ASSIST_TIP = emissive(VIOLET, 3.60, base=[0.06, 0.05, 0.16], roughness=0.2)
# Paper is a light grey surface, not a lamp: at base 0.56 with 0.24 of emission
# it clipped against the 900 W key (0.6% of the landscape frame) and the
# circulating sheets read as glowing cards. Dimmer, and it reads as paper that
# the station lamp happens to be lighting.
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
# v13's bench was roughness 0.58 at metalness 0.08: every big light in the room
# smeared into one broad sheen, so the bench read as a pale grey band across the
# frame - "a lit table", not a dark glossy surface. At 0.30 / 0.55 the same
# lights resolve into pools and streaks with dark bench between them, which is
# what makes the reflections read as reflections. Measured on stills at t=4 in
# both cuts: the band's peak brightness drops by about a third and the pools
# separate.
# The portrait cut's riser: the same dark gloss, but rougher. Seen from above
# at 2.3 m it caught a broad sheen off the fill light and read as a lit table
# splitting the frame in two; a rough surface keeps it a dark step.
RISER = {"inputs": {"base_color": [0.004, 0.006, 0.008],
                    "specular_roughness": 0.80, "base_metalness": 0.04,
                    "specular_weight": 0.30}}
# Its front lip: a dim edge, not a lit strip. At TRIM's brightness the edge read
# as a glowing bar drawn across the frame.
RISER_LIP = emissive(TEAL, 0.16, base=[0.016, 0.042, 0.040], roughness=0.34,
                     metal=0.55)
HUB = emissive(VIOLET, 0.40, base=[0.075, 0.045, 0.30], roughness=0.24, metal=1.0)
DUST = emissive(TEAL, 0.32, base=[0.02, 0.06, 0.055], roughness=0.3)
BOKEH_T = emissive(TEAL, 0.35, base=[0.02, 0.06, 0.055], roughness=0.5)
BOKEH_V = emissive(VIOLET, 0.30, base=[0.04, 0.03, 0.12], roughness=0.5)
# v63: the letters on the hero's chest. The logo's own teal - #3aa99f, sampled
# off mb-icon-1024.png (58, 170, 160 in sRGB, [0.042, 0.402, 0.351] linear) -
# and not the film's brighter accent, because the owner asked for the product's
# logo and not for the film's glow. 0.10 of emission is just enough to keep the
# mark from going grey where the key light falls off; the chest's own shell is
# 0.092/0.096/0.100, so the letters are four times greener than the surface
# they sit on, which is what makes them read at 60 px.
CHEST_MB = emissive([0.042, 0.402, 0.351], 0.10, base=[0.042, 0.402, 0.351],
                    roughness=0.42, metal=0.0)

# --- v4: the matter each station moves ---------------------------------
# A sheet's second face is darker, so a tumbling sheet reads as two-sided
# rather than as a flat white card turning inside out.
# v49: the integrations station's own connection. A jumper is a rubber cable,
# not a light: near-black, rough, and no emission until a port is seated - and
# the ports are violet (the brand's second colour), because this is the only
# station whose job is the link itself.
#
# v51: AND THAT IS WHY NOBODY COULD SEE IT. The owner moved the connection to
# this station and QA v48 had already measured the result of the same choice:
# 12 mm of near-black hose at 8 m is 4 px on a dark bench, which is the same as
# no cable at all. The jacket now carries a lit violet - not a lamp, 0.16
# against the ports' 0.95 - and it is 15.5 mm thick, so it reads as a cable at
# the station's own distance. The ports stay the only thing here that is a
# light, and they still come on one at a time as the hand seats each plug.
NET_CABLE = emissive([0.36, 0.28, 0.95], 0.30, base=[0.045, 0.036, 0.105],
                     roughness=0.45, metal=0.0)
NET_PORT = [emissive(VIOLET, 0.07, base=[0.055, 0.046, 0.130],
                     roughness=0.35, metal=0.10) for _ in range(4)]
# the panel's own edge: a lit seam, so the far end of the jumper is a thing and
# not the place where a line stops
NET_SEAM = emissive(VIOLET, 0.13, base=[0.040, 0.034, 0.100], roughness=0.40,
                    metal=0.05)
# v51: THE ASSISTANT'S JUMPER IS GONE (see the v51 block in build()). The four
# LINK_JACKET zones, LINK_SOCKET, LINK_HUB and the hub's three LINK_PORTs were
# the only place a violet cable appeared on the hero's chest; with the owner's
# ruling that the link belongs to the integrations worker, they have no
# geometry left to dress and are not emitted. What dresses the connection now
# is NET_CABLE above, brought up from near-black to a lit violet jacket - the
# same material that made v50's cable read at 7 m.
PAPER_EDGE = emissive([0.42, 0.46, 0.45], 0.06, base=[0.26, 0.29, 0.28],
                      roughness=0.60)
# v41: the one page that is a RESULT rather than stock paper - the s6 report
# that flies from the documents station into the hero's hand and out to the
# plate. Same paper, but the edge rule is the brand's teal, so it is not one
# more sheet in the documents station's cloud of floating paper.
PAGE_EDGE_TEAL = emissive([0.30, 1.00, 0.86], 0.50, base=[0.02, 0.09, 0.08],
                          roughness=0.35)
# v43: the same teal, dimmer, for the letterhead bar of a branded page. A full
# 0.90 bar 40 px wide is a lamp on a sheet of paper; this is ink that catches the
# key light.
PAGE_HEAD_TEAL = emissive([0.30, 1.00, 0.86], 0.20, base=[0.03, 0.10, 0.09],
                          roughness=0.45)
# v44: the result's seal, in the brand's violet. No other sheet in the film
# carries violet, so one 16-px square says "this is the answer, not one of the
# floating pages" at any size - and it is the same violet as the core, which is
# where the answer came from.
PAGE_SEAL = emissive(VIOLET, 0.35, base=[0.055, 0.045, 0.16], roughness=0.40)
# v60: the objects that carry the work up the row. Two families, because the
# owner's note is that a document and code must not be the same rectangle:
#
#   paper   the film's own sheet - the s6 result's paper, its teal edge rule and
#           letterhead, the violet seal. A4 at 0.22 x 0.30 m: 85 x 116 px in the
#           landscape cut and 141 x 192 in the portrait, against the 77 x 25 px
#           chip it replaces.
#   code    a code window, not a black card: a slate body that catches the key
#           light (the old chips were black and read as nothing), a teal rim, a
#           violet tab dot, and rows of monospace bars with syntax colour -
#           violet keywords, teal strings, pale identifiers, a lit caret.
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
# v45: the portrait's result page carries its own light. The same asset measured
# as two different objects in the two cuts. Landscape page at 32.0: fill 131,
# mean (149, 134, 119) - warm, 4.5 % of its pixels teal - because it stands in
# the hero's lamp at 4.3 m. Portrait page at 32.0, same frame of its own film:
# fill 108, mean (97, 112, 111) - cool, 0.0 % teal, the heading bar a neutral
# grey-green - because it hangs at 2.4-3.2 m in the night plate's cool ambient
# and reads as a grey panel that glows (critique v43, fault 2).
#
# The portrait build therefore swaps the page's five materials for these: paper
# warm in its base and lifted by emission until its fill lands on the
# landscape's 131, and head/edge/seal strong enough that the brand colour
# survives the grade instead of being washed out of it. The landscape build
# keeps SHEET, PAGE_HEAD_TEAL, PAGE_EDGE_TEAL and PAGE_SEAL, which measure
# correctly and which the critique asked not to touch.
S6_PAPER_P = {"inputs": {"base_color": [0.005, 0.005, 0.005],
                         "specular_roughness": 0.90, "specular_weight": 0.20,
                         "base_metalness": 0.0,
                         # v46: 0.28 -> 0.62 and the colour pulled off orange
                         # toward paper. At 0.28 the page delivered 134 in this
                         # clip and 64 in the graded film - the darkest large
                         # object in its own frame (critique v44 fault 1). The
                         # portrait page is lit by its own emission alone once
                         # it leaves the bench lights, so the emission IS its
                         # magnitude; the critique's own remedy was "a local
                         # light travelling with it, or emission around 0.6".
                         # (1.00, 0.42, 0.26) read rust after AgX, so the hue
                         # is warmer-neutral now.
                         "emission_color": [1.00, 0.62, 0.45],
                         "emission_luminance": 1.00}}
# the print has to hold contrast against a lifted body: darker than TEXT, and
# with no emission of its own, so the lines read as ink rather than as texture
S6_TEXT_P = {"inputs": {"base_color": [0.002, 0.002, 0.002],
                        "specular_roughness": 1.00, "specular_weight": 0.02}}
# v46: the header and the edge are PRINTED on the page, not lit by it. With the
# paper at emission 1.00 the old 0.22 teal bar rendered near-white and the ink
# picked up the bench's teal, so the card read as a glowing panel with neon
# rules. Both are now a dark saturated teal with almost no emission of their
# own, which is what a colour bar on paper looks like.
S6_HEAD_P = emissive([0.10, 0.62, 0.52], 0.05, base=[0.04, 0.26, 0.22],
                     roughness=0.50)
S6_EDGE_P = emissive([0.10, 0.62, 0.52], 0.04, base=[0.03, 0.20, 0.17],
                     roughness=0.45)
S6_SEAL_P = emissive([0.80, 0.12, 1.00], 0.30, base=[0.16, 0.03, 0.40], roughness=0.60)
# --- v6: the terminal, the editing desk and the mark --------------------
# The terminal's cells. Every cell is its own node and shares one of these, so
# a whole screen of them is a handful of materials rather than eighty.
BIT_DIM = emissive(TEAL, 0.75, base=[0.010, 0.036, 0.033], roughness=0.30)
BIT_MID = emissive(TEAL, 1.55, base=[0.014, 0.048, 0.044], roughness=0.30)
BIT_HOT = emissive([0.80, 1.00, 0.96], 3.20, base=[0.10, 0.24, 0.22], roughness=0.25)
# v23: the ruled grid of the table. It has to be visible as structure and never
# as a light source, so it is the dimmest emissive on the panel and its base is
# nearly black: a rule that glows reads as a neon frame, not as a rule.
RULE = emissive(TEAL, 0.42, base=[0.008, 0.028, 0.026], roughness=0.32)
# A character the bot has just typed, before it settles into the row's glow.
TYPED = emissive([0.85, 1.00, 0.97], 4.60, base=[0.20, 0.34, 0.32], roughness=0.22)
PROMPT = emissive(TEAL, 3.00, base=[0.04, 0.12, 0.10], roughness=0.25)
SCREEN = emissive(TEAL, 0.10, base=[0.004, 0.014, 0.014], roughness=0.09)
# v47: the key caps the code worker types on. Dark rubber with a faint teal
# edge, so a lit cap (TYPED on top of it) is the only bright thing on the desk
# and the press has somewhere to land.
KEYS = emissive(TEAL, 0.16, base=[0.020, 0.030, 0.032], roughness=0.44,
                metal=0.10)
# The picture on the editing desk is a dark canvas; what carries the colour is
# the stroke the bot draws on it.
CANVAS = emissive([0.16, 0.24, 0.23], 0.0, base=[0.014, 0.020, 0.022], roughness=0.62)
# The tablet's bezel, deliberately dark: a bright rim round the picture reads
# as a picture frame, and the owner has already rejected one of those.
CANVAS_EDGE = emissive(TEAL, 0.16, base=[0.018, 0.040, 0.040], roughness=0.30,
                       metal=0.50)
STROKE = emissive([0.30, 1.00, 0.86], 3.40, base=[0.02, 0.10, 0.09], roughness=0.22)
STROKE_TIP = emissive([0.85, 1.00, 0.97], 4.20, base=[0.20, 0.40, 0.38], roughness=0.20)
# The film strip and its cutter. The strip is dark stock with a bright frame
# edge, because a pale strip turns the whole desk into a white band.
STRIP = emissive([0.55, 0.70, 0.68], 0.06, base=[0.030, 0.040, 0.042], roughness=0.55)
STRIP_EDGE = emissive([0.60, 0.78, 0.74], 0.52, base=[0.28, 0.34, 0.33], roughness=0.40)
CUTBAR = emissive([0.62, 0.78, 0.76], 0.30, base=[0.10, 0.13, 0.13],
                  roughness=0.16, metal=0.85)
CUTFLASH = emissive([0.85, 1.00, 0.97], 0.0, base=[0.20, 0.36, 0.34], roughness=0.2)
# The mark is a neon lamp and nothing else: no block, no plate, no frame. The
# letters are tubes, so they read as glass with light in them rather than as
# cut vinyl, and the only bright thing in the upper half of the frame is their
# own glow. Its brightness is the system's state - see hub_lum below.
HUB_MARK = emissive([0.04, 0.98, 0.76], 2.20, base=[0.010, 0.060, 0.054],
                    roughness=0.30)
# The core is the brand's *other* colour. v12's core was teal because it
# inherited the letterform's material, and the brief for this scene has always
# said violet: teal belongs to the workers and their light, violet to the thing
# above them that drives them. It stays a separate material (rather than a
# recolouring of HUB_MARK) so the legacy "tube"/"slab" letterforms can still be
# reproduced in the colour they shipped in.
CORE_LAMP = emissive(VIOLET, 2.20, base=[0.030, 0.024, 0.090], roughness=0.30)
# A packet is a bright head with a short tapering tail. Two materials: the head
# is nearly white so it survives the bloom threshold, the tail is teal and dimmer
# so the direction of travel reads without the trail becoming a line.
SIGNAL_HEAD = emissive([0.88, 1.00, 0.98], 6.40, base=[0.30, 0.40, 0.38],
                       roughness=0.20)
SIGNAL_TAIL = emissive([0.30, 1.00, 0.86], 2.10, base=[0.02, 0.09, 0.08],
                       roughness=0.45)
# The wire the integrations bot draws. Two materials, because it is drawn in
# two beats that have to read as separate acts: the short piece is the bot's own
# doing and is the only one close to camera, the long piece up to the mark is
# the system carrying it on and has to stay thin enough that a title can sit
# over the upper half. Both are saturated teal rather than white: a white line
# at this length reads as a laser pointer, and a laser is a toy.
LINK_WIRE_NEAR = emissive([0.34, 1.00, 0.86], 1.80, base=[0.02, 0.10, 0.08],
                          roughness=0.38)
# The far piece is WIDER and DIMMER than v9 shipped it, and that combination is
# the whole point: at 6 mm its core was under two pixels at 1080p and the frame
# showed a scratch, while at 13 mm and full brightness the bloom turned it into
# a light beam. Ten millimetres at 0.8 sits between the two - the core has body,
# the halo stays soft, and the taper still reads.
LINK_WIRE_FAR = emissive([0.30, 1.00, 0.84], 0.80, base=[0.02, 0.09, 0.07],
                         roughness=0.38)
# v35: the bundle. Three cables from the integrations bot's hand to three stars,
# standing for the whole s4 beat. They are 1.6-3.9 m long and 2-10 m from the
# camera, so the near end is four times the far end in pixels: the ribbon is
# thinner than the single-link wire and tapers harder, or the three of them merge
# into a bright tangle at the grip (measured on the first still of this pass:
# 0.010 m at 2.5 m is 11 px, and 31 tiling pieces at 11 px is a blob).
WIRE_BUS_W, WIRE_BUS_W1 = 0.0042, 0.0018
LINK_WIRE_BUS = emissive([0.34, 1.00, 0.86], 1.35, base=[0.02, 0.10, 0.08],
                         roughness=0.38)
# v33: the panel link, a hairline filament between the fifth worker and the
# point the film's chat window sits at - his answer leaving the window at 3.35
# and the file coming out of it at 6.30. Same teal as the integrations bot's
# wire, a third of its width. v37: ONE material instead of two. Through v36 the
# two firings were two nodes with two materials, each drawn and dissolved in
# 0.9 s, which is why the film's only explanation of the product was on screen
# 23 % of its beat; they are one line now, alive from 3.04 to 8.19, and the
# second firing is a flare on it rather than a second object.
LINK_UP = emissive([0.34, 1.00, 0.86], 2.60, base=[0.02, 0.10, 0.08],
                   roughness=0.38)
# v40: the s6 link's filament. Same colour and roughness as the panel's hairline
# and its own material object, because the two are animated independently: the
# panel's level is keyed by panel_link() and the last link's by its own track,
# and two tracks on one material would fight over emission_luminance. The level
# is LINK_UP's 2.10 rather than the wire's 1.80 - at 5.7 m the integrations
# wire's 4.2 mm core is 1.5 px and reads as a grey hair, which is what the
# critique measured as "uniform, no taper, no bloom".
S6_FILAMENT = emissive([0.34, 1.00, 0.86], 2.10, base=[0.02, 0.10, 0.08],
                       roughness=0.38)
# The spark that leads the draw: the same vocabulary the integrations station
# uses for a connection being made. 10 mm at 7-8 m is 3-4 px of core and about
# 8 px with its bloom. The first still of this pass had it at 16 mm and 2.4, and
# it measured 25 px across on the frame - the v35 "a dot bigger than any star in
# the frame" fault at a new address.
LINK_PACKET = emissive([0.62, 1.00, 0.92], 1.90, base=[0.03, 0.12, 0.10],
                       roughness=0.30)
# Width at each end of the two pieces: hand -> node, then node -> mark. The
# taper is what keeps a three-metre line from reading as a laser pointer.
WIRE_NEAR_W, WIRE_NEAR_W1 = 0.010, 0.0065
WIRE_FAR_W, WIRE_FAR_W1 = 0.010, 0.0070
# The mark's own light. A lamp with no light in the room is just a bright decal,
# so the letters throw a soft teal wash on the wall behind them; its energy is
# tracked with the letters' brightness, which is what makes the state visible in
# the frame and not only in the letters' own pixels.
MARK_GLOW_BASE = 42.0
# Knobs for the v8 letters alternatives. The owner asked for the letters to be
# checked as stills at the real camera before the clip was committed, so the
# two survivors are switchable from outside the build instead of living in a
# scratch copy of it. "tube" is the one that shipped; "slab" is v7's letterform
# with the block deleted, kept here so the comparison can be repeated.
MARK_STYLE = "none"        # "none" (v32) | "core" | "tube" | "slab"
MARK_TUBE_R = 0.023        # tube radius of the letters
# Probe knob, zero in the shipped scene. The renderer renders stills only on
# whole seconds and the shortest beat of a connection is 0.15 s, so the only
# way to look at "the wire halfway out of the hand" is to move the three
# connections in time and render t=1. `still_probe.py` sets it; nothing else
# does, and at 0.0 the scene is exactly the deliverable.
LINK_PHASE = 0.0
# Typed glyph blocks on the code panel, one material per row so each row can
# light up on its own as the cursor reaches it.
# The three service nodes are separate materials so each can flash on its own
# when a packet leaves it.
NODE_LINK = [
    emissive(TEAL, 0.30, base=[0.02, 0.08, 0.07], roughness=0.2),
    emissive(VIOLET, 0.30, base=[0.06, 0.05, 0.18], roughness=0.2),
    emissive(TEAL, 0.30, base=[0.02, 0.08, 0.07], roughness=0.2),
]



def sheet(name, size, pos, rot, title=True):
    """A sheet of paper as its own node: a plate, a heading bar and four lines.

    The plate lies in local XZ, thin in Y, so a sheet is horizontal by default;
    a rotation on the node stands it up. Corner radii stay at 40% of thickness.
    """
    g = {"type": "node", "name": name,
         "translation": [round(c, 5) for c in pos],
         "rotation": {"euler": [round(c, 5) for c in rot]},
         "children": []}
    c = g["children"]
    c.append(rbox(f"{name}Plate", [size[0], 0.011, size[1]], [0.0, 0.0, 0.0],
                  SHEET, radius=0.002, segments=2))
    # a darker rule down one edge, so a sheet has a front and a back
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
        # the same writing on the other face: a sheet tumbles in the air, and a
        # blank back turns it into a grey card the moment it turns over
        c.append(rbox(f"{name}LineB{k}", [w, 0.004, size[1] * 0.042],
                      [-size[0] * 0.08, -0.0040, z],
                      TEXT, radius=0.0016, segments=2))
    if title:
        c.append(rbox(f"{name}HeadB", [size[0] * 0.52, 0.004, size[1] * 0.075],
                      [-size[0] * 0.13, -0.0042, -size[1] * 0.34],
                      TEXT, radius=0.0016, segments=2))
    return g


def brand_sheet(node, size, edge=True, head=True, seal=False):
    """Put the brand's teal ON a sheet's faces, where a camera can see it.

    `sheet()` builds its own edge rule 6.2 mm thick inside an 11 mm plate: it is
    buried in the paper and renders as nothing at all. Measured on the delivered
    v42 frame at 31.7, there was not one pixel on the s6 page where green
    exceeded red - the "teal edge" the note claimed existed only in the code.
    The critique read the page's rim as neutral grey (150,150,148), and it was
    right.

    So the marks are strips lying ON each face, 1.2 mm proud of the paper:
      edge  a 13 mm rule down the left edge, 94 % of the height - the line that
            says "a filed document" at 76 px, on whichever side is out.
      head  the letterhead bar in the same place as the grey title bar, in teal
            ink rather than light - the mark that says whose document it is.
      seal  v44: a violet stamp in the lower right corner, the brand's second
            colour, which no other sheet in the film carries. The critique's
            "the result is still one of the sheets: ambient sheets measure
            60-78 x 75-82 and the result 80x95, all with a heading bar" is what
            this answers - at 78 px the seal is a 16-px square of violet, and
            violet appears nowhere else on paper in the frame.
    Both faces get all of it, because the s6 page turns over in the palm.
    """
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
    """A finished document, as an object that travels.

    One plate with marks on BOTH faces, because it is seen from whichever side
    is toward the lens while it flies and while it stands in the hand.

    kind "check"    the reconciliation: two columns of short lines with a rule
                    between them, and the brand's teal tick in the lower right -
                    the one mark that says a comparison came out right.
    kind "research" a heading, three lines of findings and a four-bar chart.

    Everything sits 0.3 mm proud of the paper so it reads as ink on a surface
    and not as a slab inside it (the v42 lesson: marks buried inside the plate
    render as nothing at all).
    """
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
        # the brand's edge rule down the left and the letterhead bar on top
        c.append(rbox(f"{name}Edge{sfx}", [0.015, 0.0024, h * 0.93],
                      [-w * 0.465, y, 0.0], PAGE_EDGE_TEAL, radius=0.0009,
                      segments=2))
        c.append(rbox(f"{name}Head{sfx}", [w * 0.46, 0.0024, h * 0.055],
                      [-w * 0.09, y, -h * 0.395], PAGE_HEAD_TEAL,
                      radius=0.0009, segments=2))
        if kind == "check":
            # two columns, the thing being set against the thing it is checked
            # against, with the rule between them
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
            # the tick: two strokes meeting at a vertex, teal, lower right. The
            # short one descends to the vertex, the long one climbs out of it -
            # a tick and not a flag, which is what a single rotated bar reads as
            # at 100 px.
            c.append(rbox(f"{name}TickA{sfx}", [w * 0.134, 0.0026, h * 0.013],
                          [-w * 0.080, y, h * 0.300], PAGE_EDGE_TEAL,
                          radius=0.0009, segments=2,
                          rotation=[0.0, math.radians(-26.6), 0.0]))
            c.append(rbox(f"{name}TickB{sfx}", [w * 0.292, 0.0026, h * 0.013],
                          [w * 0.070, y, h * 0.215], PAGE_EDGE_TEAL,
                          radius=0.0009, segments=2,
                          rotation=[0.0, math.radians(52.0), 0.0]))
        else:
            # findings: three lines, then the chart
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
    """A code snippet as an object: an editor window with monospace rows.

    The owner: "not these small unreadable black rectangles - a normal document
    and something clearly like code". So it is not black (a black card against
    a near-black sky is a hole, and the code station's own display is already a
    dark panel - the two must not be the same object at a glance) and it is not
    a document either. It is a slate window that takes the key light: a lit
    header strip with a violet tab dot, a thin teal rim, a gutter with its line
    rule, and six rows that are LEFT-ALIGNED with a visible indent step. A grid
    of equal cells reads as a table; ragged monospace rows with a keyword
    column read as code. Three colours per row: violet keyword, pale
    identifier, teal string, and a lit caret under the last one.
    """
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
        # the header strip: what makes it a window and not a panel
        c.append(rbox(f"{name}Head{sfx}", [w * 0.94, 0.0024, h * 0.085],
                      [0.0, y, -h * 0.405], CODE_HEAD, radius=0.0010,
                      segments=2))
        c.append(sphere(f"{name}Dot{sfx}", 0.0055, [-w * 0.395, y, -h * 0.405],
                        CODE_KEY, segments=12, rings=8))
        c.append(rbox(f"{name}Gut{sfx}", [0.0022, 0.0022, h * 0.62],
                      [-w * 0.315, y, h * 0.075], CODE_DIM, radius=0.0009,
                      segments=2))
        # six rows, left-aligned at the gutter: (indent, keyword, body)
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
    """The trunk: hover rings, body, chest strip, shoulder pads, back pack.

    chest_mat / lamp_mat exist for the assistant only: it is the one worker whose
    badge is animated (v29), and a material track addresses a material by name,
    so its badge cannot be the shared TRIM.

    v31: and it has to be passed as a NAME, not as a dict. Through v30 the
    assistant passed ASSIST_BADGE - the material object - so rbox() copied it
    inline onto the mesh, and the named material in the scene's materials table
    (the one the animation track drives) was used by nothing. Measured: setting
    that material's emission from 0 to 8 changed 0 pixels. With the name passed
    through, the same change moves 4003 px on the chest strip. The badge has
    therefore never pulsed on screen, in v29 or v30, despite the track being
    present and correct in both.

    v53: bare_chest=True gives the hero a bare shell - no plate, no strip, no
    bulbs. The owner: "not only the flashes are unneeded but also these fucking
    little bulbs - this extra detail on the chest is no use at all". Only the
    hero takes it; the station workers keep their chests, and the integrations
    worker's socket is set into ITS plate (netChestPort), so removing theirs
    would take the accepted link with it.
    """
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
        # the plate the strip is set into: the second albedo family, on the largest
        # surface the camera actually sees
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


# ---- v63: THE WORDMARK ON THE HERO'S CHEST ------------------------------
# The owner: "на груди переднего бота нужно добавить буквы mb как в логотипе
# мабота. Строчные mb, бирюзовый по тёмному, как в логотипе продукта"
# (~/Desktop/mahbot/assets/mb-icon-1024.png).
#
# The letterform is MEASURED off that file, not drawn by eye. In the icon the
# glyph box is x 188-844, y 348-688: the "m" spans 357 px of a 243 px
# x-height (1.47), the "b" 236 px (0.97) with a 336 px ascender (1.38), the
# gap between them is 63 px (0.26), and the stroke is 64 px - 26% of the
# x-height. Every number below is one of those ratios times `h`.
#
# It is built the way the mark is built - the "m" as one bent run of short
# rods, the "b" as a stem and a torus bowl - so no new primitive and no
# texture enters the scene. At the size this ships (60 px wide on screen, a
# 6 px stroke) a tube reads as a printed letter; a texture would not survive
# the film's grain and would need UVs the engine's std meshes do not carry.
#
# The chest is bare (v53: the owner took the plate, the strip and the bulbs
# off it), so the letters sit on the shell itself, half-sunk into its front
# face: the tube's centre is 3.5 mm proud of a 6.8 mm radius, which is a
# raised print rather than a badge, and nothing else comes back with it.
def chest_wordmark(name, cx, y0, z, h, mat):
    """The product's "mb", as nodes in the frame of the body it sits on.

    h is the x-height in that frame's units; the pair is centred on cx, its
    baseline on y0, its plane on z.
    """
    d = 0.26 * h                     # stroke diameter, as in the icon
    r = d / 2.0
    m_r = (1.47 * h - d) / 4.0       # radius of each of the "m"'s two arches
    m_left = r
    m_mid = m_left + 2.0 * m_r
    m_right = m_left + 4.0 * m_r
    shoulder = h - r - m_r           # the arch centres' height
    b_left = 1.73 * h                # the "m" plus the 0.26 h gap
    b_stem_x = b_left + r
    b_r = (h - d) / 2.0              # bowl: outer edge on the x-height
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


def bot_head(name, pos, yaw, tip_mat=None, brow_tilt=0.0):
    """The head on its own node, so it can nod at the work in front of it.

    tip_mat exists for the assistant only (v35): its antenna bead is the point
    the film's chat window is wired to, so it has to be lit by name when the
    link arrives. Every other head keeps the shared ANTENNA.

    brow_tilt (v35) is a static tilt of the glass brow band. Five identical
    faces read as five copies of one machine; 2-4 degrees of brow, one value per
    worker, is the cheapest character in the model and it costs no track.
    """
    group = {"type": "node", "name": name,
             "translation": [round(c, 4) for c in pos],
             "rotation": {"euler": [0.0, round(math.radians(yaw), 5), 0.0]},
             "children": []}
    c = group["children"]
    c.append(sphere(f"{name}Shell", HEAD_R, [0.0, 0.0, 0.0], SHELL_HEAD,
                    segments=32, rings=20))
    for side in (-1, 1):
        c.append(sphere(f"{name}Eye{side}", 0.031, [0.058 * side, 0.015, 0.139],
                        EYE, segments=24, rings=16))
        c.append(sphere(f"{name}Pupil{side}", 0.017, [0.058 * side, 0.015, 0.158],
                        EYE_PUPIL, segments=16, rings=12))
        c.append(sphere(f"{name}Spark{side}", 0.0055,
                        [0.058 * side - 0.010, 0.024, 0.166],
                        EYE_SPARK, segments=10, rings=8))
        c.append(disc(f"{name}Ear{side}", 0.044, 0.022, [0.158 * side, -0.005, 0.0],
                      PANEL, axis="x", segments=20))
    # v35: the mouth is THREE pieces, not one slot. A box cannot bend, and the
    # critique measured the consequence: "the brow is a straight dark bar and
    # the mouth a flat 3 px capsule", so a widening slot could never read as a
    # smile. The two end pieces roll up about their inner ends when
    # smile_bend() drives them - 2 px at each corner, which is the number the
    # critique asked for, and the centre stays put so the mouth's line does not
    # wander.
    c.append(rbox(f"{name}MouthC", [0.028, 0.009, 0.006], [0.0, -0.058, 0.151],
                  MOUTH, radius=0.003, segments=3))
    for sgn in (-1, 1):
        c.append(rbox(f"{name}Mouth{'L' if sgn < 0 else 'R'}",
                      [0.016, 0.0085, 0.006], [0.020 * sgn, -0.058, 0.1505],
                      MOUTH, radius=0.003, segments=3))
    # A glass brow band above the eyes: the third material family on the most
    # looked-at part of the model, and it gives the head a brow line instead of
    # a bare sphere. It sits above the eyes, never over them - the eyes are the
    # character and covering them would kill it.
    #
    # v36: TWO pieces, not one bar. The critique's note on v35: "the brow is
    # unchanged on every face - a straight dark bar with a kink at the centre
    # that reads as a frown, most of all on the hero. The owner's 'livelier' is
    # carried by the brow, not the mouth." A single box cannot lift, so the band
    # is split at the centre (a 10 mm gap) and each half can rise and tilt on
    # its own; brow_raise() drives them. The static per-worker tilt is kept on
    # both halves, so the rest pose is the same band it was.
    # v37: the gap between the two halves is 25 mm instead of 10. The critique
    # measured the consequence of 10: "at 3.95 the 10 mm gap is 3 px at 1080p,
    # so the two pieces still merge into one heavy bar" - the split that was
    # meant to let the brow act read as one brow that flinched. 25 mm is 7 px,
    # which is wider than the gap between the eyes' pupils, so the face has two
    # brows and the lift is visible on both.
    for sgn, nm in ((-1, "BrowL"), (1, "BrowR")):
        c.append(rbox(f"{name}{nm}", [0.073, 0.030, 0.016],
                      [0.049 * sgn, 0.072, 0.136], GLASS, radius=0.006,
                      segments=4, rotation=[0.0, 0.0, brow_tilt]))
    c.append(rod(f"{name}Ant", [0.0, 0.142, 0.0], [0.0, 0.238, 0.0], 0.006,
                 SHELL_DARK, 8))
    c.append(sphere(f"{name}Tip", 0.022, [0.0, 0.252, 0.0], tip_mat or ANTENNA,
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
    """One arm as its own node pivoted at the shoulder, with an elbow and a hand.

    A node's rotation turns about its own origin, so a separate shoulder node is
    what makes the hand travel instead of the whole arm spinning about its middle.

    The hand ends in a *wrist node* whose rotation is keyed to cancel the arm's
    own, so the two fingers always point straight down in world space: they can
    close on a sheet lying flat or on a frame standing up. Without that, the
    fingers are rigidly attached to the arm and swing away from the object the
    moment the shoulder turns.
    """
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
    # The forearm and hand hang in the elbow node, so the elbow can bend and the
    # hand can reach a range of distances instead of only a sphere.
    elbow_node = {"type": "node", "name": f"{name}ElbowNode",
                  "translation": [round(c, 5) for c in elbow],
                  "rotation": {"euler": [0.0, 0.0, 0.0]}, "children": []}
    elbow_node["children"].append(rod(f"{name}Fore", [0.0, 0.0, 0.0], fore, 0.026,
                                      SHELL_ARM, 10))
    # THE HAND. v47: TWO FLAT FINGERS AND NOTHING ELSE.
    #
    # The owner's first item this round: "no modelled fingers, knuckles, nails
    # or detail inside the hand. The detail is what makes the hands look wrong".
    # Everything v24-v43 added to make the hand read at 20 px - the knuckle
    # spheres, the distal joints with their fixed 22 deg bend, the trim beads on
    # the tips, the opposed thumb, the second digit riding each jaw, the thenar
    # bump, the dark grip pad - is gone. What is left is the two shapes the
    # silhouette is actually made of at this size: one flat palm and two flat
    # fingers that slide together. No joints inside them, no spheres, no beads.
    #
    # The fingers are 20 x 55 x 12 mm plates (wide, long, thin) sliding along
    # the wrist's local X, which is the grip axis: closed, their edges meet and
    # the pair becomes one 40 mm block, which is what a hand looks like closed.
    # Open, the gap between them is the only line in the hand - and a gap is
    # what the eye needs to read two fingers rather than a paddle.
    wrist = {"type": "node", "name": f"{name}Wrist",
             "translation": [round(c, 5) for c in fore],
             "rotation": {"euler": [0.0, 0.0, 0.0]}, "children": []}
    # v38: `hand_scale` grows the whole hand about the wrist point - the palm,
    # both jaws and the thumb - without moving the wrist, so every coordinate
    # the film's DOM is aimed at stays where it was measured. The hero takes
    # 1.80: his hand was 33 x 34 px on screen against a 77 x 25 px task card,
    # and a hand smaller than the thing it holds cannot be seen to hold it.
    # The station workers stay at 1.0 - their hands work a board, they are not
    # the ones the film's content is handed to.
    if abs(hand_scale - 1.0) > 1e-9:
        wrist["scale"] = [round(hand_scale, 4)] * 3
    # The palm: one flat slab, wide and thin, with the fingers leaving its
    # lower edge. 66 x 30 x 24 mm, corner radius 37 % of the depth - strictly
    # under the 40 % limit the engine enforces (a rounded box at exactly the
    # limit produced a non-finite radiance in an earlier pass).
    wrist["children"].append(rbox(f"{name}Palm", [0.062, 0.034, 0.024],
                                  [0.0, 0.0, 0.0], SHELL,
                                  radius=0.0088, segments=5))
    # Two flat fingers. The jaw nodes are TRANSLATED by the rig (spread 0.030
    # open, 0.010 closed), so each finger is a plate that slides sideways: at
    # full grip the pair leaves a 4 mm gap, which is one sheet of paper plus
    # nothing, and their edges meet the way a closed hand's do.
    # v47b: the first cut of these were 55 mm long on a 30 mm palm and 44 mm
    # apart, and at 60 px the pair read as a two-tined fork. 24 x 38 mm on a
    # 34 mm palm, 34 mm apart open: the pair is one mitten with a slit in it,
    # which is what a hand looks like from the front with two fingers out.
    for k, sd in enumerate((-1, 1)):
        jaw = {"type": "node", "name": f"{name}Jaw{k}",
               "translation": [round(0.017 * sd, 5), -0.015, 0.0], "children": []}
        jaw["children"].append(rbox(f"{name}Jaw{k}F", [0.024, 0.038, 0.014],
                                    [0.0, -0.019, 0.0], SHELL,
                                    radius=0.0048, segments=4))
        wrist["children"].append(jaw)
    elbow_node["children"].append(wrist)
    node["children"].append(elbow_node)
    return node, {"wrist": f"{name}Wrist", "elbow": f"{name}ElbowNode",
                  "jaw": (f"{name}Jaw0", f"{name}Jaw1")}


class ArmRig:
    """One arm solved from a world-space hand target, sampled over the clip.

    The caller supplies, per instant: the trunk's pose (which moves the
    shoulder), the world point the hand should be at, and how far the grip is
    closed. Everything else - shoulder euler, wrist counter-rotation, finger
    travel - is derived. The hand actually lands on the target: `clip` records
    how far a target had to be pulled in onto the reach sphere, so an
    unreachable pose shows up as a number instead of as a hand waving at air.
    """

    def __init__(self, kind, base, yaw, side, duration, steps=240, pole=None):
        # 30 Hz, not 20: the film comps this plate at 30 fps, and at 20 Hz keys
        # every third rendered frame fell between two keys of a LINEAR track -
        # the arm was a straight line between them, which is exactly the
        # "six duplicated frames a second" the critic saw on the bot outlines.
        self.kind, self.base, self.yaw, self.side = kind, base, yaw, side
        # Which way the elbow hangs. Down and back is right for a hand working
        # something in front of the chest; a hand working a board that stands
        # *between* the camera and the shoulder needs the elbow pushed forward,
        # or the whole forearm disappears behind the board and the hand reads as
        # stuck to it.
        self.pole = pole or (0.0, -0.75, -0.66)
        self.duration, self.steps = duration, steps
        self.sh_local = [SHOULDER[0] * side, SHOULDER[1], SHOULDER[2]]
        self.node, self.parts = bot_arm(f"arm_{kind}_{side}", [0, 0, 0], yaw,
                                        None, duration, side)
        self.samples = []   # (t, hand_world, quat_world, shoulder_world)
        self.tracks = []
        self.clip = 0.0

    def shoulder_at(self, bob, pitch, yaw_extra, roll):
        e_body = [pitch, math.radians(self.yaw) + yaw_extra, roll]
        off = euler_rot(e_body, self.sh_local)
        return [self.base[0] + off[0], self.base[1] + bob + off[1],
                self.base[2] + off[2]]

    def run(self, target_fn, body_fn, grip_fn, wrist_yaw_fn=None):
        kr, kp, kw, ke = [], [], [], []
        ja, jb = [], []
        # Elbow continuity. A pole is a *direction*, but what the solve needs is
        # which side of the shoulder-target axis the elbow is on; when the hand
        # crosses the place where the pole runs parallel to that axis, the
        # perpendicular component flips and the elbow jumps to the other side
        # for exactly one sample. That was the remaining single-frame spike
        # (3.58 m/s against a 0.25 m/s median) with no cause in the authored
        # path - a median filter made it worse, because it is a real
        # discontinuity in the solve, not noise. Carrying the previous elbow
        # forward makes the elbow keep the side it was already on.
        #
        # That memory has a price: the first sample of a pass has no history, so
        # it lands on the default branch while the last sample of the same pass
        # arrives with a whole pass behind it - and the clip would no longer loop
        # (measured: arm_media_-1 came back 2.03 rad from where it started). So
        # the pass is repeated until the state it starts from stops moving, and
        # only the converged pass is recorded. Two passes left 0.047 rad of
        # residual on the media arm; four leave under a thousandth.
        frames = []
        for i in range(self.steps + 1):
            t = self.duration * i / self.steps
            bob, pitch, yaw_extra, roll = body_fn(t)
            frames.append((t, self.shoulder_at(bob, pitch, yaw_extra, roll),
                           target_fn(t)))
        pole_cur = list(self.pole)
        up_arm = upper_arm_vec(self.side)
        prev_aim = None
        prev_elbow = None
        prev_sig = None
        for _pass in range(8):
            kr, kp, kw, ke = [], [], [], []
            ja, jb, smp = [], [], []
            for t, sh, tgt in frames:
                self.clip = max(self.clip,
                                math.dist(sh, tgt) - (LEN_UPPER + LEN_FORE))
                e_arm, e_elbow, hand = arm_solve(sh, tgt, self.side, pole_cur,
                                                 prev_aim, prev_elbow)
                prev_aim = (e_arm[0], e_elbow[0])
                d_el = euler_rot(e_arm, up_arm)
                prev_elbow = [sh[i] + c for i, c in enumerate(d_el)]
                dn = math.sqrt(sum(c * c for c in d_el)) or 1e-9
                pole_cur = [POLE_BLEND * d_el[k] / dn
                            + (1.0 - POLE_BLEND) * self.pole[k]
                            for k in range(3)]
                q = quat_mul(quat_from_euler(e_arm), quat_from_euler(e_elbow))
                smp.append((t, hand, q, sh))
                kr.append([round(t, 4), {"euler": [round(e_arm[0], 5),
                                                   round(e_arm[1], 5), 0.0]}])
                ke.append([round(t, 4), {"euler": [round(e_elbow[0], 5),
                                                   round(e_elbow[1], 5), 0.0]}])
                kp.append([round(t, 4), [round(c, 5) for c in sh]])
                w = quat_conj(q)
                if wrist_yaw_fn is not None:
                    # roll the counter-rotated wrist so the fingers close across
                    # the object's thickness rather than along its width
                    w = quat_mul(w, quat_from_euler([0.0, wrist_yaw_fn(t), 0.0]))
                kw.append([round(t, 4), [round(c, 6) for c in w]])
                g = max(0.0, min(1.0, grip_fn(t)))
                # v47: the fingers are 20 mm flat plates, so the closed gap is
                # 0.010 a side: at 0.006 the two plates overlapped by 8 mm and
                # the closed hand showed a doubled edge. 4 mm between them is
                # one sheet of paper and nothing else.
                spread = 0.017 - 0.003 * g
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
        self.tracks.append({"tracks": [{"path": ["nodes", self.parts["wrist"],
                                                 "rotation"],
                                        "keys": kw, "interpolation": "LINEAR"}]})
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


# ---- two stagings of the same scene ---------------------------------------
# Everything below is authored once, as one row of four stations standing at
# z = 0.10 on one bench: that is the landscape cut, and it is what the acting,
# the props and the arm solves are written against. A *layout* only says where
# each station's finished block is put, so re-framing moves the staging and
# never the acting: a station's nodes and their world translation tracks are
# shifted together by `place`, and a pure translation cannot change a grip.
#
# The portrait cut is a two-tier bench. Four stations side by side cannot read
# at 1080 px wide without shrinking the workers to specks - a station is about
# 1.2 m of bench - so the front rank stands on the bench and the back rank
# stands 0.30 m up on a riser 1.4 m behind it. The riser is what makes the back
# rank visible: without it, everything on the back bench hides behind the front
# bot's head. The core hangs higher in portrait (2.78 m instead of 2.10 m),
# because a vertical frame has the room and the top of it has to stay empty for
# the film's titles.
AUTHORED = {"docs": (-1.75, 0.10), "code": (-0.585, 0.10),
            "media": (0.585, 0.10), "net": (1.75, 0.10)}
STATION_ORDER = ("docs", "code", "media", "net")

LAYOUTS = {
    "landscape": {
        # (x, rise above the bench, z) of each station's base
        #
        # v30, the owner's round: "the fifth robot clearly in front and a little
        # higher, the rest a little further back and to the sides". The row is
        # splayed 0.20 m wider on each side (0.585/1.75 -> 0.70/1.95) so the
        # hero's silhouette has dark bench either side of it instead of the
        # code screen and the media strip; the four stay at the bench's front
        # edge because pushing them back RAISES them in this camera (it looks
        # down 2.7 deg, so depth reads as height) and the hero is meant to be
        # the higher one. The depth in the frame comes from the hero instead:
        # 0.75 m in front of them instead of 0.32.
        # v47, the owner's item 2: "do not crop the bots - every other bot
        # moves further back and further apart from its neighbours". The row
        # is 0.50 m further from the lens than it was (z 0.05 -> -0.45) and
        # splayed 0.10 m wider each side, so the workers are smaller, the bench
        # in front of them is deeper, and the gaps between them do not close up
        # as the perspective pulls them toward the centre. The hero does not
        # move: he is the one character at the bench's front edge.
        "place": {"docs": (-2.05, 0.0, -0.45), "code": (-0.72, 0.0, -0.45),
                  "media": (0.72, 0.0, -0.45), "net": (2.05, 0.0, -0.45)},
        # v23: 2.17 -> 2.25. The v22 pass raised it 0.07 m and the critic still
        # measured the ring's faint halo 1 px from the panel's top edge (bottom
        # 175 against 176); on the plate alone the bright ring stops at 157, so
        # what reaches the panel is the bloom. Another 0.08 m puts the whole
        # halo 20 px clear at any threshold, and the frame's top is 157 px away,
        # so the core is not crowded. The portrait cut keeps its height: it
        # clears by 24 and moving it would push the ring out of its gap.
        "mark_y": 2.25,
        # v60: the two hand poses of the s4 beat - where an object lands in an
        # open hand and where the raise that sends it up ends. Solved against
        # this cut's camera at 17.4 (see build()'s S4 block): RECV puts the left
        # palm on (799, 985) and the right on (1137, 975), LIFT takes them to
        # (798, 894) and (1139, 889) - up and out, clear of his head, which
        # spans x 857-1053.
        "s4_recv": {-1: (-0.596, 0.037, -0.631), 1: (-0.779, -0.074, -0.374)},
        "s4_lift": {-1: (-0.845, -0.121, -0.786), 1: (-1.015, -0.024, -0.530)},
        # v32: where the integrations bot's wires go now that the top node is
        # gone. Six points on the far wall, all in the right third so no wire
        # crosses the title band: screen x 1354-1793, y 260-630.
        "stars": [(2.65, 0.85, -2.4), (3.15, 1.30, -3.6), (2.55, 1.60, -5.4),
                  (2.95, 0.40, -1.6), (2.20, 1.85, -4.6), (2.35, 0.50, -6.8)],
        # v37: the three stars the s4 bundle is clamped onto, and the critique's
        # fault 3: v36's three cables ran inside x 1770-1858 - a 167 px column -
        # so their fan was 11 deg and three connections read as one tassel. The
        # column cannot grow sideways, so the anchors are separated VERTICALLY:
        # y 706 / 408 / 152 against a hand at y 869, i.e. lengths 205 / 471 /
        # 718 px and angles 37 / 12 / 4 deg off vertical. Three wires of three
        # lengths ending at three heights read as three links; three of one
        # length in one column read as an antenna.
        # v41: ONE cable, not three. The critique's count at 18.60: "the far-right
        # worker carries four to five filaments from one hand ... one link is the
        # motif, four is a bunch of wires". Three of the four were these; the
        # fourth was the s6 cable, which is gone. The bundle keeps its anchor
        # nearest the hand (205 px, 37 deg off vertical) so the single wire has
        # a direction, and the other two stars stay in the field as lights.
        "bundle_stars": [((1862, 706), -2.6)],
        # v36: the film's panel's bottom-left corner at 6.5 (measured on the
        # delivered v35 frames), and the depth the link's top end is put at.
        "panel_corner": (397, 632), "panel_corner_depth": 8.0,
        # v36: star 5 too, at its own screen position: it stood at z -6.8, i.e.
        # BEHIND the back wall at -6.6, and the last link of the plate (30.6)
        # ended on a star the camera could not see.
        "star_px": {2: ((1690, 268), -5.0), 5: ((1354, 534), -5.9)},
        # v40: WHERE THE LAST LINK LANDS. The critique's fault 1: the s6 cable
        # left the right worker's hand at (1732, 861) and ended on a 12-px bead
        # at (1352, 533) - empty sky above the CTA plate - so the film's last
        # image carried a line to nowhere, in front of its only call to action.
        # The free end is now the CTA PLATE'S TOP EDGE, 20 px inside it so the
        # plate's own fill covers the tip and the cable reads as plugged into
        # the invitation instead of stopping in the air. The plate is DOM and
        # this is a screen point, so the anchor is re-solved every sample from
        # the camera's own path - the same rule the s2 filament follows.
        # Measured on the delivered v39a frame: the plate is x 700-1200,
        # y 620-744 (CSS `#sub2 top: 620px`, two lines, 500 px wide).
        # v41b: the plate moved again - 716-1203 x 578-650 on the delivered
        # v41b film - and the page has to come to rest ON it, not through it.
        # Measured on the v41b plate (projected through this scene's own
        # camera at 32.0): the page is 78.5 x 95.7 px, so with its centre on
        # the plate's bottom edge it was 45 px below the plate and 26 px
        # inside it - a sheet cut in half by the card. The anchor is now set
        # so the page's TOP EDGE sits 6 px behind the plate's bottom edge
        # (644): it hangs below the invitation, tucked under its edge, and
        # the plate's own fill never crosses it. See the note in the s6 block
        # for why "entirely inside the card" is not possible with a DOM plate.
        # v43: the page's landing point. The critique measured the v41 page
        # stopping at 739-813 x 664-698 - 15 px BELOW the plate's bottom border
        # at 649 - and asked for its top edge on that border with the face
        # turned to the lens. The face is 76 x 98 px at this depth, so the
        # centre that puts the top edge at 649 is (798, 698): x 803 in the
        # anchor because the page's projected centre lands 5 px left of the
        # point it is aimed at (measured on the v42 render).
        "s6_anchor": ((803, 698), 6.0),
        "s6_bow": -0.090,
        "riser": None,
        # v28: the assistant. In front of the row, off centre to the left so it
        # stands in the gap between the documents and code stations and covers
        # neither: its silhouette spans screen x 492-772, documents is at 440
        # and code at 858.
        #
        # v30: 1.25 -> 1.42 at z 0.75 (was 0.42). It now reads as the hero
        # rather than as "one in front": its head top is at y 705 against the
        # row's 787-794, and 1.57x their height on screen. x -0.05 because the
        # camera stands at -0.30, so the node has to be 5 cm left of the bench's
        # centre line to land on the frame's centre line (968 -> 960).
        # The ceiling on its size is the antenna: the bead's top sits ~50 px
        # above the head top, and the film's card block ends at y 660.
        "assist": {"pos": (-0.05, BENCH_TOP, 0.75), "scale": 1.42},
        # v51: "link_hub" is gone with the hub - the owner's ruling is that the
        # front worker never carried the connection (see the v51 block).
        # focus 7.3 -> 6.9 in v32, and not for the picture. With the camera
        # moving 0.34 m over the plate, the engine refuses frames 28.1-28.2 and
        # 34.4-34.5 with "non-finite scene-linear radiance" at 7.3: the depth
        # of field is on a knife edge there, and moving the plane 0.4 m nearer
        # - or the aperture from 2.3 to 4.0 - clears it. 6.9 is checked over the
        # whole forty seconds at 960x540. The look is what R17 asked for: the
        # hero at 6.8 m is the sharp plane and the row at 7.5 is just behind it.
        # (Portrait: 5.2 -> 4.9 for the same reason.)
        "camera": {"pos": (-0.30, 1.14, 7.90), "target": (0.0, 0.78, -0.20),
                   "lens": 52.0, "focus": 6.6, "fstop": 2.2,
                    "sway": (0.26, 0.02, 0.22)},
        "haze": {"band": 0.30, "wide": 0.22},
        "push": (0.12, 0.03, -0.34),
    },
    "portrait": {
        # v30, the critic's fault 1: two ranks in two columns stacked one above
        # the other, with the hero between the columns. Splayed to four distinct
        # columns - front 0.60, back 1.00 - and the back rank 0.35 m further
        # back, so each of the five has its own silhouette and the hero has dark
        # air either side of it. Measured in 1080x1920: front rank x 270/810,
        # back rank x 214/866, hero x 540.
        # v47, the owner's item 2: the back rank was cut by both side edges -
        # its props (the code panel, the net worker's reach) ran off the frame.
        # Both ranks are further back (front 0.40 m, back 0.70 m) and both
        # pairs are 0.10 / 0.08 m inward, so the whole cast - bodies AND props,
        # the media console and the code panel included - is inside the frame
        # with 80 px of air either side, and the two ranks are 1.45 m apart
        # instead of 1.15: the depth reads as depth and not as a wall of five.
        # v55: THE NET WORKER MOVES 0.23 m OUTBOARD (0.92 -> 1.15). QA v54,
        # fault 2: in this cut the patch bay is invisible - the console sat
        # directly behind the documents worker (his body covers screen x
        # 687-888 and the console is at 811-976, so 45 % of it was hidden), the
        # socket row lay behind the s2 card, and at 7.9 m against a 4.9 m focus
        # plane it was soft. What reached the frame was a grey box: the owner's
        # whole point for this worker - that his hands make the connections -
        # did not read at all in the vertical.
        #
        # Measured at 18.60 after the move: the console runs x 885-1001 against
        # the documents worker's body ending at 888, so it is clear of him; the
        # sockets sit at y 1454-1463, above the s2 card's top edge (1473); the
        # bot's own body ends at 1006 and his reaching hand at 1043, so nothing
        # is cropped (the frame is 1080 wide). The landscape is untouched: there
        # the two workers are 1.4 m apart in the frame and never overlapped.
        # v68: THE DOCUMENTS AND NET WORKERS MOVE BACK AND OUTBOARD (docs 0.56/-0.85 ->
        # 0.86/-1.45, net 1.15/-2.30 -> 1.43/-2.90). Not for the look: the film's card has
        # to reach the hero's palm at screen (737-867, 1523) and in v64-v67 the documents
        # worker's head sat directly above that palm - 707-860 wide, 1280-1418 tall, with
        # its antenna bead at 1242. The card is 97 x 24 px there, so any path from the air
        # to the palm crossed a 176 px band in one frame: 195 px, 4x the average fall. The
        # three fixes tried in the film's DOM (a forehead pass, a tag above the eyes, a
        # one-frame hop bracketed by the bead and the chin) were each measured and each
        # read as a jump, because the frame had no corridor to offer: 2 px to the hero on
        # one side, 28 px to the net worker on the other.
        # Measured on the still at 9.5 after the move: the hero's head ends at 701, the
        # documents worker's head starts at 809, so the corridor is 702-808 at y 1350 and
        # 687-791 at 1400 - 106 px, enough for the card at 90 px with 8 px either side.
        # The net worker's reaching hand lands at 1043 + 30 = 1073, 7 px inside the frame.
        # This is also the owner's task 2 (every other worker further back and further
        # apart); the media and code workers are untouched, and the landscape cut, which
        # has its own slots, is byte-identical (md5 9c55f6bc37ce04d0e56d200f75da63b6).
        # v69: THE NET WORKER STEPS BACK (1.43/-2.90 -> 1.38/-3.70). QA v68,
        # fault 1: in the portrait's finale his head was cut by the right edge -
        # at 31.33 s the plate put its centre at 1033 with a 54 px radius, i.e.
        # the silhouette ended at 1087 against a 1080 frame, and the film's 1.06
        # push (26.2-32.8) carried it to about 1100. 15-20 % of the head was off
        # frame, the cut ran down the right cheek.
        # He cannot simply go left: the documents worker's head ends at 961 and
        # his own left edge is 979 - a 19 px gap - so a 30 px left shift would
        # hide a third of his head behind a worker who is 0.4 m in front. Back
        # is the free direction: at -3.70 his head is 50 px smaller, sits 21 px
        # higher and 55 px further left, so its silhouette ends at 1029 in the
        # plate and about 1042 in the film - 38 px of air - while the two heads
        # only graze (9 px at the closest point). His lamp and pool are derived
        # from PLACED, so they travel with him; the feed line and the patch bay
        # do too.
        "place": {"media": (-0.56, 0.0, -0.85), "docs": (0.86, 0.0, -1.45),
                  "code": (-0.92, 0.0, -2.30), "net": (1.38, 0.0, -3.70)},
        "mark_y": 2.35,
        # portrait: the same six stars, pulled in to x <= 1.5 - this frame's
        # horizontal field at 9-12 m is +-1.9 m, so the landscape positions are
        # off the right edge here. Measured: screen x 826-1040, y 668-1098.
        "stars": [(1.45, 0.95, -3.2), (1.62, 1.45, -4.6), (1.30, 1.75, -5.6),
                  (1.48, 0.45, -2.6), (1.10, 2.05, -5.0), (1.38, 0.55, -7.0)],
        # v37: TWO cables in the portrait, not three. The portrait's cards cover
        # x 103-910 for the whole beat and the hand is at x 1051, i.e. 29 px from
        # the frame's edge, so every cable must run up-LEFT into a 170 px column:
        # three of them can only differ by 8 deg (measured on v36) and read as a
        # tassel. Two do not: they are 428 and 978 px long, 3.4:1, ending at y 900
        # and 330. The third star is still connected - it lights at the raise with
        # the other two - it just has no cable drawn to it.
        # v38: ONE cable in the portrait. v37's pair left the same hand 30 px
        # apart and crossed the frame within 80 % of each other's path, so the
        # critique read them as one cable with a 210 px spur. One cable to one
        # star in the left sky says the same thing and cannot be mistaken for
        # a fork; the landscape keeps its three (37 / 11 / 4 deg, measured).
        # v39: (930, 330) -> (990, 300). The critique measured the single cable
        # running 15-20 px off the cards' right edge (910) at its top, so it read
        # as a stroke alongside the stack instead of a line in the sky. 80 px of
        # air now, and the bow is flipped and enlarged (bundle_bow below) so the
        # cable also bulges AWAY from the stack instead of hugging it.
        "bundle_stars": [((990, 300), -5.2)],
        # v54: the packet arc. In this cut the media worker stands between the
        # hero and the code station, and five of the row's flights passed
        # through its HEAD (feedDown_2 -53.8 mm at 8.47, feedUp_2 -42.7 at 9.30,
        # feedDown_5 -35.5 at 20.23, feedUp_5 -43.9 at 20.90, feedUp_6 -49.7 at
        # 28.23). The arc that lifts a flight over the bench is 85 mm in the
        # landscape; here it is 230, which puts every flight clear of a 330 mm
        # head. Measured after: no packet touches a body in either cut.
        "feed_arc": 0.230,
        "feed_arc_up": 0.215,
        "s2_slip_arc": 1.75,
        "bundle_bow": [-0.060],
        "panel_corner": (130, 1058), "panel_corner_depth": 5.6,
        "star_px": {2: ((950, 800), -5.0), 5: ((838, 1059), -5.9)},
        # v40: the last link's far end, measured on the delivered v39a portrait
        # frame: the CTA plate is x 264-819, y 838-990. The hand is below and
        # right of it, so the cable enters through the plate's RIGHT edge at
        # mid-height (measured on the still: it crosses x 819 at y 927); the tip
        # sits 14 px inside that edge so the plate's fill covers it.
        # v41: the page lands on the plate's LEFT edge, not its right. The
        # documents station's cloud of floating paper sits at x 600-1040,
        # y 920-1200 in this cut, and a page arriving at the right edge
        # (798, 890) crosses the last metre of its flight inside that cloud -
        # one sheet among six. The left edge is clear, and the rise from the
        # palm at (207, 1444) is vertical, left of the hero's head.
        # v41b: same rule as the landscape. The plate here is 264-815 x
        # 830-893 (63 px tall) and the page is 95.1 x 118.7 px, so it cannot
        # be inside the card either: its top edge is set 6 px behind the
        # plate's bottom edge (887) and it hangs below the invitation.
        # v43: the portrait's landing, 15 px lower than v42. Measured on the
        # render: at (330, 946) the page's top edge sat at 881 - 12 px BEHIND the
        # plate's bottom border at 893, which is the same "half hidden" reading
        # the landscape was fixed for. At 961 its top edge is 896, three pixels
        # under the border and the whole 93 x 122 px face in frame.
        "s6_anchor": ((330, 961), 4.8),
        "s6_bow": 0.030,
        "palm_l": (-0.80, 0.40, -0.20),
        "palm_r": (-0.40, -0.39, -0.72),
        # v60: the s4 hand poses for this cut, solved against the portrait
        # camera at 17.4. His head is 296 px wide here (x 385-681), so the two
        # hands have to be further out than in the landscape: RECV lands the
        # palms on (330, 1664) and (740, 1660), LIFT takes them to (323, 1526)
        # and (751, 1521) - the object's own top edge then clears the head.
        "s4_recv": {-1: (-0.469, 0.141, -0.529), 1: (-0.666, -0.099, -0.290)},
        "s4_lift": {-1: (-0.750, 0.106, -0.739), 1: (-0.941, -0.072, -0.484)},
        # v34: where the window's filament lands. Landscape keeps the palm (the
        # line runs in the gap beside his head); the portrait has no clean path
        # to a hand and lands on the antenna bead instead - the arithmetic is
        # in the link section of build().
        "link_to": "bead",
        "riser": None,
        # v28: in portrait the two ranks stand in two columns (screen x 534/963
        # in front, 488/970 behind), so the assistant goes between the columns,
        # centred, and lower in frame: its head top lands at y 1795, below the
        # front rank's eyes at 1983.
        #
        # v29: 1.05 -> 1.31, the +25% the critique asked for. The other half of
        # that note - "chest at y 1500 instead of 1730" - is not reachable, and
        # the arithmetic is in the header. Short version: in this frame the
        # assistant's chest sits 0.30 m above the bench, and at 4.5 m from a
        # 52 mm lens one metre of height is 500 px, so +25% of body buys 40 px
        # of chest height, not 230. Reaching 1500 needs either k 2.8 (a 2.7x
        # worker) or z 0.10 with k 1.62, and that one puts its head at y 832 -
        # inside the band the film's titles occupy (y 200-1300).
        #
        # v30: 1.31 -> 1.40, and the height the note asked for comes from the
        # camera instead (see "camera" below). With the plate lifted the chest
        # lands at 1598 and the head top at 1208 in 1080x1920.
        "assist": {"pos": (0.0, BENCH_TOP, 1.15), "scale": 1.40},
        # v51: "link_hub" is gone with the hub.
        # the glow is designed at the delivery size, not at the render size
        "bloom_design": (1080, 1920),
        # The camera stands at the workers' height and looks at their faces.
        # v12 had it at y 2.14 aiming down at 0.88 - a 12.7 deg look-down that
        # showed scalps instead of eyes (brief, item 4). At 1.30 the near rank
        # is seen almost level: faces read and the bench stays a bench.
        # The aim is 0.88, not 1.02: R9 wants the stage's top edge at y 1300,
        # and the bench/wall junction is the only hard number that decides it.
        # Aiming at 1.02 put it at y 1368 (measured, frame_probe); 0.88 puts it
        # at 1305, which is 5 px off the brief instead of 68.
        #
        # v30: 0.88 -> 0.56. This is the critic's "lift the plate 200 px": the
        # hub's chest was at 92 % of the frame height, in the strip a feed
        # reserves for its caption and a phone for its home indicator, and the
        # task objects had to land on it. Pitching the camera down by 2.9 deg
        # moves the whole picture up by 160 px in 1080x1920 units, which puts
        # the chest at 1598 and the head top at 1208 (cards end at 620, so 588
        # px of empty air above the head).
        # The price, measured and named: the bench/wall junction rises from
        # 1305 to 1162 - 138 px above R9's line - and the core from 361 to 211.
        # The junction is invisible in the render (the wall is unlit), the core
        # sits between the wordmark at 67 and the chat window at 413.
        # v30: focus 5.6 -> 5.2, and not for the picture. At 4.9 the engine
        # refuses frame 3 of the portrait clip with "non-finite scene-linear
        # radiance" - and only with depth of field AND the camera's drift
        # together: a static camera at the same place renders, and so does the
        # drifting camera with use_dof off. 5.2 and 5.6 both render. The hero
        # sits at 4.4-4.7 m, so 5.2 keeps him inside the depth of field.
        "camera": {"pos": (0.0, 0.62, 5.62), "target": (0.0, 0.80, -0.60),
                   "lens": 52.0, "focus": 4.9, "fstop": 2.8,
                    "sway": (0.05, 0.020, 0.22)},
        # The portrait camera looks down at the bench instead of along it, so
        # the grazing specular streaks that light the landscape bench are gone.
        # A lower, closer fill plus one wide wash over the near bench put the
        # pools back without touching the empty air the titles go in.
        "fill": {"translation": [0.0, 3.20, 4.40], "target": [0, -0.10, -0.20],
                 "energy": 120.0, "size": 2.4},
        # v24: see the bench_mat note in build(). The portrait camera looks
        # down at the bench, so the landscape's gloss is a +3.3 luma lift here;
        # the cut keeps the v23 surface and takes the pass's other changes.
        "bench_gloss": {"specular_roughness": 0.26, "base_metalness": 0.20},
        # v26: the night's air over the right half (see MATTE). x0/x1 and y0/y1
        # are in screen space; the lower edge sits above the workers' faces.
        # v30: y0/y1 0.62/0.70 -> 0.52/0.60 with the plate's lift, so the edge
        # still dies just above the faces rather than across their eyes.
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
            # A low grazing light across the near bench: in the landscape cut the
            # bench was shot almost along its surface and the specular streak is
            # what made it read as a glossy bench rather than as a black hole.
            {"type": "light", "name": "benchStreak", "shape": "rectangle",
             "translation": [0.0, 0.72, 2.90], "target": [0.0, -0.60, 0.30],
             "energy": 110.0, "size": 1.3, "color": TEAL},
            # Close to the camera and at the workers' height: it puts light on
            # the fronts of the front rank, which the overhead fill reaches
            # only across the top of their heads.
            {"type": "light", "name": "frontKey", "shape": "rectangle",
             "translation": [0.0, 0.62, 2.30], "target": [0.0, -0.30, -0.20],
             "energy": 105.0, "size": 1.9, "color": INK},
            # A soft pool on the far wall behind the back rank. In the landscape
            # cut the bench runs away to a lit wall and that glow is what the
            # bots are read against; in portrait the riser hides it, and without
            # this the back rank stands against a void.
            {"type": "light", "name": "backGlow", "shape": "rectangle",
             "translation": [0.0, 0.45, -3.60], "target": [0.0, 0.10, -6.60],
             "energy": 45.0, "size": 2.2, "color": TEAL},
        ],
        "practical_gain": 0.80,
        # The portrait camera stands 5.6 m from the row instead of 7.9 and looks
        # at the bots from the front, so the same amber key rakes them twice as
        # hard: at the landscape energy the bots went bone-white and the frame
        # gained two stops. Half the energy, and it still separates warm from
        # cool on every head.
        "light_overrides": {"rim": {"energy": 410.0},
                            "key": {"energy": 1500.0,
                                    "translation": [-2.8, 3.2, 3.0]}},
        # v30: band 0.70 -> 0.60 with the lift - the haze hangs at bench height,
        # and the bench rose 0.10 of the frame.
        "haze": {"band": 0.60, "wide": 0.44, "strength": 0.40},
    },
}


def build(res=(1920, 1080), duration=8.0, fps=24, layout="landscape",
          state="day"):
    nodes, anim = [], []
    rnd = random.Random(7)

    # ---- the plate's clock (v32) -----------------------------------------
    # Through v31 this clip was an 8 s loop: the film played it five times with
    # a different offset per beat, so every cut landed on a pose the viewer had
    # already seen and the whole row restarted its pantomime five times in 33 s.
    # The owner's first note on v32 is that this is what reads as jerking.
    #
    # The plate is now ONE continuous performance of `duration` seconds and the
    # film plays it straight through, so a cut changes the graphics and nothing
    # else. Two clocks make that possible without rewriting every station:
    #
    #   MOD   the stations' choreography was authored on an 8 s clock. It stays
    #         exactly as authored; only the mapping from plate time to module
    #         time changes.
    #   clock(period)  each station's own period (7.4 / 8.9 / 9.7 / 11.3 s) plus
    #         a slow +-3.5 % wobble of that period. The four workers are never
    #         in lockstep, no two of them ever come round together, and even a
    #         single worker's own cycle is never the same length twice - so the
    #         plate cannot repeat at t and t+8, which is the test the critic
    #         ran on v31 (it read 0.24-0.33, i.e. grain).
    DUR = duration
    MOD = 8.0
    STEPS = int(round(DUR * 30))          # keys at the film's own frame rate
    PERIOD = {"docs": 7.40, "code": 8.90, "media": 9.70, "net": 11.30}
    PHASE = {"docs": 0.00, "code": 0.37, "media": 0.61, "net": 0.19}
    WOBBLE = {"docs": 0.035, "code": 0.028, "media": 0.041, "net": 0.022}
    WOBBLE_T = {"docs": 17.3, "code": 13.7, "media": 19.1, "net": 23.9}

    def clock(period, phase=0.0, wobble=0.035, wob_period=17.3):
        """Plate time -> a station's 8 s module time.

        The map is continuous and lands on the module's own seam (the module is
        periodic in 8 s), so the wrap is the choreography's loop point and not a
        cut. Its derivative is positive everywhere, so no station ever runs
        backwards.
        """
        def fn(t):
            phi = (t / period + phase
                   + wobble * math.sin(2 * math.pi * t / wob_period + 3.0 * phase))
            return MOD * (phi - math.floor(phi))
        return fn

    # v41: THE EXCHANGE DRIVES THE ROW (the owner's note of 29.11).
    #
    # Through v40 every station played its 8 s module on its own wobbling clock
    # for the whole forty seconds: four workers doing their pantomime in the
    # background whether or not anything was happening to them. That is exactly
    # what the owner calls a slide show with robots behind it, and the brief's
    # rule is blunt: no background robot moves without a cause shown in frame.
    #
    # So each station now works in WINDOWS - the intervals in which a request
    # is with it - and holds its module's seam pose outside them. The seam is
    # the pose the module was authored to close on (the sheet back in the rack,
    # both hands on it), so a stopped station is a worker waiting with its
    # hands on its work, not a freeze-frame of a gesture. The module is
    # sampled on module time m = 8 * (t - a) / (b - a), so it starts and ends
    # at the seam; because every station function is C1 and the seam is a
    # declared hold, the velocity is zero at both edges and the stop has no
    # jerk. A window shorter than 8 s runs the module faster (1.4-1.7x here),
    # which reads as a worker getting on with it.
    #
    # The windows are the exchange schedule, and each one starts when the thing
    # that causes it arrives:
    #   docs   3.30- 9.10  the panel's request: the digest is made (s2)
    #         10.10-15.10  the morning report, handed to the hero at 10.20 (s3)
    #         17.80-22.80  the mail task, carried into the night (s4 -> s5)
    #   media  5.40-10.40  the task card the hero throws at 4.60 (s2)
    #         18.20-23.20  the deck task (s4 -> s5)
    #   code  16.00-21.00  the calendar task, and the tablet it is typed on (s4)
    #   net   16.00-21.00  the bundle: it is wiring while the cables are up (s4)
    #         23.00-28.00  the night, and the last connection at 24.20 (s5)
    # The windows are sized so that two or three stations are working at almost
    # every moment of the film, and each one is as long as the module it plays
    # (8 s -> 0.95-1.0x), because a window much shorter than the module runs it
    # visibly faster and the row starts to look wound up. The s4 tasks are
    # still being worked on through the night, which is what the s5 beat says:
    # "24/7, while you sleep".
    #
    # v41b, s2: the request now reaches the documents worker as an object (see
    # the s2Slip block), and its window starts 0.05 s after the slip lands at
    # 4.85 - a worker that was already working before anything reached it was
    # the editor's finding. The media window that opened at 5.40 has no cause
    # left: it was the card the hero threw at 4.60, and that card was removed
    # in v41. The brief is blunt about background motion - "no robot moves
    # without a cause shown in frame" - so the media station sits out s2 and
    # works only in s4/s5. That is a quieter row in the first ten seconds, and
    # it is the price of the rule.
    WORK = {
        "docs": [(4.90, 9.90), (10.10, 15.10), (17.80, 26.20)],
        "code": [(16.00, 24.40)],
        # v43: 18.20 -> 18.50. The research chip leaves the palm at 18.16 and
        # lands on the media station at 18.52; the worker used to start 0.32 s
        # BEFORE anything reached it, which is the same inverted causality the
        # critique named for the card. Now it picks up the chip's arrival.
        # v51: 26.20 -> 28.00. The owner's item 1 is about how much of the film
        # the canvas is empty, not only about the clock bug. With the stroke fix
        # alone the slide is drawn 19.4-23.0 and wiped by 25.9, so the canvas is
        # empty for 26 of the film's 33 seconds - he would have said the same
        # thing again. 9.5 s of window instead of 7.7 runs the module at 0.84x
        # (mild: the design allows 1.4-1.7x the other way), and the slide is
        # then being drawn through the whole night plate (21.7-26.6) and stands
        # finished at its end, which is what "24/7, while you sleep" is showing.
        # The station still starts on the chip's arrival (18.52) - the cause is
        # untouched; only how long the worker takes is.
        "media": [(18.50, 28.00)],
        # v43: the services bot's 4.32 m/s is NOT the module's tempo - measured,
        # the 8 s -> 5 s window has no effect on it. The peak is a one-frame
        # branch flip in the link-arm solve at 25.90, where the hand pulls back
        # to 0.216 m from the shoulder and the upper arm passes vertical (its
        # yaw is undefined there). Left as measured, and named in the notes: the
        # window stays as tuned, because changing it fixes nothing.
        "net": [(16.00, 21.00), (23.00, 28.00)],
    }

    def gated(kind):
        wins = WORK[kind]

        def fn(t):
            m = 0.0
            for a, b in wins:
                if t >= b:
                    m += MOD
                elif t > a:
                    m += MOD * (t - a) / (b - a)
            return m % MOD
        return fn

    # the head keeps its own slow clock: a worker whose hands are waiting still
    # looks around, and a head frozen at one angle for thirty seconds is a
    # statue. Only the acting is gated.
    LCLK = {k: clock(PERIOD[k], PHASE[k], WOBBLE[k], WOBBLE_T[k])
            for k in PERIOD}
    CLK = {k: gated(k) for k in PERIOD}

    def wt(kind, fn):
        """A station function (module time) lifted onto the plate's clock."""
        c = CLK[kind]
        return lambda t: fn(c(t))

    def wtl(kind, fn):
        """The same, on the head's clock: the look is not gated."""
        c = LCLK[kind]
        return lambda t: fn(c(t))

    LAY = LAYOUTS[layout]
    # v36: where the film's HTML panel puts its bottom-left corner in this cut.
    # The panel is DOM: it does not move with the plate, so the plate has to
    # reach for it in screen space (see panel_link in build()).
    PANEL_CORNER = LAY["panel_corner"]
    CORNER_DEPTH = LAY["panel_corner_depth"]

    # v36: the camera's own path, defined at the TOP of build() and used by the
    # camera node at the bottom, because two things now need it before the
    # camera is emitted: the panel link (its top end is anchored to a screen
    # point, and a screen point moves in the room as the camera drifts) and the
    # s4 bundle's stars (placed by where they land on screen). One function, so
    # the camera and the things that hang off it cannot disagree.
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

    # v40: the s6 link's far end, solved from a screen point on the CTA plate's
    # top edge. A screen point moves in the room as the camera drifts (0.26 m of
    # sway is 15 px over the two seconds this cable stands), so it is re-solved
    # per sample exactly like the panel's corner - a fixed room point would slide
    # off the plate's edge during the beat it is anchored to.
    S6_PX, S6_DEPTH = LAY["s6_anchor"]

    def s6_anchor(t):
        return screen_world(S6_PX[0], S6_PX[1], cam_at(t), CAM["target"],
                            CAM["lens"], res[0], res[1], S6_DEPTH)

    # v36: the s4 bundle's three stars, given by screen position and solved back
    # into the room at the field's own depth. The cards of s4 are DOM - they
    # cover x 165-1753, y 291-553 in the landscape and x 103-910, y 290-937 in
    # the portrait - so a cable that runs behind one is a cable the beat does
    # not have. Placing the anchors by where they must be SEEN is the only way
    # to keep the three cables in the sky beside the stack instead of under it.
    # Star 2 is moved the same way: the s3 link ends on it at 12.7, and in v35
    # its far end was the report card's corner - a 142 px hair that stopped on
    # nothing and read as a scratch on the lens.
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
    # The mark does not belong to a station, so it does not move when a layout
    # moves one. Anything built INSIDE the net block that has to point at the
    # mark must therefore aim at where the mark will be relative to the
    # authored bench: `place()` translates the block by OFFSET afterwards, and
    # a rigid translation moves the start of a line but not its aim. Without
    # this the portrait wire was shifted 2.6 m back with its station and flew
    # off into the dark, missing the wordmark by its own offset.
    MARK_IN_NET = [MARK_X - OFFSET["net"][0],
                   mark_y - OFFSET["net"][1],
                   MARK_Z - OFFSET["net"][2]]

    def mark():
        """Where a station's block starts, so `place` can move it as a whole."""
        return len(nodes), len(anim)

    def place(kind, start):
        """Translate everything a station block emitted onto its layout slot.

        Nodes move; so do their world translation tracks (the arms, the held
        sheet, the strip, the cursor). Rotation, scale and material tracks are
        left alone, and a child's local offset is never touched - it rides on
        its parent. This is exact rather than approximate: a rigid translation
        cannot change a pose, so a grip stays a grip.
        """
        dx, dy, dz = OFFSET[kind]
        if dx == 0.0 and dy == 0.0 and dz == 0.0:
            return
        i0, a0 = start
        for nd in nodes[i0:]:
            t = nd.get("translation")
            if t:
                nd["translation"] = [round(t[0] + dx, 5), round(t[1] + dy, 5),
                                     round(t[2] + dz, 5)]
        # Only tracks on a TOP-LEVEL node are in world space. A child's
        # translation track (the cursor in the terminal, the strip in the gate)
        # is local and rides on its parent, so shifting it again would throw it
        # out of its own prop - which is exactly what it did: the film strip
        # ended up lying a metre to the left of the editing desk.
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

    # ---- the bench the workers stand on ----------------------------------
    bench_mat = BENCH
    if "bench_gloss" in LAY:
        # v24: the gloss that makes the landscape bench read as a surface is a
        # lift in the portrait cut, where the camera looks DOWN at the bench and
        # sees the whole of it. Measured on the still: the same material change
        # costs the landscape 0.5 luma units and gains the portrait 3.3, which
        # is outside the film's exposure match. The portrait keeps the v23
        # surface and takes the rest of the pass.
        bench_mat = {"inputs": dict(BENCH["inputs"], **LAY["bench_gloss"])}
    nodes.append(rbox("bench", [18.0, 0.26, 6.0], [0.0, BENCH_TOP - 0.13, -1.20],
                      bench_mat, radius=0.05, segments=6))
    # v35, the critique's "the floor is a mirror with no roughness breakup under
    # the bots; the two dark pools are the only texture in the lower third".
    # The material has no texture input, so the breakup is geometry: eight very
    # thin discs lying on the bench top, each a rougher, less specular version of
    # the bench's own surface. Where one crosses a light's reflection the
    # reflection smears instead of mirroring, which is what a scuffed floor does.
    # Three sizes per patch so the edge is a stepped ramp and not a disc's rim -
    # the same trick as CONTACT_RAMP, and for the same reason.
    # Four steps, each a small delta from the bench and from the one outside
    # it: a first attempt at three steps from 0.52 read as three hard-edged
    # OVALS lying on the floor (seen on the still), because a big disc's rim is
    # a step in brightness whatever its material. Small deltas and more steps
    # make the edge a gradient; five patches and not eight, and none of them
    # where the camera looks straight down at the near bench.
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
        # The back rank stands on this. It is furniture, not a plinth: the same
        # dark gloss as the bench, one thin trim lip so its front edge reads as
        # an edge and not as a step in the light.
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

    # ---- four workers -----------------------------------------------------
    # `stations` is the authored row; PLACED is where each one ends up.
    stations = [(-1.75, "docs"), (-0.585, "code"), (0.585, "media"), (1.75, "net")]
    yaws = {"docs": -9.0, "code": 13.0, "media": -7.0, "net": 6.0}
    bases = {kind: [x, BENCH_TOP, 0.10] for x, kind in stations}
    PLACED = {k: [AUTHORED[k][0] + OFFSET[k][0], BENCH_TOP + OFFSET[k][1],
                  AUTHORED[k][1] + OFFSET[k][2]] for k in STATION_ORDER}
    for x, kind in stations:
        m = mark()
        # R15: everything that touches the bench darkens it. The engine has no
        # AO pass and the lights are soft enough to leave no shadow, so the
        # contact is faked as five concentric opaque discs on the bench top,
        # lightest and widest first. They are emitted before `place`, so they
        # ride to the portrait slots with their station.
        # v30: axis="y". disc()'s default is "x", which lays the cylinder on
        # its side, so these five patches have stood UP as dark fins through the
        # middle of every worker since v9 - a 3-px vertical line from the neck
        # to the floor, which the critic read as "a crack in the hero's body"
        # and which is the whole of the seam fault. Lying flat they are what
        # R15 asked for all along: a patch that darkens the bench under the
        # feet.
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

    # Each station fills these in as it is built: the trunk's pose over time and
    # the point its head is looking at. They are emitted at the end, so a
    # station's acting is written in one place and drives body, head and hands.
    BODY, LOOK = {}, {}

    def emit_body(kind, fn):
        kr, kt = [], []
        for i in range(STEPS // 2 + 1):
            t = duration * i / float(STEPS // 2)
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

    # v32: mime. A head that only ever points at its work is a mount, not a
    # character. On top of the look-at solve each worker gets its own slow
    # wobble - different period, different phase, never in step with its
    # neighbour - and a reaction when a packet from the fifth worker lands on
    # it: a small lift of the chin and a tilt of the head, 0.9 s long. That is
    # the row answering the junction, and it is the one thing in the frame that
    # says the four are connected to the fifth rather than to the air.
    MIME_PERIOD = {"docs": 9.1, "code": 7.3, "media": 11.7, "net": 8.3}
    MIME_PHASE = {"docs": 0.0, "code": 1.3, "media": 2.6, "net": 3.9}
    # filled just before the emit loop, where FEED_PLAN already exists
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
        n = 120
        # R13: the head lags the trunk by 3 frames. The lag is applied
        # *circularly* (sample i looks at what the target was at i-3), so the
        # clip still closes on itself - a plain t-0.1 would make the head's last
        # frame differ from its first and the loop would jump.
        n = STEPS // 2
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
            mp, my, mr = mime(kind, t)
            kr.append([round(t, 4), {"euler": [round(p_ang + mp, 5),
                                               round(yaw + my, 5),
                                               round(mr, 5)]}])
            kt.append([round(t, 4), [round(c, 5) for c in hp]])
        anim.append({"tracks": [{"path": ["nodes", f"head_{kind}", "rotation"],
                                 "keys": kr, "interpolation": "LINEAR"}]})
        anim.append({"tracks": [{"path": ["nodes", f"head_{kind}", "translation"],
                                 "keys": kt, "interpolation": "LINEAR"}]})

    # ======================================================================
    # The acting.
    #
    # Every station is authored the same way: a piece of matter has a pose
    # over time, and the hands are solved *from* that pose. So the thing that
    # is handled is the thing that moves, and a hand cannot drift off it. A
    # hand that is holding nothing follows its own authored path, so it is
    # never parked. Beats carry weight: a lift overshoots and settles, a
    # placed object comes to rest with a small bounce, and the trunk dips
    # under the load instead of floating on one smooth curve.
    # ======================================================================

    def WRIST_ACROSS(t):
        """Roll the wrist so the fingers close across the object's thickness."""
        return math.radians(90.0)

    # v32: life. The critique's note is that "shoulders, elbows and trunk hold
    # one pose for 33 s" - every body function below had a 1 cm bob and a 0.7
    # degree roll, which at 40 px per 10 cm is under a pixel. This is one shared
    # idle layer with a per-station period, so the four are never in step, and
    # it is added to the body BEFORE the arms are solved (the rig reads the same
    # function), so a swaying trunk carries its arms with it instead of leaving
    # them behind.
    def idle(t, per, ph, amp=1.0):
        return amp * (0.012 * math.sin(2 * math.pi * t / per + ph)
                      + 0.006 * math.sin(2 * math.pi * t / (per * 0.43) + 1.7 * ph))

    # ---- documents --------------------------------------------------------
    docs_start = mark()

    def contact_under(parent, name, cx, cz, r):
        """R15 for a prop: five concentric dark discs on the bench under it.

        The engine has no AO pass and the lights are soft enough to leave no
        shadow, so a prop that stands on the bench floats. The bot has had this
        patch since v9; the props never did, and the critic has asked for it in
        every review since. The radius is set wider than the prop's footprint,
        because a patch narrower than the thing standing on it is invisible.
        """
        for k, (rr, cc) in enumerate(zip((r, r * 0.82, r * 0.64, r * 0.47, r * 0.30),
                                         CONTACT_RAMP)):
            # axis="y": disc()'s default is "x", which lays the cylinder on
            # its side - a patch emitted with the default stands up as a dark
            # fin beside the prop instead of lying under it.
            parent["children"].append(disc(f"{name}_{k}", rr, 0.0012,
                                           [cx, 0.0006 + k * 0.0004, cz],
                                           cc, axis="y", segments=40))

    # The right hand takes the front sheet out of the rack, the left hand is
    # on the other corner from the start, together they stand it up and read
    # it, the right hand taps it twice, and it goes back in the rack. Both
    # hands are on the paper at every transfer, so each change of grip is
    # literal. At t=0 and t=8 the sheet is in the rack with both hands on it,
    # which is what closes the loop.
    DOCS_X, DOCS_YAW = -1.75, yaws["docs"]

    def docs_world(p):
        r = rot_y(p, DOCS_YAW)
        return [DOCS_X + r[0], BENCH_TOP + r[1], 0.10 + r[2]]

    SHEET_W, SHEET_H = 0.14, 0.185
    # The sheet's grip points, in sheet-local space: a corner of its top edge,
    # held from above and slightly on the writing-face side.
    G_R = [0.058, 0.022, -0.133]
    G_L = [-0.058, 0.022, -0.133]
    # The sheet is worked low, at waist height, so the bot's face stays clear
    # of its own prop: a document held up at face height hides the worker
    # behind it and the acting cannot be read at all.
    C_RACK = [0.100, 0.145, 0.250]
    # v54: both poses 65 mm higher. The held sheet's bottom edge used to hang
    # 46 mm into the top edge of the sheet standing in the tray - two documents
    # through each other for most of every documents window (measured -37 mm,
    # 6.10-23.40). Raised, the held sheet clears the rack.
    C_HI = [0.100, 0.395, 0.270]
    C_DISP = [0.090, 0.375, 0.295]

    docs = {"type": "node", "name": "docsProp",
            "translation": [DOCS_X, BENCH_TOP, 0.10],
            "rotation": {"euler": [0.0, round(math.radians(DOCS_YAW), 5), 0.0]},
            "children": []}
    # a shallow tray with a low back wall; the sheets lean against the wall
    docs["children"].append(rbox("tray", [0.21, 0.016, 0.19], [0.100, 0.030, 0.255],
                                 TRAY, radius=0.006, segments=3))
    docs["children"].append(rbox("trayBack", [0.21, 0.050, 0.014],
                                 [0.100, 0.058, 0.168], TRAY, radius=0.005,
                                 segments=3))
    for sd in (-1, 1):
        docs["children"].append(rbox(f"trayRail{sd}", [0.012, 0.028, 0.19],
                                     [0.100 + 0.105 * sd, 0.048, 0.255], TRAY,
                                     radius=0.005, segments=2))
    # the rest of the rack: five sheets leaning behind the one being worked
    for k in range(1, 9):
        docs["children"].append(sheet(
            f"sheetStack{k}", [SHEET_W, SHEET_H],
            [0.100, 0.150 - 0.008 * k, 0.250 - 0.0137 * k],
            [60.0 * math.pi / 180.0, math.radians(DOCS_YAW), 0.0], title=False))

    # A real pile of paper beside the bot, not a couple of cards leaning in a
    # tray. It is the thing the right hand rests on between beats, so the pile
    # is not scenery: it is where the work comes from. Kept cheap - each sheet
    # is a plate and one line of writing, not the full ten-node sheet.
    PILE_X, PILE_Z = 0.345, 0.240
    PILE_N = 12
    PILE_STEP = 0.0062
    docs["children"].append(rbox("pileTray", [0.185, 0.014, 0.235],
                                 [PILE_X, 0.030, PILE_Z], TRAY, radius=0.005,
                                 segments=3))
    for k in range(PILE_N):
        jitter = 0.006 * math.sin(k * 2.4)
        docs["children"].append(rbox(
            f"pileSheet{k}", [0.165, 0.004, 0.205],
            [PILE_X + jitter, 0.040 + k * PILE_STEP, PILE_Z + jitter * 0.6],
            SHEET, radius=0.0016, segments=2,
            rotation=[0.0, 0.055 * math.sin(k * 1.7), 0.0]))
        docs["children"].append(rbox(
            f"pileLine{k}", [0.105, 0.0032, 0.010],
            [PILE_X + jitter - 0.014, 0.0422 + k * PILE_STEP, PILE_Z + jitter * 0.6],
            TEXT, radius=0.0012, segments=2,
            rotation=[0.0, 0.055 * math.sin(k * 1.7), 0.0]))
    PILE_TOP = 0.040 + PILE_N * PILE_STEP
    # R15 under the props, not only under the workers: the tray and the paper
    # pile are what the documents bot actually works on, and without a patch
    # they read as objects laid on a mirror.
    contact_under(docs, "contactTray", 0.100, 0.255, 0.135)
    contact_under(docs, "contactPile", PILE_X, PILE_Z, 0.125)
    nodes.append(docs)

    # the sheet that is actually handled, in world space so its pose is authored
    held = sheet("sheetA", [SHEET_W, SHEET_H], docs_world(C_RACK),
                 [60.0 * math.pi / 180.0, math.radians(DOCS_YAW), 0.0])
    nodes.append(held)

    def docs_tilt(t):
        return math.radians(kf_c1(t, [
            (0.00, 60.0), (0.75, 60.0), (1.55, 74.0),
            (2.55, 74.0), (3.60, 88.0), (4.90, 88.0),
            (5.95, 88.0), (6.65, 60.0), (8.00, 60.0)], duration=MOD))

    def docs_centre(t):
        # kf_c1, not kf: "settle" is an easeOutBack, so the sheet used to leave
        # the rack at full speed and the hand - which is on it - had to keep
        # up. Measured on the emitted track that was a 7.5 cm jump in one
        # frame. A C1 spline through the holds starts and ends at rest, which
        # is what a hand lifting paper does.
        return kf_c1(t, [
            (0.00, C_RACK), (0.75, C_RACK), (1.55, C_HI),
            (2.55, C_HI), (3.60, C_DISP), (5.95, C_DISP),
            (6.65, C_RACK), (8.00, C_RACK)], duration=MOD)

    def docs_yaw_extra(t):
        # it is turned as it comes up and turned back as it goes down: the
        # sheet is read at an angle, which also keeps its silhouette narrow
        # instead of a white card across the bot's chest
        return math.radians(-31.0) * (smoothstep(1.55, 2.55, t)
                                      - smoothstep(5.95, 6.65, t))

    def docs_pose(t):
        """World centre and euler of the handled sheet at time t."""
        c = docs_centre(t)
        return docs_world(c), [docs_tilt(t),
                               math.radians(DOCS_YAW) + docs_yaw_extra(t), 0.0]

    def sheet_point(t, g):
        c, e = docs_pose(t)
        off = euler_rot(e, g)
        return [c[i] + off[i] for i in range(3)]

    # The right hand: on the sheet, then off it to tap the page while the left
    # holds it up, then back on for the filing. Its free path is authored.
    TAP = [0.030, 0.004, 0.045]
    # between beats the right hand rests over the pile, so the pause reads as
    # reaching for the next sheet rather than as the arm switching off
    REST_R = docs_world([PILE_X, PILE_TOP + 0.042, PILE_Z])

    def tap_point(t):
        c, e = docs_pose(t)
        off = euler_rot(e, TAP)
        return [c[i] + off[i] for i in range(3)]

    # --- the sheet that arrives (v25) -------------------------------------
    # The film's window leaves at 8.02 and the plate is left with 1.18 s of
    # nothing in the top 55 % of the frame, immediately before the hardest cut
    # in the film (10.0). Copy cannot fill that hole - it has already left with
    # the window - so the hole is filled with the beat's consequence: a sheet
    # comes down out of the stream, is laid on the stack and pressed flat, and
    # the stack is the one thing in the frame that the leaving window was
    # talking about.
    #
    # It cannot lie flat: this camera looks down on the bench at under five
    # degrees, so a sheet on the bench is a one-pixel line (the same reason the
    # circulating sheets are turned up 75 deg). It comes to rest in the rack's
    # front slot, standing nearly upright - which is what paper dropped into a
    # tray does, and what gives the frame a face instead of an edge.
    #
    # The angle is set by the furniture, not by taste. The rack's stack leans
    # at 60 deg from a plane 0.236 m back; a sheet standing on the tray's front
    # rail (z 0.350, top y 0.048) clears that stack at 75 deg and would poke
    # through it at anything shallower - 62 deg overlaps by 28 mm, 55 by 40,
    # 45 by 55. At 75 deg the face reads 0.20 * sin(70) = 0.19 m, about 68 px
    # at 1080p. The paper pile was the first host tried and it is wrong: at
    # 34.5 deg (its own height limit) the sheet has to stand 0.16 m in front of
    # the stack to lean on it, which is past the frame's bottom edge.
    #
    # The beat is timed for the film, not for the loop: the descent spans plate
    # 8.55-9.35 (the hole starts at 8.82), the palm presses at plate 9.35, the
    # hand travels to the sheet it is working at 9.45-9.85, and the filing runs
    # across the cut at 10.0 - so something is arriving at the cut instead of
    # the frame going quiet before it. The sheet leaves again at plate 10.7-11.75,
    # which is the deadest stretch of s3 (10.3-12.4 at 0.1-0.4 % motion).
    #
    # The loop the stream follows is defined here rather than at the station's
    # end because the arriving sheet has to leave from a point on it and come
    # back to one, so the two definitions are one.
    # ---- v47: THE SHEET IN THE TRAY IS LIFTED, READ AND PUT BACK ----------
    # The owner's item 4: "documents never circle through the air - hand to
    # hand, resting in a hand that does something with them, or in a stack".
    # Through v46 this sheet, and three more like it, rode a closed loop above
    # the station: a metre of paper going round and round for forty seconds.
    # The loop is gone. What is left is the gesture the station actually needs:
    # the right hand takes this sheet out of the tray, holds it up to read, and
    # sets it back down in the tray. Both ends are the same stack, so the module
    # still closes on itself and no sheet teleports at a window edge.
    IN_EUL = [math.radians(75.0), math.radians(DOCS_YAW), 0.0]
    IN_H = 0.20
    IN_NEAR_Z, IN_NEAR_Y = 0.350, 0.048   # the tray's front rail
    IN_C = [0.100,
            IN_NEAR_Y + 0.5 * IN_H * math.sin(IN_EUL[0])
            + 0.0055 * math.cos(IN_EUL[0]),
            IN_NEAR_Z - 0.5 * IN_H * math.cos(IN_EUL[0])
            + 0.0055 * math.sin(IN_EUL[0])]
    IN_POS = docs_world(IN_C)
    # held up in front of the bot's chest, face to the lens: the same 86 deg
    # stand-up the worked sheet takes, turned 0.22 rad so its edge is not a
    # knife line against the dark trunk
    # v54: 0.395 -> 0.320 in z. At 0.395 the read pose was 77 mm past the arm's
    # reach: the solve pulls the hand onto the reach sphere, so the hand stopped
    # 77 mm short of the corner it is supposed to be holding - a sheet floating
    # beside a hand, which is the "not holding it" fault in its purest form.
    # 75 mm closer puts the target inside the reach and the hand on the paper.
    IN_READ = docs_world([0.200, 0.370, 0.320])
    IN_READ_EUL = [math.radians(86.0), math.radians(DOCS_YAW) - 0.22, 0.0]
    # v54: THE READ COMES FIRST. The tray sheet used to be lifted at m 4.85,
    # when the worked sheet is at its display pose right in front of it, and the
    # two documents crossed (-35 mm, 0.8 s of every documents window). The read
    # now happens in the first second of the module, while the worked sheet is
    # still down in the rack, so the two never share the same air.
    IN_LIFT = (0.20, 0.80)
    IN_BACK = (1.10, 1.75)
    # the corner the right hand holds: sheetIn is 0.15 x 0.20, a little larger
    # than sheetA, so the grip point is scaled with it
    G_IN = [0.062, 0.022, -0.142]

    def in_pose(t):
        c = kf_c1(t, [(0.00, IN_POS), (IN_LIFT[0], IN_POS),
                      (IN_LIFT[1], IN_READ), (IN_BACK[0], IN_READ),
                      (IN_BACK[1], IN_POS), (8.00, IN_POS)], duration=MOD)
        e = kf_c1(t, [(0.00, IN_EUL), (IN_LIFT[0], IN_EUL),
                      (IN_LIFT[1], IN_READ_EUL), (IN_BACK[0], IN_READ_EUL),
                      (IN_BACK[1], IN_EUL), (8.00, IN_EUL)], duration=MOD)
        return c, e

    def in_corner(t, g=None):
        c, e = in_pose(t)
        off = euler_rot(e, g or G_IN)
        return [c[i] + off[i] for i in range(3)]

    nodes.append(sheet("sheetIn", [0.15, IN_H], IN_POS, IN_EUL))

    def in_pos_fn(f, t):
        return in_pose(t)[0]

    def in_rot_fn(f, t):
        return {"euler": [round(v, 5) for v in in_pose(t)[1]]}

    anim.append(track("sheetIn", "translation",
                      lambda f, t: in_pos_fn(f, CLK["docs"](t)), duration,
                      steps=STEPS, interp="LINEAR"))
    anim.append(track("sheetIn", "rotation",
                      lambda f, t: in_rot_fn(f, CLK["docs"](t)), duration,
                      steps=STEPS, interp="LINEAR"))

    def docs_right(t):
        # The right hand is on sheetA's corner except for the 3 s it spends
        # carrying the tray sheet up, holding it, and setting it down again.
        if t >= 7.75:
            # let go of the tray sheet and come back to sheetA's corner: 0.25 s,
            # starting from rest, so the change of subject is a move and not a
            # cut between two positions
            a0 = in_corner(7.75)
            b0 = sheet_point(7.90, G_R)
            u = min(1.0, (t - 7.75) / 0.15)
            u = u * u * (3.0 - 2.0 * u)
            return [a0[i] + (b0[i] - a0[i]) * u for i in range(3)]
        if t >= 4.70:
            if t <= 4.90:
                a0, b0 = REST_R, in_corner(4.90)
                u = (t - 4.70) / 0.20
                u = u * u * (3.0 - 2.0 * u)
                return [a0[i] + (b0[i] - a0[i]) * u for i in range(3)]
            return in_corner(t)
        if t <= 2.10:
            return sheet_point(t, G_R)
        tap = tap_point(t)
        hover = [tap[0], tap[1] + 0.030, tap[2] - 0.010]
        press = [tap[0], tap[1] + 0.001, tap[2] - 0.002]  # 2 mm into the page
        # a 3-frame wind back, 0.20 s down, 2 frames of contact 2 mm deep,
        # 0.13 s up; kf_c1 keeps the velocity continuous through every key
        return kf_c1(t, [
            (2.10, sheet_point(2.10, G_R)),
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

    REST_L = docs_world([-0.150, 0.290, 0.280])

    def docs_left(t):
        # on the sheet for the whole clip; the hand drifts a little so it is
        # holding paper rather than welded to a number
        p = sheet_point(t, G_L)
        d = 0.004 * math.sin(2 * math.pi * 1.0 * t / MOD + 0.6)
        return [p[0] + d, p[1], p[2]]

    def docs_grip_r(t):
        # v47: open at the seam (m = 0 and m = 8) so the hold pose and the
        # module agree, closed on sheetA until the tap, then closed on the tray
        # sheet from 4.95 to 7.90.
        return kf_c1(t, [(0.00, 0.0), (0.30, 1.0), (2.10, 1.0), (2.32, 0.0),
                         (4.60, 0.0), (4.95, 1.0), (7.70, 1.0), (7.90, 0.0),
                         (8.00, 0.0)],
                     duration=MOD)

    def docs_grip_l(t):
        return 1.0

    def docs_load(t):
        """0..1: how much the arms are carrying, for the trunk to sag under."""
        up = smoothstep(0.75, 1.55, t) - smoothstep(4.90, 6.65, t)
        return up

    def docs_body(t):
        load = docs_load(t)
        bob = (0.010 * math.sin(2 * math.pi * t / MOD + 1.1)
               - 0.026 * load + idle(t, 9.1, 0.0, 1.15))
        # leans into the reach, straightens when the sheet is up
        pitch = -0.10 * smoothstep(0.40, 0.95, t) * (1.0 - smoothstep(1.30, 1.90, t))
        pitch += 0.05 * load
        yaw = math.radians(-4.0) * smoothstep(2.10, 3.45, t) * (1.0 - smoothstep(4.60, 5.20, t))
        roll = (0.012 * math.sin(2 * math.pi * t / MOD + 2.2)
                + 0.6 * idle(t, 9.1, 0.0, 1.15) + 0.020 * load)
        return bob, pitch, yaw, roll

    def docs_look(t):
        # the sheet, wherever it is, and the tray when the hand works it
        p = sheet_point(t, [0.0, 0.0, 0.0])
        return p

    BODY["docs"], LOOK["docs"] = wt("docs", docs_body), wtl("docs", docs_look)
    # ---- v49: THE HAND-OVER (QA v47, fault 1) ------------------------------
    # QA measured the page leaving the pile with nobody touching it: "on 26.65
    # the card lies on top of the stack, no hands at the stack - the bot stands
    # with folded arms. On 26.73 the card is already in the air." The v48 throw
    # was timed to "module 2.55", the beat where the module DOES put the right
    # hand over the pile - but the station's clock is GATED (WORK["docs"] ends
    # at 26.20), so from 26.20 the module sits on its seam and the right hand
    # is 0.52 m from the pile, on its own sheet in the rack. The page left a
    # stack nobody was touching.
    #
    # So the page now leaves from a hand that is ON it, and the hand-over is
    # authored in PLATE time instead of borrowed from the module:
    #   26.20  the right hand leaves the seam (its own sheet in the rack)
    #   26.32  anticipation: the hand lifts 35 mm and pulls back before it goes
    #   26.62  down onto the page - the wrist 70 mm above the pile's top face,
    #          which puts the fingertips (53 mm under the wrist on a station
    #          hand) 3 mm off the paper
    #   26.70  the fingers close on it: the frames QA asks for, 800-803
    #   26.98  the page leaves the hand at the top of one accelerating sweep
    #   27.04  follow-through - the hand carries on at speed and decelerates
    #   28.05  back at the seam, where it stays for the rest of the film
    # The page's own motion is built in the s6 block from this rig's samples,
    # so the paper and the fingers cannot disagree about where the hand is.
    HO_A, HO_GRIP, HO_REL, HO_B = 26.20, 26.70, 26.98, 28.05
    HO_SEAM = sheet_point(0.0, G_R)                 # the module's seam pose
    HO_PAGE = docs_world([PILE_X, PILE_TOP + 0.009, PILE_Z])   # the page
    HO_GRASP = docs_world([PILE_X + 0.015, PILE_TOP + 0.070, PILE_Z + 0.015])
    # The hero's open left palm at 27.20 - the "ask" pose, in the PLACED frame.
    # a_hand() is defined further down the file than this block runs, so the
    # two points are carried here; S6DEBUG prints the same line on every build
    # ("hand t=27.20 ...") and these are its numbers. The throw is aimed at it
    # so the sweep the page inherits points at the palm it is going to.
    HERO_PALM = {"landscape": (-0.543, 0.025, 1.149),
                 "portrait": (-0.486, 0.016, 1.544)}
    HO_DELTA = [PLACED["docs"][0] - AUTHORED["docs"][0], 0.0,
                PLACED["docs"][2] - AUTHORED["docs"][1]]
    rig_docs_r = ArmRig("docs", bases["docs"], yaws["docs"], 1, duration, steps=STEPS)
    rig_docs_l = ArmRig("docs", bases["docs"], yaws["docs"], -1, duration, steps=STEPS)
    # The shoulder the solve will actually use at the release frame - the trunk
    # bobs and yaws, so the pivot is up to 80 mm from the station's base, and a
    # release point measured from the base can land past the arm's reach (it
    # did: the portrait pulled the target in by 107 mm and the sweep died).
    _hb, _hpit, _hyaw, _hrol = docs_body(CLK["docs"](HO_REL))
    _hsh = rig_docs_r.shoulder_at(_hb, _hpit, _hyaw, _hrol)
    _hp = HERO_PALM[layout]
    _hv = [_hp[0] - HO_DELTA[0] - _hsh[0], _hp[1] - _hsh[1],
           _hp[2] - HO_DELTA[2] - _hsh[2]]
    _hn = math.sqrt(sum(c * c for c in _hv)) or 1e-9
    HO_DIR = [c / _hn for c in _hv]
    # 0.355 of the 0.403 m reach: the hand is out toward the hero but the elbow
    # is still bent, so the sweep does not end on a locked arm
    HO_REL_P = [_hsh[k] + 0.355 * HO_DIR[k] for k in range(3)]
    # The sweep has to be FAST where the page leaves it: the paper inherits
    # this hand's speed, and a hand that has already stopped at the release
    # makes the page jump from 0.5 to 2 m/s in one frame (measured on the first
    # cut of this: 0.55 -> 0.90 -> 2.08 over three frames, a pop). So the keys
    # give 0.18 m of travel in the last 0.12 s of the sweep and the hand keeps
    # moving through the release frame before it decelerates.
    HO_STEP = [(HO_REL_P[k] - HO_GRASP[k]) for k in range(3)]

    def ho_off(f):
        return [HO_GRASP[k] + HO_STEP[k] * f for k in range(3)]

    HO_KEYS = [
        (HO_A, list(HO_SEAM)),
        (26.32, [HO_SEAM[0], HO_SEAM[1] + 0.035, HO_SEAM[2] - 0.025]),
        (26.50, [HO_GRASP[0], HO_GRASP[1] + 0.030, HO_GRASP[2]]),
        (26.60, list(HO_GRASP)),
        (26.74, list(HO_GRASP)),
        # a quadratic run-up (0.0625 / 0.25 / 0.5625 / 1 of the 0.21 m sweep):
        # the hand arrives at the release doing 1.5 m/s without a kick, which is
        # what the page has to inherit. Even spacing put a 9x speed step between
        # two frames (0.14 -> 1.28 m/s) - the spline is C1, not C2.
        (26.80, ho_off(0.0625)),
        (26.86, ho_off(0.25)),
        (26.92, ho_off(0.5625)),
        (HO_REL, list(HO_REL_P)),
        (27.04, ho_off(1.30)),
        (27.35, ho_off(1.55)),
        (HO_B, list(HO_SEAM)),
    ]
    HO_GRIP_KEYS = [(HO_A, 0.0), (26.58, 0.0), (26.70, 1.0), (26.94, 1.0),
                    (27.04, 0.0), (HO_B, 0.0)]

    def ho_target(t):
        """The documents worker's right hand, plate time, for the hand-over."""
        if t <= HO_A or t >= HO_B:
            return docs_right(CLK["docs"](t))
        return kf_c1(t, HO_KEYS, loop=False)

    def ho_grip(t):
        if t <= HO_A or t >= HO_B:
            return docs_grip_r(CLK["docs"](t))
        return kf_c1(t, HO_GRIP_KEYS, loop=False)

    rig_docs_r.run(ho_target, wt("docs", docs_body), ho_grip, WRIST_ACROSS)
    rig_docs_l.run(wt("docs", docs_left), wt("docs", docs_body),
                   wt("docs", docs_grip_l), WRIST_ACROSS)
    if os.environ.get("DOCSDEBUG"):
        # temporary: where the documents worker's right hand actually is around
        # the moment the s6 page leaves the pile, and where the pile is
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

    # the sheet's own motion, keyed at the same rate as the arms
    s_keys_t, s_keys_r = [], []
    for i in range(STEPS // 4 + 1):
        t = duration * i / float(STEPS // 4)
        c, e = docs_pose(CLK["docs"](t))
        s_keys_t.append([round(t, 4), [round(v, 5) for v in c]])
        s_keys_r.append([round(t, 4), {"euler": [round(v, 5) for v in e]}])
    anim.append({"tracks": [{"path": ["nodes", "sheetA", "translation"],
                             "keys": s_keys_t, "interpolation": "LINEAR"}]})
    anim.append({"tracks": [{"path": ["nodes", "sheetA", "rotation"],
                             "keys": s_keys_r, "interpolation": "LINEAR"}]})

    # v47: the three sheets that used to circulate above this station are gone
    # (the owner's item 4). Their job - "the station is a stream of paper" - is
    # now done by the tray sheet being lifted and read above the bot's hands,
    # and by the rack holding eight sheets instead of five: paper waiting to be
    # worked, not paper in orbit.
    place("docs", docs_start)


    # ---- code -------------------------------------------------------------
    code_start = mark()
    # The panel stands where both hands can reach it, and the right hand rides
    # the cursor: it arrives on a row, presses, and the row's glyphs light as
    # the finger comes down. The left hand braces the panel's edge and slides
    # down one row behind the cursor, so neither hand is ever parked.
    CODE_YAW = yaws["code"]
    code = {"type": "node", "name": "codeProp",
            "translation": [-0.80, BENCH_TOP, 0.10],
            "rotation": {"euler": [0.0, round(math.radians(CODE_YAW), 5), 0.0]},
            "children": []}
    # ---- code -------------------------------------------------------------
    # A terminal, not an abstract panel: five rows of zeros and ones, and an
    # input line the bot types into after a prompt mark. A ring is a zero and a
    # stroke is a one, so the screen reads as binary from across the room
    # without any text being legible - which is the only way a "0" or a "1"
    # survives at the size these bots are on screen.
    #
    # The input line starts at the middle of the screen rather than the left
    # edge for one reason: the arm cannot reach the left edge of this panel
    # (see the reach note in the header), so a cursor there would be a hand
    # typing on air. Starting the line after a prompt mark is also what a real
    # terminal looks like, so the constraint does not show.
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

    # v23: the screen is a TABLE, not a texture of glyphs. In v22 it was twelve
    # zeros and ones on a grid, and at 1:1 that read as a barcode or a piano
    # roll - the owner's "abstract code" - because a character 20 mm tall is a
    # mark, not a character. What survives at this size is structure: a ruled
    # grid, a header row, and one short bar per cell standing in for a number.
    # The bar's length is the number's width, which is the one thing a viewer
    # reads off a table from across a room. The bottom row is the row being
    # entered, and it is the row the hand types into, so the picture and the
    # acting are the same object rather than a prop next to an action.
    def cell_bar(name, pos, width, height, material, thick=0.005):
        g = {"type": "node", "name": name,
             "translation": [round(c, 5) for c in pos], "children": []}
        g["children"].append(rbox(f"{name}Bar", [width, height, thick],
                                  [0.0, 0.0, 0.0], material,
                                  radius=0.0016, segments=2))
        return g

    # the ruled grid: an outer frame and the three lines that split it
    RULE_T = 0.0022
    grid_x0, grid_x1 = -0.152, 0.192
    grid_y0, grid_y1 = 0.169, 0.391
    for k, gx in enumerate((grid_x0, -0.066, 0.020, 0.106, grid_x1)):
        code["children"].append(rbox(
            f"gridV{k}", [RULE_T, grid_y1 - grid_y0, 0.004],
            [gx, 0.5 * (grid_y0 + grid_y1), PZ + 0.010], RULE,
            radius=0.0008, segments=2))
    for k, gy in enumerate((grid_y0, 0.243, 0.317, grid_y1)):
        code["children"].append(rbox(
            f"gridH{k}", [grid_x1 - grid_x0, RULE_T, 0.004],
            [0.5 * (grid_x0 + grid_x1), gy, PZ + 0.010], RULE,
            radius=0.0008, segments=2))

    BIT_COLS, BIT_ROWS = 4, 3
    BIT_PITCH_X, BIT_PITCH_Y = 0.086, 0.074
    bit_x0 = PX - 0.5 * (BIT_COLS - 1) * BIT_PITCH_X
    bit_y0 = 0.354
    # Fixed widths, so the table is the same at t=0 and t=8 by construction.
    # The header row is one long bar per column; the body cells are numbers of
    # unequal length, which is what stops a ruled grid reading as a chessboard.
    for i in range(BIT_ROWS):
        for j in range(BIT_COLS):
            w = 0.052 if i == 0 else 0.030 + 0.004 * ((i * 7 + j * 5) % 5)
            mat = BIT_MID if (i == 0 or (i * 5 + j * 3) % 3 == 0) else BIT_DIM
            code["children"].append(cell_bar(
                f"bit{i}_{j}",
                [bit_x0 + j * BIT_PITCH_X, bit_y0 - i * BIT_PITCH_Y, PZ + 0.011],
                w, 0.011 if i == 0 else 0.010, mat))

    # The entry row: four cells on the bottom line, and a prompt mark to their
    # left that never moves. It sits under the table like a spreadsheet's entry
    # bar, which is why it does not have to line up with the columns above it.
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

    # ---- v47: A KEY STRIP ON THE DESK, NOT A HAND INSIDE THE SCREEN --------
    # The owner's item 3: "no sleeve passing through the panel". Measured on
    # v46, it did: the entry row sits 0.262 m in front of the bot, at shoulder
    # height, so the forearm had to reach THROUGH the screen's plane to touch
    # it - the crossing fell 25 mm behind the wrist, i.e. the hand appeared to
    # grow out of the glass, and 8 px of sleeve lay over the display. No tilt
    # fixes that (the elbow is at the panel's own height, 0.35 m behind it), so
    # the panel becomes a terminal: the display stands where it was, and the
    # typing happens on a low strip on the desk in front of it, which the arm
    # reaches from above. The forearm now stays in front of the display's plane
    # at every frame, and the keys light under the finger - the mark the owner
    # asked for, in the place the hand works.
    # v47b: the deck is TILTED 45 deg, and not because it looks better. A
    # horizontal key strip on this bench is seen by a camera that looks down
    # 2.7 deg - nine pixels of top surface at this distance, which is a line and
    # not a keyboard. At 45 deg the face shows at 42 deg (21 px) and the four
    # keys read as four lights. The arm still comes down onto it from above:
    # the elbow sits 10 mm above the deck's plane, so the forearm never crosses
    # it, and the display's plane is 60 mm behind the far edge - nothing passes
    # through either.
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
        # the mark: a lit bar on the cap's own front face, the one the lens
        # sees. On the top face it would be 3 px of foreshortened light; on the
        # face it is 18 x 6 px and it is exactly where the finger is.
        lit = rbox(f"keyLit{k}", [0.036, 0.009, 0.004],
                   [round(kx, 5), 0.024, 0.028], TYPED, radius=0.0016,
                   segments=2)
        lit["scale"] = [0.06, 0.06, 0.06]
        deck["children"].append(lit)
    code["children"].append(deck)
    nodes.append(code)

    def key_pt(k):
        """The top face of key k, in the code prop's own frame."""
        off = rx(DECK_TILT, [KEY_X0 + k * CELL_PITCH - DECK_C[0], 0.032, 0.0])
        return [DECK_C[i] + off[i] for i in range(3)]

    def cell_world(k):
        """World point the fingertip must reach to press key k."""
        return code_world(key_pt(k))

    # The typing rhythm: three lines of four characters. The interval between
    # keystrokes is deliberately uneven - a metronome reads as a machine
    # blinking, not as someone typing - and the gaps come from a fixed table so
    # the clip still closes on itself. Between the lines the input line clears,
    # the way a terminal clears after a command has run, and the last clear
    # lands just before the loop point so the line is empty at t=0 and at t=8.
    GAPS = [0.52, 0.45, 0.58, 0.44,
            0.55, 0.47, 0.56, 0.44,
            0.49, 0.55, 0.46, 0.53]
    T_TYPE0 = 0.90
    LINE_PAUSE = 0.38
    PRESS_LEN = 0.20
    presses = []            # (time the finger lands, cell index)
    _t = T_TYPE0
    for n, gap in enumerate(GAPS):
        presses.append((_t, n % N_CELLS))
        _t += gap
        if n % N_CELLS == N_CELLS - 1:
            _t += LINE_PAUSE
    T_CLEAR = [presses[ln * N_CELLS + N_CELLS - 1][0] + 0.31
               for ln in range(len(presses) // N_CELLS)]

    # The cursor walks right as characters are typed, and returns to the left
    # when the line clears. Authored as keys so it slides rather than jumps.
    # v25: the slide now fills the whole gap between two keystrokes instead of
    # 0.30 s of it. With the hand still between keys, the 34 mm stab was 12x
    # the speed of its own neighbourhood and hand_speed.py counted it as a
    # jerk - correctly, in the sense that a limb which rests and then flicks is
    # what the owner sees. A hand that glides to the next key and presses on
    # arrival is both what a typist does and no longer a spike.
    cursor_keys = [(0.00, 0.0), (T_TYPE0, 0.0)]
    for n, (tt, c) in enumerate(presses):
        nxt = float(c + 1) if c < N_CELLS - 1 else 0.0
        gap = GAPS[n % N_CELLS] + (LINE_PAUSE if c == N_CELLS - 1 else 0.0)
        cursor_keys.append((tt, float(c)))
        cursor_keys.append((tt + max(0.12, gap - 0.06), nxt))

    def cursor_x(t):
        # kf's default (smoothstep), not "out": an easeOut on every segment made
        # the typing hand leave each keystroke at full speed and arrive slowly -
        # thirteen moves in a row with the peak on the first frame, which is the
        # opposite of what a finger does.
        return kf(t, cursor_keys)

    def press(t):
        """0..1 finger pressure, one push per keystroke.

        v25: a smoothstep in and out, not the old 1-(d/L)^2. That parabola is
        zero-slope at the contact and *fastest on its first frame* - the hand
        left the hover at 0.31 m/s and eased into the key, which is backwards
        and is what hand_speed.py flagged. Ramps of 0.22 s put the peak in the
        middle and keep it at 0.23 m/s, under the 0.30 m/s floor below which a
        frame cannot be a jerk at this scale.
        """
        v = 0.0
        for tt, _ in presses:
            a = smoothstep(tt - 0.24, tt - 0.02, t)
            b = 1.0 - smoothstep(tt + 0.02, tt + 0.26, t)
            v = max(v, a * b)
        return v

    def cell_scale(k, t):
        """Is character k on the line: typed, cleared, retyped, cleared again."""
        v = 0.0
        for n, (tt, c) in enumerate(presses):
            if c != k:
                continue
            on = smoothstep(tt, tt + 0.06, t)
            end = T_CLEAR[n // N_CELLS]
            on *= 1.0 - smoothstep(end, end + 0.16, t)
            v = max(v, on)
        return max(0.06, v)

    for k in range(N_CELLS):
        anim.append(track(f"typed{k}", "scale",
                          (lambda f, t, k=k: [cell_scale(k, CLK["code"](t))] * 3),
                          duration, steps=STEPS, interp="LINEAR"))
        # the mark left on the key the hand pressed: the same envelope as the
        # character it typed, so the key and the display agree frame for frame
        anim.append(track(f"keyLit{k}", "scale",
                          (lambda f, t, k=k: [max(0.06, cell_scale(k, CLK["code"](t)))] * 3),
                          duration, steps=STEPS, interp="LINEAR"))

    # The cursor is a solid block sitting where the next character will land.
    code["children"].append(rbox("cursor", [0.044, 0.044, 0.006],
                                 [CELL_X0, IN_Y, PZ + 0.012], BIT_HOT,
                                 radius=0.005, segments=3))

    def cursor_pos(f, t):
        tm = CLK["code"](t)
        return [CELL_X0 + cursor_x(tm) * CELL_PITCH, IN_Y, PZ + 0.012]

    anim.append(track("cursor", "translation", cursor_pos, duration, steps=STEPS,
                      interp="LINEAR"))

    def cursor_pop(f, t):
        # v25: the key press made visible at the contact. A 22 % swell of the
        # block on the frame the finger lands - 4 px, two frames - so the
        # twelve ticks have twelve visible causes and not only a moving hand.
        s = 1.0 + 0.22 * press(CLK["code"](t))
        return [s, s, s]

    anim.append(track("cursor", "scale", cursor_pop, duration, steps=STEPS,
                      interp="LINEAR"))

    def code_world(p):
        r = rot_y(p, CODE_YAW)
        return [-0.585 + r[0], BENCH_TOP + r[1], 0.10 + r[2]]

    def code_right(t):
        # v24: the target is the WRIST, and the fingertips hang one finger
        # length below it. At +0.012 the finger landed 28 mm under the row it
        # was pressing, and the pair of hands read as the terminal's legs; the
        # wrist now sits 0.042 above the row, which puts the tip on the cell.
        # v25: and it LIFTS between keys. The press was 18 mm, about 6 px - the
        # critic's "twelve keyboard ticks under hands that do not move". The
        # hand now rides 34 mm above the row and comes down onto it on every
        # keystroke, which is 12 px of travel: a contact you can see, so the
        # foley has something to be attached to.
        cx = cursor_x(t)
        # the wrist rides 34 mm above the key caps and comes down onto them;
        # the fingertip hangs a finger length below the wrist, so it lands on
        # the cap and not 3 cm over it
        # the wrist rides the line of keys, 0.042 above the caps, and comes
        # down onto them: 30 mm of travel, 10 px, which is a contact you can see
        k0 = key_pt(int(round(cx)))
        k1 = key_pt(min(N_CELLS - 1, int(round(cx)) + 1))
        u = cx - int(round(cx))
        u = max(0.0, min(1.0, u))
        return code_world([k0[0] + (k1[0] - k0[0]) * u,
                           k0[1] + (k1[1] - k0[1]) * u
                           + 0.042 + 0.030 * (1.0 - press(t)),
                           k0[2] + (k1[2] - k0[2]) * u + 0.004])

    def code_left(t):
        # braces the terminal's lower edge, left of the input line. v24: raised
        # 35 mm for the same reason - the fingers were reaching past the panel's
        # bottom edge into the air under it.
        # the left hand braces the near left corner of the key deck
        return code_world([KEY_X0 - 0.055, 0.052, 0.196])

    def code_grip_r(t):
        return 0.25 + 0.60 * press(t)

    def code_grip_l(t):
        return 0.50

    def code_body(t):
        bob = (0.009 * math.sin(2 * math.pi * t / MOD + 0.4)
               - 0.007 * press(t) + idle(t, 7.3, 1.3))
        pitch = 0.03 + 0.04 * press(t)
        yaw = math.radians(2.0) * math.sin(2 * math.pi * t / MOD)
        roll = 0.010 * math.sin(2 * math.pi * t / MOD + 1.7) + 0.6 * idle(t, 7.3, 1.3)
        return bob, pitch, yaw, roll

    def code_look(t):
        return code_world([CELL_X0 + cursor_x(t) * CELL_PITCH, IN_Y, PZ + 0.02])

    BODY["code"], LOOK["code"] = wt("code", code_body), wtl("code", code_look)
    rig_code_r = ArmRig("code", bases["code"], CODE_YAW, 1, duration, steps=STEPS)
    rig_code_l = ArmRig("code", bases["code"], CODE_YAW, -1, duration, steps=STEPS)
    rig_code_r.run(wt("code", code_right), wt("code", code_body),
                   wt("code", code_grip_r))
    rig_code_l.run(wt("code", code_left), wt("code", code_body),
                   wt("code", code_grip_l))
    nodes.append(rig_code_r.node)
    nodes.append(rig_code_l.node)
    anim.extend(rig_code_r.tracks)
    anim.extend(rig_code_l.tracks)
    place("code", code_start)



    # ---- media ------------------------------------------------------------
    media_start = mark()
    # Two jobs, one on each side of the bot. In v7 both sat in front of it: the
    # drawing above and the cutter below, worked by different hands, and the
    # owner read the result as a bot with three arms. Splitting them left and
    # right fixes that at the root - each hand works on its own side, the arms
    # never cross, and the bot's body is visible between the two props instead
    # of being covered by one big tablet.
    #
    # LEFT: a picture the bot draws - a landscape, stroke by stroke - and then
    # wipes off with the same hand. The stroke appears *behind* the fingertip,
    # so the drawing is caused by the hand rather than playing next to it.
    #
    # RIGHT: a film gate with a cutter over it. The right hand rides the handle
    # for the whole clip - it is the operator's hand on the guillotine, so it is
    # never parked - tests the blade twice without cutting, and brings it down
    # at 5.2 s: the strip parts, the far piece slides away, then the blade
    # lifts and the pieces are pulled back together.
    MEDIA_YAW = yaws["media"]
    media = {"type": "node", "name": "mediaProp",
             "translation": [0.585, BENCH_TOP, 0.10],
             "rotation": {"euler": [0.0, round(math.radians(MEDIA_YAW), 5), 0.0]},
             "children": []}

    def media_world(p):
        r = rot_y(p, MEDIA_YAW)
        return [0.585 + r[0], BENCH_TOP + r[1], 0.10 + r[2]]

    # --- the canvas, on the bot's left
    # The size is set by the arm, not by taste: the left shoulder is at local
    # x = -0.175 and the hand cannot be further than 0.403 m from it, so a
    # canvas centred at -0.30 cannot be wider than about 0.34 without the
    # strokes at its left edge becoming a hand drawing on air. 0.32 wide means
    # the picture fills its own frame, which reads better at 1080p than a
    # bigger canvas with a smaller drawing floating in it.
    # The board's right edge is kept left of the left shoulder (local x =
    # -0.175). If it crosses that line the board stands between the camera and
    # the whole forearm, and the hand reads as stuck to the board instead of
    # reaching for it.
    CANV_X, CANV_Y, CANV_Z = -0.325, 0.315, 0.200
    CANV_W, CANV_H = 0.290, 0.240
    media["children"].append(rbox("canvas", [CANV_W, CANV_H, 0.014],
                                  [CANV_X, CANV_Y, CANV_Z], CANVAS,
                                  radius=0.008, segments=4))
    media["children"].append(rbox("canvasEdge", [CANV_W + 0.014, CANV_H + 0.014, 0.008],
                                  [CANV_X, CANV_Y, CANV_Z - 0.006], CANVAS_EDGE,
                                  radius=0.007, segments=4))
    # A stand, so the canvas reads as mounted on the desk rather than held in
    # front of the bot's chest. The post is at the far end, behind the drawing
    # plane, so the hand never crosses it.
    # The board stands on a console, not on a stick: a post under a dark
    # rectangle reads as a monitor, and a monitor is not something you draw on
    # with your finger. A low console reads as furniture, and it gives the left
    # side of the desk the same weight as the right.
    media["children"].append(rbox("canvasConsole", [0.320, 0.200, 0.170],
                                  [CANV_X, 0.100, CANV_Z - 0.030], SHELL_DARK,
                                  radius=0.014, segments=4))
    media["children"].append(rbox("canvasLedge", [0.320, 0.016, 0.060],
                                  [CANV_X, 0.205, CANV_Z + 0.010], CANVAS_EDGE,
                                  radius=0.005, segments=3))

    # --- the film gate and the cutter, on the bot's right
    # Dark stock with pale frames, not a pale strip with dark marks: a pale band
    # at bench height is the brightest thing in the lower frame and it reads as
    # a ruler. The frames are what should catch the eye, and they are the only
    # thing on the desk that is allowed to.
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
    # The anvil the blade comes down on. One block under the cut, not a rail
    # across the desk: a bar the width of the strip at bench level reads as the
    # strip's own shadow and adds nothing.
    media["children"].append(rbox("gateAnvil", [0.088, 0.032, 0.044],
                                  [GATE_X, STRIP_Y - 0.042, STRIP_Z], TRIM,
                                  radius=0.008, segments=3))
    # the gate's own console, so the strip is not floating at bench height
    media["children"].append(rbox("gateConsole", [0.360, 0.100, 0.150],
                                  [GATE_X, 0.050, STRIP_Z - 0.020], SHELL_DARK,
                                  radius=0.012, segments=4))
    media["children"].append(rbox("cutFlash", [0.018, STRIP_H + 0.028, 0.018],
                                  [GATE_X, STRIP_Y, STRIP_Z + 0.004], CUTFLASH,
                                  radius=0.006, segments=3))
    # v25: the cutter is 25 % bigger and swings 20 mm further. The critic's
    # note was exact - "the film's biggest contact sound sits on its smallest
    # visible action": a 90 px lever throwing 62 mm, i.e. 22 px, while the
    # wordmark took the centre. The bar is taller, the blade wider, the handle
    # larger, and the rest position is 20 mm higher so the longer throw still
    # lands on the anvil at the same place.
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

    # --- the slide: a deck being laid out, as polylines in canvas space -----
    # v23. What stood here was a landscape - a horizon, two peaks and a sun -
    # and the critic's note on it was exact: "a lit box with a triangle on it".
    # A drawing is a picture of nothing, and at 1:1 the triangle read as an
    # icon. What the bot lays out now is the thing the film says it makes: a
    # title bar, four lines of body copy and a four-bar chart, drawn in the
    # order a slide is built - title, text, then the chart that proves it. The
    # shape is a slide at any distance because a slide is a rectangle of ruled
    # rows with a chart in the corner, and those are the two things the eye
    # picks out first.
    #
    # Canvas space is centred on the canvas, x right, y up. The layout stays
    # inside +-0.128 by +-0.105: the canvas is 0.32 x 0.25, so that leaves a
    # 20 mm margin all round and keeps every stroke inside the arm's reach. A
    # stroke past that is a hand drawing on air, and the build reports it.
    STROKES = []

    def add_stroke(name, pts, t0, t1):
        STROKES.append({"name": name, "pts": pts, "t0": t0, "t1": t1})

    # Drawn right to left on purpose: the next stroke starts at the left edge of
    # the line just finished, so the hand never flies back across the canvas
    # between two strokes. That 0.26 m return in 0.15 s was the 2.5 m/s peak the
    # critic measured on the media arm - it was the *gap* between strokes, not
    # the stroke. The one long travel that cannot be avoided (from the last line
    # of copy across to the chart) gets 0.40 s, which is 1.1 m/s at its fastest
    # against the old 2.5.
    add_stroke("title", [(-0.020, 0.078), (-0.120, 0.078)], 1.00, 1.26)
    add_stroke("copy1", [(-0.040, 0.040), (-0.120, 0.040)], 1.46, 1.66)
    add_stroke("copy2", [(-0.062, 0.004), (-0.120, 0.004)], 1.84, 2.02)
    add_stroke("copy3", [(-0.048, -0.032), (-0.120, -0.032)], 2.20, 2.38)
    add_stroke("copy4", [(-0.070, -0.068), (-0.120, -0.068)], 2.56, 2.70)
    # the chart: a base line and four columns of unequal height, drawn left to
    # right so the bars rise in the direction the eye reads them. It sits in
    # the canvas's lower right but 20 mm off its edge, because the hand passes
    # across that corner while the last bars go in.
    add_stroke("axis", [(0.108, -0.074), (-0.010, -0.074)], 3.10, 3.40)
    add_stroke("bar4", [(0.100, -0.074), (0.100, -0.020)], 3.58, 3.72)
    add_stroke("bar3", [(0.070, -0.074), (0.070, -0.046)], 3.90, 4.02)
    add_stroke("bar2", [(0.040, -0.074), (0.040, 0.004)], 4.20, 4.38)
    add_stroke("bar1", [(0.010, -0.074), (0.010, -0.038)], 4.56, 4.70)

    WIPE = (7.16, 7.66)        # the hand sweeps the finished picture off
    HOLD_END = 6.95            # the hand leaves the picture and waits here
    # Where the hand waits while the picture is on show: under the picture, not
    # on it. Parking it at the picture's edge made it look as if the bot were
    # holding the board by the corner.
    REST_C = (-0.120, -0.100)

    def densify(points, max_len=0.024):
        """Split a polyline so no segment is longer than max_len.

        Long thin cylinders lose shading-normal precision in this engine and the
        frame is refused, so a stroke is many short thick rods, not one long one.
        """
        out = []
        for a, b in zip(points, points[1:]):
            n = max(1, int(math.ceil(math.dist(a, b) / max_len)))
            for k in range(n):
                u0, u1 = k / n, (k + 1) / n
                out.append(([a[0] + (b[0] - a[0]) * u0, a[1] + (b[1] - a[1]) * u0],
                            [a[0] + (b[0] - a[0]) * u1, a[1] + (b[1] - a[1]) * u1]))
        return out

    # 20 mm, not 24: the slide has ten strokes on a 290 mm canvas and at the old
    # weight the rows of copy closed into one block. Thinner lines also let the
    # chart read as four columns instead of as one wedge.
    STROKE_R = 0.010
    SEGMENTS = []

    for st in STROKES:
        segs = densify(st["pts"])
        n = len(segs)
        for k, (a, b) in enumerate(segs):
            # each piece of a stroke appears when the fingertip reaches it
            on = st["t0"] + (st["t1"] - st["t0"]) * (k / max(1, n - 1))
            nm = f"stk_{st['name']}_{k}"
            seg = rod(nm,
                      [CANV_X + a[0], CANV_Y + a[1], CANV_Z + 0.020],
                      [CANV_X + b[0], CANV_Y + b[1], CANV_Z + 0.020],
                      STROKE_R, STROKE, 8)
            seg["scale"] = [1.0, 1.0, 1.0]
            media["children"].append(seg)
            SEGMENTS.append({"name": nm, "mid": (a[0] + b[0]) * 0.5, "on": on})

    def seg_scale(t):
        """Every stroke piece: on as the tip reaches it, off as the hand passes.

        The wipe is ordered by where a piece *is*, not by when it was drawn, so
        the picture goes out along the sweep of the palm instead of fading on
        its own clock. That is the difference between erasing something and
        watching a texture dissolve.
        """
        out = []
        for s in SEGMENTS:
            up = smoothstep(s["on"] - 0.02, s["on"] + 0.05, t)
            x = (s["mid"] + 0.144) / 0.288
            x = max(0.0, min(1.0, x))
            t_off = WIPE[0] + x * (WIPE[1] - WIPE[0])
            off = smoothstep(t_off - 0.04, t_off + 0.06, t)
            out.append(max(0.05, up * (1.0 - off)))
        return out

    # v51: THE DRAWING WAS ON THE WRONG CLOCK, AND THAT IS THE WHOLE OF THE
    # OWNER'S ITEM 1. seg_scale() is written in MODULE time (a stroke is on at
    # m 1.00-4.70, the wipe runs m 7.16-7.66), but the track was sampled with
    # FILM time. Measured on the delivered v49 scene: every stk_* scale track
    # reads 0.05 at every key from 0.0 to 40.0 - the `off` smoothstep at
    # m 7.16-7.66 is past every film time after 7.7, so the whole slide was
    # erased from 7.7 s on, and `up` (on at m 0.98-1.05) drew it during the
    # opening title, when the media station is frozen. Net effect: the canvas
    # is FULL while nobody works at it and EMPTY for the entire 18.50-26.20
    # window - the owner's "empty screen and he just rubs his hand over it".
    # The pen tip and the arm were always on CLK["media"]; only the strokes
    # were not. steps=STEPS, not 220: a 24 mm piece is reached every 0.07 s,
    # so at 5.5 Hz the line grew in four-piece steps.
    for k, s in enumerate(SEGMENTS):
        anim.append(track(s["name"], "scale",
                          (lambda f, t, k=k: [seg_scale(CLK["media"](t))[k]] * 3),
                          duration, steps=STEPS, interp="LINEAR"))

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
        # A cycloid, not 0.55*u + 0.45*smoothstep: the linear term meant the
        # fingertip started the stroke at 55% of its average speed, so every
        # stroke began at its fastest and slowed down (the critic's 2.53 m/s
        # peak on the first frames of `arm_media_-1`). u - sin(2*pi*u)/(2*pi)
        # leaves and arrives at rest and peaks in the middle, and its speed is
        # flat through the body of the stroke, which is how a hand draws.
        return u - math.sin(2.0 * math.pi * u) / (2.0 * math.pi)

    def tip_at(t):
        first = STROKES[0]["pts"][0]
        if t <= STROKES[0]["t0"]:
            return list(first)
        for si, st in enumerate(STROKES):
            if st["t0"] <= t <= st["t1"]:
                return tip_point(st["pts"], draw_p(t, st["t0"], st["t1"]))
            nxt = STROKES[si + 1] if si + 1 < len(STROKES) else None
            if nxt is not None and st["t1"] < t < nxt["t0"]:
                u = smoothstep(st["t1"], nxt["t0"], t)
                a, b = st["pts"][-1], nxt["pts"][0]
                return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]
        last = STROKES[-1]["pts"][-1]
        if t < HOLD_END:
            # the picture is finished: the hand lifts off quickly - it must not
            # sit on the sun it has just drawn, which is what a slow drift did
            u = smoothstep(STROKES[-1]["t1"],
                           min(HOLD_END, STROKES[-1]["t1"] + 0.45), t)
            return [last[0] + (REST_C[0] - last[0]) * u,
                    last[1] + (REST_C[1] - last[1]) * u]
        if t < WIPE[0]:
            # and then it drops to the bottom left, clear of the picture, and
            # comes up to the edge only when it is time to wipe
            u = smoothstep(HOLD_END, WIPE[0], t)
            return [REST_C[0] + (-0.144 - REST_C[0]) * u,
                    REST_C[1] + (-0.020 - REST_C[1]) * u]
        if t <= WIPE[1]:
            # Cycloid, not linear: a linear sweep starts at full speed on the
            # frame the hand leaves the picture and stops dead on the frame it
            # reaches the edge. The stroke fade is ordered by x and the sweep is
            # now non-linear in x, so a stroke can go up to ~3 cm before the
            # fingertip passes it - inside the fade window, and far cheaper than
            # a hand that teleports into motion.
            u = (t - WIPE[0]) / (WIPE[1] - WIPE[0])
            u = u - math.sin(2.0 * math.pi * u) / (2.0 * math.pi)
            return [-0.144 + 0.288 * u, -0.020]
        u = smoothstep(WIPE[1], 7.95, t)
        return [0.144 + (first[0] - 0.144) * u, -0.020 + (first[1] + 0.020) * u]

    # a small bright point at the fingertip, so the stroke has a visible source
    media["children"].append(sphere("penTip", 0.010, [CANV_X, CANV_Y, CANV_Z + 0.022],
                                    STROKE_TIP, segments=10, rings=7))

    def pen_pos(f, t):
        p = tip_at(t)
        return [CANV_X + p[0], CANV_Y + p[1], CANV_Z + 0.010]

    anim.append(track("penTip", "translation",
                      lambda f, t: pen_pos(f, CLK["media"](t)), duration,
                      steps=STEPS, interp="LINEAR"))

    # --- the cutter --------------------------------------------------------
    # 0 = bar up, 1 = bar down on the strip. Down at 5.2, up again at 5.9. The
    # two small dips at 1.7 and 3.5 are the operator testing the blade without
    # cutting: the hand is on the handle for the whole clip, so it has to have
    # something to do that is not the one big beat.
    def bar_down(t):
        # A blade, not a switch. v14 dropped it 0..1 in 0.20 s on a "bite" ease
        # and then held, which is a hand that arrives at full speed and stops
        # dead in one frame - the critic measured 0.72 -> 0.15 -> 0.00 m/s on
        # the frame the bar lands. It now falls over 0.30 s, overshoots by 4%
        # and settles back, so the stop has a stop in it.
        return kf(t, [(0.00, 0.0), (5.10, 0.0), (5.24, 0.55, "in"),
                      (5.40, 1.04, "out3"), (5.50, 0.99),
                      (5.78, 1.00), (6.05, 0.0, "out"), (8.00, 0.0)])

    def bar_test(t):
        """0..1: the two shallow presses before the cut."""
        v = 0.0
        for tc in (1.70, 3.50):
            d = abs(t - tc)
            if d < 0.34:
                v = max(v, 0.22 * (1.0 - (d / 0.34) ** 2))
        return v

    def bar_total(t):
        return min(1.0, bar_down(t) + bar_test(t))

    BAR_TOP, BAR_THROW = 0.252, 0.082

    def bar_pos(f, t):
        d = bar_total(t)
        return [GATE_X, BAR_TOP - BAR_THROW * d, STRIP_Z]

    anim.append(track("cutBar", "translation",
                      lambda f, t: bar_pos(f, CLK["media"](t)), duration,
                      steps=STEPS, interp="LINEAR"))

    def blade_pos(f, t):
        # the blade is the bar's edge, so it travels with it; it used to be a
        # separate static node that the bar slid over, which is why the throw
        # could not be lengthened without opening a gap between them
        d = bar_total(t)
        return [GATE_X, 0.212 - BAR_THROW * d, STRIP_Z]

    anim.append(track("cutBlade", "translation",
                      lambda f, t: blade_pos(f, CLK["media"](t)), duration,
                      steps=STEPS, interp="LINEAR"))

    def handle_pos(f, t):
        d = bar_total(t)
        return [GATE_X, 0.299 - BAR_THROW * d, STRIP_Z]

    anim.append(track("cutHandle", "translation",
                      lambda f, t: handle_pos(f, CLK["media"](t)), duration,
                      steps=STEPS, interp="LINEAR"))

    # the strip parts on the cut and is pulled back together at the end
    def strip_gap(t):
        # v25: 0.078 -> 0.115. The cut's consequence has to be bigger than its
        # cause if the cause is a lever: each piece now slides 32 px apart
        # instead of 22.
        return kf(t, [(0.00, 0.0), (5.32, 0.0), (5.72, 0.115, "out"),
                      (7.10, 0.115), (7.55, 0.0, "settle2"), (8.00, 0.0)])

    def piece_pos(sd):
        def fn(f, t):
            return [GATE_X + 0.5 * STRIP_HALF * sd + sd * strip_gap(t),
                    STRIP_Y, STRIP_Z]
        return fn

    for sd in (-1, 1):
        anim.append(track(f"stripPiece{sd}", "translation",
                          (lambda f, t, g=piece_pos(sd): g(f, CLK["media"](t))),
                          duration, steps=STEPS, interp="LINEAR"))
        for k in range(3):
            def mark_fn(f, t, sd=sd, k=k):
                return [GATE_X + 0.5 * STRIP_HALF * sd + (k - 1) * 0.047
                        + sd * strip_gap(t), STRIP_Y, STRIP_Z + 0.008]
            anim.append(track(f"stripMark{sd}_{k}", "translation",
                              (lambda f, t, g=mark_fn: g(f, CLK["media"](t))),
                              duration, steps=STEPS, interp="LINEAR"))

    def flash_lum(f, t):
        # v23: the blade cut is a prop event, not light, so it has no business
        # flashing inside s5 - the beat the film keeps for the room at night.
        # The cut itself is at clip 5.2, which lands at film 25.2, and the
        # night window is 21.8-25.8: the one flash in the silence was this.
        # It is a material track, so the two states stay geometry-identical and
        # the crossfade is still a light fade.
        d = bar_down(t)
        v = 6.5 * smoothstep(0.45, 0.90, d) * (1.0 - smoothstep(0.96, 1.0, d))
        return v * (0.12 if state == "night" else 1.0)

    anim.append(track_mat("CUTFLASH",
                          lambda f, t: flash_lum(f, CLK["media"](t)), duration,
                          steps=STEPS, interp="LINEAR"))

    # --- the hands ---------------------------------------------------------
    # The left hand draws on the canvas to the bot's left; the right hand works
    # the cutter to its right. Neither crosses the centre line, which is what
    # stops the pair reading as a single crowd of limbs.
    def media_left(t):
        p = tip_at(t)
        # v54: 24 -> 40 mm in front of the board. The forearm ends AT the wrist
        # and its radius is 26 mm, so at 24 mm its end cap sat 9 mm inside the
        # board's face - the arm looked cut off by the board. 40 mm puts the
        # whole forearm in front of it.
        return media_world([CANV_X + p[0], CANV_Y + p[1], CANV_Z + 0.040])

    def media_right(t):
        d = bar_total(t)
        return media_world([GATE_X, 0.299 - BAR_THROW * d + 0.011,
                            STRIP_Z + 0.014])

    def media_grip_l(t):
        # a fingertip on the picture: closed, and it lifts slightly as the hand
        # travels between two strokes
        return 0.90

    def media_grip_r(t):
        return 0.92

    def media_body(t):
        # leans left to draw, stands back to look at the finished picture, leans
        # left again to sweep it off, leans right to work the cutter
        draw = smoothstep(1.00, 1.40, t) * (1.0 - smoothstep(5.40, 5.85, t))
        sweep = smoothstep(6.85, 7.15, t) * (1.0 - smoothstep(7.55, 7.90, t))
        cut = smoothstep(5.05, 5.30, t) * (1.0 - smoothstep(5.95, 6.30, t))
        lean = draw + sweep
        bob = (0.010 * math.sin(2 * math.pi * t / MOD + 2.6)
               - 0.012 * lean - 0.014 * cut + idle(t, 11.7, 2.6))
        pitch = 0.05 * lean + 0.03 * cut
        # the whole trunk turns towards whichever side is being worked, so the
        # two jobs are separated by the body as well as by the arms
        yaw = (math.radians(-5.0) * lean + math.radians(5.0) * cut)
        roll = 0.012 * math.sin(2 * math.pi * t / MOD + 0.3) + 0.6 * idle(t, 11.7, 2.6)
        return bob, pitch, yaw, roll

    def media_look(t):
        # the picture while drawing, the cutter while cutting, and a glance at
        # the finished picture in between
        # v22: the handover is longer and angular. The canvas is on this bot's
        # left and the film gate on its right, 98 deg apart: over the old 0.30 s
        # positional lerp the head crossed that in three samples, the widest of
        # them 1.02 rad (58 deg) in one - a snap, and the head was pinned on its
        # downward clamp for all of it, which compresses the visible motion into
        # the middle of the move.
        cut = smoothstep(4.72, 5.48, t) * (1.0 - smoothstep(5.92, 6.58, t))
        origin = [bases["media"][0], bases["media"][1] + HEAD_Y, bases["media"][2]]
        p = tip_at(t)
        a = media_world([CANV_X + p[0], CANV_Y + p[1], CANV_Z + 0.02])
        b = media_world([GATE_X, STRIP_Y, STRIP_Z + 0.02])
        if cut <= 0.0:
            return a
        return blend_dir(a, b, cut, origin)

    BODY["media"], LOOK["media"] = wt("media", media_body), wtl("media", media_look)
    rig_media_r = ArmRig("media", bases["media"], MEDIA_YAW, 1, duration, steps=STEPS)
    rig_media_l = ArmRig("media", bases["media"], MEDIA_YAW, -1, duration, steps=STEPS)
    rig_media_r.run(wt("media", media_right), wt("media", media_body),
                    wt("media", media_grip_r), WRIST_ACROSS)
    rig_media_l.run(wt("media", media_left), wt("media", media_body),
                    wt("media", media_grip_l), WRIST_ACROSS)
    nodes.append(rig_media_r.node)
    nodes.append(rig_media_l.node)
    anim.extend(rig_media_r.tracks)
    anim.extend(rig_media_l.tracks)
    place("media", media_start)

    # ---- other services ---------------------------------------------------
    net_start = mark()
    # The bot does not hang beams: it makes connections. Each hand winds back,
    # thrusts towards a node, and the link grows out of the hand that is
    # pointing at it; a packet runs out along the beam, the node comes online,
    # then the beam retracts and that hand goes for the next node. The two
    # hands work in alternation, so two connections are often live at once.
    NET_X, NET_YAW = 1.75, yaws["net"]
    net = {"type": "node", "name": "netProp",
           "translation": [NET_X, BENCH_TOP, 0.10],
           "rotation": {"euler": [0.0, round(math.radians(NET_YAW), 5), 0.0]},
           "children": []}
    # v32: the three service nodes are GONE, and so is the top node they used to
    # feed. The owner's note is that the point the connections radiated from no
    # longer means anything: the fifth worker is the junction now, and this
    # station's job is to hook the row into the network that is already out
    # there. So its wires run out to the stars on the far wall.
    #
    # This is the one worker whose whole silhouette IS its connections, so the
    # destination had to be real geometry and not an effect: six small emissive
    # spheres at 9-15 m, one per link, placed per layout so they stay inside
    # both frames (landscape x 1354-1793, portrait x 826-1040 - measured with
    # frame_probe, not guessed). A star stays lit after its link is made, so by
    # the end of the plate the bot has connected six of them: that is the
    # station's arc, where v31 had three identical gestures per eight seconds.
    # ---- v54: THE PATCH BAY. THE CABLE IS IN HIS HANDS. -------------------
    # The owner, this round: "к заднему правому роботу добавили какой-то кабель
    # но блять не в руки, он как слабоумный стоит сзади руками машет хотя вся
    # его суть в том чтобы он этими руками налаживал связи/интеграции/
    # подключения". All three parts of that are true of v53:
    #   - he stood with his back half to the lens and raised one arm at stars
    #     9-15 m away for six seconds of s4 (the "bundle"): waving, literally;
    #   - the only cable on him was a jumper from his OWN CHEST to a panel on
    #     the bench - attached to his body, held by nothing;
    #   - so his hands did no work at all, while the station's whole meaning is
    #     that this worker is the one who connects things.
    #
    # What stands here now is a PATCH BAY, and the cords are IN HIS HANDS:
    #   netPanel        a console in front of him, 0.28 x 0.085 x 0.10 m, with a
    #                   lit seam along its front edge
    #   netPort0..3     four sockets on its top, 67 mm apart, each with a collar
    #   netPostL/R      a post at each end, 0.12 m tall, two cords hanging off
    #                   each one - a cord is parked there until a hand takes it
    #   netCord{0..3}   six short rods per cord (33 mm each: a longer, thinner
    #                   cylinder loses shading-normal precision and the engine
    #                   refuses the frame), re-solved every frame between the
    #                   post it hangs from and the plug in the hand
    #   netPlug{0..3}   the plug, and the lit collar that makes it a thing
    #
    # The act, in plate seconds: the right hand takes a cord at 16.55 and seats
    # it at 17.30, takes another at 19.15 and seats it at 19.90; the left hand
    # does 17.85 -> 18.60 and, in the night window, 23.45 -> 24.20. Each seating
    # lights its socket (and it STAYS lit) and brings up the star that socket is
    # wired to. By 24.2 four cords hang across the console and the panel is the
    # picture of a system that is patched in - which is the station's product.
    #
    # The plug's position IS the hand's target minus the grip offset, so a cord
    # can never leave the hand that carries it: there is one function for both
    # (cord_plug) and the arm is solved from it. Every millimetre of cable is
    # inside the station's own 0.4 m; nothing crosses the sky.
    NET_PANEL = [0.0, 0.0425, 0.195]
    NET_PORT_X = (0.100, 0.033, -0.033, -0.100)
    NET_PORT_Z = 0.205
    NET_PORT_TOP = 0.099          # the lens's top face
    NET_PLUG_Y = 0.115            # a plug seated on a port
    NET_PALM_UP = 0.052           # the palm rides this far above the plug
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
        net["children"].append(disc(f"netPort{_i}", 0.018, 0.007,
                                    [_x, 0.096, NET_PORT_Z], f"NET_PORT{_i}",
                                    axis="y", segments=18))
    NET_POST = {}
    for _sd, _nm in ((-1, "L"), (1, "R")):
        NET_POST[_nm] = [0.155 * _sd, 0.060, 0.195]
        net["children"].append(rbox(f"netPost{_nm}", [0.020, 0.120, 0.100],
                                    NET_POST[_nm], SHELL_DARK, radius=0.006,
                                    segments=3))
    # THE CORDS. Four, two off each post. A cord is a chain of six short rods
    # re-solved every frame between the post it hangs from and the plug that is
    # in a hand (or seated in a socket). Its plug is a node with its own
    # translation track, so the lit collar rides with it.
    NET_CORD_N = 6
    NET_CORD_R = 0.013
    NET_CORDS = [
        # side, anchor, park, port index, take, seat
        (1, [0.155, 0.118, 0.165], [0.185, 0.070, 0.165], 0, 16.55, 17.30),
        (-1, [-0.155, 0.118, 0.165], [-0.185, 0.070, 0.165], 2, 17.85, 18.60),
        (1, [0.155, 0.118, 0.225], [0.185, 0.070, 0.225], 1, 19.15, 19.90),
        (-1, [-0.155, 0.118, 0.225], [-0.185, 0.070, 0.225], 3, 23.45, 24.20),
    ]

    def net_port_pos(i):
        return [NET_PORT_X[i], NET_PLUG_Y, NET_PORT_Z]

    def cord_plug(ci, t):
        """Station-local centre of cord ci's plug: parked, carried, or seated.

        ONE function for the plug and for the hand that holds it - the arm's
        target is this plus NET_PALM_UP - so the plug cannot leave the hand and
        the hand cannot leave the plug. The carry is C1 through four keys:
        lift it clear of the post, carry it across, come down onto the socket,
        press home. The last 90 ms is the press, which is also the anticipation
        the next move starts from.
        """
        _side, _anch, park, pi, take, seat = NET_CORDS[ci]
        port = net_port_pos(pi)
        if t <= take:
            return list(park)
        if t >= seat:
            return list(port)
        lift = [park[0], park[1] + 0.075, park[2]]
        # the carry arcs HIGH over the console: 145 mm above the panel's top at
        # its peak, so the move is a move and not a shuffle. At the station's own
        # distance that is 30 px of travel up and down the frame, which is what
        # makes the act readable at 1:1.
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
        # the cord leaves the plug through its inboard face, so it never runs
        # through the palm that is holding the plug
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
        return mid, quat_from_y([b[k] - a[k] for k in range(3)]), max(1e-4, L)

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
        records what the bot has connected, the way the stars do."""
        _t0 = [c[5] for c in NET_CORDS if c[3] == i][0]

        def fn(f, t):
            return 0.07 + 0.85 * smoothstep(_t0 - 0.04, _t0 + 0.16, t)
        return fn

    # The four seatings, and the star each one brings up. Authored in plate
    # seconds, and read by the plugs, the hands and the lights from the same
    # table (NET_CORDS), so the schedule cannot drift between them.
    NET_SEAT = [c[5] for c in NET_CORDS]           # 17.30 18.60 19.90 24.20
    NET_STAR = (2, 0, 4, 6)                        # socket i -> the star it feeds
    # Where a hand waits when it is not on a cord: on the console's edge, palm
    # down, fingers hanging over the front - a worker's hand at rest on the job,
    # not an arm hanging in the air.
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
        # It leans over the console while a hand is carrying a cord, and stands
        # back between the beats. v54: the lean follows the CARRY, not a raised
        # arm - the body is doing what the hands are doing.
        live = 0.0
        for (_side, _anch, _park, _pi, take, seat) in NET_CORDS:
            live = max(live, smoothstep(take - 0.45, take - 0.05, t)
                       * (1.0 - smoothstep(seat + 0.05, seat + 0.55, t)))
        bob = (0.010 * math.sin(2 * math.pi * t / 12.9 + 1.9) - 0.016 * live
               + idle(t, 8.3, 3.9))
        pitch = 0.07 * live
        yaw = math.radians(3.0) * live
        roll = (0.012 * math.sin(2 * math.pi * t / 15.1 + 0.9)
                + 0.6 * idle(t, 8.3, 3.9))
        return bob, pitch, yaw, roll

    def arc_path(side, p_from, p_to, t_from, t_to, n=4, bulge=0.05):
        """Waypoints on the arc from p_from to p_to around the shoulder.

        v44: THE HAND WENT THROUGH THE SHOULDER. The aim pose of every link is
        on the far side of the body from the rest pose - the arm points up and
        away from the camera at a star, and rests up and toward it - and the
        straight line between the two passes within 23 mm of the shoulder.
        Measured on the v43 scene with the solve instrumented, the left hand's
        target at 25.90 sits 0.023 m from its own shoulder (aim 0.352 m one way,
        rest 0.490 m the other): the arm folds completely, the upper arm passes
        vertical, the euler that aims it is singular there, and the track flips
        3.0 rad in one frame - the 5.13 m/s hand the critique has named three
        rounds running.

        The fix is in the path, not in the solve: the hand swings AROUND the
        shoulder at a constant radius instead of through it, which is also what
        an arm does. n-1 waypoints, slerped in direction and evenly spaced in
        time, so the speed through the arc is even - one midpoint key produced a
        4.12 -> 1.84 -> 3.16 m/s hitch at 24.0, which is the "stops and starts"
        R11 forbids, moved rather than fixed.
        """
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
            return []          # nearly straight: no arc, no waypoints
        out = []
        for k in range(1, n):
            s = k / float(n)
            # slerp between the two directions
            if ang < 1e-3:
                d = u1
            else:
                sa, sb = math.sin((1.0 - s) * ang), math.sin(s * ang)
                d = [(sa * u1[j] + sb * u2[j]) / math.sin(ang) for j in range(3)]
            dn = math.sqrt(sum(c * c for c in d)) or 1e-9
            d = [c / dn for c in d]
            r = min((r1 + (r2 - r1) * s) + bulge * math.sin(math.pi * s),
                    0.395)   # the arm is 0.4026 m: a waypoint past that
                             # is a target the solve cannot reach
            out.append((t_from + (t_to - t_from) * s,
                        [sh[j] + d[j] * r for j in range(3)]))
        return out

    def net_hand_path(side):
        """One hand's key list, in plate seconds: rest, anticipate, take the
        plug, carry it, seat it, let go.

        The carry keys are cord_plug() read at the same instants the plug itself
        uses, so hand and plug are one object by construction: there is no
        second path that could disagree with the first. The rest pose is a hand
        lying on the console's edge, so a hand that is not working is a worker
        waiting with his hand on the job - not an arm hanging in the air.
        """
        rest = net_world_rest(side)
        keys = [(0.0, rest)]

        def up(p):
            return [p[0], p[1] + NET_PALM_UP, p[2]]

        for ci, (sd, _anch, _park, _pi, take, seat) in enumerate(NET_CORDS):
            if sd != side:
                continue
            park_w = net_world(up(cord_plug(ci, take)))
            lift_w = net_world(up(cord_plug(ci, take + 0.20)))
            mid_w = net_world(up(cord_plug(ci, take + 0.46)))
            over_w = net_world(up(cord_plug(ci, seat - 0.09)))
            seat_w = net_world(up(cord_plug(ci, seat)))
            # anticipation: the hand rises 22 mm off the rest before it goes
            # anywhere, then comes down onto the plug from above
            keys.append((take - 0.70, rest))
            keys.append((take - 0.50, [rest[0], rest[1] + 0.022, rest[2]]))
            keys.append((take - 0.12, [park_w[0], park_w[1] + 0.028, park_w[2]]))
            keys.append((take, park_w))
            keys.append((take + 0.20, lift_w))
            keys.append((take + 0.46, mid_w))
            keys.append((seat - 0.09, over_w))
            keys.append((seat, seat_w))
            # let go: the hand lifts clear and settles back onto the console
            # with a 6 % overshoot past the rest pose - a body releases, the arm
            # carries on a little, then it comes to rest
            rel = [rest[i] - seat_w[i] for i in range(3)]
            keys.append((seat + 0.18, [seat_w[0], seat_w[1] + 0.034,
                                       seat_w[2] - 0.010]))
            keys.append((seat + 0.50, [rest[i] + rel[i] * 0.06 for i in range(3)]))
            keys.append((seat + 0.72, rest))
        keys.append((duration, rest))
        keys.sort(key=lambda k: k[0])
        return keys

    def net_target_hand(t):
        # The bot watches what its hands are doing, and the row beyond it.
        #
        # v54: it no longer looks at a star. Through v53 the head turned to a
        # point 9-15 m away and up for every "link" - and since the hand was
        # pointing at the sky, the bot spent the whole of s4 with its face
        # lifted away from the camera, which is half of why the owner read it as
        # "stands at the back waving". A worker plugging a patch bay looks DOWN
        # at the socket in his hand.
        base = [NET_X - 0.05, BENCH_TOP + 0.62, 0.10 + 0.55]
        origin = [bases["net"][0], bases["net"][1] + HEAD_Y, bases["net"][2]]
        for ci, (side, _anch, _park, _pi, take, seat) in enumerate(NET_CORDS):
            if take - 0.45 <= t <= seat + 0.45:
                p = blend_dir(base, net_world(cord_plug(ci, t)),
                              smoothstep(take - 0.45, take - 0.02, t), origin)
                p = blend_dir(p, base,
                              smoothstep(seat + 0.05, seat + 0.45, t), origin)
                return p
        return base

    BODY["net"], LOOK["net"] = net_body, net_target_hand

    rig_net = {}
    for side in (-1, 1):
        keys = net_hand_path(side)

        def tgt_fn(t, keys=keys):
            # kf_c1: continuous velocity through every key, so the hand does not
            # stop dead at the top of the carry. The declared stops are the rest
            # pose and the seated plug, and they are stops because the keys
            # repeat there, not because each segment is eased on its own.
            return kf_c1(t, keys, duration=duration)

        def grip_fn(t, side=side):
            # half-closed at rest; closed on the plug for the whole carry, so
            # the fingers are on it from the frame it is picked up to the frame
            # it is pressed home
            g = 0.20
            for sd, _anch, _park, _pi, take, seat in NET_CORDS:
                if sd != side:
                    continue
                if take - 0.10 <= t <= seat + 0.22:
                    g = 0.90
            return g

        rig = ArmRig("net", bases["net"], NET_YAW, side, duration, steps=STEPS)
        rig.run(tgt_fn, net_body, grip_fn)
        rig_net[side] = rig
        nodes.append(rig.node)
        anim.extend(rig.tracks)

    # ---- the connection, drawn --------------------------------------------
    # v54: NOTHING IS DRAWN. Through v53 this block built the beam that grew out
    # of the hand towards a star, and the four "links" of the station's arc were
    # that beam; the owner's note this round ("он как слабоумный стоит сзади
    # руками машет") is about exactly that gesture - an arm raised at the sky
    # with a hair coming out of it. The connection is now a cord that is in his
    # hand, and what the eye reads as the result is the socket coming on and the
    # star it feeds. draw_frac/wire_scale have nothing left to build.

    # ---- the consequence: the sockets and the stars ------------------------
    # v54: there is no drawn wire anywhere in this station any more, so the
    # lights carry the whole of "a connection was made". A socket comes on as
    # its plug is pressed home and STAYS on (the panel records what has been
    # patched); the star that socket feeds flashes on the same frame and then
    # settles brighter than it was. Four seatings, four sockets, four stars, and
    # each one is one frame behind a hand that is in the shot.
    def star_lum(ni):
        # the seatings that light this star (there is at most one)
        deps = [NET_SEAT[i] for i, s in enumerate(NET_STAR) if s == ni]

        def fn(f, t):
            # v35: a star is 2-3 px and its state change is a brightness, not a
            # bead. Quiet idle, one flash on contact, a settled level after.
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

    # The stars are world geometry, not part of the station block: they are the
    # background the bot connects INTO, so they must not move with it. Small and
    # bright rather than large and dim - at 9-15 m a 0.024 m sphere is 4-7 px
    # and the bloom is what makes it read as a star instead of a speck.
    #
    # v36: the star a WIRE ENDS ON is bigger than a background star, and it has
    # to be. v35's 2-4 px star is invisible at 1080p, so the critique read the
    # end of every cable as a hair that stops on nothing - "it reads as a scratch
    # on the lens". The six the bot connects to (2, and 6-8) are 0.011-0.014 m,
    # i.e. 3-4 px with a visible core, and they light up when the wire lands.
    STAR_MATS = []
    for i, tp in enumerate(STARS):
        m = emissive([1.0, 0.90, 0.72], 0.9, base=[0.02, 0.02, 0.02],
                     roughness=0.25)
        STAR_MATS.append(m)
        # v37, the critique's last smaller 3D item: "the wires at 3.40 / 7.60 /
        # 24.20 / 30.60 still end on 1-2 px points". They ended there because
        # only the six stars v36 touched were enlarged. Every star now gets the
        # radius that makes it 5.5-6 px at its own distance, so a wire can end
        # on any of them and land on a light. A star is a fixed apparent size in
        # a picture, not a fixed radius in a room.
        dist = math.dist([LAY["camera"]["pos"][0], LAY["camera"]["pos"][1],
                          LAY["camera"]["pos"][2]], tp)
        nodes.append(sphere(f"star{i}", round(0.00108 * dist, 5),
                            tp, f"STAR{i}", 12, 8))


    # ---- the mark: the letters themselves, as neon -------------------------
    # No block, no plate, no frame. The owner does not want a rectangle up
    # there at all, so what is left is the wordmark, drawn as tubing: the "m"
    # is one polyline bent into two arches, the "b" a straight stem and a torus
    # bowl. A round cross-section is what makes it read as a lamp rather than
    # as cut vinyl, and it is much closer to the real logo than v7's three
    # stems under a bar.
    #
    # Every tube is a chain of short rods, never one long one: a long thin
    # cylinder loses shading-normal precision and the frame is refused.
    MB_TUBE = MARK_TUBE_R      # tube radius
    MB_XH = 0.235              # x-height
    MB_ASC = 0.330             # ascender
    MB_Y0 = mark_y - 0.165     # the baseline, so the pair straddles mark_y

    def arc_pts(cx, cy, r, a0, a1, n=18):
        return [(cx + r * math.cos(a0 + (a1 - a0) * k / n),
                 cy + r * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]

    def tube(name, pts, x0):
        """A bent neon tube: a polyline of short thick rods in the mark's plane."""
        g = {"type": "node", "name": name, "children": []}
        # consecutive duplicates come from the arcs sharing their end points
        # with the stems; a zero-length rod is not a degenerate tube, it is a
        # refused frame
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

    # The "m": up the left stem, over one arch, straight into the second arch,
    # down the right stem - one continuous run of tubing, the way a sign is
    # actually bent - plus the middle stem that hangs off the valley.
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

    # The "b": a stem to the ascender, and a bowl whose outer edge is the
    # x-height and whose bottom sits on the baseline.
    b_r = 0.095
    b_x = m_right + 0.042
    b_stem_x = b_x + MB_TUBE
    b_bowl_cy = MB_XH - MB_TUBE - b_r
    b_run = [(b_stem_x, 0.0), (b_stem_x, MB_ASC)]

    # The pair is centred on MARK_X, then nudged 10 mm right: the "b" is the
    # narrower letter, so a geometrically centred pair reads as sitting left.
    MB_X0 = MARK_X - (b_x + 2 * b_r + MB_TUBE) * 0.5 + 0.010
    if MARK_STYLE == "slab":
        # v7's letterform with the block removed, for comparison only: three
        # stems under a bar, and a ring for the bowl. Flat faces, no bend.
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

    # R10 of the brief: one logo per frame. The HTML wordmark sits in the top
    # band of every scene, so the baked letterform goes - it doubled the logo
    # and it sat inside the caption band in both cuts. What is left is the
    # core the film's own copy talks about: a small lamp with an orbit ring,
    # and the drawn connection terminates on it. The letterform is kept behind
    # MARK_STYLE so the v8-v12 stills can still be reproduced.
    if MARK_STYLE == "none":
        # v32: the top node is gone. The owner's note is precise about what he
        # means - not "the lamp looks bad" but "the point the connections and
        # effects radiate from no longer means anything". That point is this
        # object: the lamp, its two rings and the glow that made it a source.
        # The junction moves into the fifth worker (see the assistant block),
        # the top of the frame is left empty for the titles, and the light it
        # used to throw is replaced by `backWash` below, so the room does not go
        # dark when the object leaves.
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

    # A lamp with no light in the room is a bright decal. This throws the
    # letters' colour onto the far wall behind them, so the mark reads as a
    # source and its brightness is visible in the frame and not only in its own
    # pixels.
    if MARK_STYLE != "none":
        nodes.append({"type": "light", "name": "markGlow", "shape": "rectangle",
                      "translation": [MARK_X, mark_y, MARK_Z - 0.10],
                      "target": [MARK_X, mark_y - 0.05, MARK_Z - 3.0],
                      "energy": 70.0, "size": 0.55,
                      "color": VIOLET if MARK_STYLE == "core" else TEAL})
    else:
        # What the core's light was doing, done without a source in frame: a
        # wide, soft violet wash on the far wall behind the row. It keeps the
        # depth the room had (the wall is the only surface far enough back to
        # hold a colour) and it throws nothing on the workers' faces, because it
        # is aimed away from them. Measured against v31 at the same frame: the
        # mean luma is within 1.5 units and the wall band within 3.
        nodes.append({"type": "light", "name": "backWash", "shape": "rectangle",
                      "translation": [0.0, 1.85, -5.05],
                      "target": [0.0, 1.80, -7.20],
                      "energy": 62.0, "size": 2.90, "color": VIOLET})

    # ---- the packets: the only thing that crosses the gap ------------------
    # No wires. A packet is a bright head with a short tapering tail; it is
    # scaled up out of nothing as it leaves and back to nothing as it lands, so
    # the space between the mark and the row is empty between flights. Each
    # direction is its own node because the tail is baked into the node's
    # rotation - a straight flight does not need to be re-aimed per frame.
    # v32: 120 keys over 8 s was 15 Hz; over 40 s it is 3 Hz, and a packet that
    # crosses the bench in 0.5 s gets one and a half samples - it teleported.
    # The flights are now sampled at the render's own frame rate like everything
    # else.
    FLIGHT_STEPS = STEPS

    def flight(name, p0, p1, t0, t1, arc=0.0):
        nodes.append(signal(name, p0, p1))

        def pos(f, t, p0=p0, p1=p1, t0=t0, t1=t1, arc=arc):
            # After it lands the packet is snapped back to its origin. It is
            # scaled to a thousandth of itself by then, so nothing is visible -
            # but the track has to end where it started or the loop steps.
            if t <= t0 or t >= t1 + 0.05:
                u = 0.0
            else:
                u = min(1.0, (t - t0) / (t1 - t0))
            # it leaves hard and lands soft, so a packet reads as dispatched
            # rather than as drifting past
            u = 0.35 * u + 0.65 * (u * u * (3.0 - 2.0 * u))
            p = [p0[i] + (p1[i] - p0[i]) * u for i in range(3)]
            # a shallow arc, so a packet crossing the bench reads as something
            # thrown and caught rather than as a dot on a rail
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

    # One round trip per station, staggered left to right: the mark sends work
    # down, the station sends its result back. The last one is home by 7.6 s,
    # so the frame is quiet at the loop point.
    #
    # v23: the feeds are TRIMMED, not deleted. A straight line from the core to
    # a station is 3.4 m long and crosses the whole empty upper half; the critic
    # read those crossings twice - first as shooting stars, then as dirt on the
    # lens - and the brief keeps that half empty for the titles. So each feed
    # now ignites just under the band (FEED_CUT_Y) and falls onto its worker
    # (FEED_END_Y): the event, its direction and its sound survive, and nothing
    # crosses y 366-516 any more. The core still flares at every dispatch, so
    # the row is still fed by the mark and not by the sky.
    # v32: the packets start at the FIFTH WORKER, not in the sky. With the top
    # node gone he is the junction the owner asked for: the film's window talks
    # to him, he hands the work down the row, and the results come back to him.
    # Nothing crosses the upper half any more, so the title band stays empty
    # without the trimming v23 had to do to the old feeds.
    HUB_P = LAY["assist"]["pos"]

    def hub_point(kind):
        # v51: beside the SHOULDER, not beside the belly.
        #
        # The owner's item 2: "messages should not go somewhere into his belly".
        # They did. At 0.30 m from his centre line on a 1.42x body (half-width
        # 0.241 m) the packet appeared and vanished 6 cm off the shell, at
        # y = BENCH_TOP + 0.40 - which is the chest plate's own height, the row
        # the glowing strip sits on. A bright dot that materialises and dies
        # there reads as a message going into him, and the strip flashing at the
        # same instant (removed, see the assistant block) completed the read.
        #
        # Now: 0.50 m out (0.26 m of clear air past the shell) and at
        # BENCH_TOP + 0.50, which is the neck - above the chest plate, level with
        # the shoulder pads. The flight still starts and ends at the fifth
        # worker, so the row is still fed by him and not by the sky, but nothing
        # crosses his body on the way in or out.
        px = PLACED[kind][0]
        side = -1.0 if px < HUB_P[0] else 1.0
        return [HUB_P[0] + side * 0.30, BENCH_TOP + 0.78, HUB_P[2] + 0.02]

    def station_point(kind):
        px, py, pz = PLACED[kind]
        return [px, py + 0.30, pz + 0.22]

    # (station, dispatch window, return window) on the plate clock. The
    # dispatches sit inside the hero's own gestures - the two sweeps in s2, the
    # three after the chips land in s4, and the two in s6 - so the packet is the
    # hand's consequence and not an independent event.
    # v60: ONE DIRECTION. Through v59 every entry here was a round trip: the
    # mark sent work down to a station and the station sent its result back, so
    # a dot flew at a worker twice a beat. The owner's round reverses that - the
    # agents send to the main one and he sends it up - so the hero->station leg
    # is gone everywhere in the plate, and what is left is the station->hero
    # half: the workers handing their results up the row. The s4 beat has real
    # objects instead (see S4_PLAN), so its three entries are gone entirely.
    FEED_PLAN = [("media", 6.30, 6.75),
                 ("docs", 7.20, 7.65),
                 ("code", 9.10, 9.55),
                 ("net", 28.05, 28.50),
                 ("docs", 31.05, 31.50)]
    for i, (kind, u0, u1) in enumerate(FEED_PLAN):
        _arcu = LAY.get("feed_arc_up", 0.075)
        flight(f"feedUp_{i}", station_point(kind), hub_point(kind),
               u0, u1, arc=_arcu)

    # v48: the spark that used to run out along each wire is gone with the wire.
    # A dot crossing 2-3 m of empty sky is a shooting star, not a connection -
    # v41 already had to defend against that reading - and with no line under it
    # there is nothing left to say it is a signal. The connection is the star
    # coming on (star_lum) at the frame the hand lands.

    # The "brightness of the hub IS the state of the system" idea survives, but
    # the hub is now a body: the fifth worker's chest strip and shoulder lamps
    # pulse when a chip lands in his hand and when a result comes back to him
    # (see GRIP_EVENTS and PULSE_EVENTS in the assistant block). The old
    # HUB_MARK / CORE_LAMP / markGlow tracks are gone with the object they lit.


    # ---- dust drifting in the air, in three depth layers ------------------
    # There is no participating media in this build, so depth is carried by
    # parallax and by focus: a near layer that blurs, a mid layer around the
    # bench and a far layer that only just reads. Each layer drifts at its own
    # rate, which is what makes the air between the bots feel occupied.
    #
    # v22: dimmer and thinner. The critic read the v21 field as "dirt on the
    # lens, not atmosphere", and they were right - the motes land as short
    # dashes, not as bokeh, because a defocused emissive sphere in this engine
    # is a smeared blob and at 1.5x the density of v20 there were enough of them
    # in the empty upper half to read as a dirty frame rather than as air. The
    # count is down by a third, the radii are smaller, and the emission is down
    # from 0.50 to 0.32, so what is left sits under the threshold at which the
    # eye names it an object.
    dust = {"type": "node", "name": "dust", "children": []}
    for i in range(30):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(1.2, 7.5)
        y = rnd.uniform(BENCH_TOP + 0.1, 2.9)
        dust["children"].append(sphere(
            f"du{i}", rnd.uniform(0.004, 0.008),
            [r * math.cos(a), y, 0.5 + r * math.sin(a) * 0.55],
            DUST, segments=8, rings=5))
    # a mid layer, sitting between the row and the wall
    for i in range(22):
        x = rnd.uniform(-6.5, 6.5)
        y = rnd.uniform(BENCH_TOP + 0.2, 2.6)
        dust["children"].append(sphere(
            f"dm{i}", rnd.uniform(0.005, 0.010), [x, y, rnd.uniform(-2.4, -0.6)],
            DUST, segments=8, rings=5))
    nodes.append(dust)
    anim.append(bob("dust", [0.0, 0.0, 0.0], 0.06, 0.0, duration, steps=32))

    # A near layer would put motes in front of the row, but at this scale an
    # emissive sphere that close reads as a floating bubble rather than as a
    # mote in the air (a known limit of the engine), so the foreground is left
    # empty and the depth is carried by the mid and far layers instead.


    # ---- far specks and two out-of-focus foreground blobs ----------------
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

    # A backdrop wall far behind the row: it catches the rim light, which is
    # what gives the picture a gradient behind the bots instead of a flat void.
    nodes.append(rbox("wall", [26.0, 12.0, 0.30], [0.0, 1.60, -6.60],
                      WALL, radius=0.05, segments=4))

    # ---- lights -----------------------------------------------------------
    nodes.append({"type": "light", "name": "world", "shape": "environment",
                  "energy": 1.0, "color": [0.026, 0.040, 0.056]})
    # R18, as a light and not as a grade. v13's "warm key" was a red gain in the
    # compositor, and the critic measured it: 0.0% warm pixels, mean RGB 30/39/51.
    # The key is now actually amber and the fill stays teal, so the two sides of
    # every bot carry different colours and the row stops reading as one teal
    # wash. Energy is up because a warm tint costs luminance.
    nodes.append({"type": "light", "name": "key", "shape": "rectangle",
                  "translation": [-3.6, 2.9, 4.0], "target": [0, 0.1, 0],
                  "energy": 1900.0, "size": 4.4,
                  "color": [1.00, 0.60, 0.30]})
    # The violet rim is the other half of the contrast, but at 2400 it drew a
    # bright outline round every silhouette - the critic's "sticker outline".
    # Narrower and dimmer: it now separates the bots from the wall without
    # drawing round them.
    # v24: it also put a 244-luma mirror image of itself on the bench at the
    # media end - 0.6% of the frame clipped, and the brightest thing in the
    # lower third was an empty patch of floor. A 1.5 m source at 1.6 m is a hard
    # specular; at 2.8 m from 2.4 m up the same energy spreads into a wash and
    # the peak falls under the clip point (measured: 0.61% -> <0.1%, mean 0.22
    # -> 0.21). The silhouette separation is unchanged - it is the same light.
    # v29: the rim is a MIRRORED PAIR, and that is the whole of the critic's
    # second fault. The film flips the plate at every cut (scaleX(-1) on s2/s4/s6,
    # protected - it is what broke the replay), so anything in the room that is
    # not left-right symmetric teleports at each cut. The violet rim stood at
    # x +2.4 and 1450 W, and its reflection in the glossy bench was the bright
    # violet pool in the bottom-right corner: measured on the delivered v28 plate,
    # that corner read RGB (77,84,103) against (75,86,84) at the other, and the
    # flip moved it across the frame four times in 33 s. Two rims at 450 W each
    # put the same violet in both corners, so the mirror has nothing to swap.
    # The total energy drops from 1450 to 900 and the bench band's mean luma is
    # unchanged (79.0 before, 78.2 after, 960x540 previs, same frame).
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
    # A second rim from the left, cool and weak: one rim light makes a row of
    # identical silhouettes, two give the row some separation.
    # v35: a MIRRORED PAIR, for the same reason the violet rim became one in
    # v29. With a single cool rim at x -5.2 the bench's reflection of it pooled
    # at the bottom-LEFT corner and nowhere else - the critique measured "a teal
    # vertical band on the left edge that no other edge has, reads as a light
    # leak", and it is not the compositor: setting this light to 0 W drops that
    # corner from RGB (79,153,138) to (32,34,46) and moves nothing else. The
    # plate is flipped at every cut, so a corner that is lit on one side and
    # dark on the other is a light signature that teleports. Two at 330 W put
    # the same teal in both corners; total energy is 660 against 620.
    #
    # v36: and the pair is now OUT OF FRAME. The critique measured a bright teal
    # band at the right edge (x 1880-1920, y 850-1080 at 6.5, "the loudest thing
    # at the frame's border") and it is not the compositor: setting rimLeftR to
    # 0 W drops that band from RGB (172,216,205) to (26,31,38) and moves nothing
    # else. The light itself is a one-sided 2.2 m rectangle standing at x +5.2,
    # z -4.2, and at that depth the frame's right edge is x 4.34 - its near
    # corner sat 0.24 m inside the picture, and its bloom is what the eye found.
    # At x +-6.6 and 1.45 m up it is 1.3 m clear of the edge at every frame of
    # the drift, and its reflection lands outside the bench the camera sees.
    # Energy 330 -> 430 and size 2.2 -> 1.8: the same rim on the bots' shoulders
    # from further away, with a tighter source so the falloff still reads.
    for side in (-1, 1):
        nodes.append({"type": "light", "name": "rimLeft" if side < 0 else "rimLeftR",
                      "shape": "rectangle",
                      "translation": [6.6 * side, 1.45, -4.8], "target": [0, 0.3, 0],
                      "energy": 430.0, "size": 1.8, "color": TEAL})
    # One practical per station: it is what gives the bench coloured pools
    # instead of a single flat wash.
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
    # v24: a pool of light on the bench under each station, and the reason is
    # R15 rather than prettiness. A contact shadow needs something to darken:
    # at the documents end the bench's own luma was 40-60 before this pass, so
    # the patch under the paper stack was killing a reflection that was not
    # there and the props read as floating on black. These are low, tight and
    # aimed straight down, so they lift the bench and almost nothing else -
    # mean frame luma is unchanged at 0.21.
    #
    # v29: FOUR pools in two mirrored pairs, one colour and one energy, instead
    # of an amber one under documents and a teal one under code. That is the
    # critic's "two identical pools": with the flip at every cut, an asymmetric
    # pair is a light signature that teleports, and the amber pool was half of
    # it. Each station keeps a pool of its own, so R15 still has a lit bench to
    # darken under every prop.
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
    # A warm pool low on the far wall, behind the documents end. R18 asks for one
    # warm source against the cool fill; a key that only reaches the bots leaves
    # the *room* one cold family, which is what the critic measured as
    # whole-frame R-B of -10..-15 while the bots' own crop was 17% warm. This
    # light is the room's warm half: dim, wide, and aimed at bench height so it
    # never reaches the empty upper half the titles use.
    # v29: and its twin at the other end. One warm pool on one wall is the same
    # fault as the violet pool: the flip moves it. Two at 60 W each keep the
    # room's warm family (R18) and make it symmetric, so a cut changes the
    # position of nothing.
    for side in (-1, 1):
        nodes.append({"type": "light", "name": "wallWarm" if side < 0 else "wallWarmR",
                      "shape": "rectangle",
                      "translation": [2.3 * side, 0.62, -4.0],
                      "target": [2.3 * side, 0.55, -6.6],
                      "energy": 60.0, "size": 1.7, "color": [1.00, 0.56, 0.28]})
    # A layout may re-balance a named light: the portrait camera sees the
    # bench from above instead of along it, so the same energies put a broad
    # sheen on the floor where the landscape cut had a thin streak.
    for name, over in LAY.get("light_overrides", {}).items():
        for nd in nodes:
            if nd.get("type") == "light" and nd.get("name") == name:
                nd.update(over)
    # v29: the rims are a mirrored pair, so an override on one is an override on
    # both - otherwise the portrait cut's 820 W would re-break the symmetry the
    # day landscape just paid for.
    _rim = next((nd for nd in nodes if nd.get("name") == "rim"), None)
    if _rim is not None:
        for nd in nodes:
            if nd.get("name") == "rimR":
                nd["energy"] = _rim["energy"]
                nd["size"] = _rim.get("size", nd["size"])

    # ---- the night state ---------------------------------------------------
    # The film's s5 beat ("24/7 ... пока вы спите") is the only beat that has to
    # read as a different time of day, and the plate is the only thing that can
    # carry it: the copy was cut to two words on purpose. One lamp of four lit,
    # everything else 15% down. The lit one is the documents lamp, because a
    # single warm desk lamp is the strongest "someone left this running" read -
    # and it is at the far end of the row from the services station, so the
    # bench goes dark towards the right where the wire is.
    # The core and its glow stay at full: the product is what is still working.
    # v36: the night is DARKER. The critique measured the delivered v35 portrait
    # night at 62.1 luma against v33's 56.7 - "while you sleep sits on a room
    # only 15 % darker than the day". The plate's night/day ratio was 0.65 in
    # both cuts, unchanged since v33, so the light had to move: every ambient
    # term is 13 % down and the result is measured on the delivered clip (see
    # scene-v36.md). The one lamp that stays on is untouched - it is the beat.
    NIGHT_SCALE = {"key": 0.30, "rim": 0.045, "rimR": 0.045, "rimLeft": 0.17,
                   # v36: rimLeftR was MISSING from this table, so the mirrored
                   # teal rim kept 365 W at night while its twin fell to 73 -
                   # an asymmetric light signature at the beat where the room is
                   # supposed to be one lamp, and 15 % of the night's energy.
                   "rimLeftR": 0.17,
                   "fill": 0.19,
                   # v36: the environment light too. It was falling to the 0.85
                   # default, so the night kept 85 % of the room's ambient - the
                   # one term that lifts the sky and every shadow side at once,
                   # and the reason the whole-frame mean barely moved when every
                   # named light came down.
                   "world": 0.55,
                   "wallWarm": 0.0, "wallWarmR": 0.0, "backGlow": 0.30,
                   # v26: the portrait cut's five extra lights were never named
                   # here, so they fell to the 0.85 default and the night
                   # portrait kept 85% of the light the landscape night gave up
                   # - which is why s5 was the brightest beat in the vertical
                   # (59.4 against 54.3-58.8) while the horizontal's was the
                   # darkest (45.0). They are the cut's room light, not the
                   # beat's lamp: they go down with everything else.
                   "benchWash": 0.43, "benchWash2": 0.36, "benchStreak": 0.38,
                   "frontKey": 0.40,
                   # v24: the bench pools go out with the lights. They are small,
                   # low and close to a glossy bench, which at night - when their
                   # specular is the brightest thing in the frame - is exactly the
                   # configuration that made vork refuse frames of the night
                   # portrait with "non-finite scene-linear radiance" (measured:
                   # the same 1.5 s slice renders at final with them removed and
                   # fails with them in, four runs). The night bench is lit by the
                   # one documents lamp, which is the beat's whole point.
                   "pool_docs": 0.02, "pool_code": 0.02,
                   "pool_media": 0.02, "pool_net": 0.02}
    if state == "night":
        # v24: the two bench pools are DELETED at night rather than dimmed. They
        # are small, low and close to a glossy bench, and at night their specular
        # is the brightest thing in the frame - the configuration that made vork
        # refuse frames of the night portrait with "non-finite scene-linear
        # radiance". Dimming them to 0.26 W did not help (a light that weak is
        # its own overflow), so they go; the night bench is lit by the one
        # documents lamp, which is the beat's whole point.
        nodes[:] = [nd for nd in nodes
                    if not str(nd.get("name", "")).startswith("pool_")]
        # v29: and the PORTRAIT night loses the two lights that only exist for
        # the mirror. vork refused every frame of it with "non-finite
        # scene-linear radiance" - four refusals at 1458x2592, while the same
        # scene rendered every integer second as a still and the landscape
        # night rendered its 240 frames without complaint:
        #   full rig                                  refused
        #   rim + rimR at 0 W                         refused
        #   badge/lamp emission tracks removed        refused
        #   the assistant's five contact discs gone   refused
        #   rimR and wallWarmR DELETED, rim back at   renders
        #     41 W (v28's value)
        # So it is the extra light NODES, not their energy and not the bigger
        # assistant: a light scaled to exactly 0 W is not free, and the portrait
        # night is the one state that cannot carry a second one. At 5% the violet
        # pair buys nothing at night anyway - the beat is one lamp and the core -
        # and wallWarm is already 0 at night, so its twin goes with it.
        if layout == "portrait":
            nodes[:] = [nd for nd in nodes
                        if nd.get("name") not in ("rimR", "wallWarmR")]
        for nd in nodes:
            if nd.get("type") != "light":
                continue
            nm = nd.get("name", "")
            if nm == "markGlow":
                continue          # the core is the product: it is what is still on
            if nm.startswith("lamp_"):
                if nm == "lamp_docs":
                    # The one lamp that is still on has to carry the whole bench,
                    # so it comes down closer to the work and turns up: at its day
                    # height and power it made no pool at all (measured: 6x its
                    # energy changed nothing on screen, because a 0.55 m softbox
                    # 1.95 m up at 250 W is weaker than the key's reflection).
                    #
                    # v26: it comes down FURTHER, to the worker's own height, and
                    # aims at the chest instead of the floor. At +0.95 m the
                    # emitter sat just under the paper stream, and a sheet at the
                    # top of its arc - 0.25 m below a 10x softbox - measured 203
                    # luma in the portrait's thumb zone (x > 900) where the
                    # critic wants everything under 90. A lamp standing ON the
                    # bench cannot light the air above it, so the stream goes
                    # dark and the worker, the rack and the paper pile stay lit.
                    #
                    # v27: 3.4x -> 1.6x. The lamp was close enough to the
                    # stream that the sheets sat in its near field, and on a
                    # display curve that is flat above 0.7 nothing about the
                    # paper's material could bring them down (see the paper
                    # note below). Halving the lamp took 26 luma off a sheet
                    # and 2 off the worker - the room is doing the lighting and
                    # this is the one fixture still on, which is the beat.
                    nd["energy"] = round(nd["energy"] * 1.6, 2)
                    nd["size"] = 0.85
                    nd["translation"][1] = round(nd["translation"][1] - 0.95, 4)
                    nd["target"][1] = round(nd["target"][1] + 0.22, 4)
                else:
                    # not deleted, just off: 0.6 W so nothing divides by zero
                    nd["energy"] = 0.6
            else:
                # Ambient 15% down, as the critique asks - and then the two lights
                # that carry the *room* rather than the bench go further: the key
                # is the light the eye reads as "daylight from the left" and the
                # rim is the violet wash on the wall. At a flat 15% the state did
                # not read at all (measured: mean luma 0.22 -> 0.21); with the
                # key at 55% and the rim at 45% the bench is lit by one lamp.
                nd["energy"] = round(nd["energy"] * NIGHT_SCALE.get(nm, 0.85), 2)
        # v29: and the surviving rim takes v28's night value rather than the
        # scaled pair energy (410 x 0.05 = 20.5): the portrait night is rendered
        # from this exact rig and 41 W is what was proved to render.
        if layout == "portrait":
            for nd in nodes:
                if nd.get("name") == "rim":
                    nd["energy"] = 41.0

        # ---- v26/v27: paper at night -------------------------------------
        # Every sheet in the scene carries a 0.10 emission of INK so paper does
        # not go black in the dark room. At night that emission is the second
        # brightest thing in the frame after the one lamp, and it does not fall
        # off with distance the way a reflection does: a sheet near the top of
        # the paper stream measured 203 luma in the portrait's thumb zone
        # (x > 900) where the critic wants everything under 90. At night the
        # paper is lit by one lamp and reads grey, so the emission drops and
        # the albedo by two thirds - it still catches the lamp, it no longer
        # glows on its own.
        #
        # v27: the critic charged it again - the sheets were still the
        # brightest thing in the darkest beat (max 190 in the rail zone at
        # 23.0). What the v26 numbers missed is that at night the paper is
        # *overexposed*, not merely bright: cutting its albedo by 20x (to
        # 0.005) moved a floating sheet from 224 to 196 luma, because the
        # display curve (AgX, exposure 0.4, punchy) is flat up there. A
        # material knob cannot fix an exposure problem - only the light can.
        # The one lamp was 3.4x its day energy and stood 0.5 m from the
        # stream, so the sheets sat in its near field. At 1.6x, with the
        # paper at 0.055, the same sheet measures 194 against 220 and the
        # worker's chest 96 against 98: the paper loses 26 luma, the beat
        # loses none of its subject, and the frame's mean is unchanged
        # (40.8 against 40.9) so the night is still the darkest beat.
        SHEET["inputs"]["emission_luminance"] = 0.006
        paper = 0.046 if layout == "portrait" else 0.10
        SHEET["inputs"]["base_color"] = [paper, paper * 1.1, paper]
        PAPER_EDGE["inputs"]["emission_luminance"] = 0.012
        PAPER_EDGE["inputs"]["base_color"] = [0.16, 0.18, 0.17]
        # The drawn wire and the three service nodes are the only things in the
        # scene that are *self*-lit and thin, and at night they were the
        # brightest pixels in the portrait's thumb zone: a link standing at
        # scene 4.0 measured 117 luma at x 968-1002, y 1356-1498. They stay
        # visible - the link is the services worker's own product, and the beat
        # says the system is still running - but at night a neon line in a dark
        # room is not the same brightness as in a lit one.
        LINK_WIRE_NEAR["inputs"]["emission_luminance"] = 1.05
        LINK_WIRE_FAR["inputs"]["emission_luminance"] = 0.48
        for mat in NODE_LINK:
            mat["inputs"]["emission_luminance"] = 0.10
        # ... and the nodes' brightness is ANIMATED (they flash when a packet
        # leaves), so the static value above is overridden at render time by the
        # track. The track has to come down with it or the cube stays the
        # brightest pixel in the zone.
        for tr in anim:
            for tk in tr["tracks"]:
                p = tk["path"]
                if (len(p) == 4 and p[0] == "materials" and p[3] == "emission_luminance"
                        and str(p[1]).startswith("NODE_LINK")):
                    tk["keys"] = [[k[0], round(k[1] * 0.26, 4)] for k in tk["keys"]]


    # ---- the assistant ----------------------------------------------------
    # v28. The fifth worker stands in FRONT of the row, on the same bench, and
    # is the one the film's window talks to: the four behind it do the work,
    # this one takes the task and hands back the result.
    #
    # It is the same body as the others (bot_body / bot_head / bot_arm), one
    # group node with a scale, so nothing about its construction is special and
    # every part keeps the materials the rest of the scene uses. What is
    # special is its size and its place: at 1.35x on the near edge of the bench
    # it reads 1.4x the height of a station worker and sits 150 px lower in
    # frame, so it never covers a face - measured on the still, its head top is
    # at y 756 and the nearest station's eyes at 962.
    #
    # Its arms are NOT solved with ArmRig: the assistant grips nothing, it
    # gestures (open, dispatch, receive), so the shoulders and elbows are keyed
    # directly and there is no IK to clip. Every pose below is authored on the
    # arm node's own euler: pitch negative raises the arm forward, yaw positive
    # swings it to screen right, and the elbow curls forward on a negative
    # angle. The wrist was left at identity through v37 - a gesturing hand
    # follows its arm - and v38 keeps that as the *rest* state: what changed is
    # that the wrist is now keyed (see THE WRIST ROLL below), so the hand can
    # turn its palm to the camera when it has something to show.
    A = LAY["assist"]
    ak = A["scale"]
    # v38: the hero's hand, 1.8x the rig's - see THE WRIST ROLL below for why
    # the size and the roll are the same fix.
    # v39: 1.60 -> 2.20. The critique's rule is palm >= 1.15 x chip: at 1.60 the
    # palm is 58 px in the landscape and the chip 77 px, so the card still covers
    # the hand edge to edge and the take cannot be seen. 2.20 makes the palm
    # 80 px against a 67 px chip (0.48) - 6.5 px of palm each side of the card,
    # 20 px above it (the knuckles) and the fingers under its bottom edge.
    # v40: 2.20 -> 2.45, and the heel 48 -> 56 mm. The critique measured the
    # silhouette AT THE CARD'S OWN ROW: 60 px against a 66 px chip, flush on the
    # left and 5 px over on the right - "a card resting on a mitt, not gripped".
    # The rule it applies (palm >= 1.15 x chip at the card's row) needs 88 px
    # there for a 77 px chip, and the row sits on the heel block, which was the
    # narrow one: 0.048 m x 2.2 = 64 px. At 2.45 the palm is 92 px at the
    # knuckles and 83 at the heel, so the card at 0.55 (77 px) leaves 6-8 px of
    # hand on each side wherever it sits, and the fingers' outer edge (85 px at
    # 2.2) goes to 95 px - the digits now show beside the card instead of
    # underneath it.
    HAND_K = 2.05
    agrp = {"type": "node", "name": "assist",
            "translation": [round(c, 4) for c in A["pos"]],
            "rotation": {"euler": [0.0, 0.0, 0.0]},
            "scale": [ak, ak, ak], "children": []}
    for j, (rr, cc) in enumerate(zip((0.27, 0.22, 0.17, 0.125, 0.080),
                                     CONTACT_RAMP)):
        # v30: axis="y" - see the same fix on the station patches. These five
        # stood up as a fin through the hero's chest, which is the "3-px seam"
        # of critique-v29, fault 2: at 1920x1080 the column read 73 luma in a
        # 126 field and split the badge plate and its teal bar in two.
        nodes.append(disc(f"contact_assist_{j}", rr * ak * 0.72, 0.0012,
                          [A["pos"][0], BENCH_TOP + 0.0006 + j * 0.0004,
                           A["pos"][2]], cc, axis="y", segments=44))
    agrp["children"].append(bot_body("assistBody", [0.0, 0.0, 0.0], 0,
                                     bare_chest=True))
    abody = agrp["children"][-1]
    # v63: the wordmark, on the bare shell (see chest_wordmark). Measured off
    # the icon at 1.42x this body: 60 px wide and 6 px of stroke on the
    # delivered landscape frame, which is a printed logo rather than a badge.
    # The chest's flat front face runs x +-0.095 and y 0.085-0.295, so the pair
    # (0.128 x 0.065) sits inside it with 31 mm of shell either side. Measured
    # on the frame: 63 px wide on a torso whose visible chest is 108 px tall,
    # and its centre 20 px above the belly the first pass put it on.
    abody["children"] += chest_wordmark("assistMb", 0.0, 0.212, 0.1335, 0.047,
                                        CHEST_MB)
    agrp["children"].append(bot_head("assistHead", [0.0, HEAD_Y, 0.0], 0,
                                     tip_mat="ASSIST_TIP"))
    aarms = {}
    for side in (-1, 1):
        n, parts = bot_arm(f"arm_assist_{side}",
                           [SHOULDER[0] * side, SHOULDER[1], SHOULDER[2]],
                           0, None, duration, side, hand_scale=HAND_K)
        agrp["children"].append(n)
        aarms[side] = (n["name"], parts)
    nodes.append(agrp)

    # ---- v51: THE CABLE IS OFF THE HERO, AND THE OWNER IS RIGHT -------------
    # v50 put a socket on his chest, a 0.9 m jumper and a hub on the bench
    # beside him, because QA v48 had measured "no cable, no socket, no patch
    # panel" in s4 and the brief says the connection has to stay visible. The
    # owner, this round: "what is that fucking hub doing on the front bot? the
    # connections are the far right bot's job, he is the one throwing his arms
    # out; the front one never needed that cable or that hub."
    #
    # He is right on both counts, and the second one is the useful one: the
    # link belongs to the worker whose job it is. Everything v50 added here is
    # gone - assistSocket, assistSocketRim, assistSocketBoot, linkHub (body,
    # seam, three ports, inlet) and linkCable0..21 with their knuckles. His
    # chest is the four station workers' chest: a plate, a strip, two rivets.
    # The connection lives on the integrations station, where it always did
    # (see the net block, 0.30 m, seated at both ends), and it is made to read
    # there - a violet jacket instead of 12 mm of near-black hose.
    #
    # What the packets still need from him is a point to leave and land on that
    # is not his belly: hub_point() puts them beside his shoulder.

    # The acting. Four gestures per loop, each with an anticipation and a
    # settle: both hands open at the chest (the task is taken), the right hand
    # sweeps out and releases toward the code and media stations, the left
    # sweeps out toward the documents station, both come back and take a
    # result, the left lifts it and looks at it, the right takes a second one,
    # everything settles to the opening pose. The loop closes on frame 240.
    #
    # (t, shoulder pitch, shoulder yaw, elbow pitch) - smooth keys, so no pose
    # starts or stops on one frame.
    # v31: THE OPEN PALM HOLD, scene 3.05-3.95. The critic's fix 1 asks for the
    # film's three task chips to land in the hero's hands instead of crossing
    # his face, and fix 2 asks for a lane that misses the head. Both are one
    # change: put a palm where the chip can stop. The pose below was solved
    # against the plate's own camera so that each hand projects to
    #   (710, 975) left  and  (1200, 975) right   at 1920x1080,
    # i.e. 244 px either side of his centre line and 35 px BELOW the chin
    # (y 940) - outside the face box (x 830-1090, y 680-940) in both axes.
    # A chip descending from the s4 card (bottom y 600, x ~960) to (710, 975)
    # crosses y 940 at x 733, which is 97 px clear of the face box; to
    # (1200, 975) it crosses at x 1178, 88 px clear. Measured, not assumed.
    #
    # The hands are held in WORLD space, so the drifting camera moves them
    # ~23 px across the 0.9 s handover. Their measured screen positions at the
    # three protected arrival times are in the header; the editor aims each
    # chip at the palm's position at ITS OWN arrival, not at one fixed point.
    # v32: THE PERFORMANCE, not a loop. Through v31 these tables covered eight
    # seconds and the film replayed them five times at five offsets, so the hero
    # made the same four gestures a dozen times in 33 s and every cut landed on
    # one of them. The tables below run the whole forty seconds, and no gesture
    # in them happens twice.
    #
    # The film's beats, and what he does in each (plate time = film time now):
    #   0.0-3.0   s1  rest; he looks up at the window as the request lands (2.7)
    #   3.0-10.0  s2  reaches up to the window (3.35), takes it to the chest,
    #                 dispatches to media (5.55) and to documents (6.45), lifts
    #                 the result and presents it back up to the window (8.10)
    #   10.0-15.4 s3  a sheet flies from documents into his left hand (11.0); he
    #                 holds it up, turns it to be read, and lets it go at 13.1 -
    #                 the film's report card grows out of that hand at 12.4
    #   15.4-21.8 s4  both palms open at 16.3 and stay still for the three
    #                 arrivals (17.28 / 17.72 / 18.16); each hand closes two
    #                 frames after its chip lands; then three dispatches down
    #                 the row, each led by a forearm lift of about 10 px
    #   21.8-25.8 s5  the night: he stands, breathing, and does nothing
    #   25.8-32.8 s6  turns to the camera, opens both palms toward the plate at
    #                 27.2 and 27.6, holds the ask, and lowers them by 31.0
    #
    # The palms are 120 px further in than v31's. The critique's fault 1 is that
    # CH_PALM[0] sat 3.6 px from the media worker's chest, so "in his hand" and
    # "pinned to a worker" were the same rectangle; at (847, 978) and
    # (1097, 975) they are 130 px from the nearest station's chest and still
    # 35 px below the chin. Both poses were solved against this camera at
    # 17.30 s (see the delivery note for the numbers at each arrival).
    # v32: per layout. In the portrait the landscape palms land at (966, 1639)
    # and (141, 1629), and the right one is entirely inside the rail's "nothing
    # right of x 900 below y 840" - the critique's fault 3. The portrait pair is
    # solved against this cut's own camera to (427, 1659) and (650, 1660), i.e.
    # either side of the chest at (544, 1645) as the critique asked, and 250 px
    # clear of the rail.
    PALM_L = LAY.get("palm_l", (-0.57, 0.16, -0.61))
    PALM_R = LAY.get("palm_r", (-0.76, -0.08, -0.36))
    # v43: when the left hand lets the CTA pose go. The page leaves the palm at
    # 29.70 in the landscape and at 31.00 in the portrait (see S6_REL), so the
    # hand has to stay up until then in each cut - a hand that is already
    # lowering while it is supposed to be holding the film's last object is the
    # "gesture with nothing in it" one beat early.
    S6_DROP = 29.95 if layout == "landscape" else 31.10
    REST = (-0.72, 0.00, -0.50)
    OPEN_L, OPEN_R = (-0.58, -0.42, -0.20), (-0.58, 0.40, -0.22)
    SWEEP_L, SWEEP_R = (-0.50, -0.63, -0.02), (-0.52, 0.58, -0.08)
    A_POSE = {
        1: [(0.00, REST), (2.35, REST),
            # v41b: the right hand no longer receives in s2. The request now
            # arrives as an OBJECT in the left palm (the s2Slip block) and the
            # left hand throws it to the documents worker, so the reach that
            # used to open this hand for a packet is gone - a gesture with
            # nothing in it is the fault the editor named. The right hand's
            # first act in the beat is the answer up to the window at 8.10.
            (7.40, REST),
            (8.10, (-1.05, 0.05, -0.45)), (8.80, (-1.02, 0.06, -0.48)),
            # v43: THE TAKE. The digest lands in this palm at 9.66 and the hand
            # used to be on its way down to REST by 9.90, so the card rode a
            # moving hand and the fingers never closed - the critique measured
            # the hand box drifting 2.06 / 2.31 / 0.81 and called it "the card
            # drifting, not a grip". The hand now holds still from 9.58 to 9.98
            # (the four frames the card rests in it), the fingers close at 9.72
            # and the wrist turns 12 deg by 9.88.
            (9.58, (-0.84, 0.03, -0.54)), (9.98, (-0.84, 0.03, -0.54)),
            (10.14, REST),
            (15.60, REST),
            (16.30, PALM_R), (18.30, PALM_R),
            # the forearm lifts before the hand leaves: the critique's "separate
            # the two meanings by motion". 10 px up, 0.22 s, then the sweep.
            (18.52, (-0.88, -0.02, -0.22)),
            (18.85, SWEEP_R),                     # dispatch: media
            (19.20, (-0.62, 0.40, -0.24)),
            (19.55, (-0.70, 0.12, -0.42)),
            (19.90, (-0.72, 0.30, -0.30)),
            (20.15, SWEEP_R),                     # dispatch: code
            (20.50, (-0.68, 0.24, -0.38)),
            (21.10, REST),
            (25.90, REST),
            (26.60, (-0.66, 0.16, -0.40)),
            (27.60, (-0.95, 0.32, -0.70)), (29.70, (-0.93, 0.30, -0.72)),
            (31.00, (-0.78, 0.10, -0.56)), (32.40, REST), (40.00, REST)],
        -1: [(0.00, REST), (2.52, REST),
             # v64: THE HAND RECEIVES AND SENDS, IT DOES NOT THROW. Through v63
             # this hand caught the card out of the window at 3.02 and threw it
             # down the row at 4.25 (SWEEP_L, the dispatch pose). The card now
             # comes UP the row, so the arm does the opposite: it opens toward
             # the documents station while the card is still on the pile, takes
             # it at 3.90, turns it to the lens and carries it up - the raise
             # ends at 4.44 with the arm at rest at the top of its own move,
             # which is the frame the card leaves on.
             (2.78, (-0.74, -0.20, -0.48)),       # the arm opens to receive
             (3.24, (-0.80, -0.06, -0.55)),       # the palm waits, open
             (3.88, (-0.80, -0.04, -0.56)),       # it lands in it
             (4.14, (-0.86, -0.01, -0.53)),       # turned to the lens
             (4.44, (-1.25, -0.12, -0.58)),       # the raise; it lets go here
             (4.78, (-1.16, -0.14, -0.62)),       # follow-through, arm still up
             (5.40, (-0.90, -0.26, -0.56)),       # and it comes down
             (5.95, REST),
             (9.96, REST),
             # the sheet: it comes to the hand that is free, and the hand is
             # already rising when it arrives. v43b: the reach starts at 9.96 and
             # is halfway by 10.08, so the arm - 200 px of it - is visibly in a
             # different place on the two sides of the portrait's 10.0 cut.
             (10.08, (-0.86, -0.04, -0.60)),
             (10.20, (-0.90, -0.10, -0.66)),
             # v58: the s3 hold moved the hand DOWN 0.13 m and the elbow with
             # it (-1.02/-0.94 -> -0.45/-1.30). The page now sits in the palm
             # instead of 0.33 m in front of it, so the wrist itself has to be
             # where the page has to be seen: at the old pose the page would
             # have risen 77 px and sat at the hero's cheek. This pose puts the
             # page's centre back at (815, 880) against v57's (835, 907) - the
             # composition of the beat is unchanged, the grip is not.
             (11.00, (-0.45, 0.00, -1.30)),
             # v63: the hand LIFTS the sheet through the turn. QA v62's blocking
             # defect is that the frame stands still at the edge-on position;
             # a yaw that reverses has to stop at its own extreme, so the life
             # there has to come from a second joint - which is also what a
             # hand does: it raises the sheet as it turns it. 45 mm of lift,
             # peaking at 12.45 - 0.3 s AFTER the turn's apex, so the two never
             # stop on the same frame (R11: overlapping parts do not start or
             # stop together). Its fastest frame is 12.12, which is the apex
             # itself: 1.1 px a frame of travel on top of the yaw's.
             # v64: THE LIFT WAS A DIP. The v63 keys went -0.452 -> -0.332 ->
             # -0.45, and in this rig a LESS negative pitch is LOWER: the arm
             # sank 20 px through the turn (measured on the delivered v63b
             # scene, the sheet's centre 883.2 at 11.80 -> 903.6 at 12.60 ->
             # 884.5 at 13.20) and came back. That dip is the "movements look
             # crooked" the owner reports on this beat: the hand and the sheet
             # fall a fifth of the sheet's own height and rise again while the
             # sheet turns.
             # The lift is now MONOTONIC and in the right direction: the hand
             # starts rising 0.34 s after the sheet has settled in it and
             # climbs 0.09 rad (35 mm, 20 px) by 13.10, where the rise into the
             # card takes over. One direction, no bob - and it still puts 20 px
             # of travel into the edge-on apex, which is what QA's v62
             # dead-pause metric needs there.
             (11.34, (-0.450, 0.00, -1.30)),
             (12.22, (-0.640, 0.01, -1.30)),
             (13.10, (-0.780, 0.02, -1.29)),
             (13.90, (-0.86, -0.02, -0.62)), (14.50, REST),
             (15.60, REST),
             (16.30, PALM_L), (18.30, PALM_L),
             (19.00, (-0.88, 0.04, -0.20)),
             (19.55, SWEEP_L),                    # dispatch: documents
             (19.95, (-0.62, -0.40, -0.26)),
             (20.40, (-0.66, -0.30, -0.34)),
             (21.10, REST),
             (25.90, REST),
             (26.60, (-0.66, -0.16, -0.40)),
             (27.20, (-0.95, -0.32, -0.70)), (29.60, (-0.93, -0.30, -0.72)),
             # v44: the hand LIFTS the result to the release. Through v43 it was
             # already on its way down at 29.95 while the page was supposed to be
             # thrown at 30.90, so the film's last object left a hand that had
             # stopped holding it: measured on the v43 scene, the palm at 30.90
             # sits at (766, 936) - bench height, at the bottom edge - instead of
             # (790, 730) where the frame has air. The arm now carries the page
             # up to the lens's own height and lets go at the top of the move.
             (30.90, (-1.42, -0.80, -1.35)),
             # v45: and it lets go at once. Through v44 the arm drifted from
             # the release pose to REST over 1.7 s, so at 31.60 the fingertips
             # were still 12 px from the page's top-left corner and the sheet
             # read as held half a second after the "release" (critique v43,
             # R11). The hand now starts down on the next frames and is clear
             # of the sheet by 31.30; the rest of the drop is the
             # follow-through.
             (31.30, (-1.02, -0.34, -0.88)),
             # v46: REST at 32.10, not 32.45. The critique measured the
             # fingertips overlapping the sheet's left rule by 8 px at 32.05 -
             # the arm was still crossing the shelf on its way down. The sheet
             # also moved 20 px right (S6_FLY), so the two changes give the
             # hold 10-14 px of air at its closest frame.
             (32.10, REST), (40.00, REST)],
    }
    if True:
        # v47, the owner's item 1: in the portrait the result comes down onto
        # the front character's own chest, so his left arm has to BE there. The
        # pose (-10, 70, -90 deg) was solved by scanning the arm's own forward
        # kinematics for the hand on the torso's front face: on this camera it
        # puts the palm at (534, 1515) at 4.01 m, i.e. on his chest, and the
        # hand stays there to the last frame - the sheet is in his hand when the
        # film fades, which is the whole point of the beat.
        # v48: BOTH CUTS. QA v46, fault 5: in the horizontal the sheet shrank
        # from 285 px to nothing between 32.05 and 32.30 and the hero was left
        # with an empty chest for the last half second, while the vertical kept
        # it on his chest to 32.6. "The sheet must stay on the chest, in the
        # hand, to the end of both cuts" - so the landscape takes the same pose
        # and the same ending, and the page's exit through the lens (v46's
        # wipe) is gone.
        A_POSE[-1] = [k for k in A_POSE[-1] if k[0] < 30.85] + [
            (30.90, (-1.42, -0.80, -1.35)),      # the release, unchanged
            (31.55, (-0.175, 1.222, -1.571)),    # down onto the chest
            (33.20, (-0.17, 1.215, -1.560)),     # a 1 cm settle, no dead hold
            (40.00, (-0.17, 1.215, -1.560)),
        ]
    # the table is written with named poses for readability; the samplers want
    # flat (t, pitch, yaw, elbow) tuples
    A_POSE = {sd: [(k[0],) + tuple(k[1]) if len(k) == 2 else k for k in ks]
              for sd, ks in A_POSE.items()}

    # ---- v60: THE WORK COMES UP THE ROW -----------------------------------
    # The owner, round v60: "now black rectangles fly toward the bots, and they
    # fly straight through the front one's body, which looks crooked and
    # illogical. I want it the other way round and properly: the other agents
    # send documents and code to the main one, and he sends them up, and that
    # is how the tasks on the list get done. And not these small unreadable
    # black rectangles but proper documents and something clearly like code."
    #
    # Three objects, one per item on the film's list (сверка, код,
    # исследование), each from the station that does that kind of work:
    #
    #   check     from the documents station, a two-column reconciliation sheet
    #   code      from the code station, a code window
    #   research  from the media station, a findings sheet with a chart
    #
    # Each one: lifts out of its own station, crosses to the hero's hand on ITS
    # OWN SIDE of the frame, is taken and held up, and leaves the hand upward.
    # The side rule is the one thing that keeps the flights out of his body: a
    # station on the frame's left can only deliver to his left hand, because any
    # path from the left to the right hand crosses his trunk (measured on the
    # straight line code->right palm: x -0.03 at his own depth, i.e. dead centre
    # of his body).
    #
    # The old beat ran the other way: three DOM chips came down from the cards,
    # landed in his palms and were swept down the row to the stations, and two
    # glow packets per station flew with them. The chips are the film's overlay
    # and are gone with this round; the packets' hero->station half is gone with
    # them. What is left of the packet grammar elsewhere in the plate is the
    # station->hero half only - the same direction this beat now takes.
    # v61: THE HAND CLOSES ON THE OBJECT AS IT LANDS, NOT A FIFTH OF A SECOND
    # LATER. QA, frame by frame on v60: the code window is gripped correctly
    # (5 px of its bottom edge under the fingers) but both sheets read as
    # "propped against the hand" - the paper's edge runs continuously ABOVE the
    # fingers and 1-2 px of background show between them. Measured on the v60
    # scene, the cause is not the fingers' height: at the frames QA looked at
    # (17.10, 18.87, portrait 17.17) the close had not started - it began at
    # land+0.06 and took 0.16 s, so the object sat loose in the palm for eleven
    # frames before anything took hold of it. In those frames the jaw is still
    # 48 mm BEHIND the paper's plane, and a finger that is behind a sheet cannot
    # cross its edge at any height.
    #
    # The grip itself is right - it is the same forward close the s3 sheet uses,
    # and at full closure the fingers cross the paper's bottom edge by 13.5 px
    # of projection in every pose (measured 13.5 at 17.40 and 14.0 at 18.49 on
    # v60). So nothing about the hands is changed: what changes is WHEN. Each
    # object now lands early enough that the close is complete by the frame QA
    # measures, and the close starts one frame after contact and finishes in
    # 0.18 s instead of 0.16.
    #
    # Landing times are set from those frames: check by 16.88 (QA's 17.10 is
    # then 0.22 s into the closed hold), research by 18.66 (QA's 18.87 is at
    # the end of the close), code unchanged at 18.15 (already correct). Flight
    # DURATIONS are held at the v60 values - 1.18, 1.00, 0.79 s - so no object
    # moves faster than the speeds QA signed off; the launches move with the
    # landings. The releases and the disappearances are untouched, so the film's
    # card receipts stay where the editor has them.
    S4_PLAN = (
        # kind,       station,  launch, land,  release, gone
        ("check",     "docs",   15.70,  16.88, 17.50,   18.15),
        ("code",      "code",   17.15,  18.15, 18.55,   19.20),
        ("research",  "media",  17.87,  18.66, 19.35,   19.95),
    )
    S4_SIZE = {"check": (0.22, 0.30), "code": (0.28, 0.21),
               "research": (0.22, 0.30)}

    def s4_side(station):
        """Which hand a station may deliver to: the one on its own side."""
        return -1 if PLACED[station][0] < LAY["assist"]["pos"][0] else 1

    # The two poses the beat needs, solved against this cut's own camera (see
    # the delivery note): RECV is the open hand where the object lands, LIFT is
    # the top of the raise it leaves from. The numbers are pitch, yaw, elbow.
    S4_RECV = {sd: tuple(v) for sd, v in LAY["s4_recv"].items()}
    S4_LIFT = {sd: tuple(v) for sd, v in LAY["s4_lift"].items()}

    # The hand's own schedule, built from the plan so the two hands can never
    # disagree with the objects: for each delivery, the hand is at RECV before
    # the object lands, holds still through the take, rises to LIFT and lets go.
    for _side in (-1, 1):
        _ev = [(l, r) for (k, st, a, l, r, g) in S4_PLAN
               if s4_side(st) == _side]
        _keys = [k for k in A_POSE[_side] if not (15.30 <= k[0] <= 21.20)]
        _rest = tuple(REST)
        _recv = tuple(S4_RECV[_side])
        _lift = tuple(S4_LIFT[_side])
        _add = [(15.60,) + _rest]
        for _i, (_l, _r) in enumerate(_ev):
            if _i == 0:
                _add += [(_l - 0.55,) + _rest, (_l - 0.30,) + _recv]
            else:
                # back down to the receiving pose just before this one lands.
                # 0.12 s of lead is the least that keeps the hand still on the
                # frame the object arrives; in the portrait the two deliveries
                # that share a hand are 0.80 s apart, so the return is 0.24 s
                # and the lift 0.30 - both inside the film's own hand speeds.
                _add += [(_l - 0.12,) + _recv]
            _add += [(_l + 0.10,) + _recv, (_r,) + _lift, (_r + 0.06,) + _lift]
        _add += [(_ev[-1][1] + 0.55,) + _rest, (21.10,) + _rest]
        A_POSE[_side] = sorted(_keys + _add, key=lambda k: k[0])

    # The head's own table for the beat, built the same way: turn to the station
    # as the first object comes, then - per delivery - down onto it as it lands
    # and up after it as it goes. Only the first delivery gets the "coming" key;
    # the other two arrive while the head is still on the previous object's way
    # up, and a key there would put a 0.2 s twitch in the middle of a turn.
    S4_HEAD = [(S4_PLAN[0][2] - 0.05, 0.02, 0.26 * s4_side(S4_PLAN[0][1]))]
    for _kind, _st, _launch, _land, _rel, _gone in S4_PLAN:
        _sd = s4_side(_st)
        S4_HEAD += [(_land + 0.04, 0.22, 0.18 * _sd),
                    (_rel + 0.05, -0.18, 0.06 * _sd)]
    S4_HEAD += [(20.10, 0.00, 0.00)]


    # ---- v35: THE TAKE ---------------------------------------------------
    # The critique's fault 2, and the one thing it calls the single change of
    # the round. Measured on the v34 scene, `arm_assist_-1` rotation is
    # byte-identical from 16.40 to 18.30 - 57 frames, one value - straight
    # across all three arrivals. The palm hold that v31 built to catch the
    # chips is therefore a *static* pose, and a static pose cannot say "he took
    # it": the fingers close 20 px and nothing else on the body moves until
    # 18.33, 0.17 s after the third chip is already home.
    #
    # So the hold stays (the chips need a still palm to land in) and a take is
    # layered on top of it, once per arrival, on the hand that receives:
    #
    #   +0 frames   the forearm rotates up 0.10 rad over 4 frames
    #   +2 frames   the fingers close over 3 (GRIP_EVENTS already does this;
    #               it moves from +1 to +2 frames so it starts after the chip
    #               has stopped, which is R13)
    #   +3 frames   the upper arm follows, 0.045 rad, so the lift is a chain
    #               and not a hinge
    #   +8 frames   both ease back over 8
    #
    # Measured on the emitted keys: the hand rises 22 px and returns, the wrist
    # comes 7 px toward camera. That is the smallest take that reads at 1080p
    # and it is what makes "he took it" a fact instead of a caption.
    #
    # It is ADDITIVE and separate from A_POSE on purpose: A_POSE holds the palm
    # at the three protected arrival times, and an additive layer that is zero
    # at every arrival leaves those coordinates exactly where the editor has
    # them. What moves after an arrival is the hand, with the chip in it.
    # v60: one take per delivery, on the hand that receives it - the three
    # landings of S4_PLAN. The envelope is the same one the chips used: the
    # hand gives 22 px and comes back, which is what makes "he took it" a fact
    # rather than a caption. Built from the plan so a re-timed delivery cannot
    # leave the take behind.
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

    # ---- the head's own pose, available to the link ------------------------
    # v35: these two tables and their sampler used to live in the head block
    # further down. They are here because the panel link ends on the antenna
    # BEAD, and the bead is on a 0.25 m mast: any head rotation swings it, and
    # at 6.5 the head is pitched 0.20 rad, which moves the bead 0.07 m - 27 px.
    # A link aimed at a fixed point beside the mast therefore hangs in the air
    # with a 27 px gap to the bead it is supposed to be plugged into (measured
    # on the first still of this pass). So the link asks the head where its bead
    # is, and the head answers with the same function that emits the track.
    HEAD_KEYS = [(0.00, -0.06, 0.00), (2.10, -0.02, 0.10),
                 (2.70, -0.22, 0.00), (3.00, -0.20, 0.02),
                 (3.12, -0.16, 0.04),
                 (3.32, -0.34, 0.00),                 # the flick up
                 (3.62, -0.30, 0.02),
                 (3.92, 0.04, -0.06), (4.90, 0.00, 0.10),
                 (5.55, 0.02, 0.26), (6.20, 0.02, -0.12),
                 (6.40, 0.02, -0.30),
                 (6.56, 0.20, -0.26),                 # the nod
                 (6.80, 0.08, -0.16), (7.10, 0.06, -0.04),
                 (8.10, -0.10, 0.06), (8.80, -0.18, 0.02),
                 (9.40, -0.04, 0.00),
                 # v43: the digest lands in his hand at 9.66, so he looks at it -
                 # down and to the right, where the palm is - and then lifts his
                 # head toward the documents station across the 10.0 cut. The
                 # critique's montage note: the portrait's 10.0 cut was a match
                 # cut (|d| 2.59, luma step +0.74) because nothing changed across
                 # it. The head now swings 0.28 rad through the cut, and the left
                 # hand leaves the palm 0.14 s before it.
                 # v43b: the swing is 0.10 s, not 0.26. Measured on the first
                 # v43 render, the portrait's 10.0 cut was |d| 0.826 against a
                 # local p99 of 1.43 - in motion, but not a cut. The head now
                 # crosses 0.30 rad in three frames, which is the fastest a
                 # continuous plate can move it without a step.
                 (9.72, 0.06, 0.10), (9.95, 0.09, 0.15),
                 (10.05, -0.03, -0.15),
                 (10.18, -0.02, -0.12),
                 (10.60, 0.10, -0.22), (11.20, 0.16, -0.26),
                 (12.30, 0.18, -0.20), (13.20, 0.12, -0.16),
                 (14.00, 0.00, -0.06), (14.60, -0.02, 0.00),
                 *S4_HEAD,
                 # v60: THE HEAD FOLLOWS THE WORK, not the chips. Per delivery
                 # of S4_PLAN: he turns to the station as the object comes, down
                 # to it as it lands in his hand, and UP as he sends it away.
                 # The three turns are built from the plan below (after
                 # S4_PLAN exists), so each one follows the hand that actually
                 # receives - in the portrait the documents station is on the
                 # RIGHT of frame, and a hand-written table would look the wrong
                 # way in that cut.
                 (21.90, 0.02, 0.00), (25.60, 0.02, 0.00),
                 (26.40, -0.16, 0.00), (27.40, -0.18, 0.00),
                 (29.00, -0.10, 0.00), (29.30, -0.22, 0.00),
                 (30.20, -0.12, 0.00), (31.60, -0.04, 0.00),
                 (40.00, -0.06, 0.00)]
    # v33: the head's roll, the same two beats. A head that only pitches is a
    # mount on a hinge; a 3 deg tilt as he answers and the other way as he
    # takes the file is the cheapest "livelier" there is - 5 px at the top of
    # the head, and it costs one more curve.
    HEAD_ROLL = [(0.00, 0.0), (3.06, 0.0), (3.32, 0.055), (3.62, 0.02),
                 (3.92, 0.0), (6.32, 0.0), (6.56, -0.045), (6.80, 0.0),
                 (7.10, 0.0), (40.00, 0.0)]

    def head_pose(t):
        """(pitch, yaw, roll) of the hero's head at time t, drag included."""
        tl = max(0.0, t - 0.10)
        p = kf_c1(tl, [(k[0], k[1]) for k in HEAD_KEYS], loop=False)
        y = kf_c1(tl, [(k[0], k[2]) for k in HEAD_KEYS], loop=False)
        r = kf_c1(tl, HEAD_ROLL, loop=False)
        # v35: the head tips toward the hand that is taking (the critique's
        # "8 px toward the hand"). Additive and summed, not maxed: the three
        # takes are 0.44 s apart and the envelope is 0.53 s long, so they
        # overlap, and a max() would flip the sign between two arrivals in a
        # single frame. Summed, the two cancel through the middle and the head
        # comes back to centre between takes - which is what a head does.
        for t0, sd in TAKE:
            r += (-0.075 if sd == 1 else 0.075) * take_env(tl - t0 - 2 / 30.0)
        return p, y, r

    HEAD_ORIGIN = [LAY["assist"]["pos"][0],
                   BENCH_TOP + HEAD_Y * LAY["assist"]["scale"],
                   LAY["assist"]["pos"][2]]

    def bead_pt(t):
        """World position of the hero's antenna bead at time t."""
        p, y, r = head_pose(t)
        v = euler_rot([p, y, r], [0.0, 0.252 * LAY["assist"]["scale"], 0.0])
        return [HEAD_ORIGIN[i] + v[i] for i in range(3)]

    def a_hand(t, side):
        """World position of the assistant's hand, from the same keys the arm
        node is animated with. A prop that is meant to sit in the hand is keyed
        to this, so it cannot drift off the palm - the same rule the stations
        follow with their solved rigs."""
        keys = A_POSE[side]
        # v32: C1, the same curve the arm tracks are emitted from - the props
        # that ride the hand must be on the hand's own path, not on a second
        # approximation of it
        p_ = kf_c1(t, [(k[0], k[1]) for k in keys], loop=False)
        y_ = kf_c1(t, [(k[0], k[2]) for k in keys], loop=False)
        e_ = kf_c1(t, [(k[0], k[3]) for k in keys], loop=False)
        tk, ts = take(t, side)
        p_ -= TAKE_SHOULDER * ts
        e_ -= TAKE_ELBOW * tk
        sh = [SHOULDER[0] * side, SHOULDER[1], SHOULDER[2]]
        d_up = euler_rot([p_, y_, 0.0], upper_arm_vec(side))
        elb = [sh[i] + d_up[i] for i in range(3)]
        d_fo = euler_rot([p_ + e_, y_, 0.0], forearm_vec(side))
        hnd = [elb[i] + d_fo[i] for i in range(3)]
        return [A["pos"][i] + ak * hnd[i] for i in range(3)]

    # ---- v38: THE WRIST ROLL ----------------------------------------------
    # The owner's third note: "the fifth bot still interacts very crookedly
    # with the scenes' content, and he is the assistant the user talks to".
    # Measured on the v37 plate, he was right, and the cause is one joint:
    #
    #   the hand's local +y runs up the forearm and the palm's face is local
    #   +z; the wrist was left at identity, so the hand always followed the
    #   arm. At 17.28 the forearm is horizontal (elbow (832, 980), wrist
    #   (847, 978)), which means the palm faces UP AND FORWARD while the task
    #   card the film hands him is a vertical rectangle. A vertical card cannot
    #   be held by an upward palm: it is pinned across the hand instead, and
    #   the card - 77 x 25 px - is bigger than the palm (33 x 34 px), so it
    #   covered the hand completely and read as a label stuck to the wrist.
    #   Same at 11.0 and at 27.6: a palm turned to the ceiling under a card
    #   that stands up.
    #
    # The fix is a roll about the forearm's own axis - the local Y of the wrist
    # node - which is pronation, the one wrist degree of freedom a hand uses to
    # turn what it holds toward the viewer. 90 deg brings the palm to the
    # camera; the fingers keep pointing where they pointed (a roll about the
    # forearm does not move them), so nothing else in the pose has to change.
    #
    # It is keyed, not constant, because a hand that is always rolled is as
    # dead as a hand that never is: the roll starts 0.1-0.4 s AFTER the arm
    # that carries it, leads with a 2-frame dip the other way (R11's
    # anticipation), takes 12-14 frames to arrive, and comes back before the
    # hand has to work again. Nothing rolls during the night (21.8-25.8).
    # The roll is SOLVED per sample, not authored: the palm's normal is
    # constrained to a cone about the forearm, and the angle that brings it
    # nearest the camera is one atan2 (see the loop below). What is authored is
    # only the *weight* of that aim, 0..1, with a 2-frame dip the other way
    # before each turn and a 12-14 frame arrival after it.
    WRIST_AIM = {
        # the left hand: the s4 cards, then the CTA. NOT the s3 sheet: there
        # the forearm points up and the sheet already stands in a hand that
        # follows it - rolling that one would fold the wrist back 110 deg.
        # v51: the s6 hold keeps the aim to the RELEASE. Through v50 it decayed
        # from 29.64, so the palm rolled 150 deg back while the result page was
        # still in it - the owner's "he turns his palm while the document is in
        # it and they pass through each other" is that roll, measured at
        # -11 mm on the delivered file (30.97 landscape, 29.87 portrait). A
        # hand that holds something does not turn under it: the roll now waits
        # for the release at 30.90 and comes back over the drop.
        # v54: THE s2 CARD. Through v53 this hand had no aim at all before
        # 15.94, so it hung rigid on the forearm - and at 3.3 the forearm points
        # AT THE CAMERA, which puts the two fingers through the slip the hero is
        # holding: measured, 30.5 mm of finger inside the card at 3.23-3.97, and
        # it is the owner's "документы проходят сквозь руки" in the biggest hand
        # in the film. The aim comes up as the card arrives in the palm and goes
        # back down as it is thrown, so the fingers hang under the card instead
        # of through it.
        -1: [(0.00, 0.0), (2.60, 0.0), (3.10, 0.95), (3.95, 0.95),
             (4.35, 0.0), (15.94, 0.0), (16.06, -0.10), (16.54, 1.0),
             (18.42, 1.0), (18.56, 0.92), (18.96, 0.0),
             (26.68, 0.0), (26.80, -0.10), (27.58, 1.0),
             (30.90, 1.0), (31.02, 0.92), (31.86, 0.0),
             (40.00, 0.0)],
        # the right hand: the s4 cards, then the CTA
        1:  [(0.00, 0.0), (15.94, 0.0), (16.06, -0.10), (16.54, 1.0),
             (18.42, 1.0), (18.56, 0.92), (18.96, 0.0),
             (26.68, 0.0), (26.80, -0.10), (27.58, 1.0),
             (29.64, 1.0), (29.78, 0.92), (30.62, 0.0),
             (40.00, 0.0)],
    }

    # s6 turns the palms over: fingers up from 26.5, back to down at 31.0, so
    # the flip happens while the aim is off and no frame shows the hand spin.
    # The s6 aim runs 26.68-27.58 (0.9 s, not 0.5): at this pose the turn is
    # 150 deg, and in 0.5 s that peaked at 546 deg/s - a wrist snapping over.
    # At 0.9 s it peaks near 300, which is a hand turning, not a twitch.
    WRIST_UP = {sd: [(0.00, 0.0), (26.30, 0.0), (26.50, 1.0), (31.90, 1.0),
                     (32.15, 0.0), (40.00, 0.0)] for sd in (-1, 1)}

    # v43: the wrist's roll about the palm's own normal. One event: taking the
    # s2 digest (side +1, the hand the card lands in at 9.66). 12 deg = 0.21 rad
    # by 9.88, held while the card rests, released as the hand lets go - so the
    # turn is part of the grip and not a separate flourish.
    WRIST_ROLL = {
        -1: [(0.00, 0.0), (40.00, 0.0)],
        1:  [(0.00, 0.0), (9.62, 0.0), (9.88, 0.21), (10.06, 0.21),
             (10.34, 0.0), (40.00, 0.0)],
    }

    # ---- v51: THE HAND TURNS THE SHEET, NOT THE SHEET IN THE HAND ----------
    # The owner, on the delivered v50: "the front one can still turn his palm
    # while the document is in it and they pass through each other; that shit
    # must not happen". He is describing s3, 11.35-11.85: the report was spun
    # 180 deg about its own vertical axis while the hand stood still, and a
    # 135 mm sheet turning inside a 127 mm palm cannot do anything else - the
    # sheet's edge swept through the palm's front face and through both
    # fingers, which is the diagonal cut visible on frame 348 of the delivered
    # file.
    #
    # There is no way to rotate a sheet inside a static hand without an
    # intersection: the palm is wider than the sheet's half-width, so the palm
    # is always inside the swept disc. So the sheet no longer moves relative to
    # the hand at all - it is RIGIDLY attached (see the s3 block) - and the
    # turn is the wrist's own yaw about the vertical, which carries palm,
    # fingers and paper together. That is also what the owner asked for in
    # words: if the palm turns, the thing in it turns with it.
    #
    # 1.0 s for 180 deg (peak 270 deg/s, the rate the s6 note calls "a hand
    # turning, not a twitch"), a hold while he reads, then the same distance
    # back while the hand drops to rest and the sheet has already left it. The
    # return is not optional: with the yaw left at 180 the palm would face away
    # from the camera for the next twenty seconds, and the s4 cards land in it
    # at 17.72.
    WRIST_TURN = {
        -1: [(0.00, 0.0), (40.00, 0.0)],
        1:  [(0.00, 0.0), (40.00, 0.0)],
    }

    # ---- v58: THE REPORT SITS IN THE PALM, AND THE TURN IS THE HAND'S ------
    # The owner, on v57: "the document still hangs somewhere on the forearm and
    # not in the palm, and when he turns it with the document the palm ends up on
    # the other side of the arm while the document stays with the same face.
    # Rework this turn carefully."
    #
    # Measured on the v57 scene, and he is right twice over. At 12.00:
    #   * the page's face is 87.8 deg to the palm's face, i.e. PERPENDICULAR to
    #     it - a fin standing in the palm's plane, not a sheet lying on it;
    #   * the palm's normal is (-0.09, 0.93, 0.37): it faces the CEILING for the
    #     whole hold, so no sheet can ever be on it;
    #   * the page's centre is 139 mm below the wrist and 331 mm in FRONT of it.
    #     The 331 is not authored: it is clear_of_hand() pushing the sheet along
    #     the lens axis out of the hand it was intersecting, frame after frame.
    #     That push is the "hangs in the air beside the forearm" he sees.
    #   * the turn was quat_from_euler([0, turn, 0]) PRE-multiplied onto the
    #     hand's world quaternion - a rotation about the ROOM's vertical axis,
    #     not the hand's. The hand revolved like a hand on a turntable while its
    #     palm stayed face-up, and the page (printed on both faces) came round
    #     looking identical. That is exactly "the palm goes round, the document
    #     stays the same".
    #
    # The fix is one construction, not three nudges:
    #   * the hand's world orientation is AUTHORED for this window (s3_hold_q):
    #     palm's face at the lens, fingers down, page's plane = the palm's plane;
    #   * the page is placed in the HAND's frame at a constant offset measured
    #     from the hand's own geometry - its back face 2 mm in front of the
    #     palm's front face, its bottom edge on the fingers' upper edge - so it
    #     cannot leave the grip whatever the arm does;
    #   * the turn is a rotation about the HAND's own vertical axis (post-
    #     multiplied), which is the page's own up axis: the page and the palm go
    #     round together and the palm stays behind the page at every angle.
    #
    # 80 deg, not 180: at 180 the palm is necessarily in front of the page (a
    # rigid flip puts the hand on the far side of the sheet - geometry, not
    # taste), and this palm is 180 mm wide against a 135 mm page, so it would
    # cover it. At 80 the page goes edge-on and comes back with the palm visibly
    # turning it, which is what "проворачивает" has to look like.
    S3_HOLD = [(10.20, 0.0), (10.85, 1.0), (13.30, 1.0), (13.88, 0.0)]
    # the page's top leans 20 deg TOWARD the lens: the camera stands 1.0 m above
    # this hand, and a page square to the lens is the one thing that reads as a
    # page at 54 px. It also leaves the wrist only 25 deg bent - the forearm
    # runs up and forward here, so a backward lean would cock the hand 50 deg.
    S3_TILT = math.radians(-20.0)
    # 65 deg, not 80: at 80 the page is 15 px wide at the peak and the beat's
    # subject is a line for half a second. At 65 it goes from 54 px to 30 px -
    # still unmistakably a sheet turned over, never a sliver.
    S3_TURN_DEG = 65.0
    # ---- v63: THE TURN DOES NOT STOP AT THE EDGE ---------------------------
    # QA v62, the one blocking defect: "мёртвая пауза в середине поворота -
    # лист и кисть стоят без движения 0.37-0.40 с ровно в тот момент, когда
    # лист развёрнут ребром" (landscape frames 363-374, portrait 364-374), with
    # the per-frame difference in the hand and page boxes down at the encoding
    # noise, 0.1-1.2 against 3-10 on the turn itself.
    #
    # Measured on the v62 scene, the cause is not the easing, it is the key
    # table: (12.10, 1.0) and (12.45, 1.0) are two keys with the SAME value, so
    # the C1 curve is exactly flat between them for 0.35 s - a shelf, not a
    # turning point. The shelf is gone.
    #
    # What the curve is now, and why each piece is there:
    #   * 11.24-11.42  a 5.9 deg anticipation the OTHER way. It is a reversal,
    #                  but it happens with the page face-on and readable, which
    #                  is where QA says a pause belongs if one is wanted.
    #   * 11.42-12.14  the turn, 0.72 s, the same peak angular speed the v62
    #                  turn had (3.4 deg a frame against 4.3).
    #   * 12.04-12.24  the apex. A reversal at the edge-on position cannot have
    #                  non-zero velocity - it is a turning point, not a shelf -
    #                  so the two keys either side of it are 0.10 s away and
    #                  0.08 short of 1.0: the curve has 0.2 s of parabola and no
    #                  room to flatten. v62 had 0.35 s of flat line here.
    #   * 12.92-13.30  the follow-through: it crosses zero at 12.92, overshoots
    #                  1.9 deg past it (13.08) and settles at 13.30.
    #
    # QA's second point (not blocking) - "не доводить поворот до положения, где
    # лист тоньше 25 px по горизонтали, дольше 0.3 с" - is answered by the same
    # curve: the page is a 56.5 px sheet face-on and a 27.5 px one at the apex,
    # and it is inside the thin band for 0.17 s instead of 1.2 s.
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
            # about the hand's own Y, which is the page's own up axis: the page
            # turns, and the palm turns with it
            q = quat_mul(q, quat_from_euler([0.0, turn, 0.0]))
        return q

    def s3_hold_w(t):
        return kf_c1(t, S3_HOLD, loop=False)

    # ---- v59: THE FINGERS CLOSE FORWARD, ONTO THE PAPER --------------------
    # QA, frame by frame on v58: "the sheet is not held by the hand - it stands
    # on the hand's upper face and both flat fingers hang down and do not reach
    # it". Measured on the v58 scene at 11.17, and they are right: the fingers'
    # upper faces sit 40.8 mm below the wrist and 69 mm BEHIND the page's front
    # face, i.e. buried in the palm's depth, and what shows under the hand is
    # their lower half. The page's bottom edge is level with their tops, so the
    # page reads as balanced on the hand, not clamped in it.
    #
    # The hand cannot fix that by sliding: the jaw nodes translate along X only
    # (the lateral grip), and the palm is 70 mm deep against a 41 mm finger, so
    # the fingers' faces are 14.5 mm behind the palm's face. A sheet lying on
    # the palm is therefore ALWAYS in front of the fingers. The only way to
    # clamp it is to bring the fingers forward - in front of the paper - and
    # that cannot be a straight push, because a straight push carries the
    # fingers through the sheet.
    #
    # So each jaw rides a short path in its own (y, z): DOWN until its upper
    # face is clear of the page's bottom edge, FORWARD past the page's plane
    # while it is clear, then UP onto the page's near face. That is the same
    # route a hand takes when it closes on a sheet lying on the palm, and the
    # page's bottom edge ends up clamped between the palm's face and the
    # fingers' backs.
    #
    # The numbers are measured off the projection, not chosen to look right:
    #   * the page's centre 1.0 mm further back than v58 (S3_PAGE_OFF), so its
    #     back face is 1.0 mm off the palm - it is clamped, not floating;
    #   * the fingers' backs 0.6 mm off the page's front face (S3_GRIP_Z);
    #   * the fingers' upper faces 4-8 px above the page's bottom edge on
    #     SCREEN, which is what QA measures: the page is 56.2 px wide in the
    #     landscape (2.40 mm/px) and 95.3 px in the portrait (1.42 mm/px), and
    #     6 px is the middle of that band in both cuts. Because the page leans
    #     20 deg toward the lens and the fingers sit 20 mm in front of it, the
    #     6 px is 14.3 mm of page in the landscape and 8.2 mm in the portrait
    #     (S3_GRIP_Y) - the screen number is the one that is held constant.
    #
    # Timing: the fingers must be under the page's edge while it arrives (they
    # are 3 mm clear of its front face for the last 30 mm of the flight) and can
    # only rise onto it once it has landed at 11.00, so the close runs
    # 10.70-11.12 and the last quarter of the path - the rise - happens after
    # the page is in the palm. The release is the same path backwards over
    # 12.86-13.16, so the fingers drop off the paper before the page lifts at
    # 13.22.
    # 0.0240 / 0.0243: the hand is 2.911x in the landscape and 2.87x in the
    # portrait (the assist group's own scale), so the same millimetre of jaw
    # travel is a different number of local units. Both put the fingers' backs
    # 0.6 mm off the page's front face, which is 48.9 mm from the wrist.
    S3_GRIP_Z = 0.0240 if layout == "landscape" else 0.0243
    # +2 px over the projection-only value: the finger's rounded upper edge
    # catches the key light and its first 2 px read as paper in the render
    # (measured on the v59 half at frame 335: predicted 5.6 px of overlap,
    # 3 px visible). The raise puts 5 px where the eye and QA measure it.
    S3_GRIP_Y = -0.0078 if layout == "landscape" else -0.0106
    # ---- v62: THE PORTRAIT'S s3 GRIP WAS 2 px SHALLOWER THAN THE LANDSCAPE'S
    # Measured on the delivered v61 scenes with the page's projected bottom edge
    # against each finger's silhouette read off a two-colour render (page red,
    # fingers blue, everything else green), frames 325-400, per column:
    #
    #   landscape  hold 335-345  median +6.0 px  p10 +4.2  max +6.4
    #              turn 350-385  median +5.0-5.6  p10 +2.7-4.1
    #   portrait   hold 335-345  median +3.8-4.2  p10 +2.1-2.7  max +5.3
    #              turn 355-380  median +3.0-3.8  p10 +1.1-1.7
    #
    # The page's stand-off is the same in both cuts, but the hand's roll is not,
    # so the same jaw height reads 2 px shallower in the portrait - the same
    # per-cut effect S4_GRIP_DY already handles on the s4 hands. +1.0 mm of jaw
    # travel is 2.9 mm of world height, which is 2.05 px at the portrait's
    # 1.42 mm/px, so this puts the vertical cut's grip in the landscape's band.
    # It is a separate constant, NOT a change to S3_GRIP_Y, because S4_GRIP_Y is
    # derived from S3_GRIP_Y and the s4 grips QA signed off must not move.
    S3_GRIP_DY = 0.0 if layout == "landscape" else 0.0010
    S3_GRIP_CLOSE = (10.70, 11.12)
    S3_GRIP_OPEN = (12.86, 13.16)

    # ---- v61: ONE GRIP HEIGHT PER DELIVERY ---------------------------------
    # The same jaw height does not give the same overlap on screen: the hand's
    # roll differs per delivery, so the finger's own up axis projects at a
    # different angle. Measured on the delivered v60 scene at full closure, with
    # the v60 jaw height: check +6.1 px (landscape) / +4.8 (portrait), code +6.3
    # / +5.1, research +13.1 / +21.3. The research sheet is the one QA would
    # read as buried - it is gripped twice as deep as the other two - because
    # that delivery's hand comes across the body and the fingers stand more
    # toward the lens. So the jaw height is solved per delivery, for the same
    # 5-6 px of overlap the code window already has, and it stays a table rather
    # than a constant so the next re-timing cannot silently break it.
    # The offsets are in the hand's local units (1 unit = 2.911 m in the
    # landscape, 2.87 m in the portrait; 1 px = 2.4 mm / 1.42 mm at the hand).
    #
    # The height alone is not enough for the research sheet: its hand is pitched
    # about 10 deg further than the left one, so the jaw's 70 mm of forward
    # travel - the distance it must cover to get in front of the paper - projects
    # into the SCREEN's vertical almost twice as strongly, and no jaw height can
    # take that back (measured: 18 mm of jaw y buys 1.8 px there, because the
    # hand's up axis points nearly along the view). What buys it back is carrying
    # the sheet closer to the palm and shortening the close by the same amount:
    # the fingers still clamp its edge, with 31 mm of travel instead of 70, and
    # the sheet reads gripped at the same depth as the other two instead of
    # twice. So the object's own stand-off is per delivery too.
    S4_OFF_Z = {"landscape": {"check": 0.0434, "code": 0.0434,
                         "research": 0.0375},
                "portrait": {"check": 0.0434, "code": 0.0434,
                             "research": 0.0395}}[layout]
    S4_GRIP_DY = {"landscape": {"research": -0.0063},
                  "portrait": {"research": -0.0074}}
    S4_GRIP_Y = {k: S3_GRIP_Y + S4_GRIP_DY[layout].get(k, 0.0)
                 for k in ("check", "code", "research")}

    def s3_hook(t):
        """(progress, jaw y, jaw z) of the forward finger close, hand's frame.

        progress 0 is the hand as bot_arm() builds it, 1 is the fingers on the
        paper. The path is a cubic Bezier in (y, z) so the turn from "forward"
        to "up" is a curve, not a corner: a LINEAR track through a corner is
        exactly the "the limb starts and stops on one frame" the owner reports.
        """
        if t <= S3_GRIP_CLOSE[0] or t >= S3_GRIP_OPEN[1]:
            return 0.0, 0.0, 0.0
        if t < S3_GRIP_CLOSE[1]:
            u = (t - S3_GRIP_CLOSE[0]) / (S3_GRIP_CLOSE[1] - S3_GRIP_CLOSE[0])
            s = u * u * u * (u * (6.0 * u - 15.0) + 10.0)        # smootherstep
        elif t <= S3_GRIP_OPEN[0]:
            s = 1.0
        else:
            u = (t - S3_GRIP_OPEN[0]) / (S3_GRIP_OPEN[1] - S3_GRIP_OPEN[0])
            s = 1.0 - u * u * u * (u * (6.0 * u - 15.0) + 10.0)
        # A the rest position, E the grip. C1 pulls the path down and C2 pulls
        # it FORWARD: the fingers have to be in front of the page's face before
        # they rise, or the rounded corner of a finger clips the page's bottom
        # edge on the way up (measured -2.5 mm with C2 at z 0.0205; at 0.0265
        # the whole path clears the page's box by 0.6 mm, which is the contact
        # itself). It also reads better: the fingers press onto the paper and
        # settle back by 6 mm instead of sliding up flush against it.
        ay, cy1, cy2, ey = -0.014, -0.0260, -0.0185, S3_GRIP_Y + S3_GRIP_DY
        az, cz1, cz2, ez = 0.0, 0.0025, 0.0265, S3_GRIP_Z
        v = 1.0 - s
        y = v * v * v * ay + 3.0 * v * v * s * cy1 + 3.0 * v * s * s * cy2 + s * s * s * ey
        z = v * v * v * az + 3.0 * v * v * s * cz1 + 3.0 * v * s * s * cz2 + s * s * s * ez
        return s, y, z

    # v60: the same forward close, on the s4 hands. The objects of the new beat
    # stand in the palm exactly where the s3 page stands - centre 0.0434 m out
    # of the palm's face, bottom edge 0.042 m below the wrist - so the fingers
    # have to take the same route: down, forward past the paper's plane, then up
    # onto its near face. A lateral close (what the flat chips used) would slide
    # the two plates along the sheet's face and never touch its edge.
    def s4_hook(t, side):
        # v61: one frame after contact, closed in 0.18 s, held, and opened
        # 0.05 s before the release so the fingers are off the paper before it
        # lifts. The close used to start at +0.06 and run 0.16 s, which left
        # the object loose in the palm for eleven frames - the frames QA
        # measured. The path itself is unchanged.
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
        # The s3 numbers are the s3 pose's; the s4 hands stand at a different
        # roll, so the fingers were re-measured on the delivered v60 scene at
        # full closure: the left-hand deliveries read 6 px of overlap and the
        # right-hand research sheet 13 px (landscape) / 21 px (portrait). The
        # height is therefore per delivery - see S4_GRIP_Y - and each of the
        # three now lands in the 5-6 px band the code window already had.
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
        """(pitch, yaw, elbow, arm quat, hand world quat) for the assistant.

        One function, because the sheet in his hand has to be placed on the
        SAME frame the wrist node is keyed with - a prop that re-derives the
        hand from a second approximation of the same curves drifts off the
        palm, which is the fault every "the hand is not holding it" note in
        this file's history comes down to.
        """
        keys = A_POSE[side]
        pitch = kf_c1(t, [(k[0], k[1]) for k in keys], loop=False)
        yaw = kf_c1(t, [(k[0], k[2]) for k in keys], loop=False)
        elb = kf_c1(t, [(k[0], k[3]) for k in keys], loop=False)
        tk, ts = take(t, side)
        pitch -= TAKE_SHOULDER * ts
        elb -= TAKE_ELBOW * tk
        qa = quat_mul(quat_from_euler([pitch, yaw, 0.0]),
                      quat_from_euler([elb, 0.0, 0.0]))
        up = kf_c1(t, WRIST_UP[side], loop=False)
        qt = quat_mul(quat_from_euler([0.0, 0.0, math.pi * up]),
                      quat_from_basis([0.0, 1.0, 0.0], [0.0, 0.0, 1.0]))
        roll = kf_c1(t, WRIST_ROLL[side], loop=False)
        if abs(roll) > 1e-9:
            qt = quat_mul(qt, quat_from_euler([0.0, roll, 0.0]))
        wq = quat_mul(quat_conj(qa), qt)
        if wq[3] < 0.0:                              # shortest arc
            wq = [-c for c in wq]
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
        # v58: the s3 hold - the palm comes to the lens and the page lies on it.
        if side == -1:
            _w = s3_hold_w(t)
            if _w > 1e-6:
                _qh = s3_hold_q(t)
                qw = _qh if _w >= 1.0 - 1e-9 else _slerp(qw, _qh, _w)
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
            # v31: kf -> kf_c1. Per-segment easing stops the hand dead at every
            # key; the owner's standing note is that limbs snap. C1 tangents
            # keep the velocity continuous across a key and allow a stop only
            # at a declared hold (3.05-3.95 is one), which is where a hand
            # should actually be still.
            #
            # v51: the whole frame is solved by a_solve() - pitch, yaw, elbow,
            # the arm quaternion and the hand's world quaternion - so the prop
            # in the hand and the wrist node cannot disagree about where the
            # hand is.
            pitch, yaw, elb, qa, qw = a_solve(t, side)
            kp.append([round(t, 4), {"euler": [round(pitch, 5), round(yaw, 5), 0.0]}])
            ke.append([round(t, 4), {"euler": [round(elb, 5), 0.0, 0.0]}])
            wr = euler_from_quat(quat_mul(quat_conj(qa), qw))
            wr = [(c + math.pi) % (2.0 * math.pi) - math.pi for c in wr]
            # v51: UNWRAP. The s3 turn sweeps the wrist's own yaw through 180
            # deg; wrapped to (-pi, pi] that is a jump of 2pi at the crossing,
            # and a LINEAR euler track through it spins the hand the wrong way
            # round in one frame. Each key is put on the branch nearest the one
            # before it, so the sweep is a sweep.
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
                                 "keys": kw, "interpolation": "LINEAR"}]})

    # v31: the grip. Until now the assistant's two fingers were never keyed -
    # they hung open for the whole loop, which is why "the palm closes" was
    # impossible to answer with the plate. The jaw nodes exist in bot_arm and
    # ArmRig closes them by *translating* them together (0.026 m apart open,
    # 0.009 closed); the same channel is used here, with the rest position the
    # hand was already built with, so the open hand looks exactly as it did.
    #
    # v31: which hand takes which chip is decided by the SIDE the chip comes
    # from, not by the clock. s4 is a mirrored beat (the film flips the plate),
    # so the hero's left hand appears at film x 1210 and his right at 720,
    # while the chips leave the cards at x 440 (left), 1495 (right) and 960
    # (centre). A chip that has to cross the frame to reach the far palm crosses
    # the face doing it - which is the fault this round is fixing. Same side
    # out, same side in: 440 -> 720 (right hand), 1495 -> 1210 (left hand),
    # 960 -> 720 (right hand, bowed left over the head).
    #
    # Four closes, each starting 2 frames after the thing it grips arrives
    # (R13: the follow-through starts after contact, not with it):
    #   3.07 right  - chip 0, film 17.28 in s4 (scene 3.03)
    #   3.51 left   - chip 2, film 17.72 (scene 3.47)
    #   3.95 right  - chip 1, film 18.16 (scene 3.91)
    #   6.88 left   - the s3 report card forming in the hand, film 12.4
    # The two hands never close together, and no close is a single frame: 3
    # frames to bite, a hold, then a slower release. At 1.42x the fingers
    # travel 34 mm in world space, about 13 px on screen - visible as the gap
    # between them changing, which is what a hand at 20 px can say.
    # v32: three closures in forty seconds, one per chip, plus the hand that
    # takes the s3 sheet. Nothing else closes: the loop's other nine closures
    # were the tic the critique counted, and they are gone with the loop.
    # v60: one closure per delivery of S4_PLAN, one frame after the object
    # lands, held through the raise and released as it leaves the hand. The
    # chips' three closures are gone with the chips; these are built from the
    # plan so the hand and the object cannot be out of step.
    # v61: retimed with s4_hook - the lateral close now starts on the frame the
    # forward close does, so the two halves of one grip cannot disagree.
    GRIP_EVENTS = tuple(
        (land + 0.02, s4_side(st), 0.10, rel - land - 0.19, 0.14)
        for (kind, st, launch, land, rel, gone) in S4_PLAN) + (
                   (11.05, -1, 0.14, 1.85, 0.20),    # the s3 sheet
                   # v64: the s2 report, in the same hand, four frames after it
                   # lands (3.90) and open again by the frame it leaves (4.44).
                   (3.94, -1, 0.10, 0.24, 0.16),
                   # v43: the s2 digest, in the OTHER hand. The critique's
                   # fault 1: it lands at 9.66 and "the fingers never close".
                   # Four frames after the landing (R13: the follow-through
                   # starts after contact), a hold as long as the card's rest,
                   # and a slower release as the hand lets it go.
                   (9.72, 1, 0.10, 0.20, 0.16),
                   # v46: the s6 result, in the left hand that receives it.
                   # The critique's "the hero's hands stay open at his sides the
                   # whole way": through v45 the page rode the palm from 28.90 to
                   # the release and no finger ever closed on it, so in the film
                   # the mitten holding it belonged to a background bot. He now
                   # takes it at 30.5, holds it up for 0.30 s and lets go on the
                   # release frame, 30.90.
                   (30.40, -1, 0.10, 0.30, 0.10))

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

    # s6's "the palm opens toward the plate" is scene 2.25-2.55, where the left
    # hand is already at its dispatch apex: the fingers spread 6 mm wider than
    # they rest and the arm pushes 25 mm further out. A wrist roll to turn the
    # palm up was tried on paper and dropped - at 20 px the hand's orientation
    # does not read, but a hand whose fingers swing sideways does.
    def open_extra(t):
        # the s6 ask: the left palm opens toward the plate at 27.2 and holds
        # while the CTA is on screen
        if t <= 26.90 or t >= 31.30:
            return 0.0
        if t < 27.30:
            return 0.5 - 0.5 * math.cos(math.pi * (t - 26.90) / 0.40)
        if t < 30.90:
            return 1.0
        return 0.5 + 0.5 * math.cos(math.pi * (t - 30.90) / 0.40)

    # ---- v56: A PROP IN THE HERO'S HAND CLEARS IT ------------------------
    # The owner's note this round, verbatim: "the front one still has several
    # collisions with the sheets flying past and with the one he holds". He is
    # right, and v55 could not see it: every clearance number this file carries
    # from v44 to v55 was measured with a tool that read vork's euler angles as
    # degrees. They are RADIANS. The hand was therefore modelled 57x too small
    # and everything "measured clean" was measured against nothing.
    #
    # Measured properly (frame by frame, oriented boxes against oriented boxes,
    # both cuts), the v55 scene has these, all on the hero:
    #   landscape  s6Page   palm -76 mm, forearm -42, finger -34, 28.1-40.0
    #              assistBack  forearm -39, 11.6-13.4; palm -54, 13.33
    #              s2Slip  palm -19, 3.17-3.97
    #   portrait   s6Page   palm -96, finger -46, forearm -39, head shell -20
    #              assistBack  body -159 at 10.53; forearm -38
    #              s2Slip  upper arm -33, palm -29, body -15
    #
    # One cause underneath: the palm is a 181 x 99 x 70 mm slab centred on the
    # WRIST, so it reaches ~0.10 m from the joint in every direction, and a
    # sheet is held 0.10 m from the same joint facing the lens. Whenever the
    # wrist rolls, the slab sweeps through the sheet's plane.
    #
    # The fix is in the one direction that costs nothing: the view ray. A sheet
    # that faces the lens and moves along the ray does not move on screen at
    # all - it only changes size (1.7 % for 0.12 m at 7 m) and what it covers.
    # So a prop that would overlap the hand along the ray is pushed in FRONT of
    # it by exactly the overlap. The hand ends up behind the paper, which is
    # what a hand holding a sheet looks like, and no corner of the hand can
    # reach the sheet's plate.
    HAND_W = HAND_K * LAY["assist"]["scale"]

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
        keys = A_POSE[side]
        p_ = kf_c1(t, [(k[0], k[1]) for k in keys], loop=False)
        y_ = kf_c1(t, [(k[0], k[2]) for k in keys], loop=False)
        tk, ts = take(t, side)
        p_ -= TAKE_SHOULDER * ts
        sh = [SHOULDER[0] * side, SHOULDER[1], SHOULDER[2]]
        d_up = euler_rot([p_, y_, 0.0], upper_arm_vec(side))
        elb = [sh[i] + d_up[i] for i in range(3)]
        return [A["pos"][i] + ak * elb[i] for i in range(3)]

    def hero_hand_boxes(t, side):
        """The palm and the two fingers at t: (centre, half extents, the hand's
        own quaternion). Same solve the arm nodes are keyed from, so the boxes
        cannot disagree with what is rendered."""
        h = a_hand(t, side)
        q = a_frame(t, side)
        g = grip(t, side)
        spread = 0.017 + (0.004 * open_extra(t) if side < 0 else 0.0) - 0.003 * g
        # v59: the same forward close the jaw tracks are keyed with, so a prop
        # cleared against this hand is cleared against the hand that is drawn.
        hs, hy, hz = s3_hook(t) if side < 0 else (0.0, 0.0, 0.0)
        jy = -0.014 - 0.003 * g
        if hs > 0.0:
            jy = (1.0 - hs) * jy + hs * hy
        jaw_y = jy - 0.019                          # jaw node plus its plate
        loc = [((0.0, 0.0, 0.0), (0.031, 0.017, 0.012)),
               ((-spread, jaw_y, hz), (0.012, 0.019, 0.007)),
               ((spread, jaw_y, hz), (0.012, 0.019, 0.007))]
        out = []
        for c, half in loc:
            v = quat_rot(q, [HAND_W * c[k] for k in range(3)])
            out.append(([h[k] + v[k] for k in range(3)],
                        [HAND_W * half[k] for k in range(3)], q))
        # the forearm, as five balls on its axis: 26 mm of radius at this scale
        # is 37 mm, and it is the part a sheet at the wrist actually meets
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

    def clear_of_hand(p, half, q, t, side, gap=0.004, reach=0.30):
        """Push a prop along the view ray until it sits in front of the hero's
        hand. Returns p untouched when the two do not overlap along the ray, or
        when the prop is nowhere near the hand. `side` may be a tuple: a sheet
        thrown from the left hand passes the right one on its way out."""
        sides = (side,) if isinstance(side, int) else tuple(side)
        eye = cam_at(t)
        f = norm([CAM["target"][k] - eye[k] for k in range(3)])
        # How near the hand the prop is, as a smooth weight, from the real
        # separation between the sheet's plate and the hand's boxes - not from
        # the distance between two centres, which is 0.45 m for a sheet lying
        # on a palm and also for a sheet parked at the far end of the bench.
        # Full push at contact, none from 0.15 m clear.
        near = 0.0
        for sd in sides:
            for c, hh, hq in hero_hand_boxes(t, sd):
                near = max(near, 1.0 - smoothstep(0.03, 0.15,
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
        shift = (s_page - (s_hand - gap)) * near
        return [p[k] - f[k] * shift for k in range(3)]

    # The loop the owner asked for, made visible. The window sits just above his
    # head, so every hop is short and none of them crosses the title band.
    WINDOW_PT = [0.02, 0.62, 0.36]
    # v33: the request lands at 2.98, not 3.62. The copy puts the user's question
    # on screen at 3.00 and his answer at 3.35, so a packet that arrived at 3.62
    # was landing AFTER the answer it was supposed to cause. His hand is at its
    # reach apex from 3.00 to 3.60 (A_POSE side 1), so it lands in an open palm.
    # v41b: reqDown is gone. The request used to arrive as a PACKET that landed
    # in his right palm at 2.98 and then had nowhere to go; it is now the
    # s2Slip page, which lands in the LEFT palm at 3.02 and is thrown to the
    # documents worker at 4.25 (see the s2Slip block). A packet and a page
    # cannot both be the request in one beat.
    flight("ansUp", a_hand(8.20, 1), WINDOW_PT, 8.16, 8.74, arc=0.05)
    flight("ansUp2", a_hand(29.90, -1), WINDOW_PT, 29.90, 30.48, arc=0.05)

    # ---- the panel link: the film's only connection grammar ---------------
    # v33, the copy's picture 1 and the owner's point 2. The bubble at 3.35
    # appeared out of nowhere and nothing tied it to the fifth worker; with the
    # top node gone, his line to the window is the only connection grammar the
    # film has left, and the loop he asked for IS this line. Two events:
    #
    #   3.04-3.38  up    his answer leaves his hand and reaches the window as
    #                    the bubble lands (film 3.35)
    #   6.28-6.56  down  the file leaves the window and lands in his palm, and
    #                    he nods on it (film 6.30)
    #
    # They are HAIRLINES, not packets. The copy asks for "thin, brief, the
    # film's own vocabulary - not a beam", and the vocabulary it names is the
    # wire the integrations bot already draws: same primitive (grow_line), a
    # third of its width, and it DISSOLVES instead of being reeled back, because
    # a thread that retracts into his hand reads as "he takes it back".
    #
    # Why an arc and not a straight line: measured against his own head, a
    # straight hand->window line passes 3.8 px from the head's silhouette in the
    # landscape at 3.35 and CROSSES it by 10 px in the portrait at 6.30. The
    # chain has closed a chip through this face twice; a hairline through it is
    # the same fault at a smaller size. The line is a quadratic arc pushed
    # 0.42 m to the camera's right, which puts its closest approach at 64-112 px
    # in all four cases (both cuts, both events) and keeps it in the empty gap
    # between him and the media worker - the corridor the request and the answer
    # already use.
    LINK_W, LINK_W1 = 0.0085, 0.0046
    LINK_LUM = 2.10
    # v37, the critique's fault 1. Measured on the v36 plate: the line was fully
    # lit for 276 of 276 samples only at 3.40-3.83 and 6.53-6.97 - 23 % of the
    # beat - and both ends were a one-frame pop (276 -> 12 at 3.87, 276 -> 1 at
    # 7.00) on the brightest linear thing in the frame. The GEOMETRY below is
    # v36's and is not touched: the corner, the bead, the 8 mm bow, the width.
    # What changed is the envelope:
    #   - each firing is held 1.35 s instead of 0.18;
    #   - its fall is 6 frames instead of one sample;
    #   - between them the line stays as a 38 % thread, so the room is never
    #     unconnected;
    #   - it is drawn out of the corner at 3.04 and pulled back into it at
    #     7.95, which is 0.07 s before the film's panel starts to leave (8.02),
    #     so the line is gone with the window it belongs to and not after it.
    # v38: 0.38 -> 0.22. The critique measured the v37 thread at luma 190
    # against the flare's 213 - 89 % of it, because the emissive saturates - so
    # the two firings did not land at all and the line read as one continuous
    # wire for 4.9 s. At 0.22 the thread is still a line (the room is never
    # unconnected) and the firings are a step you can see.
    LINK_THREAD = 0.22          # idle level between the two firings
    LINK_DRAW = 3.04            # the thread draws out of the corner
    LINK_FIRINGS = ((3.40, 4.75), (6.36, 7.55))   # (full from, full to)
    LINK_END = 7.72             # retraction begins
    LINK_RETRACT = 0.28         # 8-9 frames; gone by 8.00, panel leaves 8.02
    LINK_RISE, LINK_FALL = 0.18, 0.20   # 5-6 frames in, 6 frames out
    # the spark that leads each firing along the same arc: (from, to)
    LINK_PACKETS = ((3.04, 3.42), (6.24, 6.62))
    LINK_PACKET_R = 0.010

    def panel_link(name, mat, bead_fn, bow):
        """One hairline from the panel's corner to the antenna bead: drawn,
        held, flared twice, pulled back.

        v36, the critique's fault 2, measured on the delivered v35 film at 6.5:
        the panel's bottom edge is at y 640 and the bead's top at y 654, and the
        only thread between them was 10 px of 1-2 px line - "a speck you cannot
        read as 'the answer comes through him', in the beat that has to explain
        the product". The top end is now the panel's bottom-left CORNER, which
        is 570 px away from the bead in the landscape and 420 in the portrait.

        The end is anchored to a SCREEN point and not to a room point, and that
        is the whole of the work: the film's panel is DOM, fixed to the frame,
        while the plate's camera drifts 0.43 m across s2. A fixed room point
        that sits on the panel's corner at 6.5 is 120 px off it at 3.0, so a
        static anchor would slide out from under the panel during the very beat
        it explains. So the node's translation, rotation and length are re-keyed
        every sample: the top end follows the corner as the camera moves, the
        bottom end stays on the bead (which itself swings on the antenna mast).

        The bow is a sag of a few centimetres along local x - which, on a line
        that runs across the frame, is vertical. A line 570 px long lying 15 px
        under a panel's edge reads as the panel's border; a line that hangs away
        from it reads as a wire.
        """
        p0 = corner_world(LINK_FIRINGS[0][0])
        p1 = bead_fn(LINK_FIRINGS[0][0])
        length_ref = math.dist(p0, p1)
        n = grow_arc(name, p0, p1, bow, LINK_W, mat,
                     cam=cam_at(LINK_FIRINGS[0][0]), seg=0.05,
                     width_end=LINK_W1)
        n["scale"] = [1.0, 1.0, 1.0]
        nodes.append(n)
        # The spark is a WORLD node and not a child: the line's own y scale is
        # the draw, so a child's local y would be squashed toward the corner for
        # exactly the frames the spark is travelling. Its position is solved from
        # the same per-sample frame the line is, one Bezier evaluation ahead.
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
                    # 3 frames at each end, so the spark is not a dot that
                    # switches on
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

    # v35 ended both legs on the antenna bead and cost the film its long line:
    # the visible hairline was 26 px. v36 keeps the bead as the bottom end - it
    # is the one point under the window with clear air in both cuts, and the
    # v35 note has the arithmetic - and takes the top end away from the window
    # point (which sat under the panel, 15 px above the bead) to the panel's
    # bottom-left corner. In the landscape the line now runs 570 px from (397,
    # 632) to the bead at (965, 668): over the hero's crown at y 684 with 16 px
    # to spare, above the media worker's head at 740, and clear of every face.
    # The bead still flares on both events (ASSIST_TIP), so the landing point
    # has its own light.
    BEAD_Y = BENCH_TOP + (HEAD_Y + 0.252) * LAY["assist"]["scale"]

    def link_pt(t):
        # the bead's actual, animated position: the mast swings with the head
        return bead_pt(t)

    # v47, the owner's item 5 / the editor's B2: THE THREAD FROM THE ANTENNA TO
    # THE WINDOW IS GONE. It read as a tether and it meant nothing: the window
    # is a chat, and the action in s2 is a request and an answer, not a cable
    # from the character's head to the interface. panel_link() and the spark
    # that led it are not emitted any more; the bead still flares on the
    # answer's arrival, which is a tell, not a line.
    # panel_link("link", "LINK_UP", link_pt, 0.008)

    # The bead answers each link: a short rise as the thread lands, a slower
    # fall. Same envelope shape as the chest badge, so the body has one
    # vocabulary. 3.60 -> 6.20 peak, i.e. +70% on a 19 px ball.
    # v37: the flare is on the SPARK's arrival (3.42, 6.62), not on the moment
    # the line started drawing, so the bead lights because something reached it.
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

    # ---- the faces: blinks and one smile -------------------------------
    # v34, the owner's point 3. Five faces, nine blinks each at different
    # moments, none of them together: at 20 px an eye that closes is the
    # difference between a machine that is on and a machine that is waiting.
    # No blink lands inside 21.5-26.9: that window is the night render, which
    # is a separate pass of the same performance and must stay frame-identical
    # to the day or the crossfade would ghost an eyelid.
    BLINKS = {
        "assistHead": (1.32, 4.58, 7.04, 10.92, 14.26, 17.86, 20.34, 27.94, 31.42),
        "head_docs":  (0.94, 3.24, 5.86, 8.72, 12.14, 15.78, 19.36, 27.62, 30.58),
        "head_code":  (1.66, 4.34, 7.58, 11.44, 14.88, 18.62, 20.88, 28.12, 31.86),
        "head_media": (2.08, 5.12, 8.14, 11.92, 15.16, 19.92, 27.34, 30.12),
        "head_net":   (1.12, 3.88, 6.92, 10.42, 13.94, 17.44, 20.66, 27.68, 31.08),
    }
    for head_name, times in BLINKS.items():
        for side in (-1, 1):
            for part in ("Eye", "Pupil", "Spark"):
                anim.append(blink(f"{head_name}{part}{side}", times))

    # v35: the smile is a BEND, not a widening - see smile_bend(). Five faces,
    # each with its own two moments, and none of them inside 21.5-26.9 (the
    # night window has to stay frame-identical to the day). Every event is
    # earned by something the bot has just done or just received.
    SMILES = {
        "assistHead": (3.52, 6.70, 27.30),   # answered the window, took the file, CTA
        "head_docs": (4.60, 13.20),          # the hero glanced at it; its page turned
        "head_code": (9.70, 19.00),          # its row was taken
        "head_media": (6.00, 15.60),         # its slide was accepted; the beat opens
        "head_net": (3.90, 18.00),           # a star connected; the bundle is clamped
    }
    for head_name, events in SMILES.items():
        anim.extend(smile_bend(head_name, events, duration=duration,
                               steps=STEPS))

    # v36: the brow, two frames behind the mouth. Same events as the smile plus
    # one of its own on the hero, so the face answers twice in a beat instead of
    # once; the tilt is the worker's own static value, kept.
    BROW_EVENTS = {
        "assistHead": (2.10, 3.56, 6.74, 27.34),
        "head_docs":  (4.64, 13.24),
        "head_code":  (9.74, 19.04),
        "head_media": (6.04, 15.64),
        "head_net":   (3.94, 18.04),
    }
    for head_name, events in BROW_EVENTS.items():
        kind = head_name.replace("head_", "").replace("assistHead", "assist")
        anim.extend(brow_raise(head_name, events,
                               tilt=BROW_TILT.get(kind, 0.0),
                               duration=duration, steps=STEPS))


    for side in (-1, 1):
        arm_name, parts = aarms[side]
        ja, jb = [], []
        for i in range(STEPS + 1):
            t = duration * i / float(STEPS)
            # v47: two flat plates slide together - no thumb, no distal curl,
            # nothing inside the finger. Open 30 mm each side of centre, closed
            # 10 mm, so the pair meets over the card with a 4 mm gap that is
            # the sheet and nothing else.
            spread = 0.017 + (0.004 * open_extra(t) if side < 0 else 0.0)
            g = grip(t, side)
            spread -= 0.003 * g
            # v59: the hero's left jaw also closes FORWARD onto the paper (see
            # s3_hook). Zero everywhere else, so no other hand in the film moves
            # differently: the hook is only the s3 sheet's grip.
            hs, hy, hz = s3_hook(t) if side < 0 else (0.0, 0.0, 0.0)
            h4s, h4y, h4z = s4_hook(t, side)
            if h4s > hs:
                hs, hy, hz = h4s, h4y, h4z
            jy = -0.014 - 0.003 * g
            if hs > 0.0:
                jy = (1.0 - hs) * jy + hs * hy
            ja.append([round(t, 4), [round(-spread, 5), round(jy, 5), round(hz, 5)]])
            jb.append([round(t, 4), [round(spread, 5), round(jy, 5), round(hz, 5)]])
        anim.append({"tracks": [{"path": ["nodes", parts["jaw"][0], "translation"],
                                 "keys": ja, "interpolation": "LINEAR"}]})
        anim.append({"tracks": [{"path": ["nodes", parts["jaw"][1], "translation"],
                                 "keys": jb, "interpolation": "LINEAR"}]})
    # ---- the props that travel ------------------------------------------
    # Two objects, both keyed against a_hand() so they sit in the palm while
    # held:
    #   assistTask  a violet task card. Held in the right hand, released at
    #               1.55 s toward the media station, and ABSORBED by the
    #               station at 2.05-2.35.
    #               v31: it used to come back into the hand at 2.85 and stay
    #               there for the rest of the loop - which meant the right palm
    #               was full of card at exactly the moment the film's three
    #               task chips are supposed to land in it. Measured on a still
    #               at 3.60, the card is larger than the hand and covers the
    #               fingers. "He dispatches a task and it is accepted" is also
    #               the truer reading than "he takes it back".
    #   assistBack  a sheet. It leaves the documents station at 4.35, arrives
    #               in the left hand at 5.0, is held up and looked at until
    #               6.10, then lifts and shrinks away by 6.70. That is the
    #               return leg, from the station that makes paper. v31: the
    #               exit moved 0.4 s earlier so the hand is empty when it
    #               closes on the s3 report card at 6.88.
    # Both are world-space nodes: they are not part of the group, so the
    # group's scale does not touch them and their arcs stay in metres.
    # v41: THE TASK CARD IS GONE. Through v40 the hero released a violet card at
    # 4.60 that flew to the media station and was "absorbed" there - it shrank to
    # a thousandth in 0.35 s, which is the vanish the brief forbids, and the
    # media station's desk sits 100 px from the bottom of the frame and behind
    # its own bot, so there was nowhere for it to land that a viewer would see.
    # The s2 exchange does not need it: the panel's request draws (3.04), the
    # documents station starts work (3.30) and the digest arrives in the hero's
    # hand (9.18). One carrier per beat, and that carrier is the DOM card.

    DOCS_HAND = [LAY["place"]["docs"][0] + 0.16, BENCH_TOP + 0.46,
                 LAY["place"]["docs"][2] + 0.08]
    back = sheet("assistBack", [0.135, 0.175], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0],
                 title=True)
    # v43: the sheet the hero holds at 11-13 is the same document as the one
    # that lands on the plate at 31.7 - the report - so it carries the same teal
    # rule and letterhead. The critique's s3 note: "the sheet the hero holds for
    # 2.6 s is the same white page as the four floating ones", and it was; the
    # mark is what makes it the RESULT rather than more stock paper.
    brand_sheet(back, [0.135, 0.175])
    back["rotation"] = {"euler": [round(1.15, 5), round(-0.12, 5), 0.0]}
    nodes.append(back)
    # the s3 card's own box, measured on the delivered plate: x 360-1560,
    # y 486-739 at 1920x1080. The page is aimed 50 px inside its bottom edge and
    # 240 px left of the hero's head (which is centred at x 945).
    # v41: 690 -> 600. The critique asks the editor to move this card UP (its
    # bottom edge at 655 instead of 739, so the hero's antenna bead clears it),
    # and a page hidden behind the card's bottom at 690 would be out in the air
    # in the version that moves. 600 is inside the card in BOTH rects
    # (486-739 and 415-655), so the page is hidden whichever the editor ships.
    # per cut: the s3 card's own box. Landscape 360-1560 x 486-739 (and, after
    # the critique's fix, 415-655); portrait #acard is 120-900 x 620-1010 when
    # open. The point is inside the card in every one of those rects, so the
    # page is hidden whichever the editor ships.
    #
    # v63: 700 -> 812 IN THE LANDSCAPE, and the reason is the owner's reading of
    # the beat, not the card. "в той же сцене в момент ответа бота в чате
    # улетает файл к переднему и от него к заднему боту, хотя логичнее было бы
    # ровно наоборот". He is right about what is on screen: the hand is at
    # x 802, so a destination of 700 is a 100 px climb up and LEFT, and 700 is
    # exactly the code worker's column (his head spans 660-771 at 13.5). The
    # sheet therefore crossed the gap and came to rest directly above the back
    # worker - a hand-off to him, which is the opposite of the flow: the agents
    # send work IN, the hero gives the result to the chat.
    #
    # 816 is the middle of the only gap on that row: the code worker's head
    # ends at 771, the hero's begins at 854, and the 57 px page clears both by
    # 5 px all the way up (the rise's forward bow widens it by 3 px at mid-
    # height, which is the 13 px of slack this gap has). The rise is a 14 px
    # climb: the sheet goes UP out of his hand into the card, not sideways to
    # anybody. It is still inside the card in all three
    # rects (x 328-1585, y 366-619 on the delivered v62 film).
    S3_PX = (816, 590) if layout == "landscape" else (420, 880)
    # the rise's duration, per cut: the portrait's palm sits 540 px below the
    # card's middle and 0.58 s put the page through it at 74 px a frame (5.5 m/s,
    # a thrown sheet); one second makes it 18 px a frame, which is a hand
    # carrying a page.
    S3_LEG = 0.58 if layout == "landscape" else 1.00
    S3_END = 14.30 if layout == "landscape" else 14.70
    S3_CARD_PT = screen_world(S3_PX[0], S3_PX[1], cam_at(13.5), CAM["target"],
                              CAM["lens"], res[0], res[1], 6.6)
    # ---- v51: THE SHEET IS WELDED TO THE HAND ------------------------------
    # The owner: "the front one can still turn his palm while the document is
    # in it and they pass through each other". Until v50 the page was placed
    # with a WORLD offset under the wrist and spun 180 deg about its own axis,
    # and the hand was a separate object standing still: on frame 348 of the
    # delivered file the sheet's edge crosses the palm and both fingers.
    #
    # Two changes, and they are one idea:
    #   * the offset is now expressed in the HAND's frame and rotated by the
    #     hand's own quaternion every sample, so the paper cannot leave the
    #     grip no matter what the arm does;
    #   * the turn is the wrist's yaw (WRIST_TURN), so the paper and the palm
    #     go round together. There is no relative motion left to intersect.
    # The offsets are taken AT THE GRIP FRAME (11.00), which is where the
    # accepted v48 placement is reproduced exactly: the sheet's plane moves
    # from 20 mm to 30 mm in front of the wrist, because at 20 mm it sat 4.6 mm
    # INSIDE the palm's front face (the palm is 2.05 x 24 mm deep) - hidden by
    # the palm, but an intersection all the same, and the owner's note is that
    # there must not be one in any frame. 30 mm clears the palm by 5.4 mm.
    S3_T0 = 11.00
    # v51: the rise into the card starts 0.22 s later than it used to, while
    # the arm is already falling away from the paper (see the rise branch).
    S3_RISE0 = 13.22
    # ---- v58: THE PAGE'S PLACE IN THE HAND ---------------------------------
    # The offset is in the HAND's own frame and is measured from the hand's
    # geometry, not chosen to make a frame look right:
    #
    #   the palm is 180.5 x 99.0 x 69.9 mm at this hand's scale (2.05 x 1.42),
    #   so its front face - the one the palm's normal points out of - is
    #   34.9 mm from the wrist. The page is 11 mm thick.
    #
    #   z = 34.9 (palm's face) + 3.0 (a sheet rests on a palm; the forearm's
    #       rod is 37 mm in radius and already pokes 2.1 mm through the palm's
    #       own face, so anything closer than 2.2 mm is inside the rod) + 5.5
    #       (half the page's thickness)                    = 43.4 mm
    #   y = 45.5 mm: the page's bottom edge 42.0 mm below the wrist, with the
    #       fingers' upper faces rising 14.3 mm over it once they close forward
    #       (v59, s3_hook). Through v58 the edge sat ON the fingers' upper edge
    #       and the fingers were 69 mm behind the page, which is the "balanced
    #       on the hand" QA measured.
    #
    # So the palm covers the page's lower 88 mm of 175, and the page cannot
    # leave either of them: it is one
    # constant in the hand's frame, rotated by the hand's own quaternion every
    # sample. There is no clear_of_hand() push here any more - the push was the
    # 331 mm of air between the hand and the page (see the v58 note in a_solve).
    S3_PAGE_OFF = [0.0, 0.0455, 0.0434]
    # the sheet's local axes are X across, Y = its normal, Z = its length, and
    # its head is printed at -Z. The hand's are X across, Y up the forearm,
    # Z out of the palm. R_x(+90) sends the page's normal onto the hand's +Z and
    # the page's head onto the hand's +Y: the page lies on the palm, upright.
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
            # v58: ONE CURVE, ARRIVING FROM IN FRONT OF THE PALM.
            # Through v57 this was two legs: a Bezier to a point 0.15 m under
            # the hand, then a 0.16 s slide. That was written for a palm that
            # lay face-up; with the palm facing the lens the slide has to come
            # from the front, and two legs put a velocity dip and a second
            # acceleration into the arrival (measured 0.33 -> 0.43 -> 1.63 m/s
            # across 10.83-10.90 - a sheet that slows, then darts). One Bezier
            # with its last control point 0.16 m in front of the palm's face
            # arrives along the lens axis and decelerates into the hand.
            u = (t - 10.05) / 0.95
            u = u * u * (3 - 2 * u)
            _v = 1.0 - u
            # v56: in the portrait it comes round the FRONT of him. The
            # portrait's documents station is on the other side of the frame
            # (x +0.56 against the landscape's -1.9), so the same curve crosses
            # the hero's own chest: measured -159 mm inside his body at 10.53.
            # A sheet passed to a hand goes in front of the body it passes, so
            # the first control point is pushed to the front on this cut only.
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
            # v58: AND IT COMES IN FROM THE FRONT. A single cubic cannot both
            # start behind the hero's hand and arrive on its palm: the middle
            # of a cubic is dominated by its endpoints, so the curve dips
            # behind the palm's plane just before it reaches it (measured
            # -35 mm at 10.70 on the portrait, with the page's centre inside
            # the palm's own box). A bow along the PALM'S NORMAL that vanishes
            # at both ends of the arrival keeps the whole approach in front of
            # the hand and still lands exactly on it.
            _n = quat_rot(a_frame(t, -1), [0.0, 0.0, 1.0])
            _bow = (0.40 if layout == "portrait" else 0.34) * math.sin(math.pi * u)
            p = [p[j] + _n[j] * _bow for j in range(3)]
            u = min(1.0, (t - 10.05) / 0.95)
            sc = max(0.001, min(1.0, u * 3.0))
        elif t <= S3_RISE0:
            # v51: and it waits in the hand while the arm starts to fall. The
            # rise is the same 0.58 s, moved 0.22 s later: the hand is already
            # on its way down at 13.10 and the sheet has room to go up.
            # v58: it rides the hand right up to the rise (it used to freeze at
            # 13.00 while the hand kept turning, which put the palm 0.3-1.0 mm
            # into the page for four frames).
            p = held
            sc = 1.0
        elif t <= S3_RISE0 + S3_LEG:
            # v41: the report does not shrink away in the hand. It rises into
            # the s3 card - the row «сводка.pdf 6 стр.» lands at 13.15, so the
            # page goes up into the card at the moment the card names it - and
            # is hidden behind the card's own fill, which is opaque.
            # v51: it leaves the hand FORWARD. The card's bottom edge is
            # 0.55 m above the grip, and the palm at this scale is 181 x 99 x
            # 70 mm, so a plain rise takes the sheet's top edge through the
            # hand it has just left (measured -9.9 mm at 13.33 without the
            # bow). The page goes out toward the lens on its way up: at 6.9 m
            # the bow is 12 px, and the sheet is climbing into the card's own
            # bottom edge, which hides it.
            u = (t - S3_RISE0) / S3_LEG
            u = u * u * (3 - 2 * u)
            # v58: the page now starts AT THE WRIST (it used to hang 0.33 m in
            # front of it), so a straight line to the card leaves through the
            # hand: measured -26.8 mm inside the forearm at 13.33 in the
            # portrait. The rise is a quadratic Bezier whose control point lifts
            # the sheet UP and TOWARD the lens first - out of the palm before it
            # travels - which is also how a hand gives a page up.
            _c3 = [_held_end[0], _held_end[1] + 0.30, _held_end[2] + 0.22]
            _v3 = 1.0 - u
            p = [(_v3 ** 2) * _held_end[j] + 2 * _v3 * u * _c3[j]
                 + (u ** 2) * S3_CARD_PT[j] for j in range(3)]
            # v56: 0.16 -> 0.30 in the portrait. The rise takes the sheet up
            # past the hero's own ear (measured -32.6 mm at 13.47 on the
            # portrait cut, where the card's bottom edge sits closer to his
            # head than the landscape's does).
            p[2] += (0.16 if layout == "landscape" else 0.30) * math.sin(math.pi * u)
            p[1] += 0.030 * math.sin(math.pi * u)
            if layout == "portrait":
                # ... and it goes up the LEFT of his head: the card's bottom
                # edge is 0.25 m behind his ear on this cut, so the rise crosses
                # the ear's own radius (measured -27 mm at 13.50).
                p[0] -= 0.11 * math.sin(math.pi * u)
            # and it DIPS before it goes up: 30 mm down over the first 0.13 s
            # and back, which is a sheet settling in the hand before it is
            # drawn away - the anticipation the brief asks for, and it buys
            # the clearance the bow alone does not.
            _uu = (t - S3_RISE0) / S3_LEG
            p[1] -= 0.030 * math.sin(math.pi * min(1.0, _uu * 2.2))
            sc = 1.0
        elif t <= S3_END:
            # gone behind the card: the shrink happens where nothing can see it,
            # so nothing pops when the card leaves at 15.4
            p = list(S3_CARD_PT)
            u = (t - S3_RISE0 - S3_LEG) / (S3_END - S3_RISE0 - S3_LEG)
            sc = 1.0 - 0.999 * (u * u * (3 - 2 * u))
        else:
            p = list(DOCS_HAND)
            sc = 0.001
        kb2.append([round(t, 4), [round(c, 5) for c in p]])
        ks2.append([round(t, 4), [round(sc, 4)] * 3])
        # the orientation: welded to the hand from the catch on, and eased into
        # it over the flight so the change of parent is not a step
        if t <= 11.00:
            w = 0.0 if t <= 10.05 else smoothstep(10.05, 11.00, t)
            q = _slerp(_r0q, held_q, w)
        elif t <= S3_RISE0:
            q = held_q
        else:
            # v51: and it leaves the hand with the pose it had in it. Through
            # 13.0 the sheet is rising into the card while the wrist starts its
            # unwind at 13.10; a paper that keeps riding the hand it has left
            # swings back through the palm (measured -10 mm at 13.03).
            q = _q_end
        # v58: NO clear_of_hand() FOR THIS SHEET, IN EITHER DIRECTION.
        # v56 pushed the report out of the hand along the lens axis, and that
        # push is what put it 331 mm in front of the palm for the whole hold -
        # the "hangs in the air beside the forearm" the owner is looking at.
        # It is not needed any more: the page comes in along the lens axis and
        # lands on a palm that is facing the lens, so nothing crosses anything
        # (measured: 237 mm clear at 10.97, 3.0 mm at 11.00). Keeping it only
        # while the sheet flies in was worse than removing it - the push ramps
        # up as the page nears the hand, so the page jumped 0.26 m in z on the
        # frame the guard switched off, and 0.33 m on the frame the push
        # reached full strength (measured on the portrait build).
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

    # ---- v41: THE RESULT LEAVES BY ITSELF -------------------------------
    # The owner's grammar, step 5 and 6: "the result comes back to the hero,
    # and the hero gives the result to the viewer - it flies out of his hands
    # towards the camera or the CTA plate, not into empty sky". And the brief's
    # s6 line is exact: "the result arrives in the hand and flies to the plate;
    # the line into empty sky is replaced by this gesture".
    #
    # So the v40 cable - a background wire from the net bot's hand to the
    # plate's top edge - is GONE, and with it the fifth link (S6_LINK) that
    # aimed the net bot's arm at it. The critique's fault 1 was that this cable
    # crossed the right worker's face and its antenna bead in the portrait and
    # ended on his mouth in the landscape; a cable that has to be routed around
    # the characters in the last frame of the film is a cable the frame does
    # not want. What the frame wants is the film's own subject: a document.
    #
    # One page, three acts, all of them visible:
    #   lift    26.70-28.90  it rises out of the documents station's tray and
    #                        crosses the row to the hero's open left palm
    #   hold    28.90-30.60  he holds it up to the lens, tilted back
    #   release 30.60-31.70  it leaves his hand and lands on the CTA plate's
    #                        top edge, where the plate's own fill takes it
    # Both ends are on screen and nameable: a tray of paper at one end, the
    # invitation at the other. The page always faces the lens (its normal is
    # the camera direction tilted back), because a sheet seen edge-on is a
    # grey line.
    # v49: the page leaves the documents worker's hand, not the pile.
    #   26.70  the fingers close on it (HO_GRIP, the documents block)
    #   26.70-26.98  it rides that hand up out of the stack
    #   26.98  it leaves the hand at the top of the sweep (HO_REL)
    #   28.22  it lands in the hero's open left palm, which has been waiting
    #          for it since 27.20
    # QA v47, fault 1, is the reason for all of this: the v48 page left the
    # stack at 26.55 with no hand within 0.5 m of it.
    S6_GRIP = 26.70
    S6_THROW = 26.98
    S6_CATCH = 28.22
    # the old name, kept because the later phases (the hero's release at 30.90
    # and the yaw ramp) are keyed off the frame the page is in a HAND
    S6_LIFT = (S6_GRIP, S6_CATCH)
    # v43: the hold is 0.4 s, not 1.7. The critique's fault 1 measured the frame
    # still from 28.27 to 31.17 - 2.93 s, the longest near-still in the film, in
    # its payoff - because the page arrived in the palm and then only rode it to
    # the plate. The brief's step 2 asks for a visible act in the hand, so the
    # page is TURNED OVER in the palm at 29.30 and released at 29.70:
    #   28.90-29.30  held, still (0.4 s - the settle after the catch)
    #   29.30-29.70  turned over: 180 deg about the page's vertical axis, so the
    #                hand is seen to do something with the result
    #   29.70-...    released: the turn carries on through the flight and the
    #                page squares up to the lens over the last 0.3 s
    S6_HOLD_END = 29.30
    S6_TURN_END = 29.70
    S6_LAND = 31.70
    # ---- v44: THE RESULT COMES AT THE VIEWER, NOT INTO A HOLE --------------
    # The critique's fault 1, and it corrects its own v41 note. The page was
    # released at 29.70 and parked on the plate's bottom edge: 100 px in 1.8 s
    # (55 px/s) on an object that is 0.37 % of the frame, into the one patch of
    # air left free between the plate's left end (719) and the hero's head
    # (840) - "no overlap, no shadow, no contact - a 3D sheet aligned to a DOM
    # pill". The payoff's stillest run grew from 2.93 s to 3.27 s and the viewer
    # got 0.7 s of a readable face.
    #
    # A page that crosses the lens needs no hole. So:
    #   30.90  released, 0.4 s after the turn (the settle after the act)
    #   31.10  face squared to the lens, spin complete
    #   31.10-32.30  it comes AT the camera: the depth closes 5.95 -> 2.35 m, so
    #          its apparent size grows 2.6x by perspective alone (the node's own
    #          scale stays 1: a sheet that grows in its own space is a sticker,
    #          one that grows because it is nearer is an object) and it leaves
    #          through the bottom edge, clear of the plate and of the hero's face
    #   32.30-     the frame is clean for the last half second under the fade
    #
    # The path is authored in SCREEN space plus depth, not as a 3D chord: the
    # screen path is what the frame sees, and a straight 3D line from a palm at
    # (782, 747) to a point near the lens slides off-centre in a direction the
    # author cannot set. screen_world() turns each key back into a room point.
    #
    # The portrait releases at 30.70 and is at its final presentation by 31.20 -
    # the critique's portrait note - so the result is readable for 1.2 s before
    # the fade at 32.45. It keeps creeping toward the lens until the last frame,
    # so the beat never freezes. It cannot grow as far as the landscape's 2.6x:
    # the portrait's free air between the plate's bottom edge (893) and the
    # hero's head top (1200) is 307 px, and a 2.6x page is 257 px tall.
    # v45: the shelf. Through v44 the growth curve peaked exactly where the
    # sheet stopped existing - 1.6x was all the viewer got, and 0.3 s of that
    # was a sliver sliding out of the bottom edge (critique v43, fault 1).
    # The path now climbs to 2.0x (156 x 200 px) by 31.50, holds it while the
    # whole sheet is in frame, and only then leaves - in 0.25 s, so the exit is
    # an exit and not a two-second drift.
    #
    # The authored y is 24 px ABOVE the frame's own target, and that is a
    # measurement, not a fudge: the editor's composite places the background
    # 10 px left and 24 px down (measured by correlating the row and column
    # profiles of my clip against the delivered film at 32.0 - the film's row y
    # is my row y-24, best fit over 800 rows, RMSE 13). Everything the critic
    # measures is in the film, so the plateau is authored where the FILM needs
    # it: top edge 846 here is 870 there.
    # v48: THE SAME ENDING AS THE VERTICAL. QA v46, fault 5: through v47 the
    # horizontal grew the page to 2.0x under the plate, then wiped it through
    # the lens - "it shrinks from 285 px to nothing and the last 0.5 s the hero
    # stands with an empty chest, while in the vertical the same sheet stays on
    # the chest until 32.6". The wipe was the v46 answer to a different fault
    # (a small card falling off the bottom edge) and it cost the film its last
    # object. The page now rides the hero's own left hand down onto his chest
    # and stays there, in the hand, to the last frame of both cuts.
    #
    # The keys are the palm's own projection (S6DEBUG at 6.7 m) - (784,775) at
    # 30.90, (778,800) at 31.10, (867,862) at 31.30, (955,903) at 31.50,
    # (966,909) at 32.40 - offset 8 px right and 34 px down, so the palm lies
    # across the page's top third the way it does in the portrait. The depth is
    # the tight one: his torso's front face is at z 0.935 (assistBodyBody is
    # 0.26 m deep at 1.42) and the palm at 32.0 is at 0.964, so there are 30 mm
    # of air between the chest and the hand and the page has to sit inside it -
    # 0.02 m behind the palm. The first pass put it 0.14 m back, which is inside
    # his chest: the page was invisible at 32.0 and only the hand showed.
    S6_FLY = [
        # (t, sx, sy, depth) - sx/sy in frame pixels, depth along the view axis
        # None = the palm's own projection - INCLUDING its depth (v46). Through
        # v45 the depth was a constant while the palm moves, and the page jumped
        # 0.61 m away from the camera on the release frame.
        (30.90, None, None, None),
        # the page rides the palm exactly until the hand is over the chest, and
        # only then settles the 30 px that put the palm across its top edge -
        # a slip spread over 0.25 s while the hand decelerates, 1.6 px a frame,
        # instead of the 34 px in 0.2 s the first pass put at the release.
        (31.10, 778.0, 800.0, 6.83),
        (31.30, 867.0, 864.0, 6.65),
        (31.55, 961.0, 933.0, 6.73),   # on the chest, under his palm
        (32.30, 966.0, 938.0, 6.725),  # 5 px of settle, no dead hold
        (33.20, 969.0, 940.0, 6.72),
        (40.00, 972.0, 941.0, 6.715),  # still in his hand at the last frame
    ]
    S6_FLY_PORTRAIT = [
        # v47, the owner's item 1: "the portrait's result goes into HIS hand and
        # comes down onto his chest, not into the hand of a bot standing behind
        # him". Through v46 the page rose to the upper left and hung there at
        # 2.6 m - in front of the code worker's head, held by nobody, which is
        # what "the hand of a bot behind him" describes. Now it goes DOWN: out
        # of the raised left hand at 30.90, across and down to the chest, and it
        # rests there against him with his palm on its top edge until the fade.
        # The hand is at (554, 1433) at 4.01 m from 31.55 (the A_POSE tail), so
        # the page is placed under it, not through it: its top edge 12 px below
        # the palm's centre, its face square to the lens.
        (30.90, None, None, 4.20),      # the palm's own projection
        (31.10, 300.0, 1215.0, 4.10),
        (31.40, 500.0, 1435.0, 3.94),   # in front of the arm that reaches for it
        # v48: the depth is 4.00 and stays there; what changes is that the page
        # no longer DRIFTS. Through v47 the screen-space keys held it at a
        # fixed depth while the camera pushed, so between 32.6 and 36.0 it sank
        # 0.17 m into his chest and came out again. From 31.75 it is the palm's
        # own position plus S6_OFF, so it holds this depth to the last frame.
        #
        # Still wrong: his own forearm crosses the space between the chest and
        # the hand, and from about 32.5 the arm's silhouette cuts a pale wedge
        # across the page's right half that hides two of its four rules. It is
        # a real occlusion, not an intersection - moving the page +45 mm clears
        # it at 32.0 but puts it behind the fingers by 33.0, and the room
        # between the forearm and the fingers is 6 mm for an 11 mm sheet.
        (31.75, 556.0, 1572.0, 4.00),   # on the chest, under his palm
        (32.30, 559.0, 1576.0, 3.99),   # 4 px of settle, no dead hold
        (33.20, 561.0, 1579.0, 3.98),
        (40.00, 563.0, 1582.0, 3.97),   # still in his hand at the last frame
    ]
    S6_KEYS = S6_FLY if layout == "landscape" else S6_FLY_PORTRAIT
    S6_REL = (S6_KEYS[0][0], S6_KEYS[-1][0])
    # v44: the tray comes from the station that is actually in this cut's shot.
    # docs_world() is nailed to the landscape station (x -1.75, z 0.10), and in
    # the portrait that point is 361 px OUTSIDE the left edge - so the result
    # entered from off-frame with no origin in the shot, which is what the
    # critique measured. PLACED carries the layout's own slot, and the formula
    # is the one the s2 carrier already uses for the paper pile.
    # v44: the tray comes from the station that is actually in this cut's shot.
    # docs_world() is nailed to the landscape station (x -1.75, z 0.10), and in
    # the portrait that point is 361 px OUTSIDE the left edge - so the result
    # entered from off-frame with no origin in the shot, which is what the
    # critique measured. PLACED carries the layout's own slot, and the formula
    # is the one the s2 carrier already uses for the paper pile.
    #
    # Landscape keeps docs_world(): there that point IS in the shot (the tray at
    # 350, 1027) and the page lies on the paper stack where four rounds of the
    # film have had it. Re-slotting it moved the parked page 100 px left, where
    # it stands in the in-tray and hides the documents worker's rack for the
    # first 26 s - measured on the first v44 render, which is why this is per
    # layout and not a straight replacement.
    if layout == "portrait":
        DOCS_TRAY = [PLACED["docs"][i] +
                     rot_y([0.100, 0.075, 0.225], yaws["docs"])[i]
                     for i in range(3)]
        # v48: and the page now waits ON THE PILE, flat, not standing in the
        # tray. QA v46, fault 4, measured it sliding 0.9 m across the table at
        # table height with no hand within 68 px: "the sheet is either already
        # in the stack or goes from hand to hand". It is both now - it lies in
        # the stack for the first 26 s, the documents worker's own right hand is
        # on it when it leaves (his module puts it at the pile at 26.55), and it
        # crosses to the hero's palm in 0.65 s as a throw, not a glide.
        S6_PARK = [PLACED["docs"][i] +
                   rot_y([PILE_X, PILE_TOP + 0.009, PILE_Z], yaws["docs"])[i]
                   for i in range(3)]
    else:
        DOCS_TRAY = docs_world([0.100, 0.075, 0.225])
        # docs_world() is the AUTHORED frame (x -1.75, z 0.10) and the station
        # itself is placed at PLACED["docs"] (-2.05, -0.45) - a node created
        # here, after every place() call, is not shifted with it. Measured on
        # the first v48 still at 26.0: the page lay flat on the bench 0.15 m
        # short of the pile, beside it instead of on it.
        S6_PARK = [PLACED["docs"][i] +
                   rot_y([PILE_X, PILE_TOP + 0.009, PILE_Z], yaws["docs"])[i]
                   for i in range(3)]
    # A4 at 0.16 x 0.21 m: 1.4x the palm, 76 x 98 px at 6.0 m in the landscape
    # (measured on the render, not computed - the lens is 36 mm on the long side).
    # The first pass used 0.13 x 0.17 and read as a card clutched in the
    # fingers - a page has to be bigger than the hand that holds it.
    s6_page = sheet("s6Page", [0.160, 0.210], S6_PARK,
                    [0.0, 0.0, 0.0])
    # the node's own rotation is a quaternion, so its track says "quaternion"
    # too (the engine refuses a 3-list key on a quaternion node)
    s6_page["rotation"] = [0.0, 0.0, 0.0, 1.0]
    brand_sheet(s6_page, [0.160, 0.210], seal=True)
    if layout == "portrait":
        # v45: the page's own light inside the night plate (see S6_PAPER_P).
        # Keyed by the child's suffix, because brand_sheet() and sheet() name
        # their parts the same way on both faces.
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

    def s6_palm(t):
        """Where the page sits while it is held: on the open left palm, a
        little above it, so the hand is under the paper and not through it."""
        h = a_hand(t, -1)
        # v44: 0.05 -> 0.09 m toward the lens and 0.03 up. At the release
        # pose the wrist roll turns the fingers up and forward, and at 0.05 the
        # mitt covered the page completely - measured on the v44 still at 30.90,
        # only the violet seal and a sliver of the teal rule showed between two
        # digits. A page held in a hand is in FRONT of the palm, not inside it.
        # v51: 0.090 -> 0.102. At 0.090 the page's top edge sat inside the
        # palm's own silhouette (the palm is 127 x 70 x 49 mm at this scale and
        # its corners reach 76 mm from the wrist): a 12 mm graze, invisible at
        # 6.9 m but an intersection all the same.
        return [h[0], h[1] + 0.030, h[2] + 0.280]

    def s6_lerp(p0, p1, u):
        return [p0[k] + (p1[k] - p0[k]) * u for k in range(3)]

    def s6_ease(u):
        # ease out of the tray, ease into the palm: no page arrives at speed
        return u * u * (3.0 - 2.0 * u)

    # The page does not fly in a straight line from the tray to the palm, and
    # the first pass proved why: a straight-ish arc at chest height put it
    # behind the code worker's head for a third of a second. It goes UP first,
    # over the row - which is also what a hand passing a document along a bench
    # does - then across, then down into the palm.
    # The carry line runs FORWARD of the row rather than over it: at bench+0.5
    # and 0.7 m towards the lens it passes in front of the code worker's tablet
    # instead of behind his head, and it stays out of the documents station's
    # own cloud of floating paper (which is at bench+0.9 and further back), so
    # the result is not one more sheet in the air.
    S6_CARRY_Y = BENCH_TOP + 0.28
    # the release's waypoint: (1100, 930) at the page's own depth - between the
    # hero's head (x 843-1042) and the media worker's (x 1180-1300)
    _p6 = s6_palm(S6_TURN_END)
    CARRY_A = [DOCS_TRAY[0] + 0.12, S6_CARRY_Y, 0.78]
    # ---- v44: the release is a screen-space path, not a chord ---------------
    # The first key of S6_KEYS is the palm's own projection, resolved here so
    # the page leaves the hand exactly where the hand is: no jump on the release
    # frame, whatever the pose does. The rest are frame coordinates.
    def s6_view(p, t):
        """(screen x, screen y, depth) of a world point at time t."""
        f, r, u = cam_basis(cam_at(t), CAM["target"])
        fp = CAM["lens"] * max(res[0], res[1]) / 36.0
        d = [p[k] - cam_at(t)[k] for k in range(3)]
        dep = sum(d[k] * f[k] for k in range(3))
        return (res[0] / 2.0 + sum(d[k] * r[k] for k in range(3)) * fp / dep,
                res[1] / 2.0 - sum(d[k] * u[k] for k in range(3)) * fp / dep,
                dep)

    _palm_rel = s6_palm(S6_REL[0])
    if os.environ.get("S6DEBUG"):
        for _t in (11.00, 12.50, 25.90, 26.60, 27.20, 27.60, 31.75, 33.20, 36.00, 30.60, 30.90, 31.10, 31.30, 31.50, 31.80, 32.10, 32.40):
            _h = a_hand(_t, -1)
            _v = s6_view(_h, _t)
            print("hand t=%.2f world=%s screen=(%.0f,%.0f) depth=%.2f"
                  % (_t, [round(c, 3) for c in _h], _v[0], _v[1], _v[2]),
                  file=sys.stderr)
    if os.environ.get("POSE_SCAN"):
        # temporary: find the arm pose that puts the hero's left hand on his
        # own chest (the page comes down onto it in s6)
        _save = list(A_POSE[-1])
        _rows = []
        for ip in range(-120, 21, 10):
            for iy in range(-40, 121, 10):
                for ie in range(-220, 41, 10):
                    A_POSE[-1] = [(0.0, math.radians(ip), math.radians(iy),
                                   math.radians(ie))]
                    h = a_hand(0.0, -1)
                    sx, sy, sd = s6_view(h, 31.6)
                    if abs(sx - 540) < 90 and abs(sy - 1520) < 110:
                        _rows.append((abs(sx - 540) + abs(sy - 1520), ip, iy, ie,
                                      round(sx), round(sy), round(sd, 2)))
        A_POSE[-1] = _save
        for r in sorted(_rows)[:14]:
            print("POSE", r, file=sys.stderr)
        sys.exit(0)
    _vx, _vy, _vd = s6_view(_palm_rel, S6_REL[0])
    S6K = []
    for (kt, ksx, ksy, kd) in S6_KEYS:
        S6K.append((kt, _vx if ksx is None else ksx,
                    _vy if ksy is None else ksy,
                    _vd if kd is None else kd))
    S6_T_SX = [(k[0], k[1]) for k in S6K]
    S6_T_SY = [(k[0], k[2]) for k in S6K]
    S6_T_D = [(k[0], k[3]) for k in S6K]
    S6_REL_LEN = S6_REL[1] - S6_REL[0]
    # the page's own vertical, squared to the lens: from the release to
    # S6_SQUARE the half turn left over from the palm is completed
    S6_SQUARE = 0.20 if layout == "landscape" else 0.25
    # v46: the portrait's 2.0x is SPLIT between perspective and the node's own
    # scale. Perspective alone needs 2.1 m against a 6.6 m focus, which is twice
    # the shelf's blur and would make the payoff the softest object in its own
    # frame - the critique's standing complaint about this asset. At 2.6 m with
    # 1.24 of scale it is the same 2.0x with 1.45x the shelf's blur.
    S6_SCALE = 1.16 if layout == "portrait" else 1.0
    # v47: the portrait no longer grows the page - it comes DOWN onto the
    # chest at a nearly constant depth (4.2 -> 4.0 m), so a scale ramp would be
    # a size pop, not an approach. 1.16 is the whole of its size.
    S6_SCALE_END = S6_SCALE * (1.0 if layout == "portrait" else 1.0)
    # v48: the page hangs this far under the wrist, in metres, once it is on the
    # chest - the landscape's is 8 px right and 34 px down at 6.7 m with the
    # palm across its top edge, the portrait's is the offset the v47 landing
    # already had (measured at 31.75: wrist (0.027,-0.059,1.361), page
    # (0.057,-0.139,1.361)). S6_LAND is the frame it is down; from there the
    # page is the palm's own position plus this offset, so it cannot drift.
    # v49: unchanged from v48. QA v47, fault 2 (a pale wedge across the page in
    # the portrait) was NOT this offset - see the s2Slip loop below: a second
    # sheet was pasted onto the page's exact position. The hand and the page
    # here are the same relationship the landscape has, and the landscape was
    # measured clean at 32.1, 32.5 and 32.7.
    S6_OFF = ((0.017, -0.072, -0.012) if layout == "landscape"
              else (-0.030, -0.080, -0.009))
    S6_LAND = 31.55 if layout == "landscape" else 31.75

    # ---- v49: the page rides the documents worker's own hand ----------------
    # The rig's samples are in the AUTHORED frame - place() shifts the node's
    # translation track, not the numbers the solve produced - so the placed
    # hand is the sample plus the station's delta. The page is then the hand
    # plus one constant, taken at the grip frame: at 26.70 it is exactly where
    # it lay on the pile, and after that the paper and the fingers cannot
    # separate.
    _smp = rig_docs_r.samples

    def docs_hand(t):
        if t <= _smp[0][0]:
            _h = _smp[0][1]
        elif t >= _smp[-1][0]:
            _h = _smp[-1][1]
        else:
            _i = max(0, min(len(_smp) - 2, int(t * 30.0)))
            _t0, _h0 = _smp[_i][0], _smp[_i][1]
            _t1, _h1 = _smp[_i + 1][0], _smp[_i + 1][1]
            _uu = (t - _t0) / max(1e-9, _t1 - _t0)
            _h = [_h0[k] + (_h1[k] - _h0[k]) * _uu for k in range(3)]
        return [_h[k] + HO_DELTA[k] for k in range(3)]

    S6_HAND_OFF = [S6_PARK[k] - docs_hand(S6_GRIP)[k] for k in range(3)]
    _P0 = [docs_hand(S6_THROW)[k] + S6_HAND_OFF[k] for k in range(3)]
    _P3 = s6_palm(S6_CATCH)
    # A Bézier whose first control point is 44 % of the way and 12 cm up: the
    # page leaves with the sweep's own speed (the hand's, at the top of the
    # lift), rises over the bench, and comes down into the palm from above.
    # v56: the carry clears the hero's own shoulder on the portrait cut. The
    # page comes over the bench to his palm and its bottom edge grazed the top
    # of his trunk at 27.80 (-4.4 mm, one frame) - the portrait's camera is
    # lower and the hero's body is nearer the carry line. 0.16 m of bow toward
    # the lens at the far control point is 0.07 m at the crossing, which at
    # 6.6 m is a 1 % size change and no screen movement at all.
    _CX = -0.35 if layout == "portrait" else 0.0
    _CZy = 0.18 if layout == "portrait" else 0.0
    _C1 = [_P0[k] + 0.30 * (_P3[k] - _P0[k]) + (0.120 if k == 1 else 0.0)
           + (0.5 * _CX if k == 0 else 0.0) + (0.5 * _CZy if k == 2 else 0.0)
           for k in range(3)]
    _C2 = [_P0[k] + 0.82 * (_P3[k] - _P0[k]) + (0.045 if k == 1 else 0.0)
           + (_CX if k == 0 else 0.0) + (_CZy if k == 2 else 0.0)
           for k in range(3)]

    kp, kr, ks, k_s6s = [], [], [], []
    for i in range(STEPS + 1):
        t = duration * i / float(STEPS)
        spin = 0.0
        if t <= S6_GRIP:
            p = list(S6_PARK)
            tilt = 8.0          # flat on the pile: the normal is the room's up
        elif t <= S6_THROW:
            # IN THE DOCUMENTS WORKER'S HAND: the paper rides the fingers up
            # out of the stack and swings from flat to hanging as it rises
            p = [docs_hand(t)[k] + S6_HAND_OFF[k] for k in range(3)]
            u = (t - S6_GRIP) / (S6_THROW - S6_GRIP)
            tilt = 8.0 + (0.62 - 8.0) * s6_ease(min(1.0, u * 1.45))
        elif t <= S6_CATCH:
            # THE THROW, hand to hand: 1.2 s over the bench, the sheet turning
            # as it goes (a tossed sheet does not stay square) and squaring up
            # to the lens as it comes into the palm
            u = (t - S6_THROW) / (S6_CATCH - S6_THROW)
            v = 1.0 - u
            p = [(v ** 3) * _P0[k] + 3 * (v ** 2) * u * _C1[k]
                 + 3 * v * (u ** 2) * _C2[k] + (u ** 3) * _P3[k]
                 for k in range(3)]
            tilt = 0.62 + (0.16 - 0.62) * s6_ease(u)
            spin = 0.50 * math.sin(math.pi * u)
        elif t <= S6_HOLD_END:
            u = (t - S6_CATCH) / (S6_HOLD_END - S6_CATCH)
            p = s6_palm(t)
            # it settles back in the hand over the first 0.3 s, then rides it
            tilt = 0.16 + 0.04 * math.sin(math.pi * u)
        elif t <= S6_TURN_END:
            # THE ACT: turned over in the palm. The hand holds it still and the
            # page goes round its own vertical axis - face, edge, back - which
            # is the one thing a sheet can do at 76 px that says "he is reading
            # it". The back carries the same lines and the same teal rule (see
            # sheet() and brand_sheet()), so the turn never shows a blank card.
            u = s6_ease((t - S6_HOLD_END) / (S6_TURN_END - S6_HOLD_END))
            spin = math.pi * u
            p = s6_palm(t)
            # v51: and it is held 16 mm further out while it goes round. The
            # page is 160 mm wide and turns about its own centre 102 mm in
            # front of the wrist, so at 90 deg its edge reaches 22 mm from the
            # wrist - inside the palm's 70 mm depth (measured -5.1 mm on the
            # palm's box). Sixteen millimetres of reach puts the edge outside
            # it, and at 6.9 m that is 2.5 px.
            p[2] += 0.016 * math.sin(math.pi * u)
            tilt = 0.16 + 0.04 * math.sin(math.pi * u)
        elif t <= S6_REL[0]:
            # the turned page waits in the palm - and the palm is still rising
            # (A_POSE carries the CTA ask up to S6_DROP), so this is not a hold:
            # the page lifts 134 px toward the lens before it is let go, which is
            # the anticipation of the throw
            p = s6_palm(t)
            tilt = 0.16
            spin = math.pi
        elif layout == "landscape":
            # v48: THE PAGE RIDES THE HAND, in world space, from the release to
            # the last frame. The first pass of this ending authored it in
            # screen space plus depth (the S6K keys below), and a screen point
            # held at a fixed depth is not a point on a moving body: the
            # camera pushes 0.2 m over the last seven seconds, so the page
            # drifted 0.16 m back into his chest between 33.2 and 36.0 and came
            # out again - QA's fault 5 at a slower speed. It is now the palm's
            # own position plus a constant offset, so it cannot leave the hand.
            # The offset is 8 px right and 34 px down at 6.7 m (the palm lies
            # across its top edge) and 12 mm behind the palm, which puts the
            # page's back face 11 mm clear of the chest at z 0.935.
            u = smoothstep(S6_REL[0], S6_REL[0] + 0.65, t)
            h1 = s6_palm(t)                      # where the hold left it
            h2 = [a_hand(t, -1)[k] + S6_OFF[k] for k in range(3)]
            p = [h1[k] + (h2[k] - h1[k]) * u for k in range(3)]
            sq = s6_ease(min(1.0, (t - S6_REL[0]) / S6_SQUARE))
            spin = math.pi + math.pi * sq
            tilt = 0.16 - 0.14 * sq
        elif t <= S6_REL[1]:
            # the portrait's path: screen space plus depth (S6K), which is how
            # v47's chest landing was authored and measured. It works there
            # because the portrait's camera barely moves over the last second.
            sx = kf_c1(t, S6_T_SX, loop=False)
            sy = kf_c1(t, S6_T_SY, loop=False)
            dep = kf_c1(t, S6_T_D, loop=False)
            p = screen_world(sx, sy, cam_at(t), CAM["target"], CAM["lens"],
                             res[0], res[1], dep)
            sq = s6_ease(min(1.0, (t - S6_REL[0]) / S6_SQUARE))
            spin = math.pi + math.pi * sq
            tilt = 0.16 - 0.14 * sq
        else:
            sx = kf_c1(t, S6_T_SX, loop=False)
            sy = kf_c1(t, S6_T_SY, loop=False)
            dep = kf_c1(t, S6_T_D, loop=False)
            p = screen_world(sx, sy, cam_at(t), CAM["target"], CAM["lens"],
                             res[0], res[1], dep)
            tilt = 0.02
            spin = 2.0 * math.pi
        if layout == "portrait" and t > S6_LAND:
            # v48: the portrait's landing was authored in screen space and held
            # there; the camera keeps pushing, so the page drifted 0.17 m back
            # into his chest between 32.6 and 36.0 and came out again at 40.
            # From the landing frame it is the palm's own position plus S6_OFF,
            # blended in over 0.3 s so the change is not a step.
            uu = smoothstep(S6_LAND, S6_LAND + 0.30, t)
            hh = [a_hand(t, -1)[k] + S6_OFF[k] for k in range(3)]
            p = [p[k] + (hh[k] - p[k]) * uu for k in range(3)]
        # v51: the page goes UNDER the hand on its way to the chest. From the
        # release to the landing it travels from 102 mm in front of the wrist
        # to 12 mm behind it, and a straight line between those two points
        # crosses the palm's own body (measured -11.6 mm at 31.33 on the
        # rounded palm). A 55 mm dip over the flight takes it below the palm's
        # lower edge and lets it come up onto the chest from underneath, which
        # is how a hand puts a page down.
        if S6_REL[0] < t < S6_REL[0] + 0.65:
            _d = (t - S6_REL[0]) / 0.65
            p[1] -= 0.055 * math.sin(math.pi * _d)
        if t <= S6_REL[0]:
            sc = 1.0
        elif t <= S6_REL[0] + 0.70:
            sc = 1.0 + (S6_SCALE - 1.0) * s6_ease((t - S6_REL[0]) / 0.70)
        elif t <= S6_REL[1] - 0.30:
            sc = S6_SCALE
        else:
            u = min(1.0, (t - (S6_REL[1] - 0.30)) / 0.30)
            sc = S6_SCALE + (S6_SCALE_END - S6_SCALE) * u
        k_s6s.append([round(t, 4), [round(sc, 5)] * 3])
        # A sheet's face is what has to face the lens: local +Y is the page's
        # normal, so the normal is the camera direction tilted back by `tilt`,
        # and local +Z (the page's height) is kept on the room's up axis. Euler
        # was tried first and cannot express it: a page standing upright is a
        # 90 deg rotation about X, and any yaw about the vertical then tips the
        # normal off the camera.
        yaw = 0.0 if t <= S6_LIFT[0] else min(1.0, (t - S6_LIFT[0]) / 1.2) * 0.16
        cd = norm([cam_at(t)[k] - p[k] for k in range(3)])
        n = norm([cd[0] + yaw * cd[2], cd[1] + tilt, cd[2] - yaw * cd[0]])
        if spin:
            # the turn over, about the room's up axis: the page's normal swings
            # in the horizontal plane, which is a sheet being turned, not a card
            # being flipped end over end
            cs, sn = math.cos(spin), math.sin(spin)
            n = [n[0] * cs + n[2] * sn, n[1], -n[0] * sn + n[2] * cs]
        # v43: z_hint is DOWN, not up. `sheet()` puts its heading bar at local
        # -Z, so a basis with +Z on the room's up axis renders every one of
        # these pages upside down - heading at the bottom, lines above it.
        # Measured on the v42 frame at 31.7: the wide bar sat under the text.
        # The station sheets are euler-authored at x = +pi/2, which is the same
        # convention (+Z down once the page stands up).
        kr.append([round(t, 4), [round(c, 6) for c in
                                 quat_from_basis(n, [0.0, -1.0, 0.0])]])
        # v56: the page clears the hand it is in. Applied after the rotation
        # because the push runs along the view ray, and a point moved along the
        # ray through the lens keeps both its screen position and its normal -
        # so the orientation above is already the orientation the page ends up
        # with. See clear_of_hand() for why the ray is the free direction.
        if sc > 0.9:
            p = clear_of_hand(p, [0.080 * sc, 0.0055 * sc, 0.105 * sc],
                              quat_from_basis(n, [0.0, -1.0, 0.0]), t, (-1, 1))
        kp.append([round(t, 4), [round(c, 5) for c in p]])
    anim.append({"tracks": [{"path": ["nodes", "s6Page", "translation"],
                             "keys": kp, "interpolation": "LINEAR"}]})
    anim.append({"tracks": [{"path": ["nodes", "s6Page", "rotation"],
                             "keys": kr,
                             "interpolation": "LINEAR"}]})
    anim.append({"tracks": [{"path": ["nodes", "s6Page", "scale"],
                             "keys": k_s6s,
                             "interpolation": "LINEAR"}]})

    # ---- v41b: s2's carrier - the request goes to the documents worker ------
    # The editor's finding, and the brief's step 3: through v41 the s2 exchange
    # stopped at step 2. The panel's request drew at 3.04, the documents station
    # was already working at 3.30, and the digest arrived in the hand at 9.18 -
    # so the worker worked before anything reached it and the hero never sent
    # anything anywhere. Two dispatch gestures swept through empty air (his
    # right hand at 5.55, his left at 6.45) because the card they used to throw
    # was removed in v41 as "one carrier per beat". The carrier is back, and it
    # is an object, not a line - the same small page with the brand's teal edge:
    #
    #   drop   2.62-3.02  out of the window above his head and down into his
    #                     open LEFT palm: the request is seen in flight and seen
    #                     to arrive (step 1)
    #   read   3.02-4.05  in the palm - he lifts it 14 mm, turns it 0.20 rad
    #                     and draws the arm back (step 2, a beat of its own)
    #   throw  4.05-4.85  forward of the bench and down the row into the
    #                     documents station's tray (step 3): 540 px of travel in
    #                     the landscape, 670 in the portrait
    # and the documents station's window opens at 4.90, 0.05 s after it lands
    # (step 4). The left hand is the one that deals in this beat - it also
    # receives the digest at 9.18 - so the right hand stays at rest until its
    # answer goes up at 8.16, and no hand sweeps through nothing.
    #
    # The tray point is built from PLACED, not from docs_world(): docs_world is
    # pinned to the AUTHORED station x (-1.75) and to z 0.10, which is 0.2 m
    # right of the placed documents station in the landscape and a metre off it
    # in the portrait (it is the point the s6 page rises from, and in the
    # portrait that point is 361 px outside the frame). The slip has to land AT
    # the worker, so it is solved from where the worker actually is.
    # ---- v64: THE REPORT COMES FROM THE AGENTS INTO THE CHAT ---------------
    # The owner, round v64, verbatim: "мое замечание по этой сцене что документ
    # летит от чата к агентам а не ровно наоборот - не было выполнено. Было бы
    # намного логичнее чтобы документ летел ровно в обратную сторону, как раз
    # когда показывается сообщение про 12 моделей и 3 новые как результат
    # работы/отчет."
    #
    # He is describing this card, and through v63 it ran the wrong way: it
    # appeared at the film's window point (2.55, behind s1), dropped into the
    # hero's palm and he threw it down the row to the documents worker at
    # 3.98-4.88 - so on screen a document left the chat and landed on an
    # agent's desk exactly as «12 моделей → 3 новые» came up. That is the
    # REQUEST going out. The beat says the opposite: the agents do the work,
    # the report comes back up the row through the front bot, and it arrives in
    # the chat AS the answer.
    #
    # So the same three points are flown in the other order:
    #   * it stands on the documents worker's pile from the first frame - it is
    #     that station's own paper, so nothing pops into clear air;
    #   * 2.86-3.10 it tips back and lifts off the pile (anticipation);
    #   * 3.10-3.90 it crosses to the hero's open left palm, decelerating into
    #     it, on the same arc the old throw used (the waypoint bows 0.14 m up
    #     and 0.30 m toward the lens, so the card passes IN FRONT of the code
    #     worker's terminal instead of behind it);
    #   * 3.90-4.44 he turns it to the lens and raises it - the card rides the
    #     palm, rigid, on the same rule the s3 page and the s4 objects follow;
    #   * 4.44-4.96 it rises out of his hand along a screen-space path, over
    #     his own side of the frame, and goes in behind the chat panel's lower
    #     edge as the film's digest fades up at 4.80.
    #
    # The speeds are the old throw's: 1.75 m to the hand in 0.80 s (the throw
    # took 0.90 s for the same distance the other way) and 0.37 m of screen
    # travel to the window in 0.52 s. The hand lets go at the TOP of its own
    # raise, where it is at rest, so the card does not leave a hand that is
    # still moving.
    S2_LIFT = (2.86, 3.10)     # anticipation on the pile: it tips, then goes
    S2_FLY = (3.10, 3.90)      # pile -> palm
    S2_REL = 4.44              # the hand lets go, at the top of its raise
    S2_ARR = 5.02              # the card is behind the panel's lower edge
    S2_SC0, S2_SC1 = 4.90, 5.02
    # in the documents prop's own frame: the top of the paper pile, on its left
    # third. The tray was the first choice - it is the station's in-tray and it
    # is the point the s6 page rises from - and it works in the landscape, but
    # measured on the portrait plate at 5.4 the tray is behind the hero's own
    # right hand (his hand is at x 780-810, the tray at 857, and the card in it
    # shows as a 20-px sliver behind a finger). The pile is clear in both cuts
    # and it is the same story: the request is put down on the documents
    # worker's paper.
    # v55: 0.215 -> 0.1770. v54 lifted the card 55 mm to clear the pile and the
    # s6 page lying on it, and the lift is exactly what QA v54 measured as a
    # FLOATING SHEET: at 28.70 the card's bottom edge stood 20 px above the top
    # of the stack with background in the gap, in both cuts (27 px in the
    # portrait), from 17.90 to the end of the film. Nothing held it - the
    # nearest forearm ended 8 px short of its left edge and the worker's right
    # hand was down at his side.
    #
    # The card stands ON the stack again. Its bottom edge is at the top sheet's
    # surface (local 0.1102, the top of pileSheet11), so it is in contact in
    # every frame: with the page under it (0-26.5) the page's top face swallows
    # the lower 19 mm of the card, and after the page leaves the card stands on
    # the paper itself. It is a card standing in a stack of paper, which is what
    # the beat says: the request is put down on the documents worker's paper.
    #
    # The overlap with the s6 page is deliberate and hidden: the page is opaque
    # and 90 mm nearer the lens, and the card's lower edge is inside its slab.
    # v54's alternative - lifting the card clear of the page - is what produced
    # a sheet hanging in the air, and a visible float is worse than an overlap
    # nobody can see. Measured: 19 mm inside the page's top face, 0 mm above
    # the pile's top sheet, no gap in either cut at any frame.
    S2_TRAY_LOCAL = [0.300, 0.1540, 0.150]
    S2_TRAY = [PLACED["docs"][i] + rot_y(S2_TRAY_LOCAL, yaws["docs"])[i]
               for i in range(3)]
    # 0.128 x 0.092 m: 55 x 40 px in the landscape, 68 x 50 in the portrait - a
    # card, not a sheet. The s6 page is 0.16 x 0.21 and has to read as a
    # document at 6.6 m; the request is one message, and the two must not be
    # mistaken for each other.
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
    # the throw's waypoint: 0.20 m towards the lens of the straight line, so the
    # card passes IN FRONT of the code worker's tablet instead of behind it -
    # the corridor the s6 page uses in the other direction
    # v54: the waypoint is scaled per layout. In the portrait the throw passed
    # through the HERO'S OWN BODY (-85 mm at 4.43-4.47, two frames): the chord
    # from his palm to the tray runs through his trunk there. 1.40 puts the
    # waypoint 196 mm above and 420 mm in front of the chord's midpoint, which
    # is clear of him; the landscape keeps 1.0 and renders byte for byte as v53.
    # the waypoint is the point the v41 throw used, unchanged: a quadratic
    # Bezier reads the same in both directions, so the reversed flight keeps
    # the arc that was measured clear of the code worker's terminal.
    _s2a = LAY.get("s2_slip_arc", 1.0)
    # v56: the throw's arc, per cut. In the portrait the documents station is on
    # the other side of the frame, so the card leaves his left hand and crosses
    # his own right shoulder: measured -33 mm into the upper arm and -27 into
    # the shoulder pad at 4.47, one frame of a 2.5 m/s move. The bow is 0.30 m
    # in the landscape, where the throw goes away from him, and 0.62 in the
    # portrait, where it has to go round him - 0.24 m more at the middle, which
    # at 6.6 m is a 3 % size change.
    _s2z = 0.30 * _s2a if layout == "landscape" else 0.62 * _s2a
    _s2m = [_s2p[0] + (S2_TRAY[0] - _s2p[0]) * 0.5,
            max(_s2p[1], S2_TRAY[1]) + 0.14 * _s2a,
            max(_s2p[2], S2_TRAY[2]) + _s2z]
    # ---- the send: a path authored in PIXELS -------------------------------
    # What has to be cleared on the way up is screen geometry, not room
    # geometry: the film's panel (its lower edge measured at y 517 in the
    # landscape and 1054 in the portrait on the delivered v63b films) and the
    # hero's own head (its silhouette measured off the v63b frames: x 855-1044
    # at the widest, crown at 712, antenna at 939-962 in the landscape). A
    # cubic in metres cannot be held inside a 180 px corridor, so the path is
    # keyed in pixels and converted frame by frame at an interpolated depth.
    # The card's box is 55 x 40 px in the landscape and 98 x 70 in the
    # portrait, and every key below clears the head by 15 px or more.
    _s2P0 = project_px(s2_palm(S2_REL), cam_at(S2_REL), CAM["target"],
                       CAM["lens"], res[0], res[1])
    _s2D0 = _s2P0[2]
    _s2D1 = 7.54 if layout == "landscape" else 5.24      # the window's depth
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
            # the station's own paper: it stands on the pile from the first
            # frame, so it never appears in clear air
            p = list(S2_TRAY)
            tilt = 0.28
        elif t <= S2_LIFT[1]:
            # anticipation: it tips back and lifts 6 mm before it goes
            u = (t - S2_LIFT[0]) / (S2_LIFT[1] - S2_LIFT[0])
            e = math.sin(0.5 * math.pi * u) ** 2
            p = [S2_TRAY[0], S2_TRAY[1] + 0.006 * e, S2_TRAY[2]]
            yaw = 0.07 * e
            tilt = 0.28 - 0.10 * e
        elif t <= S2_FLY[1]:
            # the flight to the hand: out of rest and into rest, on the arc
            # the old throw used in the other direction
            u = (t - S2_FLY[0]) / (S2_FLY[1] - S2_FLY[0])
            u = u * u * (3.0 - 2.0 * u)
            b = s2_palm(t)
            p = [(1 - u) ** 2 * S2_TRAY[k] + 2 * (1 - u) * u * _s2m[k]
                 + u ** 2 * b[k] for k in range(3)]
            yaw = 0.07 * (1.0 - u)
            tilt = 0.18 + 0.20 * u
        elif t <= S2_REL:
            # in the palm and rigid: the hand turns it to the lens and raises
            # it. No hump on top of the hand's own path - the hand IS the
            # motion here, and a second curve over it is what makes a prop
            # read as floating.
            p = s2_palm(t)
            tilt = 0.38
        elif t <= S2_ARR:
            # out of the hand and up into the window, along the pixel path.
            # The path is sampled at a VIRTUAL time so the timing is this
            # ease and not the key table's own tangents: the card leaves the
            # hand from rest (the hand is at rest at 4.44, so the two agree)
            # and settles into the window instead of stopping dead in the
            # air. v64 first cut had a 4.1 -> 18.4 px/frame step here, which
            # is the speed change at a cut the owner names.
            du = (t - S2_REL) / (S2_ARR - S2_REL)
            # a trapezoid, not a smoothstep: the card has to leave a hand that
            # is at rest, so a symmetric ease spends 5 frames at 2-3 px a frame
            # - a hesitation between the raise and the send. Three frames of
            # ease, a cruise at 22 px a frame and four of settle give a clean
            # departure and a clean arrival.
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
        # v49: THE v48 LANDING IS NOT HERE. This loop is the s2 SLIP - the card
        # the hero throws at 4.05 that settles into the documents tray - and it
        # was never meant to move again. The v48 edit that pinned the s6 page to
        # the hero's palm after S6_LAND was pasted into this loop as well, so in
        # the portrait only, the slip left the tray at 31.75, crossed the frame
        # in 0.30 s and landed exactly ON the s6 page (both at the same point
        # and the same size). Two coplanar sheets are a hard-edged bright wedge
        # across the paper - which is what QA v47, fault 2 measured at
        # 504-596 x 1590-1626 and read as the palm cutting the page. It was not
        # the palm: the landscape has the same hand pose and the same offset and
        # is clean, because this branch is portrait-only. The slip now stays in
        # the tray, where it has been since 4.9.
        # v55: THE v51 DIP BELONGS TO THE PAGE, NOT TO THIS CARD, and it was
        # pasted into this loop as well - the same mistake the v48 landing made
        # (see above). It dipped the parked slip 55 mm at 30.93-31.57 and
        # brought it back, with no reason in frame: the slip has stood on the
        # stack since 4.9 and nothing touches it there. The page's own copy of
        # the dip is in the s6 loop, where it belongs. Measured before removal:
        # the slip's y track moved 55 mm down and back over 0.64 s in the middle
        # of the final shot with no hand within 0.4 m of it.
        # the card's own size: full from the first frame (it is standing in
        # the pile) and out as it goes in behind the window's edge. Needed here
        # as well as at the end of the loop because the clearance below works
        # on the card's real size.
        if t <= S2_SC0:
            _s2c = 1.0
        else:
            _su = min(1.0, (t - S2_SC0) / (S2_SC1 - S2_SC0))
            _s2c = max(0.001, 1.0 - _su * _su * (3.0 - 2.0 * _su))
        _s2sc = _s2c
        if t <= S6_REL[0]:
            sc = 1.0
        elif t <= S6_REL[0] + 0.70:
            sc = 1.0 + (S6_SCALE - 1.0) * s6_ease((t - S6_REL[0]) / 0.70)
        elif t <= S6_REL[1] - 0.30:
            sc = S6_SCALE
        else:
            u = min(1.0, (t - (S6_REL[1] - 0.30)) / 0.30)
            sc = S6_SCALE + (S6_SCALE_END - S6_SCALE) * u
        k_s6s.append([round(t, 4), [round(sc, 5)] * 3])
        cd = norm([cam_at(t)[k] - p[k] for k in range(3)])
        n = norm([cd[0] + yaw * cd[2], cd[1] + tilt, cd[2] - yaw * cd[0]])
        # v43: z_hint is DOWN, not up. `sheet()` puts its heading bar at local
        # -Z, so a basis with +Z on the room's up axis renders every one of
        # these pages upside down - heading at the bottom, lines above it.
        # Measured on the v42 frame at 31.7: the wide bar sat under the text.
        # The station sheets are euler-authored at x = +pi/2, which is the same
        # convention (+Z down once the page stands up).
        kr.append([round(t, 4), [round(c, 6) for c in
                                 quat_from_basis(n, [0.0, -1.0, 0.0])]])
        # v56: the card clears the hand that throws it (see clear_of_hand).
        if _s2sc > 0.9:
            p = clear_of_hand(p, [0.064 * _s2sc, 0.0055 * _s2sc, 0.046 * _s2sc],
                              quat_from_basis(n, [0.0, -1.0, 0.0]), t, (-1, 1))
        kp.append([round(t, 4), [round(c, 5) for c in p]])
        ks.append([round(t, 4), [round(_s2c, 5)] * 3])
    anim.append({"tracks": [{"path": ["nodes", "s2Slip", "translation"],
                             "keys": kp, "interpolation": "LINEAR"}]})
    anim.append({"tracks": [{"path": ["nodes", "s2Slip", "rotation"],
                             "keys": kr, "interpolation": "LINEAR"}]})
    anim.append({"tracks": [{"path": ["nodes", "s2Slip", "scale"],
                             "keys": ks, "interpolation": "LINEAR"}]})

    # ---- v60: THE THREE OBJECTS OF THE LIST BEAT -------------------------
    # One document, one code window, one findings sheet - the three items of the
    # film's list, each coming from the station that does that work and each
    # going up out of the hero's hand. Built from S4_PLAN, so the object, the
    # hand that receives it, the grip that closes on it and the head that
    # follows it are all keyed from one table.
    #
    # WHERE EACH ONE STARTS. Not at a point in mid-air: at the station, behind
    # the worker's own body, where it is hidden from the lens by the body itself
    # for the first frames. It is scaled up there (0.06 s before the launch to
    # 0.14 s after) and rises out from behind the shoulder - so nothing appears
    # out of nothing in clear air, which is the one thing the old packets did
    # and the one thing that reads as a pop at this size.
    #
    # WHERE IT GOES. Up and out: the hand's raise (S4_LIFT) carries it to
    # y_screen 894 in the landscape and 1526 in the portrait, and from there it
    # rises 0.62 / 0.67 m and shrinks away at the top, under the film's list.
    # The rise is on the OUTSIDE of the head in both cuts - the head spans
    # x 857-1053 in the landscape and 385-681 in the portrait, the columns run
    # at 798 and 1139, and 323 and 751 - so the object's own silhouette never
    # crosses his head or his trunk on the way up.
    S4_Q_PAGE = quat_from_euler([math.pi / 2.0, 0.0, 0.0])
    S4_RISE = {"landscape": 0.62, "portrait": 0.67}[layout]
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
        P1 = [P0[0] + 0.06 * side, P0[1] + 0.28, P0[2] + 0.22]
        P2 = [P3[0] + 0.16 * side, P3[1] + 0.10, P3[2] + 0.34]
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
                # fast out of the hand, slow at the top: the hand is already
                # moving when it lets go, so the object must not start from rest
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
            # in at the station, out at the top: both ends are a scale, never a
            # cut, and the arrival end happens behind the worker's body
            sc = (smoothstep(t_launch - 0.06, t_launch + 0.14, t)
                  * (1.0 - smoothstep(t_gone - 0.30, t_gone, t)))
            ks.append([round(t, 4), [max(0.001, sc)] * 3])
        anim.append({"tracks": [{"path": ["nodes", nm, "translation"],
                                 "keys": kp, "interpolation": "LINEAR"}]})
        anim.append({"tracks": [{"path": ["nodes", nm, "rotation"],
                                 "keys": kr, "interpolation": "LINEAR"}]})
        anim.append({"tracks": [{"path": ["nodes", nm, "scale"],
                                 "keys": ks, "interpolation": "LINEAR"}]})

    # the net bot watches the page go out - the one head turn in s6 that has a
    # cause on screen, and the reason its last link no longer exists
    _net_links_look = LOOK["net"]

    def net_watch_page(t):
        """The integrations bot turns its head to the page as it crosses the row
        and follows it to the plate. It is the only head turn in s6, and it has
        its cause in frame - which is what the brief's background rule asks of
        every moving thing."""
        origin = [bases["net"][0], bases["net"][1] + HEAD_Y, bases["net"][2]]
        w = (smoothstep(S6_LIFT[0] - 0.10, S6_LIFT[0] + 0.55, t)
             * (1.0 - smoothstep(S6_LAND - 0.10, S6_LAND + 0.60, t)))
        p = _net_links_look(t)
        if w <= 0.0:
            return p
        i = min(STEPS, max(0, int(round(t * STEPS / duration))))
        return blend_dir(p, kp[i][1], 0.55 * w, origin)

    LOOK["net"] = net_watch_page

    # ---- v57: the report's contact shadow is GONE, not darkened -------------
    # v39 put two flattened ellipsoids 1.7 mm proud of the page's face to fake a
    # contact shadow where the hand grips it (the engine has no AO pass, so the
    # bench contacts are faked the same way). The owner looked at 12 s and read
    # the result as a translucent sheet: "the hand shows through the paper, the
    # sheet looks like glass". He is right about what it looks like.
    #
    # Measured, not guessed. The paper is opaque and always was: with the hero's
    # palm, both fingers and forearm re-materialed as emissive magenta and the
    # frame re-rendered, the arm behind the page stays completely hidden by it -
    # no blending, no transmission. What the owner sees is geometry: the fake
    # shadow sits IN FRONT of the page, so its own silhouette is drawn on the
    # paper. Four flattened ellipsoids (a soft and a core one per patch, the
    # core offset down the page) overlapping each other read as a hand: fingers
    # and a palm printed on the sheet.
    #
    # Ray-picked at 12.00 on the delivered v56 scene, pixel (810,905):
    #   assistBackPlate   at 6.447 m   <- the page
    #   shadowHandCore    at 6.459 m   <- 12 mm behind the page's front face
    #   shadowHandSoft    at 6.459 m      but its own front surface is 1.7 mm
    #   arm_assist_-1Fore at 6.851 m      PROUD of it, so it is what is drawn
    # A frame-by-frame sweep of all thirteen sheet plates in both cuts finds no
    # other node in front of a page's face anywhere in the film.
    #
    # Deleted rather than dimmed. Any shape lying on a white page reads as
    # something seen through it, and the grip is already legible from the hand's
    # silhouette, which crosses the page's top edge. The page is now uniformly
    # lit paper - which is what it is.

    # The head: to the camera, then to whichever hand is working, then down at
    # the sheet it is holding, then back. Three frames of lag, applied
    # circularly so the loop closes.
    #
    # v29: and down at its own chest from 16.4 to 18.3, where the film's three
    # tasks arrive on it (film 17.28 / 17.72 / 18.16 = plate time now). One look
    # down for the whole handover, not three nods: three dips in 1.2 s would be
    # a twitch, and the badge is what answers each arrival.
    #
    # v33: s2's two reactions, which until this pass DID NOT RENDER. The v31
    # table had a second block of keys appended after (40.00) - the s2 nod, the
    # lift at 6.40, the s3 look-down - and kf_c1 walks the list in order, so
    # every one of them sat behind a key at the end of the clip and was never
    # sampled. Measured: the head's pitch track is a straight drift from 2.70 to
    # 3.60 and has no local extremum in the whole of s2. That is why the critic
    # read the "nod" as 5 px of eye travel and the editor's own note says he
    # "stands behind the window for seven seconds": the gesture was authored and
    # never drawn. The block is gone and the two moves are in the sorted list,
    # at the times the v33 copy puts the two events:
    #   3.12-3.42  six frames up to the panel as his answer lands (3.35),
    # v35: the tables and the sampler now live above the link block (see
    # "the head's own pose"), because the panel link has to know where the
    # antenna bead is. This is only the emission.
    kh = []
    # v31: 121 -> 241 samples. At 15 Hz the nod was 1.5 samples wide and came
    # out as a single ramp; the arm tracks were always sampled at the render's
    # own 30 Hz and this one was not. The lag is 3 samples (0.10 s, was 0.2 s):
    # the head still drags behind the trunk, but a 0.2 s drag on a 0.2 s
    # gesture put the nod 0.34 s after the chip landed, which reads as a
    # separate event rather than as a response.
    for i in range(STEPS + 1):
        t = duration * i / float(STEPS)
        p, y, r = head_pose(t)
        kh.append([round(t, 4), {"euler": [round(p, 5), round(y, 5),
                                           round(r, 5)]}])
    anim.append({"tracks": [{"path": ["nodes", "assistHead", "rotation"],
                             "keys": kh, "interpolation": "LINEAR"}]})
    # The trunk: a slow breath and a lean toward the hand that is working, so
    # the body is never a fixed mount for two moving arms.
    kb, kr2 = [], []
    for i in range(STEPS // 4 + 1):
        t = duration * i / float(STEPS // 4)
        bobv = 0.006 * math.sin(2 * math.pi * t / 9.7)
        leanv = 0.035 * math.sin(2 * math.pi * t / 13.3 + 0.4)
        kb.append([round(t, 4), [0.0, round(bobv, 5), 0.0]])
        kr2.append([round(t, 4), {"euler": [0.0, 0.0, round(leanv, 5)]}])
    anim.append({"tracks": [{"path": ["nodes", "assistBody", "translation"],
                             "keys": kb, "interpolation": "LINEAR"}]})
    anim.append({"tracks": [{"path": ["nodes", "assistBody", "rotation"],
                             "keys": kr2, "interpolation": "LINEAR"}]})

    # v51: THE BADGE NO LONGER ANSWERS. The owner, on the delivered v49: "what
    # is that thing glowing on this teletubby for - pointless; messages should
    # not go somewhere into his belly, no indicator needed there". He is right
    # about what it was: ASSIST_BADGE was a status light on the front worker's
    # belly, and it flashed to 2.6 luminance (from 0.55, the same value every
    # other worker's chest strip rests at) on each of seven arrivals. That is a
    # notification LED, and nothing in this film needs one.
    #
    # Removed: the emission tracks on ASSIST_BADGE and ASSIST_LAMP. Both
    # materials keep their rest values, which are TRIM and ACCENT_V to the last
    # decimal, so the front worker's chest is now exactly as lit as the four
    # station workers' and no part of his body changes brightness for any
    # reason. The body still acts - the trunk breathes and leans, the head
    # turns, the hands work - it just no longer has a lamp on it.
    #
    # The packets were the other half of the same reading: they left and landed
    # 0.30 m from his centre line, which on a 1.42x body (half-width 0.241 m)
    # is 6 cm off the belly surface, at belly height. See hub_point() - they now
    # come and go beside his shoulder, 0.26 m clear of the shell.

    # ---- v51: the link's pulses are gone with the link ---------------------
    # v50 ran three pulses down the hero's jumper at the integrations worker's
    # three clamps and lit the hub's ports as they arrived. The cable, the
    # socket and the hub are gone (the owner: the front bot never needed them),
    # so the three tracks that dressed them have nothing to light. The link's
    # own record is on the integrations station: netPort0..2, which come on as
    # the hand seats each plug and stay on (NET_PORT below).

    # ---- trunk and head, from what each station wrote ---------------------
    # Emitted last, so a station's acting lives in one place and drives the
    # body, the head and the hands from the same curve. Placed here too, since
    # this is where the body and the head are finally emitted.
    # ---- the payoff beat's one action: the row looks up at the core --------
    # The critic's third fault: the last 7 s are the least designed beat and the
    # plate has nothing under the wordmark. This is that action, and it is
    # authored on the one channel that costs no rig work and cannot break a
    # grip: where each bot is looking.
    #
    # A wave, not a chorus - left to right, 0.09 s apart, so no two heads start
    # or stop on the same frame. Each bot lifts, holds, and settles back; the
    # last one is down by 7.78 s. That number is not free: the head lags the
    # trunk by 3 samples and reads its target circularly (emit_head), so frame 0
    # reads the look target at 7.80 s. The wave has to be finished before that,
    # or the first and last frames of the head differ and the loop steps. On the
    # film's clock the looks go up at 26.2-27.0 and are done by 27.8, so the
    # action completes as the CTA reads.
    #
    # The services bot is not in the wave. Its head is already up, watching the
    # node it is wiring, and the core is 133 deg behind its face: the shortest
    # way to swing it there runs through the back of the bot, where the head's
    # own clamp changes side and the emitted yaw flips 97 deg in one sample. It
    # keeps the look it has; the row still reads as one gesture because it was
    # the first head up.
    #
    # The blend is angular (blend_dir), not a lerp of the target point: a lerp
    # across the 3 m from a sheet in a rack to the core swings the head 74 deg
    # in two frames, which is the jerk the owner complained about.
    #
    # The core is the target, and the head's own clamps (48 deg of yaw, 37 of
    # pitch, see emit_head) stop the far bots from turning unnaturally far: what
    # you see is a glance up and along the row, not a swivel.
    # v32: the row glances at the FIFTH WORKER, not at the mark, because the
    # junction is a body now. Three glances, spread across the plate instead of
    # fired together - at 4.1 s the documents bot looks up as the request
    # arrives, at 9.3 the code bot as the answer goes back, at 13.7 the media
    # bot as the report is handed over. That is the "one system" reading the
    # brief asks for, done with three heads instead of four light shafts.
    # v60: a worker now also looks up as its own object leaves - the send is the
    # one event in the station's own beat that has a cause in frame, and a head
    # that follows it to the hero is what says "this agent sent it to that one"
    # without a caption. One glance per station as before, plus one at the send.
    # Each glance is (start, rise, hold, fall). The send glances fall more
    # slowly than the originals: measured on the first build, the media
    # worker's head came off its send at 0.127 rad/frame against the 0.076 the
    # film's own glances peak at - a snap back, not a turn. A 1.00 s fall puts
    # it back inside the film's range.
    S4_SEND = {st: launch - 0.02 for (k, st, launch, land, rel, gone) in S4_PLAN}
    GLANCE = {"docs": ((4.10, 0.55, 0.20, 0.70), (S4_SEND["docs"], 0.55, 0.30, 1.00)),
              "code": ((9.30, 0.55, 0.20, 0.70), (S4_SEND["code"], 0.55, 0.30, 1.00)),
              "media": ((13.70, 0.55, 0.20, 0.70),
                        (S4_SEND["media"], 0.55, 0.30, 1.00))}
    GLANCE_AMOUNT = 0.72
    CORE_LOOK = [LAY["assist"]["pos"][0], BENCH_TOP + 0.66, LAY["assist"]["pos"][2]]

    def with_glance(kind, fn):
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
            # 0.85 of the way to the core, not all of it: at 1.0 the head sits
            # on its own clamp for most of the gesture, and a clamped head moves
            # in a burst when it comes off the stop - measured as a 0.48 rad
            # step in one sample. Stopping short keeps the whole swing inside
            # the range and spreads it over the full rise and fall.
            return blend_dir(p, CORE_LOOK, w * GLANCE_AMOUNT, origin)
        return g

    for kind in STATION_ORDER:
        if kind in GLANCE:
            LOOK[kind] = with_glance(kind, LOOK[kind])

    # v60: the workers' "something left / something arrived" reaction now fires
    # on the SEND (the one leg left), not on a delivery that no longer exists.
    for kind_, u0, u1 in FEED_PLAN:
        ARRIVALS[kind_].extend((u0, u1))

    for x, kind in stations:
        m = mark()
        emit_body(kind, BODY[kind])
        emit_head(kind, BODY[kind], LOOK[kind])
        place(kind, m)

    # A hand target the arm cannot reach is silently pulled onto the reach
    # sphere, which is exactly how a "grip" turns into a hand waving near the
    # object. Every rig reports its worst shortfall, so it is visible here
    # rather than on screen.
    rigs = [("docs", 1, rig_docs_r), ("docs", -1, rig_docs_l),
            ("code", 1, rig_code_r), ("code", -1, rig_code_l),
            ("media", 1, rig_media_r), ("media", -1, rig_media_l),
            ("net", 1, rig_net[1]), ("net", -1, rig_net[-1])]
    for kind, side, rig in rigs:
        if rig.clip > 0.004:
            print(f"  reach: {kind} arm {side:+d} falls short by "
                  f"{rig.clip * 1000:.0f} mm")

    # ---- camera -----------------------------------------------------------
    # Landscape: a slow push across the row, the row low in frame. Portrait: a
    # slow rise into a two-tier bench, the core high and the air under it
    # empty. Either way the target sits above the bots on purpose - aiming high
    # pushes the whole row into the lower part of the frame and leaves the top
    # free for the film's titles.
    CAM = LAY["camera"]
    nodes.append({
        "type": "camera", "name": "cam",
        "translation": list(CAM["pos"]), "target": list(CAM["target"]),
        "rotation": {"euler": [0.0, 0.0, 0.0]},
        # v36: DOF ON, after four passes of it being off. v32 turned it off
        # because the engine refused frames with the depth-of-field path and a
        # moving camera ("non-finite scene-linear radiance", at 1920x1080 and at
        # 1458x2592, at focus 7.3 and at 6.9). That is no longer true: this
        # build renders 6.5, 28.1, 28.2, 34.4 and 34.5 - the four frames v32
        # named as failures - at f/2.8 and f/2.0 without a complaint, and the
        # clip is checked frame by frame before it ships.
        #
        # The numbers are R17's: the hero's hands (7.1 m) are the plane and the
        # row behind him (7.85 m) is 1.5 px soft at f/2.2 with the plane at 6.6,
        # the far wall (14.5 m) and the stars (10-15 m) are 3-6 px soft. The
        # landscape's four stations stand on one bench, so the "far rank" here
        # is the row behind the hero and the wall behind that - 1.7 px is what
        # a 52 mm lens at 7 m can give and is what R17 asks for. The portrait's
        # two ranks are 2.3 m apart and get 2.2 px at f/2.8.
        "material": {"program": "std/camera", "inputs": {
            "lens": CAM["lens"], "use_dof": True,
            "aperture_fstop": CAM.get("fstop", 2.0),
            "focus_distance": CAM["focus"]}},
    })
    # The move is a slow pull-back and return rather than a one-way push-in:
    # this clip is a background that loops, so a camera that ends somewhere
    # else would jump every time the plate came round.
    # R14: the sway used to be one sine with the period of the loop, so the
    # whole move repeated metronomically every 8 s. It is now three layers at
    # 2, 3 and 5 cycles per loop with different phases and a small roll: no
    # component has the loop's period, and because every frequency is an
    # integer number of cycles the plate still closes exactly.
    # v32: the plate no longer loops, so the camera no longer has to come home.
    # It is one slow dolly-in across the whole forty seconds - 0.34 m in
    # landscape, 0.20 m in portrait - with three breathing layers at 9.3, 11.7
    # and 13.1 s and a roll of 0.2 deg. None of those periods divides the clip,
    # so no two frames of the move are the same, and the push gives the film a
    # continuous sense of approach that a per-beat loop could not have: the
    # background keeps moving through the cuts instead of restarting at them.
    cam_keys, roll_keys = [], []
    steps = STEPS

    # Sampled at the render's own frame rate and played back LINEAR, not as a
    # CUBICSPLINE. The engine gives the first and last key of a spline a
    # one-sided tangent, so the camera's velocity changed by 0.17 m/s across the
    # loop seam - a 5.7 mm step in one frame on a move that is supposed to be a
    # drift. At 30 Hz with linear interpolation every frame is exact and the
    # seam is just one more frame.
    #
    # v36: the position comes from cam_at(), defined at the top of build() and
    # shared with the panel link and the bundle's stars. The push is eased over
    # the film's length and then held for the tail, so the last two seconds are
    # as still as the first two.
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

    # Euler wrap is the real "jerk": the rig solves an arm pose per sample and
    # stores it as three euler angles, so a pose that crosses +/-180 deg comes
    # out as a jump of ~2pi between two neighbouring keys - one frame in which
    # the shoulder spins 224 deg. v12 has 21 such jumps across the four arms;
    # on screen they are the sharp twitches the owner reported. Unwrapping each
    # component against the previous sample keeps the shortest path, which is
    # what the solve actually meant.
    for tr in anim:
        for tk in tr["tracks"]:
            if tk["path"][-1] != "rotation":
                continue
            keys = tk["keys"]
            prev = None
            for k in keys:
                # a quaternion track (the wrists) is continuous by construction
                # only if its sign is: q and -q are the same rotation, and the
                # engine's slerp takes the long way round between them. Measured
                # on the v31 tracks: 1.64 in one component, one frame, no motion
                # in the hand at all.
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
        # vork 0.6.0 moved the picture out of `render`: the display curve is
        # `composition.view`, the graph is `composition.compositor`, and a
        # composition must state its space ("3d" = a world; an image's
        # composition takes none). Bindings name a step, not a node.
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
    """Checks the rig numerically: the hand must land where it was told to.

    Run with --selftest. Every station's acting is authored as world points, so
    a solve that is a few millimetres out shows up here rather than as a hand
    hovering beside a sheet on screen.
    """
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
                # a target out of reach is expected to fall short, not to be hit
                reach = math.dist(sh, tgt)
                if reach <= LEN_UPPER + LEN_FORE - 1e-3 and reach >= abs(LEN_UPPER - LEN_FORE) + 1e-3:
                    if err > worst:
                        worst, worst_at = err, (side, sh, tgt)
    print(f"IK worst error on reachable targets: {worst * 1000:.3f} mm")
    if worst_at:
        print(f"  at side={worst_at[0]} shoulder={worst_at[1]} target={worst_at[2]}")
    print(f"reach range: {abs(LEN_UPPER - LEN_FORE):.3f} .. {LEN_UPPER + LEN_FORE:.3f} m")
    # and the euler convention the whole rig rests on
    for e, v in (([0.4, 0.3, 0.2], [1.0, 0.0, 0.0]), ([0.0, 0.9, 0.0], [0.0, 0.0, 1.0])):
        back = euler_rot_inv(e, euler_rot(e, v))
        print(f"euler round-trip err {max(abs(back[i] - v[i]) for i in range(3)):.2e}")
    return 0 if worst < 1e-4 else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="shot1080.json")
    ap.add_argument("--res", default="1920x1080")
    ap.add_argument("--duration", type=float, default=8.0)
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--layout", default="landscape",
                    choices=sorted(LAYOUTS))
    ap.add_argument("--state", default="day", choices=("day", "night"),
                    help="day: the plate as the film uses it everywhere; night: "
                         "one lamp lit and 15%% less ambient, for the s5 beat")
    ap.add_argument("--selftest", action="store_true")
    # v55: --window A B emits only the frames in [A, B] seconds of the full
    # plate, re-timed to start at 0, and sets the render duration to B - A.
    # The film needs a four-second night plate out of the middle of a
    # forty-second scene (21.7-26.6, the s5 beat); rendering all 1200 frames of
    # the night state to throw 1053 of them away costs 48 minutes instead of 6.
    # This is a RENDER window, not a re-timing of the animation: the scene is
    # built for the full duration exactly as the day plate is, and only the
    # emitted key times are shifted. Keys are on the 1/30 s grid, A and B are
    # multiples of it, so no key is interpolated across the cut.
    ap.add_argument("--window", nargs=2, type=float, default=None,
                    metavar=("START", "END"))
    args = ap.parse_args()
    if args.selftest:
        raise SystemExit(selftest())
    w, h = (int(v) for v in args.res.lower().split("x"))
    scene = build(res=(w, h), duration=args.duration, fps=args.fps,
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

            Keys are per frame after `track()`, but `track()` drops keys whose
            value repeats, so the first key at or after the window start is not
            always at the window start - dropping the earlier ones and holding
            the first would shift the whole night plate by up to two frames.
            The value at the cut is interpolated here with the same rule the
            engine uses, and becomes the first key.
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

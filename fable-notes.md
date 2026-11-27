# Fable's notes: mapbattle-station-fable.html

The copy started on 2026-11-23 as an exact copy of `mapbattle-station.html` (restore point `before-fable-2026-11-23`).
Add an entry for each decision: the date, what the designer said, what changed and why.

## 2026-11-23: the brief

The designer: go through the whole flow and find glitches; make it feel premium, exciting and fun for kids; do not
change the mechanics (delight and storytelling only); fix the intro so kids understand what the game is; give kids a
clear idea or story for going from the strike screen to the Q&A screen; add sound that makes the game feel great.

## 2026-11-23: what the walkthrough found (before any change)

Played headless at 1366×657 with frames every 220–300 ms through the intro, a 3-right set, a max-power strike, the way
back, a shield turn, being struck while answering, a 0-right set and the end card. No console errors. What was off:

1. **The screen goes dead black at every hand-off.** When the set ends, the question fades and the monitor sits as an
   empty black rectangle for about a quarter of a second before it rises. On the way back it comes down black and
   stays black until the question is built. Both read as the display dying, not as a scene change.
2. **The intro ends on a cut.** The last beat ("Your first question is coming") pushes in on your ship, the field
   fades to black, and the cockpit with the question already on it appears underneath. Nothing hands the cockpit over.
3. **The intro never says that answering charges your Strike.** Beat 3 says right answers grow your orbit (points),
   beat 5 says Strike shrinks theirs. The one link that explains the whole loop, answers charge the strike, is only
   on the question screen's small label. That is the gap the designer calls "why am I answering questions".
4. **The end card opens as an empty panel.** For about half a second after the final turn the results panel is drawn
   with nothing in it, then the content appears.
5. **"Strike ready" is small.** The third right answer is the set's high point and its tag is a 25 px line beside
   the meter, easy to miss while the eyes are on the answer tile.
6. **Nothing marks the strike being spent.** After the hit the field just dims and the screen comes down. The
   battery on the screen is empty again but nothing shows the charge leaving, so the next set starts without a
   reason.
7. **Sound is off, and split across six separate blocks.** Kenney samples for most cues, three different synth
   blocks (answers, launch, celebration), the music player. The music select lost its "Calm to battle" layers option
   although the files are in `assets/music/layers/`.

Not glitches, left alone: the ships drifting while you choose, the four strike weights, the aim tags, the rank board,
the "Next: 3 questions" line and its skip, the loot capsule that cracks into the two keys.

## 2026-11-23: how the changes are laid out in the file

Everything new sits between `<!-- FABLE START -->` and `<!-- FABLE END -->` just before `</body>`, as five style and
script blocks in order: sound, the screen, the spent strike, the intro's battery, small delights. The one place an
earlier block was edited in place is the intro block (the one that builds `.intro2`), because its beats are a closure
nothing outside can reach: eleven small edits, each marked where it was not obvious. Nothing in the mechanics moved:
no points, no rules, no timings of the turn itself.

## 2026-11-23: one sound engine, on by default, with a speaker button

**What the designer asked:** add sound that makes the game feel great.

**What changed.** Every cue the game used to pull from a Kenney sample now comes from one synthesised set
(`window.FSND`): the sample player hands every key to it. The set is built for the cockpit: lasers are a pitch dive
with a crack and a sub kick, impacts are a boom with a burst of air and a metal ring, a blocked strike is a glass clang
with a shimmer, your shield is crystal notes rising through the space, being struck is a thud and a short two-tone
alarm, incoming is three radar blips. The fire and hit cues scale with the strike's weight (50 / 100 / 300 / 500), so a
max-power shot sounds like one. All of it runs through one master chain: a generated 1.6 s space reverb plus a slow
stereo echo, a compressor and a limiter, so cues never clip or stack into mush.

Kept as they were, because earlier rounds tuned them by ear: the right and wrong answer chimes, the "passed" notes,
the launch beats (readback, punch, arrival chord) and the landing fanfare. The new set was voiced to sit with them.

New cues for moments that had none: the screen powering on and off, a cell of charge landing, the strike being spent,
the intro's title and beat changes, a question arriving mid-set (a tiny chirp), the answer tiles under the pointer.

**Sound starts on** in this copy. The designer asked for audio off on the main file the same day, but this round is
about sound, so here it plays from the first click. A round speaker button sits at the bottom left of the game
(outside the screen, clear of the keys and the intro's Skip); it mutes everything, is remembered between visits, and
shows a one-time "Sound is on · click to mute" hint on the title. Prototype controls → Sound still works and the
button follows it.

**Sound check**, a new button in Prototype controls beside Sound, lists every cue in game order with a play button
each and "Play all in order", so the set can be judged by ear without playing a whole game. I cannot hear the result;
the voicing is from the synthesis and the designer's earlier notes (spacey, no bombs, nothing harsh, nothing that reads
as losing on a right answer).

**Music** is untouched except that the picker gets its "Calm to battle (3 layers)" option back: the layer files were
in `assets/music/layers/` and the code for them was in the file, only the option had gone.

## 2026-11-23: the screen is alive

**What was wrong:** at every hand-off the cockpit screen was a dead black rectangle (see the walkthrough list, 1).

**What changed.** The screen has three states now. Standby: a dim grid, a soft glow and a blinking marker, shown
whenever the screen is down with no question on it (the way back from a turn, the end of the intro). Power off: as the
set ends and the screen is about to rise, the picture folds into one bright horizontal line that snaps shut, with a
short dive in sound. Power on: when the screen lands, a band of light rolls down the glass and the whole face flares
for a moment as the picture locks in, with a rising sweep and a ping. The same power-on closes the intro, so the first
question arrives the way every later one does. All of it is opacity and transform on three small elements in a layer
that moves with the screen; reduced motion drops the effects and keeps the standby picture.

## 2026-11-23: the strike is spent, and the questions recharge it

**What the designer asked:** a clear idea or story for going from the strike screen to the Q&A screen.

**Why not a fifth version of the four rejected ones.** The log lists a banner per set, a tilted battlefield, a
cockpit cannon and a rival you drain, all rejected on "why do I answer questions". Each of those added a new thing to
explain the cut. This round does not add a thing: it makes the charge the student already has into something that is
seen to leave and to come back.

- **The strike is seen to be spent.** The "Next: 3 questions to charge your Strike ▸" line now carries a small battery
  that drains from full to empty as the line appears, with three blips down, where the Strike key sat a moment before.
  The battery is gold for a charged strike and blue for a 50 or 100 one.
- **The next set opens as a recharge.** When the screen powers on for the first question after a strike, the battery
  on the screen is the first thing to light: its rim pulses red three times and the label reads "Strike spent · Each
  right answer charges it again" for 3.6 s, then returns to "Strike charge · Each right answer powers up your Strike".
  It is the meter's own state, not a banner, and it says nothing before the question itself. The first set of the
  game, with no strike behind it, gets none of this.
- **The intro teaches the loop in this order.** See the next entry.

What was not changed: the "Next" line's words and skip, the timings of the way back, the camera move.

## 2026-11-23: the intro says what answering is for

**What the designer asked:** fix the intro so kids understand what the game is.

**What was missing** (walkthrough list, 3): the one link that explains the loop. The beats said right answers grow
your orbit and Strike shrinks theirs, but never that answers charge the strike.

**What changed, beat by beat.** The beats, their order, their camera and their words are the designer's from the
2026-11-23 rebuild, with these additions:
1. Title: the class fleet is behind it now, dimmed to 30%, instead of an empty sky, and the title has its own low
   boom and shimmer.
2. This is you: unchanged, plus a soft whoosh on the beat change.
3. Right answers grow your orbit: the quiet line under it now reads "Every correct answer adds points and charges your
   Strike", and a small Strike battery (a bolt and three cells) sits under your "You" tag. When the +600 lands and the
   orbit grows, the first cell lights with a sparkle.
4. The biggest orbit wins: unchanged.
5. Strike to shrink their orbits: before the beam, the second and third cells light and the battery turns gold with
   the "strike ready" stinger; the beam fires and the battery drains with the "spent" blips. The STRIKE! slam card plays
   as before.
6. Or shield to block a strike: unchanged, plus the beat whoosh.
7. Your first question is coming: no longer fades the field to black for a second before a cut. The camera pushes in
   on you, the overlay fades, and underneath the screen comes down in standby and powers on with the first question
   (the beat is 2.0 s, was 2.3 s).
Skip and Escape still end it at any point and the screen still boots.

## 2026-11-23: small moments made bigger

- **Strike ready** (the third right answer): the tag is 32 px (was 25) and the whole screen's edge flashes gold with it.
  The tag stays beside the meter and never touches the question.
- **The end card** draws its panel with its first line instead of half a second before it (walkthrough list, 4).
- **Things you can press answer back:** the answer tiles and the Shield and Strike keys lift 3 px under the pointer;
  the tiles tick very quietly.
- **A question arriving mid-set** has a tiny radio chirp; the first question of a set has the screen's power-on
  instead, so the two never play together.

## 2026-11-23: checked

- `<style>`/`</style>` 177/177 and `<script>`/`</script>` 104/104; `node --check` passes on every inline script.
- Headless Chrome at 1366×657, whole 12-question games: a max-power strike, a Shield turn, a 300 strike, the final
  strike with nothing right, the end card and Play again, with sound on. No page errors. The same game again with
  reduced motion on: no page errors, the standby picture stays and the light effects are off.
- The cue log for one game reads, in order: title, beat, the cells, the screen on, the answer chimes with a chirp
  between questions, strike ready, warp, screen off, your turn, select, fire, hits, spent, screen on.
- Frames of every changed moment are in `assets/fable/screenshots-2026-11-23/` (01 to 10). Everything was also
  played in the browser pane at 1366×657.
- Not checked: by ear (no audio here), a Chromebook under 4× CPU throttle, the phone layout (broken before this).

## Open, for the designer

- Sound starts on in this copy. If that is wrong for a class, the one line to flip is `want()` in the sound block.
- The cues were voiced blind. Prototype controls → Sound check plays them in order; the ones most worth an ear are
  fire, hit, blocked and the screen's on/off.
- The music is the designer's own loop as before; "Calm to battle (3 layers)" is back in the picker to compare.

## 2026-11-24: calm keys, a glass screen, one line of rank, no charge label, a new soundtrack

The designer, on a screenshot of the question screen: fix the Shield and Strike keys, whose states look jarring and
whose text is not aligned; make the container very soft glass, centred, without the double border; remove "280 to
catch Fatima". Then, mid-way: remove the "Strike charge · Each right answer powers up your Strike" label too, and use
their soundtrack (`serhii_kliets-spaceship-arcade-shooter-game-background-soundtrack-318508.mp3`) as the music.

All of it is one new block at the end of the Fable section, except the music, which needed four small edits to the
music player and the picker markup where they live.

**The keys.**
- What was wrong: each state was a different drawing swapped in with no transition. Hover was a paler, washed-out
  slab; Pressed was a darker one without its side wall, and the label dropped 9px to follow it. So every pointer move
  flashed and every press jumped.
- Now the Default drawing is the only one. Hover lifts the key 4px and adds a soft glow in its own colour (blue for
  Shield, amber for Strike). Pressed sets it down 3px and dims it slightly, and stays that way while the choice plays
  out. Everything eases (0.26s; 0.09s for the press). The label rides the key, so it never moves against the plate.
- The labels were tilted (a perspective tilt plus half a degree of roll) and sat 18px below the middle of the plate.
  They are flat now, centred top to bottom on the plate's face, and start the same distance after each icon. The
  Strike key's charge pips sit in a row the same height as the Shield key's line, so both titles share a baseline.
- The designer's Hover and Pressed drawings stay in `assets/spacetime/`; nothing uses them now.

**The screen.**
- What was wrong: three rings (a cyan line inside, a dark 7px band, a pale line outside), an opaque face with
  scanlines, and content that was not centred in it: 16px above the header, 33px below the answers, and the two corner
  readouts 22px and 14px in from their sides.
- Now it is one pane of glass: a translucent face (74% of a deep blue) with the cockpit blurred behind it, one hairline
  edge, a faint sheen across the top and a soft shadow, with a 22px radius. It is 6px from the top and 565px tall, so
  there is 18px above the header and 18px below the answers, and both corner readouts sit 22px in.
- A first try at 56% let the planets and cockpit struts read too clearly behind the question; 74% keeps them as a
  soft glow.
- The blur was measured at 4× CPU throttle before keeping it: 5 s of answering, no frames over 33 ms with or without
  it; the hand-off into a turn, the same spread of slow frames with or without it (between 4 and 13 over 33 ms per
  run either way). So it costs nothing measurable here. Not measured on a real Chromebook.
- The "Strike ready" gold flash follows the new single edge.

**The rank board** is one line: your place and your points. "280 to catch Fatima" read as a sum to work out, not a
fact. The "Passed Leo" flash lived on the same second line, so it is gone too; the green ▲ chip on the first line
still marks a climb.

**The charge label** beside the meter is off. The meter, its bolt and its fill stay. The "Strike spent · Each right
answer charges it again" text from 2026-11-23 lived in that label, so it goes with it; the empty battery still pulses
red three times when the next set starts, which now has to say it on its own.

**The music** is the designer's track, copied to `assets/fable/music/spaceship-arcade.mp3` (credit in the
`CREDITS.txt` beside it; Pixabay Content License, check before shipping). It is the default in Prototype controls →
Music as "Spaceship Arcade (Serhii Kliets)", at a level of 0.34 (the same as the other Pixabay tracks, which were
measured; this one was not). It loops, plays at 78% while you answer and rises on your turn, and dips under strikes,
as every track does. The remembered music choice now uses its own key (`fable-track`), so a browser that had the
music switched off in the main file still starts this copy with the new track. Checked headless: the file loads (200)
and plays, looping, unmuted.

Checked: tag counts 178/178 and 104/104, every inline script passes `node --check`, whole 12-question games at
1366×657 in normal and reduced motion with no page errors, Play again included. Frames before and after are in
`assets/fable/screenshots-2026-11-24/`.

## 2026-11-24 (2): the aim zooms in, the plus grid is back, Strike ready is one beat, no sound button on the intro

The designer, on a screenshot of the targeting screen: the cockpit takes a lot of the screen, so zoom in during the
transition; add the plus-sign grid over the targeting screen. On the meter filling: the Strike ready animation looks
very bad and is not smooth at all. And: remove the sound button from the intro.

**The aim zooms in.** Picking Strike used to shrink the field to 90% so it sat inside the cockpit window, with the
frame and dash taking about a third of the screen. Now the camera pushes in: the cockpit art scales up 35% about a
point a third of the way down, so the struts slide out past the edges and the dash drops to a strip along the bottom,
and the field stays at full size. It eases in over 0.6 s as the aim opens and back out as the turn ends. Choosing
Shield or Strike keeps the still cockpit decided on 2026-11-23; only the aim zooms. Reduced motion skips it, as it
skipped the old shrink.
- Seen while checking: with the dash lower, there is now an empty band above it, because ships keep the 172px clear
  of the old dash. Not changed; it can be narrowed if the field should use it.

**The plus grid** shows over the field while you aim: a soft four-point star at every grid crossing, at half
strength, under the ships and names. It was switched off on 2026-11-17 ("less to look at while you aim"); the
designer asked for it back. The lines of the grid stay off. It does not show while choosing Shield or Strike.

**Strike ready.** What was on screen, timed frame by frame:
- the bar started filling at the answer click, not when the bolt arrived;
- the whole meter flared and the tag popped 100 ms later, before the bar was full;
- the battery popped again when the bolt landed at 600 ms;
- the screen's gold edge flash (added on 2026-11-23) animated a shadow on the glass, so it repainted the whole
  blurred screen every frame.
Four scale animations on one small group, out of step, plus one expensive repaint.

Now one thing owns the meter. The battery's level follows the cells that have landed, so it fills when the bolt
arrives, in 0.32 s, and turns gold. As it reaches full, all at once: the bolt badge pops once, a gold ring leaves it,
a sheen crosses the battery, "STRIKE READY" slides in beside it (where the old label was), and a gold rim on the
screen fades in and out, with the chime (moved from the start of the fill to this moment). A cell that lands before
the last gets a small nudge only. Everything is transform or opacity on small layers.
- Measured at 4× CPU throttle over the 1.5 s after the third right answer: no frames over 33 ms (the original file:
  0 to 2 over 33 ms).
- Retired with it: the old flare, tag, sparks, sweep and screen-edge rim, the battery's own pop, and the launch
  readback's rings, which were drawn at the hidden meter cells and so appeared in the top-left corner.

**No sound button on the intro**, or on the short start screen after Play again. It fades in with the first
question. The one-time "Sound is on · click to mute" hint went with it, since it only ever showed on the title.

**Fixed while building:** a watcher on the screen removed a class on every class change, and removing even an absent
class rewrites the attribute, so it re-triggered itself and froze the page. Caught in the first test run; that
watcher is gone and the old trigger it fought was removed at its source.

Checked: tag counts 179/179 and 105/105, every inline script passes `node --check`, whole 12-question games at
1366×657 in normal and reduced motion with no page errors, Play again included. Frames 08 to 11 in
`assets/fable/screenshots-2026-11-24/`.

## 2026-11-24 (3): no spent battery, the STRIKE! card moves to the triple hit, the title in Stormfaze

The designer: the battery "breaking down" after the questions come back feels weird, remove it. Take the red
full-page strike out of the intro and add it after a kid does something intense, like a triple hit (open to
discussion). Use the attached font, Stormfaze, for the title.

**The spent battery is gone, both halves.** It was mine, from 2026-11-23, and the base game has no animation on an
empty meter. It had two parts, and both are off:
- on the "Next: 3 questions to charge your Strike" line, a small battery that blinked and drained to empty;
- when the questions came back, the empty battery on the screen pulsed red three times.
The block is retired whole. The intro's own battery still empties as the strike fires, since that is the lesson
being taught, and its "strike spent" sound stays with it.

**The STRIKE! card is off the intro.** The strike beat now goes straight from the beam to the hit (the hit lands at
1.72 s instead of 2.5 s), and the beat is 3.7 s instead of 4.3 s.

**It plays on a triple hit instead.** When one strike takes points off three or more ships, the same card (the
orange burst, speed lines, shake and flash) reads "Triple hit!", or "Mega hit!" for four or more, with "3 orbits
shrink" under it, and a new sound: a deep double boom, a falling crash and a brass stab.
- Why three: at full charge, aiming at a ship catches three or more for 2 ships out of 20. It has to be aimed for,
  so it stays special. A blocked ship does not count.
- When: 0.7 s after the blast resolves. The card was taken out of the strike once before (2026-11-20) because it
  covered the ships at the moment you needed to see who you hit. So the blast, the knock-back and the damage numbers
  play on the field first; the card holds for about a second and clears with the "Triple hit" banner and the
  shrunken orbits still on screen.
- It sits above the cockpit and the banner, and below the intro. Reduced motion keeps the card and its words and
  drops the burst, shake and flash, as the card already did.
- Open for discussion: the threshold (three or more) and whether a different intense moment, such as passing the
  leader, should also earn it.

**The title is in Stormfaze.** "SPACE WARS" on the intro's first beat, at 80 px with light tracking. The font is
by Ray Larabie and released CC0 (no rights reserved), so it can ship; it is in `assets/fable/fonts/`. An older rule
forces one font family on every element in the game with `!important`, so the title had never actually shown in the
Orbitron it asked for; it showed in Exo 2. The new rule forces Stormfaze on the title only.

**The intro is one line per beat.** The designer, on the intro: remove the subtitles, and remove the "Auditory
nerve" answer box in the right-answer beat, which felt random.
- The smaller second line under each caption is no longer drawn. Screen readers still hear it. The title's tagline
  ("A quiz battle for your whole class") is gone too, so the title is the name alone.
- What the sub-lines said that is now unsaid: "You get a turn after every 3 questions". The game says it on its own
  line on the way back from every turn ("Next: 3 questions to charge your Strike").
- The right-answer beat has no answer card. The +600 appears just above your orbit and drops into it, the orbit
  grows and one cell of the battery lights. The beat is 3 s instead of 3.8 s, since it no longer waits on the card.

**The triple-hit card, made cheap enough.** Measured at 4× CPU throttle over the 1.5 s after a big hit, against the
same moment with no card. The moment is already the heaviest in the game. As first built, the card ran at about
two-thirds the frame rate of the field alone (about 36 frames against about 54). Three changes:
- while the card fully covers the screen (0.2 s to 0.93 s), nothing under it is painted;
- the scanlines lose their screen blend, and the bolt its blurred glow;
- half the speed lines go.
After, over three runs each: about 62 frames with the card against about 57 without, which is no measurable cost.

**Jiki Tourai for titles and big text.** The designer: Jiki Tourai for titles and big text, and (first) Anokha for
all other text. Anokha was then judged hard to read and taken back out; everything else stays in Exo 2, as before.
Stormfaze, set on the title earlier the same day, is superseded.
- Jiki Tourai is on: the title "SPACE WARS" (88 px), the intro's lines (32 px) and its numbers, the Shield and
  Strike key names, "Strike ready", the damage numbers on the field, the hit banner's headline and total, the
  triple-hit card's word and line, and the end card's rank ("3rd").
- It has one weight and no italic, so the browser is told not to fake bold or italic on it.
- It has no minus sign, so in the big numbers the minus is swapped for its own dash as the text changes ("-1,500"
  instead of a thin minus from Exo 2 sitting low beside the block digits).
- The file carries no licence, only "Copyright (c) 2023, Haley". Fine for the prototype; check it before shipping.
- An older rule forces one font family on every element in the game with `!important`, and the rank board and keys
  force their own by id, so the Jiki Tourai rules are written heavy enough to beat both.

**The title goes back to Stormfaze.** The designer: Jiki Tourai does not feel space-like on the title. "SPACE WARS"
is in Stormfaze at 84 px (Ray Larabie, CC0, so it can ship); everything else listed above stays in Jiki Tourai.
Checked: tag counts 180/180 and 106/106, every inline script passes `node --check`, a whole game at 1366×657 with no
page errors, Play again included. Frame 27 in `assets/fable/screenshots-2026-11-24/`; the Jiki Tourai frames (20 to 26) are deleted, and frames 27 to 33 show Stormfaze.

**Jiki Tourai is removed; Stormfaze is on all the big text.** The designer: remove Jiki Tourai and use Stormfaze
instead. Stormfaze now sets the title and everything Jiki Tourai had: the intro's lines and numbers, the Shield and
Strike key names, "Strike ready", the damage numbers, the hit banner, the triple-hit card and the end card's rank.
Everything else stays in its original faces. Stormfaze has a real minus sign, so the script that swapped the minus
for a dash is gone with Jiki Tourai, and so is the font file. Stormfaze is CC0, so the licence question that hung
over Jiki Tourai is gone too.

**The intro explains strike power, and the battery no longer covers the last line.** The designer, with a screenshot
of the last beat: the Strike battery sat on "Your first question is coming", and the intro said right answers grow
your orbit but never said what charges a strike.
- The overlap: the last beat zooms in on your ship (2.4×), and the battery under the ship grew with it until it sat
  on the line, at 1366×657 as well as in a taller window. The battery has done its job by then (the strike spent
  it), so it fades out as the beat starts.
- Strike power gets its own beat, between "The biggest orbit wins" and the strike: "Right answers charge your
  strike". The camera comes in on your ship and its battery; three cells light one after another, and the full
  charge turns gold. The strike beat after it spends that charge. "Right answers grow your orbit" no longer lights a
  cell, so the battery is introduced once, with the line that names it. The intro has six steps now (was five) and
  runs about 3.4 s longer.
Checked: tag counts 180/180 and 106/106, every inline script passes `node --check`, the intro at 1366×657 and at
1640×1154 with no overlap, and whole games in normal and reduced motion with Play again, no page errors. Frames 34 to
37 in `assets/fable/screenshots-2026-11-24/`.

## 2026-11-25: one continuous meter, no capsule, Shield zooms once

The designer: the strike meter is built for 3 answers, but a set may be 4 or 5 questions, so make it a meter that
fills rather than 3 segments. After picking Shield the animation lags and glitches. After the questions, a battery
cracks in the centre; remove it.

**The meter.** It was already one bar, but two tick marks cut it at the strike strengths (20% and 60%) and it jumped
to them. Now it has no marks and fills by the share of the set you got right: thirds in a set of 3, fifths in a set
of 5. It glides to each new level (0.6 s), with a bright leading edge and a slow current of light through the charge,
and still turns gold with the Strike ready beat when it is full. The Strike key's three dashes are one small bar
filled the same way, and the intro's battery is one fill too. What the fill shows changed: it was the strike's
strength (1 right = 20%), it is now how much of the set you got right (1 of 3 = a third). The strengths themselves,
and every rule, are unchanged.

**No capsule.** The gold battery that dropped into the middle of the battlefield as your turn opened, cracked in two
and threw the Shield and Strike cards into their keys (the base game's "loot drop") is gone. The keys rise onto the
dash a beat apart, with the turn's sound, and work the moment they show.

**Shield.** The glitch was in the base game too: Shield zoomed in on your dome, then zoomed back out to the whole
field with everyone lit again, then the way back zoomed in on your ship a second time before the screen came down.
Now the zoom stays on your dome and the way back carries on from it, a smaller push-in, with the others still
dimmed. Two small edits in place (the Shield zoom and the way back's camera), each marked with a dated comment.
Shield to the next question is 3.9 s (was 4.7 s). Frame times without screenshots, 5.5 s after the click: 1 slow
frame at normal speed, 5 at 4× CPU throttle, the same as the original (2 and 3). Earlier stutter readings came
from the screenshot capture itself.

Checked: tag counts 181/181 and 107/107, every inline script passes `node --check`, whole games at 1366×657 in
normal and reduced motion with Play again and no page errors, the intro with no overlap, and a set of 5 forced from
the console (the meter read 0.2, 0.4, 0.4, 0.6, 0.6 for right, right, wrong, right, wrong). Frames in
`assets/fable/screenshots-2026-11-25/`.

## 2026-11-26: the teacher view, side by side

The designer: fix the teacher side. The leaderboard on the right and the spaceships on the left, and if either is
hidden, the other expands to fit.

It was two tabs, Battlefield and Leaderboard, one at a time. Now both are on screen together: the battlefield on the
left, the leaderboard in a column on the right (a third of the width, 360 to 560 px). The two buttons in the top bar
that were tabs now show and hide their panel, under a small "Show" label; a lit button is showing. Hiding one gives
the whole width to the other, in the full layouts it had as a tab (the leaderboard's big podium and two columns; the
battlefield at full width). One panel always stays: the last lit button is disabled, with "One panel always stays
on" as its tooltip. The choice is remembered in this browser (`fable-tv-panels`). Shuffle shows only while the
battlefield does.

Fitting both into 1366×657:
- The narrow leaderboard is a small podium over one column of everyone else: rank, face, name, a thin points bar
  and the points, with the up/down move. The strikes-landed and times-struck counts are left to the full leaderboard.
  All 21 players fit without scrolling at 1366×657 (rows about 22 px) and at 1920×1080 (about 40 px).
- The narrower battlefield uses a little more of its width (93% instead of 88%), and its name tags are smaller,
  with the rank chip only on the top three, since the leaderboard beside it has every rank. Without this, tags of
  neighbouring ships overlapped.
- The strike glow is redrawn when the field changes width.

All in place in the teacher view block, each change marked with a dated comment. Checked: tag counts 181/181 and
107/107, every inline script passes `node --check`, the view at 1366×657 and 1920×1080 in all three states, the last
panel refusing to hide, the choice surviving a reload, Escape back to the student view, and a whole student game
with Play again, no page errors. Frames in `assets/fable/screenshots-2026-11-26/`.

**No tabs (later the same day).** The designer: remove the tab feature, and keep hiding from the panel itself. The
Battlefield and Leaderboard buttons are gone from the top bar (it is the title and status on the left, Shuffle and
Student view on the right). Each panel has a small "Hide" in its top-left corner, with an arrow toward the edge it
goes to. A hidden panel leaves a slim tab at that edge, the battlefield's on the left and the leaderboard's on the
right, with its icon and name running down it; clicking it brings the panel back. The panel left on its own has no
Hide, so one always stays. Checked again in all three states at 1366×657 and 1920×1080, with a reload and Escape:
no page errors. The frames in `assets/fable/screenshots-2026-11-26/` are replaced with this version.

## 2026-11-27: the shield step is off the intro

The designer: remove the "Or shield to block a strike" part from the intro. The step (a dome closing over your
ship, a classmate's beam turned away, "BLOCKED") is gone, so the strike step leads straight into "Your first
question is coming". The intro is five steps after the title (was six) and about 3.5 s shorter. Shield is still in
the game: its key on your turn says "Blocks the next strike", and the shield sound and dome are unchanged there.
One edit in place in the intro block, marked with a dated comment.

Checked: every inline script passes `node --check`, the intro at 1366×657 with no overlap, and a whole game with Play
again, no page errors. Frames in `assets/fable/screenshots-2026-11-27/`.

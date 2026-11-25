# Fable pass: what changed, for the build

This branch makes the map battle prototype feel more finished and tells its story better. **The rules did not
change.** Points, strike strengths, the blast area, the 3-question sets and the turn's own timings are the same as
the version before it. That version is tagged `before-fable-2026-11-23` if anything here needs comparing or undoing.

This page is the end result. `fable-notes.md` is the full history, one entry per decision, including things that
were tried and then taken back out. Its screenshot paths point to the design workspace; the frames that matter are
copied to `screenshots/fable/` here.

Run it as before: `python3 -m http.server 8765` in this folder, then open http://localhost:8765/ in Chrome at
1366×657.

## What a student sees now

### The intro
One line per step, in Stormfaze, with Skip intro and Escape working at any point:
1. **SPACE WARS**, over the class fleet dimmed behind it.
2. "This is you": the camera comes in on your ship.
3. "Right answers grow your orbit": a +600 drops into your orbit and it grows.
4. "The biggest orbit wins": the top three get their medals.
5. "Right answers charge your strike": a small Strike battery under your ship lights three cells, then turns gold.
6. "Strike to shrink their orbits": the beam fires, the battery empties, two orbits shrink with −300 on each.
7. "Or shield to block a strike": a dome closes over you and turns a beam away ("BLOCKED").
8. "Your first question is coming": the camera pushes in, and the question screen powers on underneath, the same way
   it does for every later question.

The battery fades out before the last step's zoom, so it never sits on the line. Screenshots 01 to 05.

### The question screen
- **One pane of glass.** A translucent face (74% deep blue) with the cockpit blurred behind it, one hairline edge, a
  22 px radius, and the content centred: 18 px above the header and below the answers. The old three-ring frame and
  scanlines are gone. Screenshot 06.
- **The screen is never dead black.** It has three states: standby (dim grid, soft glow, blinking marker), power off
  (folds into one line as a set ends) and power on (a band of light rolls down as a question arrives).
- **Strike ready is one beat.** The battery fills when the last bolt lands. As it reaches full, all at once, the bolt
  pops, a gold ring leaves it, "STRIKE READY" slides in beside it and a gold rim fades round the screen, with one
  chime. Screenshot 07.
- **The rank board is one line:** your place and your points. "280 to catch Fatima" and the "Passed Leo" flash are
  gone; the green ▲ still marks a climb.
- **No charge label beside the meter.** The meter, its bolt and its fill stay.
- Answer tiles and the Shield and Strike keys lift 3 px under the pointer. A question arriving mid-set has a small
  radio chirp.

### The turn
- **Shield and Strike keys:** one drawing, no state swaps. Hover lifts 4 px with a glow in the key's colour, pressed
  sets it down 3 px. Labels are flat and centred on the plate. Screenshot 08.
- **The aim zooms in.** Picking Strike scales the cockpit art up 35%, so the struts slide off the edges and the field
  stays full size. The plus grid (four-point stars at grid crossings, half strength) shows while you aim. Screenshot 09.
- **The triple-hit card.** When one strike takes points off three or more ships, a full-screen card reads "Triple
  hit!" ("Mega hit!" at four or more) with "3 orbits shrink" under it. It waits 0.7 s so the hits are seen on the
  field first, holds about a second, and has its own sound. Blocked ships do not count. Screenshots 10 and 11.

### The end card
It draws its panel together with its first line, instead of showing an empty panel for half a second. Screenshot 12.

### Sound
- One synthesised sound set replaces the Kenney samples and the three older synth blocks. **Sound starts on.** A
  speaker button turns it off; it is hidden on the intro and appears with the first question.
- Prototype controls → **Sound check** lists every cue in game order with a play button.
- Default music is "Spaceship Arcade" by Serhii Kliets (`assets/fable/music/`). **Pixabay Content License: check
  before shipping.** "Calm to battle (3 layers)" is back in the music picker.

### Type
Stormfaze (Ray Larabie, CC0, free to ship) sets the title and the big text: the intro lines and numbers, the Shield
and Strike names, "Strike ready", the damage numbers, the hit banner, the triple-hit card and the end card's rank.
Everything else keeps its fonts (Exo 2 and the rest).

## Tried and taken out: please don't bring these back
- A draining battery on the "Next: 3 questions" line, and the empty battery pulsing red when the questions return.
- The full-screen STRIKE! card in the intro (it now plays only on a triple hit).
- The intro's smaller second lines, the title's tagline, and the answer card in the right-answer step.
- The Jiki Tourai and Anokha fonts.
- "280 to catch …", "Passed …", and the "Strike charge · Each right answer powers up your Strike" label.

## Where the code is
- Nearly everything new is between `<!-- FABLE START -->` and `<!-- FABLE END -->`, just before `</body>`: eight
  style-and-script pairs, each opening with a `/* ===== Fable: … ===== */` header. In order: the sound engine, the
  screen states, the intro's battery, small delights, keys/glass/rank, aim zoom and Strike ready, the triple-hit
  card, the fonts.
- Two places were edited in place, because nothing outside can reach them. The intro block (the closure that
  builds `.intro2`) has its steps edited, each marked with a dated comment. The music player's `FILES` map and the
  picker markup gained the new track.
- An older rule forces one font family on every element with `!important`, and some elements force their own by
  id. That is why the Stormfaze selectors are deliberately heavy (`html body.st2.st2.st2.st2 #game#game …`).
- Sound: `window.FSND.play(name)`. The on/off default is `want()` in the sound block (stored as `fable-sound`).
- The triple-hit card hooks `MBP.result(hits, …)`, which several Fable blocks wrap in turn; each wrapper sets a flag
  (`__ret`, `__big`, …) so it only wraps once.

## Open
- The triple-hit threshold: three or more ships. At full charge, aiming at a ship catches three or more for about 2
  ships in 20, so it has to be aimed for.
- Whether sound should start on in a classroom.
- The music licence (above).
- During the aim, the dash sits lower, leaving an empty band above it, because ships still keep clear of the old
  dash. It can be narrowed if the field should use it.

## Checked
- Every inline script passes `node --check`; style and script tags balance (180 and 106).
- Whole 12-question games in headless Chrome at 1366×657, in normal and reduced motion, with Play again: no page
  errors. The intro also at 1640×1154.
- The triple-hit card and Strike ready measured at 4× CPU throttle: no measurable frame cost.
- Not checked: by ear, on a real Chromebook, and the phone layout, which was already broken before this pass.

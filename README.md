# Strike & Shield: Map Battle prototype

A clickable prototype of the student game for the Strike & Shield redesign. You answer questions in a cockpit; each right answer raises your strike power. After every 3 questions everyone gets a turn: shield yourself, or strike an area of the map with a laser. The more of the 3 you got right, the more each player hit loses (100, 300 or 500); none right means Shield only. A strike only takes points off the players it hits; the striker gains nothing. Your land is a circle on the map; right answers grow it and strikes shrink it. The biggest land wins.

## Open it

The page loads sounds and images, so it needs a local web server; opening the file directly will not work. From this folder:

```bash
python3 -m http.server 8765
```

Then open http://localhost:8765/ in Chrome. Design and test at **1366×657** (a Chromebook screen) first.

Card art, Qbit avatars and fonts load from the internet (cf.quizizz.com, wayground.com, Google Fonts), so stay online.

## Try it

- The first game opens with a 7-second mission intro: the class fleet flies in, and three lines say what the game is made of — "Answer right to charge your strike", "Strike and they lose points", "Shield to keep yours" — each one demonstrated on the fleet behind it (the charge rail under your ship fills, two beams go out and take 500 off those ships, a shield dome closes over you and turns an incoming beam away). A fourth beat hands you over: the fleet falls away, your ship comes at the camera with an empty charge rail under it, and "Get ready to charge your ship" leads into the first question. Tap to go on, or Skip intro (top right). It goes straight into the first question; the five-beat map intro is retired (one tutorial only). `__intro(false)` in the console turns the opening off.
- Each right answer fires a bolt of energy from your card into the meter (top left), and a bar lights when it lands. A wrong answer fizzles at the card. **Open question: why a student answers at all, and how the question half and the battle half become one game. Nothing in the prototype answers it yet.** Each question comes in as a transmission (a bright line scans down the card): within a set the last card leaves upward and the next rises into its place, so a question is handed over rather than swapped.
- A turn has no clock on screen. Each half of it — choosing, then aiming — runs quiet for 20 seconds; after that a bar appears at the top with 10 seconds on it as a warning, amber then red and ticking. If it runs out, the turn resolves itself: your Shield goes up if you never chose, or the strike fires where you are pointing.
- A land is a ring of fine, widely spaced dots (an SVG with non-scaling-stroke, so the dots keep their size and spacing at any land size), and you can watch it contract when a strike takes points off it. The ring never goes away: a land you would hit turns its dots red. The blast is a thin solid pink box, and your own land and the leader's are drawn with a solid line.
- Aiming is blind to shields. Every land in the blast previews the same damage; a shield only shows itself when the strike lands, as "BLOCKED · THEIR SHIELD HELD".
- The chip above the question counts the set you are in (1/3, 2/3, 3/3), in a mild yellow meant to sit behind the question.
- The meter (top left) is built to the Figma frame (Game consistency 212:1129): the Strike card's bolt in a circle, opening into a bar with a cut right end. One cell per question in the set — a right answer charges it cyan, the cell that completes the charge is gold, a missed question leaves it spent and dim red, and the cell you are answering for pulses. What a strike is worth is on the Strike card ("Takes 300 from each hit"), not here.
- **Prototype controls → Cockpit** switches the frame: Glass teal, Glass blue, Bright blue, Deep glass, Slim cyan, Amber, Violet, Magenta, or the older Neon. "Match style" follows the Style instead.
- **Style: Geometric teal** (Prototype controls → Style, and what the prototype opens in) and **Geometric blue**, which goes further: the cards take the cockpit's glass — a bright cyan edge, a facet of light across the top-left and a soft sheen — while keeping the stock container shape and staying opaque behind the text. Teal is flat by comparison; blue is the glassy one. Spacetime and the previous Cockpit are also in the list; they keep the older cockpit and the blue cards.
- The radar is retired for now (it's hidden; its code is still in the file).
- The HUD top left starts with a strike bolt (dim when the meter is empty, glowing when it's full; your shield badge still shows on it). The battlefield before you choose looks like the aiming view: the neon cockpit round the edges and the plus grid. While aiming, every ship the blast would hit turns the same neon red, with a red ring on its land, and the rest dim a little.
- Questions come in sets of 3. Every set ends in a turn: you fly out of the cockpit at warp speed to the battlefield, then choose Shield or Strike. After your turn the cockpit closes back round you and the next question rises. 1 right = 100 off each player hit, 2 = 300, 3 = 500 (max); 0 = Shield only. The Strike card says it ("−300 each"). The blast area is the same at every power. The power shows as coloured bolts on the Strike card ("MAX" at 3 of 3). The last set's turn is a final strike (none right: no final strike).
- While you answer, stars stream past and the planets fly by the window, so the ship is always moving forward.
- Music: Loop WIP 1 (`assets/music/loop-wip1.ogg`, the default) or Without Fear (`assets/music/without-fear.ogg`); switch or turn it off in Prototype controls → Music. It plays at 78% while you answer (it used to dip to 45%, which sounded like failing), rises with each charged cell and is full on your turn. A right answer is a major arpeggio running up, four notes with the last held, starting a tone higher for each cell; the cell lighting up is a soft high sparkle. A wrong answer is one soft low tone. Passing someone in the rankings used to play a one-second sample (`passed.ogg`) straight after the right-answer cue, which made a correct answer sound like a miss; it is now two quick rising notes from the same synth.
- Your shield shows as a glowing ring and shield badge on your ship (top left), and pops when it ends; there is no shield text.
- **Strike** brings the cockpit back round the battlefield and takes you off the map; one rounded zone shows the blast area, and two lasers fire from under the dashboard. Struck lands slide away from the blast like pucks on a table, slow down, and bounce off the lands they run into (a small physics simulation, about 2 s). While you aim, each land in the zone shows what it would lose (no total: you add it up). **Shields show only once you pick Strike:** every shielded land then has a pale dome with a shield emblem, so you can aim around them. A shielded land in the zone turns blue, not red, and its tag says "Blocked" instead of a number; it isn't counted in the total. Striking it anyway takes nothing off them, but uses their shield up, so they are open next turn. When it lands: a flash, the view pushes in, each ship hit flares and rings out, then a banner ("Direct hit" / "Double hit" / "Triple hit") with their faces counts up the damage done. All shielded: a blue "Blocked" banner. The cockpit closes about 4.5 s after the hit. **Shield** zooms in on your land and the dome closes round your ship.
- When someone strikes you, their face, name and the number show by your ship (top left). Your points sit beside your rank (top right). Rank holds still while you answer and changes between questions (or when a strike involves you), with a ▲ or ▼; it shows "–" before your first answer.
- **The launch** is the high point of a round, and it scales with how many you got right. Three beats, about 4 s from your last answer: the cockpit dims and your meter bars flash back one by one, each with a rising note and the engines spinning up; the ship punches out (the cockpit rushes past the camera, streaks, a whoosh); then the battlefield opens and what you bring is declared — gold "MAX POWER · −500 EACH" at 3 of 3, "CHARGED · −300/−100 EACH" at 2 or 1, and a muted blue "NO CHARGE · SHIELD ONLY" at none, each with its own chord. The cards rise after it.
- Each turn opens with the warp (stars only), then the radar scan finds every ship and they appear (the first turn's scan was 2.45 s and is now 1.68 s: it was dead time in the middle of the launch). On the battlefield every ship flies slowly around the map, nose first, and its land (the circle) goes with it; lands turn back at the edges and nudge apart when they meet. They hold still while a strike plays out. While you aim, the zone stays where you put it and the ships drift through it; what it would hit updates as they do, and the strike hits whoever is in range when it lands. Yours flies too (with your tag under it); classmates' ships vary a little in tint and angle. Lands are spread apart as each turn opens so none overlap, and the battlefield fades out at its edges.
- **The finale:** your place, your ship (with a crown at 1st), points and title, strikes landed, players hit, shield saves, biggest swing, the top 3, and Play again.
- **Teacher view:** Prototype controls → Teacher view, or open `index.html#teacher`. Two tabs. **Battlefield**: every ship with its points, rank and name, and a soft glow where strikes land most; **Shuffle** gives everyone a new spot (on the students' map too). **Leaderboard**: a podium for the top 3, then everyone in rank order with strikes landed and times struck. The class keeps playing while it's open.
- **Prototype controls → Turn every** switches between sets of 3 and 2 questions (remembered in this browser).
- **Prototype controls** (bottom right) set up any situation without playing to it: incoming strikes and shields, the strike and shield types on offer, the blast size, territory style, music, reduced motion, a slow-device mode, and jumping to the end.
- In the browser console: `answer(curQ().c)` answers right, and `strikeMe({ from: 'Leo', variant: 'standard' })` has a classmate strike you.

## What's settled, and why

`decision-log.md` records every change with the reason behind it; the `mapbattle-station` entries are this prototype, newest last. Reading the last five or six entries first is the quickest way in. The main decisions:

- **Territory is the core idea.** Each player's land is a calm cyan circle; its size follows points and a strike shrinks it. Answer right to grow your land; the biggest land wins. The opening and the key say this in one line, and there are no numbers on the map.
- **Top right is the radar and your place in land.** Your land is the cyan disc in the radar's centre, inside a gold ring the size of the biggest land; classmates are the dots. A digital board hanging beside it shows your rank ("RANK 8"; gold with a crown at 1). Your shield is the ring round your arrow on the radar, and the dome on your circle when the map is open. Your circle is on the map with a white edge and your "You" tag.
- **Your turn looks out through the glass.** The grid is projected over open space, not drawn on a screen.
- Things the person who commissioned this asked to keep: the windscreen crack when you're struck, and the asteroids drifting past the cockpit.

Constraints: Chromebook first, no scrolling, no drag-only actions, little text, the words "Strike" and "Shield", a laser rather than bombs, and the question card on top with 4 answers below.

## Rule changes this prototype proposes

The live game's rules are M1–M18 in `fe-join/apps/join/docs/SNS_SKY_STATION.md`. This prototype changes some of them on purpose:

- A turn after every set of 3 questions for everyone; right answers in the set set the strike's power (−100 / −300 / −500 per player hit, same blast area), and none right gives Shield only. The last set ends in a final strike (Strike only). Classmates' strikes lean towards bigger land. Live (M1, M2): 2 right for the first turn, then 3, and no turn after the last question.
- One strike hits an area, so it can hit several players. Live: exactly one target.
- Everyone's land shows on the map while you choose a target. Live: the picker shows only avatar and name (M9).
- Shields other than Classic aren't modelled for area strikes yet.
- A classmate's shield is hidden while you answer and visible once you pick Strike. Live (M9): the picker shows only avatar and name.
- The basic cards are called "Strike" and "Shield" (live: "Classic strike" / "Classic shield").
- The space creatures are gone.

## How the file is built

Everything is in `index.html`. It grew by layering: each change is a `<style>` or `<script>` block added just before `</body>`, so **later blocks override earlier ones**. To change something, search for the newest block that touches it (blocks open with a comment saying what they do), or add your own block at the end. The map logic lives in `window.MAPB`.

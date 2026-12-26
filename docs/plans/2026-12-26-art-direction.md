# Art direction: scoping pass

**Status: Proposed** (2026-12-26). Three visual directions drafted as pictures; Brandon picks one (or a mix) and answers the questions at the end. Nothing is built into the game, and `index.html` is unchanged. For Milestone 5 ([ROADMAP.md](../ROADMAP.md)); it comes before the growth timer and any further minigame ([2026-12-23-resume-plan.md](2026-12-23-resume-plan.md), Steps 2b and 2c).

**The pictures:**
- All three side by side: <https://claude.ai/artifact/BwyiCSZAdYKhbVPaAQ129a> (private to Brandon), or [`docs/art/2026-12-26/index.html`](../art/2026-12-26/index.html) opened in a browser.
- One page each: [The Cutaway](../art/2026-12-26/cutaway.html), [The Founder's Desk](../art/2026-12-26/desk.html), [Night Shift](../art/2026-12-26/nightshift.html).
- The six mockups as files: `cutaway-main.svg`, `cutaway-call.svg`, `desk-main.svg`, `desk-call.svg`, `nightshift-main.svg`, `nightshift-call.svg` in [`docs/art/2026-12-26/`](../art/2026-12-26/). They are drawn by small Python scripts in `src/` there, with no external assets or fonts. Numbers in them are examples.

## What this has to do

Brandon (2026-12-26): "the entire game could benefit from an art design session and establish how the game should look as well as play. the basic mechanics are in place, but there is nothing visual to keep a player engaged. im thinking something like the popular Simulator games as a baseline." On the persuasion minigame: "i was hoping for more of a minigame format of interaction rather than a set of menu choices."

The game today is a dark dashboard: panels, numbers, a cash tank, a runway chart and modal dialogs. Nobody is in it and it is nowhere. This pass has to settle three things:

- **A look** that fits the tongue-in-cheek tone and makes the company a place.
- **How the hands play it:** what a minigame is when it isn't four buttons, with the persuasion call as the worked example.
- **What can be built now** in the single-file HTML game, and what waits for the engine decision ([2026-12-23-resume-plan.md](2026-12-23-resume-plan.md), Step 4).

Three bars every direction has to clear:

- **Original.** Names, characters and art are ours. "Simulator games" is a genre reference only.
- **Pillar 3 holds** ([GDD.md](../GDD.md) §1): losing should feel statistically likely, not a gotcha. So the exact numbers and the four gate bars stay one glance away, and no result is decided by fumbling an object.
- **No balance change.** The look sits on top of today's simulation. The harness must print the same numbers after any of this is built.

## What "Simulator games as a baseline" means here

The job-simulator genre works by taking an ordinary job completely seriously. What to take from it:

| Take | What it means for this game |
|---|---|
| **Being in a place** | The company is somewhere you can see: a room, a desk, a floor. The four tracks are four spots in it, not four rows. |
| **One clear thing to do with your hands** | Each decision is a physical act with a small, satisfying response: put a thing on a thing, tear a page, press a stamp. |
| **Progress you can see without a number** | The genre's before and after. The room fills with people, the whiteboard fills up, the plant grows or wilts, the lights go out in a team you neglected. |
| **Deadpan** | The joke is the gap between how seriously the game takes the job and what the job is. The world never winks; the copy does the work, as the persuasion lines already do. |
| **Calm, then a small emergency** | Allocation is the calm stretch. A firedrill is a phone ringing in that calm, in the room, not a dialog over a dimmed page. |
| **The place upgrades** | The vision's growing offices ([2026-12-21-simulation-vision.md](2026-12-21-simulation-vision.md) §5): a garage at Seed, somewhere better at Series A. |

What doesn't fit:

- **No way to fail.** Most of the genre is a calm sandbox. This game has a clock, a gate and real odds (GDD §2). The look can be cheerful; the stakes stay.
- **A long real-time grind.** The target is a 20 to 30 minute arc. Hands-on actions take seconds, not minutes.
- **Slapstick physics deciding outcomes.** A loss has to trace to a decision (pillar 1), not to a dropped mug.
- **Dexterity as a gate on the strategy.** Allocation remains the game. Hands-on is how you make a choice, not a second skill test stacked on it (question 3).
- **Full 3D first person, now.** That needs the engine, which is undecided. The three directions below are each a different answer to the vision doc's camera question (first person, looking in, or top down) that can be tested in HTML first.

## The three directions

### A. The Cutaway

**Pitch.** The company is a toy: one cheerful, chunky cutaway room with a corner for each team, drawn in thick outlines and flat colour. Everything the dashboard says today is an object in the room: cash is the water cooler, the quarter is the wall calendar, the Series A gate is a door with four lights. It is the toy-box look of the genre played straight: a very serious business, rendered as a very cheerful toy.

| | |
|---|---|
| **Palette** | Daylight. Mint walls `#BFE0D6`, plywood floor `#EBD3A8`, navy ink outline `#22304A`. One colour per team: Product blue `#3D7DD8`, Sales tomato `#F0553A`, Customer Success green `#2BB58A`, Ops yellow `#F2B01E`. |
| **Typography** | A rounded, bold sans in sentence case, with large friendly numbers. The mockups use a system font; the build would embed one display face in the file. |
| **The office and its four functions** | One room at Seed (a garage with good lighting). Product is a workbench under the roadmap whiteboard, with a pile of boxes and cable that grows with tech debt. Sales & Marketing is a row of desks with a bell and a funnel poster. Customer Success is the helpdesk with headsets, and a plant that stands in for NPS. Ops is the coffee machine, the filing cabinet and one tidy desk. People at a station show its level; a team that got nothing last quarter dims. |
| **The numbers** | The room carries the feel; a clipboard ("Quarter 2 plan") and a gate card beside it keep the exact figures. Cash is the water level in the cooler, with the 3 and 6 month marks from today's cash tank. The four gate bars are four lights over the Series A door and a checklist beside it. The board hangs framed on the wall, and its expression follows investor confidence. The full P&L and balance sheet are one click away, as a binder. |
| **A firedrill** | Something happens in the room: the helpdesk phone rings red, smoke comes from under the Product bench, a board member appears at the door. The view pushes in to that station, and the choices are the things on it. |
| **The call, hands-on (dragging)** | A close-up at the Customer Success desk. The customer is on the monitor, and the tells are things you can see as well as read: a visor, a spreadsheet behind them with your invoice on row 14. Four props sit on the desk: the sorry card (Apologize), a calendar page with a date on it (Promise), a coupon (Discount), a rubber chicken (Joke). You answer by sliding one under the camera. Patience is a light bar on the monitor with a mark where no concession is needed. A prop used twice comes back creased, which is the repeat penalty made visible. At Customer Success level 3+, your CS lead's note is stuck to the monitor. |
| **Tone and pillar 3** | Cheerful room, honest clipboard. The forecast line says the plan already includes the usual shortfall. The gate checklist never leaves the screen. |

**Cost.**
- *In today's HTML game:* medium. An inline SVG scene drawn from game state (level to people, cash to water level), and dragging with pointer events. Roughly 600 to 900 lines in `index.html`, no new files.
- *Needs the engine:* walking around, a free camera, real lighting and physics, animation at scale.
- *Carries over:* yes. A fixed-camera diorama is the cheapest kind of 3D to build in any of the three engines, and it is where the upgradable offices would live.

### B. The Founder's Desk

**Pitch.** You never leave your chair. It is late, the lamp is on, and the whole company is within arm's reach: a jar of coins, a candle, four letter trays, a phone that rings at bad moments. This is the closest of the three to what the hands do in a job simulator (pick up, stamp, tear off, drop in), and it has the smallest world. The humour is in analog, slightly sad objects taken seriously.

| | |
|---|---|
| **Palette** | Lamp-lit. Wall `#3A302D`, walnut desk `#7A5236`, paper `#F3EAD3`, felt green `#2F5D4E`, brass `#D4AF37`, stamp red `#B5332B`. |
| **Typography** | Three voices: a serif for what the world printed (the term sheet), a typewriter face for what a machine printed (the P&L tape, the call slips), handwriting for notes to self. |
| **The office and its four functions** | There is no office. The four teams are four letter trays at the front of the desk; brass tokens in a tray are its level, and a tray you skip gathers dust. It gives the least sense of place of the three, and the growing-offices idea has nowhere to go but a bigger desk. |
| **The numbers** | Cash is a jar of coins with the 3 and 6 month lines on the glass. Runway is a candle, because it burns. The gate is a term sheet with four checkboxes pinned to the corkboard. The P&L is the tape from an adding machine. The quarter is a tear-off calendar; tearing the page runs the quarter. Growth metrics are on the laptop. A card on the board states the odds ("92% of startups like this one fail in 3 years. hang in there"). |
| **A firedrill** | The phone rings and its light goes red. Other events arrive the way bad news does at a desk: a slip under the door, a fax, a knock. |
| **The call, hands-on (pressing)** | The phone prints each complaint as a slip of paper, and a needle on the phone shows the customer's patience. You answer by choosing one of four rubber stamps (SORRY, WE PROMISE, 10% OFF, HA HA), inking it and pressing it on the slip. The answered slip goes on the spike with the customer's reply typed under your stamp. A stamp used twice prints fainter. Discount ink costs $5K a press, and a receipt says so. |
| **Tone and pillar 3** | The odds are pinned to the wall and the term sheet is always in view. The risk is legibility: the numbers are spread over a dozen objects, so the P&L tape and the laptop have to stay readable at a glance. |

**Cost.**
- *In today's HTML game:* lowest. One static scene with draggable objects in SVG and CSS. Roughly 400 to 700 lines.
- *Needs the engine:* a real 3D desk with physics.
- *Carries over:* as a first-person desk, yes. It never becomes the walkable office.

### C. Night Shift

**Pitch.** A small pixel office seen from above, lit by monitors. You walk the founder between four rooms with a coffee in hand, so making a decision is going somewhere. It is the literal version of the walkable office ([2026-12-21-simulation-vision.md](2026-12-21-simulation-vision.md) §1) at 2D cost. The humour is arcade seriousness: the board is three silhouettes with glowing eyes behind a locked door.

| | |
|---|---|
| **Palette** | Night. Background `#0B0F1E`, walls `#2B345C`. Product cyan `#4FE3E1`, Sales magenta `#FF4F9A`, Customer Success green `#6BE675`, Ops and the board amber `#FFC857`. It keeps the lineage of today's dark dashboard. |
| **Typography** | Capitals in a fixed-width face; numbers as segmented bars. The mockups use a system monospace; the build would embed a small pixel face. |
| **The office and its four functions** | Four rooms off a hallway, with the board room locked at the top and the kitchen at the bottom. People at desks show a room's level. A room that got nothing last quarter loses its lights. Bugs crawl the Product floor as tech debt climbs. |
| **The numbers** | A panel at the side with segmented bars: cash as a battery with the 3 and 6 month marks, runway, ARR against the gate. The four gate bars are four lamps beside the board room door, red or green. A text box under the office says what you're holding and what it would do. |
| **A firedrill** | A phone rings or a light flashes in one of the rooms, and the text box says what is happening. You walk there, or you don't. |
| **The call, hands-on (moving)** | The customer is on the speakerphone in the hallway. Each answer lives with a team: the sorry basket in Customer Success, the roadmap in Product, the coupon book in the Ops safe, the joke book in Sales. You fetch one and carry it to the phone, three times. Hold music plays; there is no time limit. A stronger team keeps its answer nearer its door, which is the rule that a Strength changes what's available in a firedrill (GDD §1). |
| **Tone and pillar 3** | The side panel is the most dashboard-like of the three, so nothing is hidden. The risk is the other way: walking every quarter becomes a chore, and the vision doc's own question ("what does the player do with their hands, beyond opening the same screens in a room?") is only half answered by "walks". |

**Cost.**
- *In today's HTML game:* highest. A canvas game loop, a tile map, collision, sprites, and touch controls for phones. Roughly 1,000 to 1,500 lines and the most art.
- *Needs the engine:* nothing. It is a 2D game in its own right, not a step toward 3D.
- *Carries over:* the room layout and the fetch idea would; the pixel art would not.

### Side by side

| | A. The Cutaway | B. The Founder's Desk | C. Night Shift |
|---|---|---|---|
| Camera | Looking down into the room | First person, seated | Top down, walking |
| Sense of place | Strong | Weak | Strongest |
| Hands-on feel | Good: drag things onto things | Best: stamp, tear, drop | Different: your feet, not your hands |
| Visible progress | The room fills; a bigger office each round | Trays fill, the jar empties | Rooms fill, lights come on |
| Numbers stay readable | Yes | Mostly | Yes |
| Phone | Yes, with care | Yes | Hardest |
| Time added to a game | Little | Little | Most |
| Cost in HTML | Medium | Lowest | Highest |

## How a minigame stops being a menu

The same answer in all three: **keep the rules, change the hands.** "Read the room" stays exactly as built ([2026-12-24-persuasion-minigame.md](2026-12-24-persuasion-minigame.md), "As built"): four approaches, three exchanges, a hidden temperament, the same scoring table, the same three outcomes. What changes:

- **The choice is an object, and choosing is moving it.** A prop to slide, a stamp to press, an item to fetch.
- **The tells are in the picture** as well as in the words: what's behind the customer, what they're wearing, what's on their desk.
- **The state is in the scene.** Patience is a light bar, a needle or a row of segments on the thing you're using. The repeat penalty is a creased prop or a faint stamp. The Discount's cost is a receipt.
- **The result lands in the room,** not in a line of text: the customer hangs up, the light goes green, the plant perks up.

Because the choice still decides the result, the harness needs no change: `-Call best|worst|random` and the ninth check keep working as they are. If hand skill ever counts (how firmly you press, how fast you fetch), that is a new balance surface and needs its own simulated skill in the harness. The recommendation is to leave that for the security-breach game, which was always going to be the reflex one (question 3).

## Recommendation

**The Cutaway for the place, with close-up minigames you play with your hands.**

- It fixes the screen players spend nearly all of the game on. The call shows up in about one default game in three; the allocation screen shows up six times in every game.
- It shows progress without a number, and it gives the growing offices somewhere to happen: winning the Series A can mean moving out of the garage.
- It keeps the exact figures beside the room, so nothing about the odds is hidden.
- It is medium cost in HTML, and it is the look that survives whichever engine is chosen.
- The Founder's Desk has the best hands and the least place. Its ideas are worth stealing for close-ups: the stamps would suit a later minigame, and tearing the calendar page is a good way to run a quarter.
- Night Shift is the only one where you walk. If walking turns out to be the point (question 2), it is the way to test that in HTML, at the highest cost and the most added time.

### The first slice

Small enough to build next, in `index.html`, interface only:

1. **The office replaces the Company Vitals panel.** The cutaway room in inline SVG, drawn from the game's state: people at a station for its track level, the water cooler for cash (reusing the cash tank's 3 and 6 month marks), the wall calendar for the quarter, four lights over the Series A door from the existing `gateChecklist()`, and a dimmed station where the neglect warning shows today.
2. **Allocation by dragging three coffees onto teams.** The plus and minus buttons stay, for keyboard and phone and as the fallback.
3. **The page takes the Cutaway's palette and type.** The panels that remain (Growth & Retention, the P&L, the log) keep their content.

Not in the first slice: the call close-up (the second slice, with the same scoring), firedrills happening in the room, animation beyond simple moves, sound.

The harness is the test: no formula, constant or outcome changes, so every number it prints must match `main`.

## Out of scope

- Building any direction into the game. This pass is pictures and a choice.
- The engine decision, and anything that needs it: walking in 3D, a free camera, physics.
- New minigames (the bug puzzle, the security reflex game). They wait on the look chosen here.
- The growth timer.
- Balance: the gate's four bars, the starting numbers, the default company type, the Sales bookings term.
- Named characters and a cast. Heads of Function ([heads-of-function.md](heads-of-function.md)) is where named people come in.
- Sound and music beyond today's effects.
- VC and Outside Hire modes.

## Done when

- [x] Three directions drafted as pictures: a main play screen and the call as a hands-on minigame for each
- [x] The pictures published where Brandon can open them, and linked here
- [ ] Brandon picks a direction (or a mix) and answers the questions below
- [ ] The choice logged in the GDD decision log, and the first slice given its own short build plan
- [ ] STATUS and ROADMAP updated with the choice

## Questions for Brandon

1. **Which direction?** *Recommended: A, The Cutaway, with close-up minigames.* B and C are real alternatives, and a mix is fine: say what you'd take from each.
2. **Is looking into the office enough for now, or is walking around it essential?** *Recommended: look in now, and decide walking with the engine.* If walking is the heart of it for you, Night Shift is the way to find out in HTML.
3. **Should skill with your hands change a minigame's result, or only what you choose?** *Recommended: only the choice, for the call.* The balance stays pinned and the harness needs no change. Save hand skill for the security-breach game, with its own harness simulation.
4. **Do the three points become three coffees,** and "Commit & Advance Quarter" become "Run the quarter"? *Recommended: yes.* It is the first piece of the deadpan tone on the main screen. Other names are easy to swap in.
5. **People in the office: anonymous figures, or named staff?** *Recommended: anonymous for now.* Named people arrive with Heads of Function.
6. **Light or dark?** The game is dark today; the Cutaway is daylight. *Recommended: go light.* It is the clearest sign that this is a place and not a dashboard.
7. **Build order: the office and drag allocation first, then the call close-up?** *Recommended: yes.* The main screen is where a player's time goes.
8. **Does the cold-player playtest (Milestone 4) run before or after the first slice?** *Recommended: after.* The playtest then judges the game a player will see, and its question about what the session lacks most gets a fairer answer. It does push the playtest back by one build.

## Brandon's answers (2026-12-26)

- **Direction: a mix.** A, The Cutaway, is the primary view. B, The Founder's Desk, becomes the founder's own laptop, desk and office as the company expands; actions only the founder or CEO can take live there. C, Night Shift's walk-around office with departments, is for when the company has grown enough to have them.
- **Hand skill: open.** Brandon first said "minigame only", then (same day) that he is not settled. It does not block the first build: the persuasion call stays choice-only, as built, and the question is decided when a minigame that could use hand skill is scoped. If hand skill ever changes a result, the harness needs a simulated skill level for that minigame before it merges.
- **Playtest timing:** the cold-player playtest (Milestone 4) runs after a first build of the new look, not before.
- **3D, and Unreal as a candidate.** Brandon would rather the game be 3D and is interested in an Unreal Engine build. This brings the engine decision (resume plan, Step 4) forward. The first slice above was written for HTML and is on hold until the engine is chosen. Brandon the same day: it does not have to stay in a browser. The comparison is in [2026-12-26-engine-comparison.md](2026-12-26-engine-comparison.md).
- Questions 2 and 4 to 7 are not answered yet; several depend on the engine.

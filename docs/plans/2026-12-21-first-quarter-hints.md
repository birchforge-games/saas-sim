# First-quarter player hints: scoping pass

**Status: Decided and built** (2026-12-21). Drafted for [Milestone 3](../ROADMAP.md) ("a short scoping pass: which concepts get a hint during the first allocation"); Brandon took the recommendation on all four questions at the end, and the hints are built as described here (`index.html`, "FIRST-QUARTER HINTS"). Waiting on a cold-player playtest.

## What this has to do

The vertical slice's question is whether a cold player gets a satisfying sit-down session ([ROADMAP.md](../ROADMAP.md)). Two playtest losses show what a cold player misses today:

- **Neglect decay, hit blind.** A player rotated secondary tracks every third quarter and lost levels without understanding why ([GDD.md](../GDD.md) §7). The allocation panel only warns once a track has already been skipped.
- **The gate, misread.** A Sales-at-all-costs run looked on track by ARR alone while growth and NRR failed, and lost by surprise at quarter 6 ([GDD.md](../GDD.md) §6, item 19). The gate chips now help, but nothing says the four bars must all pass at once, at quarter 6.

The decided scope (Brandon, 2026-08-25): a **set of hints across the player's first allocation**, covering the four tracks' tradeoffs, the neglect-decay cadence, points being cumulative and sticky, and firedrills coming. It replaces the narrower "first-time cadence hint".

Pillar 3 sets the bar: losing should feel statistically likely, not a gotcha. A hint should make a loss traceable, not prevent it.

## What a cold player sees today, before the first commit

- The header: "Founder mode · Seed → Series A gate · 6 quarters".
- Company Vitals: the gate as an ARR bar and four ✓/✗ chips (ARR, Growth, NRR, Confidence), with no bars shown.
- Every track already at level 1, with a one-line description each ("Drives new bookings — overextends without Product/CS support").
- Projected deltas on every metric, already showing before any point is placed.
- "Points remaining this quarter: 3 / 3" and Commit & Advance Quarter.

Nothing on screen says the following:
- Points are permanent, and so is their cost. A Sales point costs $30K every quarter for the rest of the game; Product $24K, CS $21K, Ops $12K.
- What decay is, before it's already happening.
- That firedrills and market events exist.
- What the gate needs, beyond its chip names.
- That the previews show a typical quarter, not a promise. With variability, results now land about 15% under plan on average, and the preview already accounts for that.

## Proposed hints

Five in total: the four decided concepts plus the goal. Each is one or two sentences, about 150 words in all (under a minute of reading, spread across the first decision). They appear one at a time, each when the player reaches the moment it explains.

| # | Concept | When it appears (quarter 1 only) | Where | Draft text |
|---|---|---|---|---|
| 1 | **The goal** (added, Brandon 2026-12-21) | On load | Beside the gate chips in Company Vitals | "Raise your Series A at the end of quarter 6: ARR $1.2M+, 15%+ growth, 100%+ NRR and 50+ investor confidence, all four at once. Run out of cash first and it's over." |
| 2 | **The tracks' tradeoffs** (decided) | On load, after hint 1 is dismissed | Top of Strategic Allocation | "Each track feeds different bars. Sales brings new bookings; Customer Success protects NRR; Product cuts tech debt and grows you organically; Ops cuts burn and steadies the board." |
| 3 | **Points are cumulative and sticky** (decided) | The first time the player clicks + | Under Points remaining | "Points stay where you put them, and so does their cost: each one adds to your burn every quarter for the rest of the game. You get 3 new points a quarter." |
| 4 | **Neglect-decay cadence** (decided) | When all 3 points are placed and a track got none | On the skipped track | "{Track} gets nothing this quarter. That's fine once; skip it two quarters running and it loses a level. Any strategy works if you touch every track at least every other quarter." |
| 5 | **Firedrills coming** (decided) | When all 3 points are placed, with hint 4 | Above Commit & Advance | "When you commit, the quarter plays out. Expect surprises: about half of quarters bring a firedrill you'll answer on the spot, and your weak spots make the matching ones likelier." |

Notes on the drafts:
- **Hint 4 is the one that fixes the playtest loss.** It names the cadence rule at the exact moment the player first skips a track. With 3 points and 4 tracks, every player skips one in quarter 1.
- **Hint 2 doesn't list the costs.** Hint 3 covers spend, and the P&L preview shows it live. Hint 2 maps tracks to the gate's bars, so it ties straight back to hint 1.
- **Hint 5's "about half"** matches the 45% firedrill chance. Macro events (30%) are left implicit in "surprises".
- **The previews aren't hinted.** The plan for variability said to add no ± range on the dashboard and to revisit only if playtests show the divergence confuses players. A sixth hint could say "The +/− figures show a typical quarter; real results vary". It's an open question below rather than in the set.

## How they behave (as built)

- **Inline callouts, not a modal.** Each is a small box in the panel it explains, with "Got it" to dismiss it. A blocking intro screen front-loads reading the player has no context for yet. Coach marks that dim the screen are heavier to build and feel like a tutorial.
- **Never blocking.** Every control keeps working while a hint shows; clicking past one dismisses it. This also keeps the balance harness working: it drives `adjustTrack()` and `beginQuarterSequence()` directly, so hints must hold no game state and gate nothing.
- **Quarter 1 only.** From quarter 2 the existing neglect warning ("neglected last quarter — one more skip decays it") carries the cadence rule.
- **A "Hide tips" link** on every hint turns them off. **First game only:** once the player commits quarter 1, the browser remembers (`localStorage`, key `saas-sim:first-quarter-tips-done`) and later games skip them. A **Show tips / Hide tips** button in the header turns them back on or off; turned on during quarter 1, they show at once.
- **No new game state.** Hints read `state` and never write it, so seeds, replays and the harness are unaffected.
- **Single file, plain HTML/CSS/JS,** in the game's existing style, with the panel's yellow accent for callouts.

## Out of scope

- Explaining the P&L, balance sheet or unit-economics figures (tooltips, if ever, are their own item).
- The quarter review slideshow, the postmortem, and the log.
- Hints after quarter 1, beyond the existing neglect warning.
- Cheeky flavor text (scoped with event tiering).
- The "Phase 0 Prototype" header.

## Done when (Milestone 3)

- [x] Brandon signs off the hint set and wording (the questions below; 2026-12-21)
- [x] Built: the agreed hints appear in quarter 1 at their triggers, inline, dismissible, never blocking; "Hide tips" works (checked in a browser, desktop and phone width)
- [x] The harness still passes (no game state or flow touched; 200-trial results identical to before)
- [ ] A cold player sees them during quarter 1 (part of the Milestone 4 timed playtest)
- [x] GDD and STATUS updated

## Questions for Brandon (answered 2026-12-21: the recommendation on all four)

1. **The goal hint (hint 1):** add it, given the quarter-6 surprise loss? It's the only hint outside the four decided concepts. *Recommended: yes.*
2. **A preview hint:** add a sixth hint that the +/− figures show a typical quarter and real results vary? Or wait for a playtest to show the divergence confuses players, as the variability plan said? *Recommended: wait.*
3. **Every new game, or first game only?** First game only needs the browser to remember that tips were seen (`localStorage`); the game stores nothing today. *Recommended: first game only, plus a "Show tips" toggle to bring them back, since playtesters often replay and don't need them twice.*
4. **The draft wording:** edit freely. One rule: hints say how the game works, never what to do. Hint 4 states the cadence rule, but doesn't tell the player which track to pick.

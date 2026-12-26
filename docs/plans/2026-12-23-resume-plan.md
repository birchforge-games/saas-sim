# Coming off hold: the development sequence

**Status: Decided** (Brandon, 2026-12-23). The order of work for picking the game back up, and how the simulation-game ideas ([2026-12-21-simulation-vision.md](2026-12-21-simulation-vision.md)) fit with the milestones in [ROADMAP.md](../ROADMAP.md).

## The three calls behind it

- **Direction:** test the cheap vision ideas (software types, one event minigame, a growth timer) in today's single-file HTML game before any port. It keeps the harness and the balance work.
- **Engine:** decide later. A short comparison happens when the port comes up (Step 4).
- **Event tiering or Company Morale first:** the Milestone 4 playtest decides.

## Step 1: Milestone 4, the timed cold-player playtest

Needs Brandon's PC and a player who hasn't seen the game. No engineering first.

**The playtest sheet:**
- **Time** the full arc, first click to end screen, against the 20–30 minute target.
- **Hints:** did the player read the five first-quarter hints, and did any of them change what they did? (Milestone 3's last box.) Did they skip a track two quarters running anyway?
- **Variability:** results land about 15% under plan on average, and the preview already shows that. Did a short quarter read as fair, or as the game cheating?
- **What the session lacked most.** More event variety and bigger stakes points to event tiering; a felt cost for crunch, pivots and over-extension points to Company Morale. This answers which comes first (Step 3).
- **Seeds:** note `state.seeds` from the browser console at the end (`resetGame(seeds)` replays the same game), so an odd run can be replayed.
- **The loss, if any:** could the player say why they lost, before reading the postmortem? (Pillar 1, [GDD.md](../GDD.md) §1.)

**Done when:**
- [ ] A cold-player session, timed
- [ ] The sheet's answers logged in [STATUS.md](../STATUS.md)
- [ ] Brandon's calls after playing it: the variability sign-off (shape, constants, the `max()` width), and luck versus skill (the random bot wins about 30%)
- [ ] Event tiering or Company Morale chosen for Step 3

## Step 2: Milestone 5, vision experiments in HTML

One at a time. Each gets a short scoping pass in `docs/plans/` with questions for Brandon first (the pattern of [2026-12-21-first-quarter-hints.md](2026-12-21-first-quarter-hints.md)), then a build on its own branch, then a full harness run, then a short playtest and a keep / change / drop call in the GDD decision log. One balance-affecting system at a time, so the harness can say which caused what.

### 2a. Software types (vision §4)

A start-screen choice of about three company types. Each is a small set of overrides on `CONFIG` and `freshState()`: starting stats, ARPA, churn, firedrill weights, and which track is the natural strength.

- **Harness:** add a company-type dimension to `runBalance()` in `tools/harness.html`. `setConfig(path, value)` and the runner's `-Set` already let a type's values be swept without editing the game. 200 trials per strategy per type.
- **Guardrail:** the default type keeps today's starting numbers and gate bars exactly, and must reproduce today's balance table. The other types are new starting positions, each signed off by Brandon.
- **Worth watching:** a type whose natural track is Product or Customer Success is a way to look at the strategy spread (Sales-led and Balanced about 65%, Product-led and CS-led about 30%) without touching the Sales bookings term.

**Done when:**
- [x] Scoping pass answered (2026-12-23: [2026-12-23-software-types.md](2026-12-23-software-types.md))
- [x] Built; the default type reproduces today's harness results (2026-12-24)
- [x] Each new type harness-tested at 200 trials per strategy
- [x] Played by Brandon; keep / change / drop logged (keep, 2026-12-24)

### 2b. One event minigame (vision §3)

Persuasion on `churn_risk_call`, the idea with the most detail behind it. It replaces that one event's choice buttons in `showFiredrill()`; its result maps onto the event's existing outcomes, so it adds no new balance surface.

- **Harness:** the driver picks firedrill choices from a seeded stream today. The minigame needs a simulated result (a seeded skill level) so headless runs still work.
- **For the scoping pass:** can it be skipped for an average outcome; does a higher Customer Success level make it easier (the SWOT coupling, GDD §1); how long may it run against the 20–30 minute target; its own mechanic, played for laughs.

**Done when:**
- [x] Scoping pass answered (2026-12-24; the lines wait on Brandon's edit: [2026-12-24-persuasion-minigame.md](2026-12-24-persuasion-minigame.md))
- [x] Built for `churn_risk_call` only; the harness passes with a simulated result (2026-12-24)
- [x] Played by Brandon; keep / change / drop logged (keep, 2026-12-26; he wants a more game-like interaction, which goes to an art direction session first)

### 2c. Growth timer (vision §6)

Scoped last because it needs Step 1's pacing result. If the arc already runs long, a real-time clock hurts; if it resolves in under 10 minutes, a timer is one answer. The scoping pass decides between a real-time clock and a deadline in quarters, and how it adds pressure without a loss feeling like a gotcha (pillar 3).

**Done when:**
- [ ] Scoping pass answered, using the playtest's timing
- [ ] Built, harness-tested, played; keep / change / drop logged

## Step 3: the system the playtest picked

Event tiering or Company Morale, with its own design pass first ([GDD.md](../GDD.md) §9). If the minigame is kept, event tiering is its natural home: a bigger tier, a harder minigame.

## Step 4: the port decision (not scheduled)

Once the experiments show which ideas are worth carrying: a short engine comparison (Unity, Godot, a web 3D library) against the vision doc's criteria (does it stay playable in a browser, what the studio's other games use, how the harness keeps working), then an office prototype. The HTML build stays as the reference model. The walkable office, the upgradable offices and arc extension all wait on this.

## Not changed by this plan

- The Series A gate's four bars and the starting numbers.
- The Sales bookings term.
- Single-file, no build step, for everything in Steps 1 to 3.
- Founder mode only.

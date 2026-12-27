# Roadmap

From Notion's "Vertical Slice Plan" (2026-07-30) as reordered in the reprioritization session (2026-08-25; [GDD.md](GDD.md) §11). Moved here 2026-12-16.

## The vertical slice's question

Phase 0 already delivered most of what the original "Phase 1 digital vertical slice" was scoped to prove: it's a real playable build. What's left is the harder question: **not "can this be played," but "does a cold player get a satisfying sit-down session out of this, not just a fast validated loop."**

**Already proven (don't re-litigate):** the core loop and SWOT coupling create real tension; the three stat → event feedback loops work; specialization is viable under the "touch every track every other quarter" rule. (The 30–50% win band was measured before the softening pass, [GDD.md](GDD.md) §7; decay-safe strategies now win about 100% by the harness. 30–50% stays the target: Brandon, 2026-12-20.) Every milestone below re-runs the harness before it's called done.

**Pacing target** (Proposed): **20–30 minutes for a full arc**, still Seed → Series A over 6 quarters. Add decision surface before reaching for a longer arc; if 6 quarters still resolves in under 10 minutes after the milestones below, revisit arc length next.

## Done

### Milestone 1: visual layer · 2026-07
- [x] Cash tank, runway forecast graph, ARR-vs-gate bar (pure rendering, no balance impact)
- [x] Playtested across Sales-led, Product-led and Customer-led runs

### Playtest rounds 1-7 · to 2026-08-25
- [x] Everything in [GDD.md](GDD.md) §6, "Shipped, in order"

## Next

### Milestone 2: allocation-outcome variability (top priority)
[Plan](plans/2026-08-25-allocation-outcome-variability.md). Built, harness-tuned, and merged to `main` 2026-12-21 (#2; results in [STATUS.md](STATUS.md)).

**Done when:**
- [ ] Brandon signs off the design's shape (the plan's "Sign-off needed")
- [x] Built: one execution roll per track per quarter on its own RNG stream; width shrinks with track level and grows with tech debt; projections stay mean-case (the expected quarter, with rolls centered at 0.85)
- [x] Harness, variance alone (events off): Sales-led's 4/4 quarter-5 clearance drops, and bankruptcies appear on the aggressive builds (Q5 100% → 28%; bankruptcies on every strategy)
- [ ] Harness, both on: every strategy stays in the 30–50% win band; no crashes, NaNs or clamp violations (no crashes, NaNs or clamp violations; Product-led and CS-led at about 30%, Sales-led and Balanced about 65%, accepted for now: Brandon, 2026-12-21)
- [ ] "Touch every track every other quarter" still holds as the real skill test
- [x] 50+ trials per strategy (200)
- [x] GDD and STATUS updated

### Milestone 3: first-quarter player hints
**Done when:**
- [x] A short scoping pass: which concepts get a hint during the first allocation (the tracks' tradeoffs, neglect decay, cumulative points, firedrills coming): [plans/2026-12-21-first-quarter-hints.md](plans/2026-12-21-first-quarter-hints.md), decided 2026-12-21
- [ ] Built; a cold player sees them during quarter 1 (built 2026-12-21; the cold-player check is part of Milestone 4)
- [x] GDD and STATUS updated

### Milestone 4: timed playtest checkpoint
After Milestones 2 and 3.

**Done when:**
- [ ] A cold-player session, timed, against the 20–30 minute target
- [ ] The result decides the scope of what follows, including whether event tiering or Company Morale comes first (Brandon, 2026-12-23)

The playtest sheet: [plans/2026-12-23-resume-plan.md](plans/2026-12-23-resume-plan.md), Step 1.

### Milestone 5: vision experiments in HTML
Decided 2026-12-23 (Brandon): three of the simulation-game ideas are tried in today's single-file game before any port. One at a time, each with a scoping pass first, a full harness run, and a keep / change / drop call after a playtest. [Plan](plans/2026-12-23-resume-plan.md), Step 2.

**Done when:**
- [x] **Software types:** a start-screen choice of about three company types; the default reproduces today's balance; each new type harness-tested (built, harness-tested and merged 2026-12-24, #7: [plans/2026-12-23-software-types.md](plans/2026-12-23-software-types.md); kept by Brandon)
- [x] **One event minigame:** persuasion on `churn_risk_call`, feeding the event's existing outcomes; the harness runs it with a simulated result (built 2026-12-24, kept and merged 2026-12-26, #9: [plans/2026-12-24-persuasion-minigame.md](plans/2026-12-24-persuasion-minigame.md))
- [ ] **Art direction session** (added 2026-12-26, Brandon): how the game should look as well as play, with the popular Simulator games as a baseline and the tongue-in-cheek tone; plan, propose and draft visual options. Comes before the growth timer and any further minigame. Drafted 2026-12-26: three directions as pictures (The Cutaway, The Founder's Desk, Night Shift), with a recommendation and a first slice; Brandon chose a mix led by the Cutaway (2026-12-26) and wants it in 3D, and chose Unity the same day; the Unity build comes next ([plans/2026-12-26-engine-comparison.md](plans/2026-12-26-engine-comparison.md)): [plans/2026-12-26-art-direction.md](plans/2026-12-26-art-direction.md)
- [ ] **Growth timer:** scoped after Milestone 4's timing result; built, harness-tested
- [ ] Keep / change / drop logged for each ([GDD.md](GDD.md) §11)

## Later (event tiering or Company Morale first: Milestone 4 decides)

- **Event tiering:** four tiers (Small / Medium / Large / XL) plus Black Swan; more than one firedrill in a heavier quarter; positive events that force a decision; the cheeky flavor text. A direct gameplay change: full harness re-test. Follows variability.
- **Company Morale:** recorded as the next major phase after variability; prototyped in isolation (its own harness) before it's wired in.
- **Heads of Function and executive directives:** after variability and event tiering, with its own design pass first ([plans/heads-of-function.md](plans/heads-of-function.md)). Expect to retune: it changes track effectiveness directly.
- **Second playtest checkpoint:** a full cold-player session against the assembled slice, to choose between Company Morale, Black Swan and arc extension as the next investment.
- **QBR review**, the **post-Series-A teaser**, and the rest of the backlog ([GDD.md](GDD.md) §9).

## Future vision (after Milestone 5; not scheduled)

Brandon's ideas, logged 2026-12-21: [plans/2026-12-21-simulation-vision.md](plans/2026-12-21-simulation-vision.md). Software types, a first minigame and the growth timer moved to Milestone 5 (2026-12-23). What stays here waits on the port decision ([plans/2026-12-23-resume-plan.md](plans/2026-12-23-resume-plan.md), Step 4):

- **A simulation game:** a virtual office the player walks around, with cubicles and offices for each function, the simulation running around them.
- **Leaving single-file HTML:** the engine is decided later (Brandon, 2026-12-23), with a short comparison of Unity, Godot and a web 3D library when the port comes up. Brought forward 2026-12-26: Brandon wants 3D, does not need a browser build, and named Unreal as a candidate: [plans/2026-12-26-engine-comparison.md](plans/2026-12-26-engine-comparison.md).
- **More minigames,** if the first one is kept: a puzzle for product bugs, a reflex or timing challenge for security breaches.
- **Upgradable offices,** from a garage to Series A, B, C, D and beyond.
- **Tagline** (Proposed): "Manage the business. Survive the shareholders."

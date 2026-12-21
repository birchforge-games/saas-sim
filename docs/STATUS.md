# Status

Last updated: **2026-12-20** (the variability branch reviewed; hypergrowth strain split out; seeded random streams added). Read this first when resuming, then [AGENTS.md](../AGENTS.md) and [GDD.md](GDD.md).

## Where things stand
- **Phase 0 prototype, live on `main`** (last pushed 2026-08-25): feature-complete through seven rounds of playtesting. Core loop, four allocation tracks, firedrills, macro events, the Series A gate, the P&L and light balance sheet, Company Vitals with persistent gate chips, and the 5-page quarter review are built and balance-tested ([GDD.md](GDD.md), "As built").
- **Live demo:** GitHub Pages, from `main` (`https://birchforge-games.github.io/saas-sim/`). Responds (checked 2026-12-20).
- **Allocation-outcome variability, in progress on `variability-system`** (top priority; the plan: [plans/2026-08-25-allocation-outcome-variability.md](plans/2026-08-25-allocation-outcome-variability.md)). Not merged.
  - Built: one execution roll per track per quarter, applied to every formula the track feeds; committed spend stays at plan; track levels never change. The width shrinks with level and grows with tech debt, but uses `max()` of the two terms instead of the plan's multiplied form (a departure, waiting on sign-off).
  - Built (2026-12-20): **seeded random streams.** `rng.execution` for the rolls and `rng.events` for firedrills and macro events, both seeded by `resetGame(seeds)` and kept in `state.seeds`. Same seeds replay an identical game; each stream can be held fixed while the other varies.
  - Checked in the browser (2026-12-20): with the roll pinned at 1.0×, the projected P&L matches the real one to the dollar (`computeProjectedQuarter()` still mirrors `finishQuarterMath()`); no console errors.
  - **Not yet doing its job.** A rough variance-only sweep (events off, 50 runs per build, approximate strategies, not the real harness) on the code before the split: Sales-led still cleared at Q5 in 49/50, and no build went bankrupt. At typical track levels the roll's spread is about ±12% and evens out over 6 quarters. The width needs tuning against the harness.
- **Hypergrowth strain, split out to `hypergrowth-strain`** (2026-12-20): a second system that was in the same WIP commit, not part of the variability plan (it came from the Notion backlog). Its premise doesn't hold: every build, Balanced, CS-led and Product-led included, grows past its 30% threshold and pays the strain in 4 of 6 quarters, so it acts as a flat cost on everyone. Kept unchanged on its own branch, on top of `variability-system`, as a separate decision.
- **Two balance findings wait on variability:** Sales-led clears the gate a quarter early, and there's no real cash tension ([GDD.md](GDD.md), "Known balance findings").
- **No tests in the repo.** Balance has been checked with an automated multi-trial harness run in past sessions; the harness itself isn't in the repo ([SETUP.md](SETUP.md)).

## Open decisions (Brandon's)
1. **Sign off the variability design's shape and constants** (the plan's "Sign-off needed"), including the `max()` width formula the branch uses instead of the plan's multiplied one, or treat them as harness-tuned starting values.
2. **Hypergrowth strain:** keep, rework (for example a threshold relative to the strategy's own pace, or a much higher one) or drop. It's on `hypergrowth-strain`.
3. **The order after variability** ([ROADMAP.md](ROADMAP.md), "Open"): Company Morale is recorded as the next major phase after variability, while event tiering is also recorded as following variability.
4. **The harness:** bring it into the repo (it isn't here), so every balance change can be re-run. The seeded streams are ready for it.

## Next work
- Bring the harness into the repo, using `resetGame({ execution, events })` to hold one stream fixed.
- Tune the variability width against it: variance alone first, then with events, 50+ trials per strategy (the plan's re-test).
- Then, per [ROADMAP.md](ROADMAP.md): first-quarter player hints, the timed playtest checkpoint, event tiering.

## Done recently
- 2026-12-20: `variability-system` reviewed against the plan; hypergrowth strain moved to `hypergrowth-strain`; seeded random streams added; `main` merged into the branch.
- 2026-12-16: the repo brought up to the studio's game repo standard: `AGENTS.md` (from `CLAUDE.md`, which now points to it), `GEMINI.md`, and `docs/` with the GDD, roadmap, status, setup and credits; the Notion design notes moved into `docs/GDD.md`, `docs/ROADMAP.md` and `docs/plans/`.
- 2026-12-12: the variability work pushed to `variability-system` (WIP).
- 2026-12-12: the repo moved to `birchforge-games`.
- 2026-08-25: playtest rounds 6-7 shipped (QoQ deltas in the review, persistent gate chips); the variability design pass and the reprioritization session.

# Status

Last updated: **2026-12-16** (the repo brought up to the studio standard; the design notes moved here from Notion). Read this first when resuming, then [AGENTS.md](../AGENTS.md) and [GDD.md](GDD.md).

## Where things stand
- **Phase 0 prototype, live on `main`** (last pushed 2026-08-25): feature-complete through seven rounds of playtesting. Core loop, four allocation tracks, firedrills, macro events, the Series A gate, the P&L and light balance sheet, Company Vitals with persistent gate chips, and the 5-page quarter review are built and balance-tested ([GDD.md](GDD.md), "As built").
- **Live demo:** GitHub Pages, from `main` (the repo's homepage is `https://birchforge-games.github.io/saas-sim/` since the move to `birchforge-games`). Not checked from a browser since the move.
- **Allocation-outcome variability, started:** a work-in-progress commit on the `variability-system` branch, `b01b70d` "WIP: allocation-outcome variability and hypergrowth strain" (2026-12-12; about 160 lines of `index.html`). Not merged, and not harness-tested here. It's the top priority (the plan: [plans/2026-08-25-allocation-outcome-variability.md](plans/2026-08-25-allocation-outcome-variability.md)).
- **Two balance findings wait on that system:** Sales-led clears the gate a quarter early, and there's no real cash tension ([GDD.md](GDD.md), "Known balance findings").
- **No tests in the repo.** Balance has been checked with an automated multi-trial harness run in past sessions; the harness itself isn't in the repo ([SETUP.md](SETUP.md)).

## Open decisions (Brandon's)
1. **Sign off the variability design's constants** (the plan's "Sign-off needed"), or treat them as harness-tuned starting values.
2. **Finish or restart the WIP branch:** play `variability-system` and decide whether it's the basis for the system.
3. **The order after variability** ([ROADMAP.md](ROADMAP.md), "Open"): Company Morale is recorded as the next major phase after variability, while event tiering is also recorded as following variability.
4. **The harness:** bring it into the repo (it isn't here), so every balance change can be re-run.

## Next work
- Allocation-outcome variability: finish it from the WIP branch or the plan, then the plan's harness re-test (variance alone, then with events, 50+ trials per strategy).
- Then, per [ROADMAP.md](ROADMAP.md): first-quarter player hints, the timed playtest checkpoint, event tiering.

## Done recently
- 2026-12-16: the repo brought up to the studio's game repo standard: `AGENTS.md` (from `CLAUDE.md`, which now points to it), `GEMINI.md`, and `docs/` with the GDD, roadmap, status, setup and credits; the Notion design notes moved into `docs/GDD.md`, `docs/ROADMAP.md` and `docs/plans/`.
- 2026-12-12: the variability work pushed to `variability-system` (WIP).
- 2026-12-12: the repo moved to `birchforge-games`.
- 2026-08-25: playtest rounds 6-7 shipped (QoQ deltas in the review, persistent gate chips); the variability design pass and the reprioritization session.

# Status

Last updated: **2026-12-23** (off hold, with the development sequence decided; before that, 2026-12-21: the variability branch reviewed; hypergrowth strain split out; seeded random streams added; the balance harness brought into the repo; the win-band target confirmed; the rolls tuned to a moderate width with a shortfall-leaning center; per-track centers tried; the remaining spread accepted for now; variability merged to `main` and live; the first-quarter hints built, merged and live; hypergrowth strain dropped). Read this first when resuming, then [AGENTS.md](../AGENTS.md) and [GDD.md](GDD.md).

## Where things stand
- **Off hold, planning done** (2026-12-23; on hold 2026-12-21 to 2026-12-23). The sequence: [plans/2026-12-23-resume-plan.md](plans/2026-12-23-resume-plan.md). Brandon's calls: try the cheap simulation-vision ideas (software types, one event minigame, a growth timer) in today's HTML game before any port; decide the engine later; let the Milestone 4 playtest choose between event tiering and Company Morale. No game code has changed since #4.
- **Phase 0 prototype, live on `main`**, with allocation-outcome variability merged 2026-12-21 (#2): feature-complete through seven rounds of playtesting. Core loop, four allocation tracks, firedrills, macro events, the Series A gate, the P&L and light balance sheet, Company Vitals with persistent gate chips, and the 5-page quarter review are built and balance-tested ([GDD.md](GDD.md), "As built").
- **Live demo:** GitHub Pages, from `main` (`https://birchforge-games.github.io/saas-sim/`). Responds (checked 2026-12-20).
- **Allocation-outcome variability, merged to `main` and live** (2026-12-21, #2; the plan: [plans/2026-08-25-allocation-outcome-variability.md](plans/2026-08-25-allocation-outcome-variability.md)). Merged before a playtest, at Brandon's call; open decisions 1 and 3 below are still the sign-off questions on it.
  - Built: one execution roll per track per quarter, applied to every formula the track feeds; committed spend stays at plan; track levels never change. The width shrinks with level and grows with tech debt, but uses `max()` of the two terms instead of the plan's multiplied form (a departure, waiting on sign-off).
  - Built (2026-12-20): **seeded random streams.** `rng.execution` for the rolls and `rng.events` for firedrills and macro events, both seeded by `resetGame(seeds)` and kept in `state.seeds`. Same seeds replay an identical game; each stream can be held fixed while the other varies.
  - **Tuned (2026-12-20, Brandon's call: moderate width plus shortfall-leaning rolls):** three times the design pass's widths (`maturityFloorBase` 0.84, `debtFloorBase` 0.18, `debtFloorSlope` 0.60, `sdMax` 1), rolls centered at **0.85** (`center`: execution falls short of plan more often than it beats it), clamped to 0–2×. Harness-tuned starting values, not signed off.
  - **The previews show the expected quarter:** wherever the real quarter uses rolled levels, the P&L preview, the Tech Debt, NPS and Confidence deltas and the runway burn now use each level times its roll's expected value (`expectedEffectiveTracks()`), so they don't overpromise by 15% every quarter. Since #4, that's the clamped roll's true average (about 0.89 for a level-1 track, 0.85 for a mature one), not the bare 0.85 center. Spend still uses the raw levels in both.
  - **Results** (harness, 200 trials per strategy, seed 1). Wins / bankrupt / cleared by Q5:

    | Strategy | Before (baseline) | Variance alone | Both on |
    |---|---|---|---|
    | Sales-led | 100% / 0% / 100% | 66% / 18% / 28% | 64% / 17% / 32% |
    | Product-led | 100% / 0% / 0% | 22% / 43% / 2% | 28% / 38% / 2% |
    | CS-led | 100% / 0% / 0% | 26% / 30% / 0% | 30% / 28% / 0% |
    | Balanced | 100% / 0% / 38% | 64% / 14% / 8% | 67% / 14% / 11% |
    | Sales all-in (bot) | 0% / 94% / 0% | 0% / 94% / 0% | 0% / 92% / 0% |
    | Random (bot) | 68% / 0% / 24% | 31% / 8% / 5% | 30% / 8% / 8% |

    Both findings move: Sales-led's Q5 clearance falls from 100% to about 30%, and every strategy now goes bankrupt some of the time. Product-led and CS-led land at the band's lower edge; **Sales-led and Balanced sit about 15 points above it.** Brandon accepted that spread for now (2026-12-21); why per-track centers can't close it is below. No single center fits all four, because Sales-led (median ARR about $1.9M) and Balanced (a Sales point every quarter) finish further above the gate than Product-led and CS-led (about $1.3M), so a uniform shortfall hits the thin-cushion strategies first. Two other things to weigh: Product-led loses more often to bankruptcy than to the gate (38%), and the random bot now wins about as often as Product-led and CS-led (30%), so luck may be crowding out the skill of the allocation.
  - The sweep that chose the values (`both`, wins for Sales-led / Product-led / CS-led / Balanced): at 50 trials, widths 2×, 2.5× and 3× against centers 0.90, 0.85, 0.80 and 0.75, the Product-led and CS-led columns fell through the band (for example 56/56 → 8/2 at 2×) while Sales-led and Balanced stayed 15-40 points higher; at 200 trials, 3× gave 53/14/22/48 at 0.80, 61/21/26/56 at 0.825 and 64/28/30/67 at 0.85, and 2.5× at 0.825 gave 66/20/24/64. 3× at 0.85 is the closest fit with the least harsh bankruptcy rates.
- **Hypergrowth strain: dropped** (Brandon, 2026-12-21). A second system that was in the variability WIP commit, not part of the variability plan (it came from the Notion backlog). Its premise didn't hold: every build, Balanced, CS-led and Product-led included, grew past its 30% threshold and paid the strain in 4 of 6 quarters, so it acted as a flat cost on everyone. Its branch is deleted; the code is still in `main`'s history, in commit `b01b70d` ("WIP: allocation-outcome variability and hypergrowth strain"), if it's ever wanted again.
- **The two balance findings variability was for** (Sales-led clears early; no cash tension, [GDD.md](GDD.md) §8) both move under the tuned values, but Sales-led still wins most (above).
- **The balance harness is in the repo** (on `variability-system`, 2026-12-20): [`tools/harness.html`](../tools/harness.html) plays the game through its own code; `tools/run-harness.ps1` runs it headless and is the test command ([SETUP.md](SETUP.md)). Seven pass/fail checks (seeded replay, stream independence, the P&L preview mirroring the real math, no errors, NaNs or out-of-range values) all pass, and a deliberately broken preview makes it fail. It's a rebuild from the description of the past sessions' harness, not that harness itself.
- **The 30–50% win band is the target, and today the decay-safe strategies win about 100%.** The band was measured before the softening pass ([GDD.md](GDD.md) §7); after it, decay-safe play won 20/20, which the rebuilt harness reproduces (`baseline`: Sales-led, Product-led, CS-led and Balanced 100% of 50 runs). Brandon kept 30–50% as the target (2026-12-20).
- **Width alone couldn't reach it** (sweep with rolls averaging 1.0×, `both`, 50 trials each): Sales-led / Product-led / CS-led / Balanced won 100/96/96/100% at 1×, 86/82/76/90% at 3× and 74/72/70/82% at 4×. Wider rolls add misses at the edges without moving the middle, hence the shortfall-leaning center above.

## Open decisions (Brandon's)
1. **Sign off the variability design's shape and constants** (the plan's "Sign-off needed"), including the `max()` width formula the branch uses instead of the plan's multiplied one, or treat them as harness-tuned starting values.
2. **The order after variability:** event tiering or Company Morale. Brandon (2026-12-23): the Milestone 4 playtest decides, by what the session lacks most.
3. **Luck versus skill:** the random bot now wins about as often as Product-led and CS-led (30%). Is that acceptable for now, or should the width come down once the gap is closed?

## Next work
In order ([plans/2026-12-23-resume-plan.md](plans/2026-12-23-resume-plan.md)):
1. **Milestone 4, the timed playtest with a cold player** (needs Brandon's PC; the sheet is in the plan, Step 1). It also checks that the first-quarter hints land (Milestone 3's last box), whether a 15% shortfall on average reads as fair once the preview shows it, and which of event tiering and Company Morale the game needs first. Open decisions 1 and 3 are Brandon's to call after playing it.
2. **Milestone 5, vision experiments in HTML,** one at a time, each starting with a scoping pass for Brandon: software types, then a persuasion minigame on `churn_risk_call`, then the growth timer (scoped after the playtest's timing). The software-types scoping pass is the next thing an agent can do without the playtest.
3. **The system the playtest picked:** event tiering or Company Morale, with its own design pass.
4. **The port decision** (not scheduled): an engine comparison, then an office prototype.

## Done recently
- 2026-12-23: the plans reviewed with Brandon and the development sequence decided (above); ROADMAP gained Milestone 5; AGENTS.md's scope updated now that variability is merged.
- 2026-12-21: the game put on hold; Brandon's simulation-game ideas logged (a walkable office, an engine port, event minigames, software types, upgradable offices, a growth timer, the tagline).
- 2026-12-21: hypergrowth strain dropped (Brandon); its branch deleted, along with the merged branches (`claude/repo-standard`, `variability-system`, `hints-scoping`, `fix/preview-clipped-mean`). `main` is the only branch.
- 2026-12-21: #4 merged (from a review of #2, in another session): the previews use the clamped roll's true average instead of the bare center, which they had underpromised against by up to about 4% on new tracks; the harness pins rolls at that value. Game rules and balance unchanged.
- 2026-12-21: the first-quarter hints merged to `main` (#3) at Brandon's call; GitHub Pages redeployed and the live game checked (the goal hint shows on a first visit, no console errors).
- 2026-12-21: variability merged to `main` (#2) at Brandon's call; GitHub Pages redeployed and the live game checked (rolls centered at 0.85, seeded games, no console errors). The hints pull request (#3) retargeted to `main`.
- 2026-12-21: first-quarter hints built: the goal, the tracks, points being permanent, neglect decay at the first skipped track, and firedrills coming. Inline, never blocking, first game only (`localStorage`), with a Show/Hide tips button. Checked in a browser at desktop and phone width; the harness passes with identical results.
- 2026-12-21: the Milestone 3 hint scoping pass drafted; Brandon took the recommendation on all four questions.
- 2026-12-21: the strategy spread accepted for now (Brandon); the pull request for `variability-system` opened.
- 2026-12-20: per-track roll centers (`centerOffset`) added and swept, Sales lower and Product/CS higher; neither closes the gap. Offsets left at 0, so balance is unchanged.
  - Why: every strategy puts points into every track, so one track's center moves all four together. A lower Sales center (overall 0.85–0.90, Sales offset −0.10 to −0.25, 100 trials): Sales-led 27–65%, Product-led faster down at 5–29% (its bookings also come mostly through Sales); for example overall 0.90 with Sales at 0.65 gave 42/12/22/38% for Sales-led / Product-led / CS-led / Balanced. A higher Product and CS center (0.95–1.05) raised every strategy, for example 72/44/55/70%.
  - The gap is in the base numbers: before any luck, Product-led and CS-led clear the $1.2M ARR bar by about $0.1M at quarter 6, Sales-led by about $0.7M. Narrowing it would take a base-formula design pass (Product's and CS's bookings paths, or Sales' direct term, which the "don't nerf Sales directly" rule covers).
- 2026-12-20: the rolls tuned (3× width, center 0.85, clamp 0–2×) after a width-by-center sweep; previews switched to the expected quarter (Brandon chose moderate width plus shortfall-leaning rolls).
- 2026-12-20: the 30–50% target confirmed (Brandon); a roll-width sweep run; the harness gained `-Set` overrides, and its runner now stops the server it starts (the Windows Store `python` launcher had left it running).
- 2026-12-20: the balance harness and the test command added (`tools/`); SETUP and AGENTS updated.
- 2026-12-20: `variability-system` reviewed against the plan; hypergrowth strain moved to `hypergrowth-strain`; seeded random streams added; `main` merged into the branch.
- 2026-12-16: the repo brought up to the studio's game repo standard: `AGENTS.md` (from `CLAUDE.md`, which now points to it), `GEMINI.md`, and `docs/` with the GDD, roadmap, status, setup and credits; the Notion design notes moved into `docs/GDD.md`, `docs/ROADMAP.md` and `docs/plans/`.
- 2026-12-12: the variability work pushed to `variability-system` (WIP).
- 2026-12-12: the repo moved to `birchforge-games`.
- 2026-08-25: playtest rounds 6-7 shipped (QoQ deltas in the review, persistent gate chips); the variability design pass and the reprioritization session.

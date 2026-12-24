# SaaS Sim: rules for AI agents

Studio-wide rules: [birchforge-games/studio AGENTS.md](https://github.com/birchforge-games/studio/blob/main/AGENTS.md). The rules below are specific to this game and win where they differ. `CLAUDE.md` and `GEMINI.md` point here.

A single-file, dependency-free browser game: `index.html`. The player is a startup founder taking a company from Seed to Series A over 6 quarters. Brandon is the sole designer and director; Claude has been the main builder across many sessions, first in chat (artifacts) and now through this repo.

## Where the code lives
Brandon's local working copy is `C:\Users\dawe0\Birchforge\saas-sim`, with `origin` at `https://github.com/birchforge-games/saas-sim.git`. Worktrees made from it and cloud sessions that clone the repo are fine. Stop and tell Brandon only if `origin` points elsewhere, or you're in a plain folder outside `Birchforge\` (the old `OneDrive\Claude Project\repos\saas-sim` copy is being retired).

## Git
Follow the studio [Git workflow](https://github.com/birchforge-games/studio/blob/main/AGENTS.md#git-workflow): commit and push your own branch without asking; ask Brandon before merging to `main`. Every push to `main` redeploys the live game on GitHub Pages, so `main` is what players see.

## Read first
1. `docs/STATUS.md`: where things stand and what's next.
2. `docs/GDD.md`: the design, the mechanics as built, and the known balance findings. Read the section for the area you're touching, and **read "Known balance findings" before touching balance.**
3. The plan for the work in hand, in `docs/plans/`.

## Commands
No build step. Open `index.html` in a browser, or serve it locally:
```
python3 -m http.server 8000     # then visit http://localhost:8000
```
Test command, run before every commit (the balance harness, headless; exits 1 if a check fails):
```
powershell -ExecutionPolicy Bypass -File tools\run-harness.ps1
```
Details, other platforms, and how to read the balance report in [docs/SETUP.md](docs/SETUP.md).

## Cloud sessions
Studio-wide split: [cloud and local sessions](https://github.com/birchforge-games/studio/blob/main/AGENTS.md#cloud-and-local-sessions). For this game:
- Cloud environment: none needed beyond a browser for checks; a cloud session can serve the repo and run `tools/harness.html` headless in Chromium (docs/SETUP.md) to check the game and its balance.
- Needs Brandon's PC: playtests.

## Scope
- **Work follows the sequence in [docs/plans/2026-12-23-resume-plan.md](docs/plans/2026-12-23-resume-plan.md)** (Brandon, 2026-12-23): the Milestone 4 playtest, then the vision experiments in HTML, one at a time, each with a scoping pass Brandon answers before any code. Allocation-outcome variability, the top priority from 2026-08-25, is merged and live; its constants still wait on his sign-off ([docs/plans/2026-08-25-allocation-outcome-variability.md](docs/plans/2026-08-25-allocation-outcome-variability.md)).
- **Backlog items are not built without discussing them first** (GDD, "Backlog").
- **Founder mode only.** VC and Outside Hire modes are parked until the vertical slice is proven: sequencing, not a cut.

## Conventions specific to this game
- **Keep it single-file.** No build step, no bundler, no framework. This constraint is deliberate: it makes rapid iteration and sharing a playtest link easy. Don't introduce a build pipeline without discussing it first.
- **Prefer single, targeted edits** over multi-part batch edits: large diffs against a 1,600+ line single-file app are easy to get subtly wrong.
- **Balance changes go behind harness testing, not gut feel.** The project has a documented history of "fix the obvious lever" backfiring until the cause was found with an automated multi-trial harness (GDD, "Balance history"). A stochastic system needs 50+ trials per strategy.
- **Don't nerf the Sales bookings term directly** to fix early gate clearance. That's deferred to the variability system; revisit only if variability doesn't land or doesn't fully resolve it. This protects the default game: a non-default software type may give a Sales point a different return (Brandon, 2026-12-23; [docs/plans/2026-12-23-software-types.md](docs/plans/2026-12-23-software-types.md)).
- **The live projections must mirror the real math:** `computeProjectedQuarter()` mirrors `finishQuarterMath()`. A formula change updates both.
- **Original only:** all names, places and copy are original.

## Don't touch without asking
- The Series A gate's four bars and the starting numbers: they're tuned and grounded in real SaaS benchmarks (GDD, "The numbers grounding the design"). That includes the default company type (`CONFIG.companyTypes.business`: every multiplier 1), which the harness pins to the cent.
- Anything in the backlog.

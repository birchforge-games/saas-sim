# Setup

- **Engine:** none. A single HTML file, plain JavaScript, no dependencies and no build step.
- **Run:** open `index.html` in any browser, or serve it locally and visit `http://localhost:8000`:
  ```
  python3 -m http.server 8000
  ```
- **Deploy:** GitHub Pages serves `index.html` from `main` and redeploys on every push. Static hosting only; no server-side component.
- **Test command** (Windows; needs Python and Chrome or Edge). Run it before every commit; it exits 0 when every check passes and 1 otherwise, then prints the balance report:
  ```
  powershell -ExecutionPolicy Bypass -File tools\run-harness.ps1
  ```
  Options: `-Trials 200`, `-Seed 7`, `-Modes both` (any of `baseline,variance,both`), `-Types all` (the balance report for every company type, or a list such as `devtools,industry`; the default is `business`, the default type), `-Browser <path>`, `-Port <n>`, and `-Set 'execVariance.sdMax=1;execVariance.multMin=0'` to try CONFIG values for a tuning experiment without editing the game (`?set=` in the URL). A full run (50 trials, three modes) takes about 30 seconds.
- **The harness** is [`tools/harness.html`](../tools/harness.html), a dev page beside the game (the game itself stays one file). It loads `index.html` in a hidden frame and plays it through the game's own code: the real quarter sequence with events and firedrills, the animation timers made instant, firedrill choices picked at random from a seeded stream. To watch it in a browser instead, serve the repo (`python -m http.server 8000`) and open `http://localhost:8000/tools/harness.html` (add `?trials=200&seed=7&modes=both` as wanted). On another OS, any Chromium can run it headless: `chromium --headless=new --virtual-time-budget=1800000 --dump-dom <url>`, then read `#harness-status`.
  - **Checks (pass/fail):** same seeds replay an identical game; the two random streams are independent; the P&L preview matches the real quarter to the dollar when execution rolls are pinned at the expected value the previews assume (the clamped roll's average) and events are off (decay-safe builds only, since the preview doesn't model neglect decay); that preview check runs for every company type; the default company type plays four seeded games exactly as recorded, to the cent (skipped when `-Set` is used; a change meant to move the default game's balance updates `GOLDEN` in the harness, and the failed check prints the new value); no run throws, produces a NaN, or leaves Tech Debt, NPS, Confidence or an execution roll out of range.
  - **Balance report (numbers, not pass/fail):** for each strategy, wins, bankruptcies, gate misses (and which criteria), gate cleared by quarter 5, median final ARR, and minimum cash. Strategies: Sales-led, Product-led, CS-led and Balanced (all decay-safe rotations), plus two adversarial bots (Sales all-in, random). Modes: `baseline` (events on, execution rolls pinned at 1.0x: the game before variability), `variance` (rolls on, events off: the plan's re-test, step 1) and `both`. Every strategy and mode plays the same seed list, so they're compared on the same luck.
  - **Company types:** `resetGame(seeds, typeId)` starts a game as one of `CONFIG.companyTypes` without the start screen; a type's numbers can be swept with `-Set 'companyTypes.devtools.returns.sales=0.7' -Types devtools`.
- **Seeds:** `resetGame({ execution, events })` seeds the game's two random streams; the harness derives each trial's seeds from `-Seed`. A run is fully reproducible.
- **Balance changes** go behind the harness: 50+ trials per strategy for anything with variance. Also check a change by playing it.

# Setup

- **Engine:** none. A single HTML file, plain JavaScript, no dependencies and no build step.
- **Run:** open `index.html` in any browser, or serve it locally and visit `http://localhost:8000`:
  ```
  python3 -m http.server 8000
  ```
- **Deploy:** GitHub Pages serves `index.html` from `main` and redeploys on every push. Static hosting only; no server-side component.
- **Tests:** none in the repo. Check a change by playing it, and check that the live projections still match the quarter's real results (`computeProjectedQuarter()` mirrors `finishQuarterMath()`).
- **Balance:** every balance change has been checked with an automated harness: each strategy (Sales-led, Product-led, CS-led, Balanced, and adversarial bots) played for several trials, reporting win rate, the quarter the gate cleared, and bankruptcies. The harness ran in past sessions and isn't in the repo yet (STATUS, open decisions). Deterministic changes used 4 trials per strategy; anything with variance needs 50+.

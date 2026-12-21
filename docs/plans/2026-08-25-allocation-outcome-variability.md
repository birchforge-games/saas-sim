# Allocation-outcome variability: design pass

**Status: Proposed, waiting for Brandon's sign-off on the constants** (see the end). Design pass completed 2026-08-25, per direction that this is the engine for the whole game and the top priority. Moved here from Notion on 2026-12-16. A work-in-progress build is on the `variability-system` branch (2026-12-12), not yet checked against this plan or the harness.

**As built (2026-12-20):** the shape is built on `variability-system`, with harness-tuned values that differ from the ones below: widths three times these, rolls centered at 0.85 rather than 1.0 (Brandon's call, after a sweep showed width alone can't reach the 30–50% band), a 0–2× clamp, and previews that show the expected quarter. Results and the remaining gap: [STATUS.md](../STATUS.md).

It answers the four open questions from playtest feedback round 2 ([GDD.md](../GDD.md)). The numbers are a first pass for implementation and harness tuning, not final balance.

## What this system has to do

Two harness-verified findings wait on it, and both are its test criteria ([GDD.md](../GDD.md) §8):

1. **Sales-led clears the gate a quarter early.** 4/4 trials hit all four gate conditions by quarter 5, because Sales is the only track with a direct linear bookings term (`t.sales × 3000` a quarter) and nothing stops that compounding predictably.
2. **No real cash tension.** 0/12 bankruptcies across all four strategies (4 trials each): committed spend and realized revenue never diverge enough to threaten the business.

The brief, from Brandon's round-2 note: *"a marketing dollar doesn't always convert the same way."* Put real execution risk into what a point of allocation returns, instead of a fixed, guaranteed result.

## Q1: Where does variance apply?

**One execution-quality draw per track per quarter, applied to every formula that track feeds.** Not a single global output, and not independent noise on each stat.

Each quarter, before `finishQuarterMath()` runs, roll one multiplier per track:

```javascript
execMult.sales, execMult.product, execMult.cs, execMult.ops
```

Every formula that reads a track's level (Sales' bookings term, Product's tech-debt reduction and NPS lift, CS's churn reduction and upsell/referral bookings, Ops' burn discount and confidence lift) multiplies that term by the track's `execMult` for the quarter. The track's persistent level (the sticky point count) is **never** changed by variance: only that quarter's *output* is. One draw per track keeps a good or bad quarter *coherent*: a lucky Sales quarter is lucky across everything Sales drives, which reads as a story, not noise. It's also cheap to reason about and to harness-test: 4 draws a quarter.

Why not a single global output (only bookings)? The no-cash-tension finding isn't Sales-specific; every strategy shows it. Every track needs its own execution risk.

## Q2: Does variance shrink as a track levels up?

**Yes: process maturity, with a floor.**

```javascript
sd(level) = max(0.06, 0.28 / sqrt(level))
```

| Track level | 1 | 2 | 4 | 6 | 9 | 13+ |
| --- | --- | --- | --- | --- | --- | --- |
| sd | 0.28 | 0.20 | 0.14 | 0.11 | 0.093 | ~0.06 (floor) |

A barely-invested track stays volatile; a heavily specialized one tightens toward a 6% floor (real organizations never execute with zero variance). This reinforces the "touch every track every other quarter" rule: a neglected track isn't just decaying, it's also the least predictable one on the board.

## Q3: How does it interact with firedrills and macro events?

**A fully separate, independently seeded RNG stream, applied at a different point than events.**

- Execution variance resolves **first**, inside the allocation math (`finishQuarterMath()` / `computeProjectedQuarter()`), before any firedrill or macro roll. Events keep working as today, on top of the (now noisy) allocation result.
- **Its own RNG stream** (`rng.execution`), separate from the events stream (`rng.events`). A test run can hold one fixed and sweep the other, so an outcome swing can be pinned on one source. A shared stream would make every future harness result ambiguous.
- **The live projections keep showing the mean case** (`execMult = 1.0`). The existing disclaimer (the real outcome can diverge from the preview because of firedrills and macro events) adds execution variance to its list. No visible ± range on the dashboard in Phase 0; revisit only if playtests show the divergence confuses players.

## Q4: Should variance width key off an existing stat?

**Yes: Tech Debt, as an "organizational chaos" multiplier on the width from Q2.**

```javascript
chaosMult = 1 + (techDebt / 100) × 0.5
finalSD = clamp(sd(level) × chaosMult, 0.05, 0.5)
execMult ~ Normal(1.0, finalSD), clamped to [0.5, 1.5]
```

| Tech Debt | 20 (start) | 50 | 70 (severe threshold) | 100 |
| --- | --- | --- | --- | --- |
| chaosMult | 1.10× | 1.25× | 1.35× | 1.50× |

Tech debt already gates outages and `missed_window` above 70; this reuses it as the "harder to execute predictably" signal instead of adding a separate chaos variable. It also ties variance to the cash finding: a Sales-only build that neglects Product runs tech debt up fast (`(Sales×1.5 − Product×3)` a quarter), which now *also* widens that build's variance, on top of the over-extension penalty it already takes.

## Why this should resolve both findings

- **Sales-led early clearance:** committed OpEx is driven by *intended* allocation, unaffected by variance, while bookings now vary around a mean of 1.0×. "Clears by Q5 in 4/4 trials" should become likely but not certain. Sales-led can stay the fastest strategy; 4/4 dropping meaningfully is the pass bar.
- **No cash tension:** downside variance on bookings, with OpEx fixed to plan, is the mechanism Brandon's round-2 note predicted. An unlucky quarter or two, especially on a high-tech-debt build, should be able to produce a real bankruptcy. The target is a non-zero bankruptcy rate on at least the aggressive or high-tech-debt builds.

## Harness re-test plan

1. **Isolate the new system:** the 4-strategy harness with variance on and firedrills/macro off (`rng.events` fixed or disabled). Confirm Sales-led's Q5 4/4 drops and bankruptcies appear on the aggressive builds.
2. **Recombine:** both on. Every strategy stays in the 30–50% win band (none toward 0% or 100%); no crashes, NaNs or clamp violations.
3. **Re-confirm the standing rule:** "touch every track at least every other quarter" must still be the real skill test; variance makes execution riskier, not dice the deciding factor.
4. **More trials:** 50+ per strategy per run (the old 4 suited a deterministic system).

## Not in this pass

- No visible ± range or confidence-interval UI (Q3).
- No interaction with Heads of Function yet (a strong hire tightening a track's variance is a natural extension later).
- No change to the Sales bookings formula or any other base formula: this is the organic fix, not a nerf on top.

## Sign-off needed before implementation

The constants (`0.28` base width, the `0.06` floor, the `chaosMult` coefficients, the `[0.5, 1.5]` clamp) are a first proposal, sized to move both findings without reading as chaotic. Confirm the shape; then every constant is tunable against the harness, the same way starting cash took three tries to land at $1.6M.

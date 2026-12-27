# SaaS Sim: Game Design Document

| | |
|---|---|
| **Owner** | Brandon (decides everything marked Open or Proposed) |
| **Last updated** | 2026-12-24 (software types merged: §6, §11) |

Status words: *Open* → *Proposed* → *Decided* → *Built* → *Played*.

Working title. Tagline (Proposed, 2026-12-21): **"Manage the business. Survive the shareholders."**

A VC-backed SaaS business simulator: Seed to a $100M exit, with SWOT-driven strategy under real financial stakes. The built game (Phase 0) covers Seed to Series A over 6 quarters.

Moved from Notion on 2026-12-16: "Core Fundamentals", "Phase 0 Build Log" and "Backlog & Future Ideas" are here; "Vertical Slice Plan" is in [ROADMAP.md](ROADMAP.md); the two design passes are in [plans/](plans/). The repo is the source of truth from now on; the Notion pages stay as history.

## 1. Design pillars · Decided

1. **SWOT is the engine, not a slide.** Strengths and Weaknesses are internal, mostly player-built. Opportunities and Threats are external, mostly reactive. The game is legible when a player can point at any bad outcome and trace it to "I was weak here when a threat hit there."
2. **Context-switching is the core skill being tested.** Strategic planning happens at the quarter level; firedrills interrupt at the tactical level, often mid-plan, with incomplete information and a countdown.
3. **The stakes are real because the odds are real.** Every threshold, failure rate and benchmark here comes from actual SaaS/VC data, not invented for balance. Losing should feel like the statistically likely outcome, because it is.

## 2. The numbers grounding the design · Decided

- B2B SaaS 3-year failure rate: ~92%. First-year failure: ~20–21.5%.
- Root causes of failure (CB Insights, 400+ post-mortems): 43% poor product-market fit; ~70% of failures show up as "ran out of cash" as the proximate cause, even when the root cause was upstream.
- Only 1 in 10 startups that raise venture funding reach $10M ARR; roughly 1 in 50 reach $25M ARR within 10 years.
- Burn benchmarks: pre-seed ~$25K/mo, seed ~$80K/mo, Series A ~$350K/mo. Healthy burn multiple: under ~1.5–2.0x (spend $1.50–2.00 to generate $1 of new ARR); above 3.0x is a red flag.
- Runway expectation has shifted from 12–18 months (old norm) to 24–30 months before founders start fundraising outreach. Median seed-to-Series A gap is now ~2.2 years.
- Series A bar: roughly $1–2.5M ARR, 15%+ month-over-month growth, net revenue retention (NRR) above 100%.
- Churn by stage: early-stage (under $300K ARR) ~6.5% monthly is normal, 8% *annual* is considered good; growth stage ($1–3M ARR) ~3.7% monthly; scale stage ($8M+ ARR) ~3.1% monthly, tightening toward ~1.8% net MRR churn at $15M+.
- Time to milestones: ~2 years 9 months to $1M ARR on average; ~4.5 years to $10M ARR; $100M ARR typically takes 6–9 years for companies on a strong growth path.

These numbers live inside the game as the actual math, not just flavor text: the player should feel, mid-game, whether they're tracking above or below the real benchmark for their stage.

## 3. Core loop · Decided (Phase 0 builds a simplified version; see §6)

A **quarter cycle**, interrupted by tactical events:

1. **Dashboard review:** the player reads the current S/W state: product (feature coverage, tech debt, uptime), team, financial (burn multiple, runway, NRR, CAC:LTV), customer (NPS, logo concentration, churn).
2. **Strategic allocation:** the player commits limited resources against a partially visible external outlook. This is the SWOT decision: shore up a weakness, press a strength, or position for a telegraphed opportunity or threat.
3. **Firedrills:** mid-quarter, unplanned events fire (churn-risk call, security incident, key resignation, viral surge). Time-boxed, incomplete information. Available responses are gated by current Strengths: a strong eng team gets a "hotfix" option during an outage that a thin team doesn't.
4. **Quarter resolution:** allocation, firedrill outcomes and the external macro state combine into the quarter's real numbers: MRR growth, churn, burn, runway delta.
5. **Board/investor check-in:** runway update, milestone check, consequences: term sheet, down round, forced pivot demand, or (late game) acquisition interest or an IPO signal.
6. Repeat, with stakes and event complexity escalating toward the exit window.

The key coupling: a Weakness changes what happens when a Threat lands, and a Strength changes what's available during a Firedrill. That's what makes "know your SWOT" a mechanical requirement instead of a framing device.

## 4. Systems · Decided (in outline)

**Internal (S/W), mostly player-built, always visible:**
- Product: feature completeness, tech debt, uptime/reliability
- Team: headcount by function, capacity/velocity, morale, skill coverage
- Financial: burn rate, burn multiple, runway, CAC, LTV, CAC payback
- Customer: NPS, logo concentration risk, NRR, churn (logo and revenue)

**External (O/T), mostly reactive, partially telegraphed:**
- Macro: interest rate hikes/cuts (affect the fundraising climate and CAC)
- Market: sector tailwinds/headwinds (hype cycles, recession-driven budget freezes)
- Competitive: feature launches, price undercuts, competitor M&A
- Labor market: hiring difficulty/ease, talent bidding wars vs. downturn layoff pools

External events should be partially visible one quarter ahead (a "board memo" or "industry signal"), so strategic allocation has something real to react to, but never fully certain.

**Player archetypes** (the same simulation engine, a different control surface and win condition):
- **Founder:** full control across product, team, GTM, fundraising. Highest stakes. Built first and fully.
- **VC:** board-seat influence: capital allocation, follow-on vs. pass, pushing for a pivot or founder replacement. Win condition: fund return multiple, not company survival. *Parked* (§9).
- **Outside hire** (CRO/CTO/COO-style): narrow domain control within constraints set by an NPC founder. *Parked* (§9).

## 5. Progression arc · Decided (in outline; Phase 0 covers Seed to Series A)

Mapped to real fundraising stages, using the benchmarks above as literal in-game gates:
- **Pre-seed / PMF hunt:** the tutorial threat is literally "no market need" (the #1 real cause of death).
- **Seed:** ~$80K/mo burn norm, 24–30 month runway target; 6.5% monthly churn is the baseline you're fighting, not a losing state.
- **Series A gate:** the "prove it" wall: ~$1–2.5M ARR, 15%+ MoM growth, NRR above 100%, burn multiple under control. Should be genuinely hard to clear.
- **Growth (B/C):** org scaling, first M&A-driven threats, labor market swings, professionalizing support and success functions.
- **Path to $100M / exit:** a compressed version of the real 6–9 year horizon. NRR and burn discipline (not raw growth) separate a winning run. Ends in an IPO roadshow, an acquisition offer, or a failure state.

**Failure states mirror the real postmortem gap.** The proximate death screen is almost always "ran out of cash" (matching the real ~70%), but the postmortem reveals the actual root cause, the same structure as CB Insights' failure analysis.

## 6. As built: Phase 0 · Built, Played

Single file, `index.html`, live on GitHub Pages from `main`.

- **Company types** (merged 2026-12-24, #7; kept by Brandon): the player picks one on a start screen, for the whole game. Business software is the default and is the game described below, unchanged. Developer tools leans toward Product, Industry software toward Customer Success; each changes a few starting numbers, what a point in a track returns, and which firedrills come up more often ([plans/2026-12-23-software-types.md](plans/2026-12-23-software-types.md), "As built").
- **Starting state** (the default type)**:** $1.6M cash, $15K MRR (~$180K ARR), tech debt 20/100, NPS 50/100, investor confidence 60/100, 30 customers at $500/mo ARPA.
- **Four allocation tracks,** 3 points a quarter, cumulative and sticky: Product, Sales & Marketing, Customer Success, Ops/Efficiency.
- **Neglect decay:** a track with no new investment for 2 consecutive quarters erodes 1 level (floored at 1); any investment resets the streak. The allocation panel warns before the cost lands. The real rule, validated through playtesting: **any strategic emphasis is viable as long as every track is touched at least every other quarter.** Not "well-rounded only", and not "specialists get a narrow path".
- **Series A gate at quarter 6:** $1.2M+ ARR, 15%+ QoQ growth, 100%+ NRR, 50+ investor confidence, all four at once. Compressed from the real ~2.2-year seed-to-Series-A gap into 6 quarters for playability.
- **10 firedrills** (weighted by current weaknesses: outage risk scales with tech debt) and **4 macro events** (rate hike/cut, sector tailwind/headwind). ~45% firedrill chance and ~30% macro chance a quarter. The two severe firedrills touch allocation directly: `emergency_board`'s board-pivot choice moves one point from your highest track to your lowest; `missed_window`'s rush choice costs one point of next quarter's budget (both floor-guarded).
- **The persuasion minigame** (merged 2026-12-26, #9; kept by Brandon): on the churn-risk firedrill, "Take the call yourself" opens "Read the room", three exchanges with a customer whose temperament is hidden; the result is one of that firedrill's three existing outcomes ([plans/2026-12-24-persuasion-minigame.md](plans/2026-12-24-persuasion-minigame.md), "As built").
- **Feedback loops:** investor confidence drives `board_pressure` and a severe `emergency_board` below 25, and drops when NPS < 30 or tech debt > 70; tech debt above 70 suppresses `viral_moment` and unlocks `missed_window`; NPS feeds new bookings through a word-of-mouth term; Ops gives a steady confidence contribution.
- **The P&L drives cash:** Revenue − COGS (hosting 8% of revenue + CS cost) = Gross Profit − OpEx (R&D/S&M/G&A, discounted up to 20% by the Ops track) = Operating Income, which moves cash. EBITDA equals Operating Income (no interest, taxes or D&A modeled). Also modeled: CAC, LTV (floored at 0), LTV:CAC, CAC payback, GRR beside NRR, churn rate.
- **Light balance sheet:** cash is the only modeled asset, $0 liabilities, equity = Common Equity & APIC (fixed at the amount raised) + Retained Earnings (= Cash − Common Equity). Balances by construction.
- **Postmortem:** rule-based and reason-aware. On a bankruptcy it tells the cash story; on a quarter-6 gate failure with healthy cash it names the bars that were missed. A per-criterion gate checklist (✓/✗, actual vs. bar) shows on every failed run.
- **Interface:** Strategic Allocation as the centre column (Growth & Retention and GTM/Unit Economics left, P&L and Balance Sheet right, the log as a full-width footer); live projected figures with colored deltas for pending allocation on every allocation-driven metric (including Tech Debt, NPS, Investor Confidence and Churn Rate); Company Vitals (cash tank, runway forecast, ARR-vs-gate bar with all four gate criteria as pass/fail chips); a 5-page quarter review slideshow (Overview with events, Growth & Retention, GTM & Unit Economics, Quarterly P&L, Company Vitals) with QoQ deltas against last quarter's actuals, shown every quarter, before the end screen; a reset-points button; a second-click confirm when committing with unspent points; a staged "time passing" animation on commit; synthesized Web Audio sound effects with a mute toggle; first-quarter hints (merged 2026-12-21, #3): five dismissible callouts during the first allocation, shown in the player's first game only, with a Show/Hide tips toggle ([plans/2026-12-21-first-quarter-hints.md](plans/2026-12-21-first-quarter-hints.md)).

### Shipped, in order
1. Core loop, 4 tracks, firedrills, macro events, Series A gate.
2. P&L and GTM/unit-economics metrics.
3. Stat → event feedback loops closed.
4. UX polish: live projected P&L, staged "time passing" animation.
5. Full-panel live projections, single-line log entries, neglect decay.
6. Company Vitals: cash tank, runway forecast, ARR-vs-gate bar.
7. Quarter-close review, later a 5-page slideshow.
8. Delta previews on allocation-influenced metrics.
9. Event ordering fixed: events before results in the log and review.
10. The two severe firedrills touch allocation.
11. Postmortem misattribution fixed; the gate checklist on every failed run.
12. Reset points; a warning on committing unspent points.
13. Layout redesign around Strategic Allocation.
14. Web Audio SFX and visual polish.
15. Investor Confidence delta preview.
16. Churn Rate as its own metric.
17. The review rebuilt as the 5-page slideshow.
18. QoQ deltas throughout the review (needs `s.prevQuarterSnapshot`, captured before `finishQuarterMath()` mutates state).
19. The Series A gate's four criteria shown persistently (`gateStatusCompactHtml()`, reusing `gateChecklist()`). This one mattered: a Sales-at-all-costs run looked on track by ARR alone while growth and NRR failed underneath, and lost by surprise at quarter 6.

## 7. Balance history · Played

- **Original bug:** cash was only ever decremented by gross burn, with MRR never offsetting it, so every strategy went bankrupt by quarter 4–5. Fixed by netting revenue against burn.
- **Original band:** all-in-Sales 0% wins (tech debt maxes, NRR/NPS collapse: the "growth without support" trap); pure Defensive 0% (never bankrupts, but ARR plateaus under the gate: "too safe" also loses); balanced/growth-supported 30–50% (the intended "hard but winnable" middle).
- **P&L/GTM rebalance:** hosting cost plus the rescoped Ops discount pushed every strategy to 0%. Starting cash retuned: $1.5M too tight, $1.75M overcorrected to 100% wins, $1.6M back in the band.
- **Feedback-loop rebalance:** the 4-strategy harness plus two adversarial bots: balanced/growth-supported held 40–50%, all-in-Sales and Defensive still reliably failed, no crashes across 140 trials.
- **"Is well-rounded the only viable strategy?"** A test showing 85% wins for even rotation vs. ~0% for everything else was investigated rather than defended:
  1. The losing bots zeroed a whole track for 6 quarters, far more extreme than a real player. Realistic weighted specializations (2 Sales + 1 rotating) won 20/20; only single-lever tunnel vision (13 points in one track) still failed near 0%.
  2. A softening pass: eased the over-extension penalty (it crushed Sales-only), doubled Product's NPS contribution (a real PLG word-of-mouth path), raised CS's upsell rate and gave it a direct referral bookings term (land-and-expand). Pure CS-only and Product-only moved from 0% to ~10–15%; pure Sales-only stayed at 0%.
  3. The Sales-only wall is tech debt: with no Product investment it drifts by `(Sales×1.5 − Product×3)` a quarter, maxing within two quarters for a 13/1 split. Left in place as thematically right.
  4. Specialist tests had rotated secondary tracks every third quarter, which neglect decay silently cancelled. Touching them every *other* quarter: Sales-led and CS-led won 20/20, Product-led 14/20. Hence the rule in §6. A player hit this trap blind in a playtest, so it's worth a first-time hint (ROADMAP).

## 8. Known balance findings · Open (deliberately unresolved: read before touching balance)

**Sales-led clears the gate early.** Verified by automated harness (4 trials per strategy, decay-safe rotations): Sales-led clears all four gate conditions at quarter 5 in 4/4 trials, making quarter 6 a formality. Balanced, CS-led and Product-led resolve only at quarter 6. Cause: Sales is the only track with a *direct* linear bookings term (`t.sales × 3000` a quarter); after the softening pass eased the over-extension penalty and boosted Product's and CS's indirect paths, Sales still compounds fastest.

**No real cash tension.** 0/12 bankruptcies across all four strategies (4 trials each), regardless of strategy or how close to the gate. Same cause family: the softening pass that made every specialization viable also removed most real cash risk.

**Both are deferred to the same fix: allocation-outcome variability**, not a targeted nerf (Brandon). Both are the explicit test criteria for it: [plans/2026-08-25-allocation-outcome-variability.md](plans/2026-08-25-allocation-outcome-variability.md).

**Progress on `variability-system` (2026-12-20, harness, 200 trials):** with the tuned rolls, Sales-led's Q5 clearance falls from 100% to about 30%, and every strategy now goes bankrupt some of the time (14–38%). Sales-led and Balanced still win about 65% against Product-led's and CS-led's 30%, a spread accepted for now (§11, 2026-12-21): [STATUS.md](STATUS.md).

**Known simplifications** (flagged, not urgent):
- Churn and growth are flat quarterly rates, not compounding monthly (the benchmarks are monthly).
- Firedrill and macro pools are static lists, not a scaling difficulty curve.
- No "reputation" carry-over between a firedrill choice and future firedrill odds, beyond the stats it touches.
- LTV:CAC runs high (13–17x for winning strategies) vs. the real "3x is healthy" benchmark; not rebalanced since it isn't gate-relevant.

## 9. Backlog · Not to be built without discussing first

- **Allocation-outcome variability:** the top priority, not backlog: [plans/2026-08-25-allocation-outcome-variability.md](plans/2026-08-25-allocation-outcome-variability.md).
- **Event tiering:** elevated to must-build (2026-08-25). Four tiers, Small / Medium / Large / Extra Large, with **Black Swan** as a fifth, exceedingly rare (~0.01%-class) tier above XL. Higher tiers should come with more meaningful choice, not just bigger numbers. More than one firedrill in a heavier quarter. Design note: future *positive* events should still force a real decision: a tempting "yes" that can pull against the player's strategy, and a "no" that costs something real now (`viral_moment` is the only opportunity event today, and only partly fits). Event tiering is the natural home for the cheeky SaaS flavor text below.
- **Player hints in the first quarter:** scoped and built (2026-12-21): [plans/2026-12-21-first-quarter-hints.md](plans/2026-12-21-first-quarter-hints.md).
- **Heads of Function:** the person in a seat modifies that track's effectiveness; seats scale with company stage, shifting the player from direct control to strategy-setting. Its own notes: [plans/heads-of-function.md](plans/heads-of-function.md).
- **Company Morale:** team sentiment, distinct from NPS; pushed by over-extension, layoffs, forced pivots, crunch, cash anxiety and leadership. The proposed mechanic is a *multiplier* on initiative effectiveness, the game's first multiplicative stat, so it needs careful bounding and an isolated prototype before it's wired in. Recorded (2026-08-25) as the next major phase after variability. Owned by an HR/Head of People seat (Heads of Function).
- **QBR review:** a multi-quarter look-back with trend lines. Refined (2026-08-25): the previous quarter's review should be pullable up *while* allocating, and the review should look like a real board deck whose production value grows with company maturity (bare-bones at Seed).
- **Deeper allocation agency:** sub-choices within a track (Sales motion: outbound / inbound / partnerships), pricing as a lever (ARPA vs. churn), player-initiated fundraising (when, how much, live with the terms), product roadmap targeting. Expand only once the vertical slice confirms the base loop.
- **Investment areas instead of list-style tracks:** each track as its own visual "investment area" rather than a row with +/- buttons. No direction yet.
- **Post-Series-A strategies (PLG / SLG / CLG) and department skill trees:** only once the arc extends past Series A. Refined (2026-08-25): give them a teaser or preview beat at or near the Series A gate before they're built.
- **Cheeky SaaS flavor text:** humor in firedrill descriptions, review lines and log entries, without undercutting "losing should feel statistically likely, not a gotcha". Scoped with event tiering.
- **A fuller three-statement model** (AR/AP, deferred revenue, PP&E, depreciation): only if ever wanted; the light balance sheet doesn't block it.
- **VC and Outside Hire modes:** parked until Founder mode's vertical slice is proven. Sequencing, not a cut.
- **Arc extension** into Growth (B/C) and the path to exit.
- **The simulation-game vision** (2026-12-21): a walkable virtual office with an area per function, a port off single-file HTML, minigames on the scripted events, software types to choose from, offices that upgrade with each funding stage, and a growth timer. Its own notes: [plans/2026-12-21-simulation-vision.md](plans/2026-12-21-simulation-vision.md).

## 10. Open questions

1. The variability design's constants: signed off as proposed, or harness-tuned from the start (the plan's "Sign-off needed").
2. The order after variability, event tiering or Company Morale: the Milestone 4 playtest decides (§11, 2026-12-23).
3. The pacing target for the vertical slice: 20–30 minutes for a full 6-quarter arc is the recommendation ([ROADMAP.md](ROADMAP.md)); not confirmed.
4. Heads of Function's open questions: [plans/heads-of-function.md](plans/heads-of-function.md).
5. The simulation-game vision: whether the game becomes a walkable-office simulation, and which engine it moves to (decided later, §11). Software types, one minigame and the growth timer are tried in the HTML game first ([plans/2026-12-23-resume-plan.md](plans/2026-12-23-resume-plan.md)); what each one changes is its scoping pass's question.

## 11. Decision log

| Date | Decision | Why | Source |
|---|---|---|---|
| 2026-08-25 | Allocation-outcome variability is the top priority, the engine for the whole game; nothing else gets engineering time ahead of it | Both deferred balance findings wait on it | Brandon (reprioritization session) |
| 2026-08-25 | Event tiering elevated from on hold to must-build: four tiers plus Black Swan above XL; it follows variability, not alongside it | Two new balance-affecting systems at once would make the harness unable to say which caused what | Brandon |
| 2026-08-25 | Player hints widened to a set across the first quarter's allocation | The single neglect hint was too narrow | Brandon |
| 2026-08-25 | The timed playtest checkpoint runs after variability and the player hints | | Brandon |
| 2026-08-25 | Company Morale is the next major phase after variability; HR is one Head-of-Function seat that owns morale, not a merged meta-system | Keeps morale's ownership legible | Brandon |
| 2026-08-25 | Heads of Function: seats scale with company stage; it comes after variability and event tiering, with its own design pass first | It touches the most systems | Brandon |
| 2026-08-25 | Code source of truth moved to GitHub; GitHub Pages deploys from `main` | Version history and a stable public URL instead of a Claude artifact | Brandon |
| Phase 0 | Don't nerf the Sales bookings term or add cash tension directly; let variability address both | Variance could soften a dominant strategy and create cash risk organically | Brandon (playtest rounds 2-3) |
| Phase 0 | A light balance sheet: totals only | Enough for the slice; a fuller model stays backlog | Brandon (round 2) |
| Phase 0 | Starting cash $1.6M | $1.5M too tight, $1.75M overcorrected | Harness |
| 2026-12-16 | Design notes move from Notion into this repo | Git is the studio's source of truth | Studio standard |
| 2026-12-21 | Drop hypergrowth strain (built in the variability WIP commit, never merged) | Every strategy crossed its 30% growth threshold, so it acted as a flat cost on everyone rather than a price on growth at all costs; the code stays in commit `b01b70d` | Brandon |
| 2026-12-21 | First-quarter hints: five (the goal, added to the four decided concepts), inline and never blocking, first game only with a Show tips toggle; no preview hint until a playtest shows the need; the drafted wording as is | The recommendation on each of the scoping pass's questions | Brandon |
| 2026-12-21 | Accept the strategy spread for now: Sales-led and Balanced win about 65%, Product-led and CS-led about 30%; no base-formula pass yet | Per-track roll centers move every strategy together; the gap is in the base numbers, which would need its own design pass | Brandon |
| 2026-12-26 | Keep the persuasion minigame and merge it. Next: an art direction session (plan, propose and draft visual options), before the growth timer or further minigames | The minigame works but reads as a set of menu choices, not a minigame; the mechanics are in place but nothing visual keeps a player engaged. Baseline: the popular Simulator games, in the tongue-in-cheek direction | Brandon |
| 2026-12-26 | Art direction is a mix: the Cutaway as the primary view; the Founder's Desk as the founder's own desk and office once the company expands, holding founder-only actions; a walk-around office with departments once the company is large enough | Each fits a stage of the company | Brandon |
| 2026-12-26 | The cold-player playtest (Milestone 4) runs after a first build of the new look | The playtest should judge the game a player will see | Brandon |
| 2026-12-26 | The game should be 3D; Unreal Engine is a candidate. The engine comparison comes forward, ahead of any art build | Brandon's preference; open point: Unreal has no supported browser export, and the game is played from a link today | Brandon |
| 2026-12-26 | The game does not have to stay in a browser; a download is fine | The browser build was a proof of concept and a joke | Brandon |
| 2026-12-26 | The engine is Unity. The style is not set; the first build is a grey-box office. Whether hand skill changes a minigame's result is left open | An agent can do Unity's editor work as well as its code; Unity is installed and used by the studio; Brandon is in the Unity Spark beta | Brandon |
| 2026-12-24 | The persuasion minigame: "Read the room" (three exchanges, four approaches, a hidden temperament, no timer); it replaces only the founder's-call choice; a clean win may beat today's result; Customer Success at level 3+ names the temperament; frequency unchanged, forced by a URL flag for playtests; lines drafted before building | The recommendation on each of the scoping pass's questions ([plans/2026-12-24-persuasion-minigame.md](plans/2026-12-24-persuasion-minigame.md)) | Brandon |
| 2026-12-24 | Keep software types; make Product-led less of a trap in Industry software (Product bookings 1.5×, upsell 1.4×, referrals 1.5×: Product-led 6% → 25%, CS-led 48% → 40%) | A 6% strategy reads as a trap, not a trade-off | Brandon |
| 2026-12-23 | Software types: three (Business software as the default, Developer tools, Industry software); starting numbers plus track-return multipliers; one gate for all; the target is the natural strategy in the 30–50% band and nothing above about 65%; the picker shows pros and cons in words | The recommendation on each of the scoping pass's questions | Brandon |
| 2026-12-23 | A non-default software type may change what a Sales point returns; the default type's Sales bookings term stays as it is | A sweep showed starting numbers alone don't change which strategy wins, so a type needs its own track returns ([plans/2026-12-23-software-types.md](plans/2026-12-23-software-types.md)) | Brandon |
| 2026-12-23 | Try the cheap simulation-vision ideas (software types, one event minigame, a growth timer) in the single-file HTML game before any port, one at a time | Tests them cheaply and keeps the harness and the balance work | Brandon |
| 2026-12-23 | The engine for a port is decided later, with a comparison when the port comes up | The experiments show first which ideas are worth carrying | Brandon |
| 2026-12-23 | Event tiering or Company Morale first: the Milestone 4 playtest decides | The cold-player session shows what the game lacks most | Brandon |
| 2026-12-20 | Variability uses a moderate width plus rolls that lean toward shortfall (centered below 1.0×), not width alone; the previews show the expected quarter | A width-only sweep couldn't reach the band without letting dice decide; rolls averaging 1.0× don't move the middle | Brandon (after the harness sweep) |
| 2026-12-20 | The 30–50% win band stays the balance target for the decay-safe strategies, though today's harness puts them at about 100% | The band was measured before the softening pass (§7); since it, decay-safe play wins nearly always | Brandon |

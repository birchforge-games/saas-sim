# SaaS Sim

A browser-based SaaS business simulation game. Play as a founder taking a company from Seed to Series A over 6 quarters — allocate strategic points across four tracks (Product, Sales & Marketing, Customer Success, Ops/Efficiency), navigate firedrills and macro events, and try to clear the Series A gate before you run out of cash.

**Play it:** open `index.html` in any browser, or play the live demo on GitHub Pages: https://birchforge-games.github.io/saas-sim/

A [Birchforge Games](https://github.com/birchforge-games/studio) project.

Single-file HTML, zero dependencies, zero build step.

## Series A Gate

To raise, you need all four at once by quarter 6:
- $1.2M+ ARR
- 15%+ QoQ growth
- 100%+ NRR
- 50+ investor confidence

## Current status

Phase 0 prototype — feature-complete through several rounds of playtesting. Where things stand and what's next: [docs/STATUS.md](docs/STATUS.md). The short version:

- Core loop, allocation tracks, firedrills, macro events, and the Series A gate are built and balance-tested.
- Company Vitals panel (cash tank, runway forecast, persistent gate-status chips), a 5-page quarter-close review slideshow with QoQ deltas throughout, full P&L/balance sheet, and delta previews on all allocation-influenced metrics are all shipped.
- Sales-led, Product-led, and Customer-led strategies all clear the gate in playtesting. Sales-led clears early (Q5) and there's little real cash tension in any strategy — both are known, deliberately deferred balance findings. The plan is to address them through a new **allocation-outcome variability system** (introducing execution-risk noise on allocation outcomes) rather than direct rebalancing.

## Repo structure

```
index.html        — the game (single file, no build step)
README.md         — this file
AGENTS.md         — rules for AI agents (CLAUDE.md and GEMINI.md point to it)
docs/GDD.md       — the design: pillars, the real-world numbers, the mechanics as built, balance findings, backlog
docs/STATUS.md    — where things stand and what's next
docs/ROADMAP.md   — milestones toward the vertical slice
docs/SETUP.md     — running, deploying, checking balance
docs/CREDITS.md   — third-party assets (none yet)
docs/plans/       — design passes for upcoming systems
tools/harness.html    — the balance harness: checks and a balance report (a dev page, not part of the game)
tools/run-harness.ps1 — runs the harness headless; the test command (docs/SETUP.md)
```

The design history moved here from Notion on 2026-12-16; the repo is the source of truth.

## Local development

No build tooling required. Just open `index.html` in a browser, or serve it locally:

```bash
python3 -m http.server 8000
# then visit http://localhost:8000
```

## Deployment

Static hosting only — GitHub Pages, Netlify, or similar. No server-side component.

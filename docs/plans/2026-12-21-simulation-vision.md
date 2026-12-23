# The simulation-game vision: ideas to revisit

**Status: Open.** Brandon's ideas, logged 2026-12-21 while the game went on hold. Notes, not a plan: nothing here is decided or scheduled, and nothing gets built before it's discussed ([ROADMAP.md](../ROADMAP.md), "Future vision"). The questions under each idea are the ones to answer when this is picked up.

**Picked up 2026-12-23:** software types (4), one minigame (3) and the growth timer (6) are tried in the HTML game first, each with its own scoping pass; the office (1), the engine (2) and the upgradable offices (5) wait on a later port decision. The sequence: [2026-12-23-resume-plan.md](2026-12-23-resume-plan.md).

## Tagline (Proposed)

**"Manage the business. Survive the shareholders."** Wording not final.

## 1. A simulation game, not a dashboard

Brandon's picture: the game should feel like the "job simulator" genre (Power Wash Simulator, a truck-driving sim): the player is *in* the world, and the simulation runs around them. Today's game is a dashboard the player reads and allocates from; the vision is a place the player moves through.

**A virtual office.** The player walks around their company and manages it from inside: cubicles and offices for each function (Sales, Product, Customer Success, Operations; later the Heads of Function seats, [heads-of-function.md](heads-of-function.md)). Visiting a function's area is how the player checks on it and acts on it.

Open questions:
- What does the player *do* with their hands in each area, beyond opening the same allocation screens in a 3D room? The genre works when the moment-to-moment action is satisfying on its own.
- First person, third person, or top-down / isometric?
- How much of today's quarter loop survives: does time run continuously while the player walks around, or does it still advance in quarters, with the office as the place to make each quarter's calls?
- Does the existing simulation (the formulas in `index.html`, tuned by the harness) carry over as the engine underneath, or get rewritten? Keeping it would keep the balance work.

## 2. Leaving single-file HTML

A walkable office needs more than one HTML file. **The engine is an open decision**: Unity, Godot, or a web 3D library (three.js or similar) that keeps the game on GitHub Pages. To weigh: whether it stays playable in a browser, what the studio's other games use, and how the current balance harness keeps working (port it, or keep the HTML build as the reference model and test the new one against it).

## 3. Minigames on the scripted events

Mini games during the events the game already scripts, to keep the player engaged between quarters. Each one stands in for a firedrill choice today, so its result should feed the same outcomes (and the harness needs a way to simulate it).

| Event | Today's event | Minigame idea |
|---|---|---|
| Customer escalation | `churn_risk_call` | **Persuasion:** a speech/persuasion minigame where the player reads the customer and picks approaches to win them back. Inspired by the persuasion wheel in Oblivion; it should be played for laughs, with its own mechanic rather than a copy of that one. |
| Product bug | `outage` is the closest; there's no bug event yet | **A puzzle** the player solves to find and fix the bug. |
| Security breach | `security_scare` | **A reflex or timing challenge.** |

Open questions:
- Does skill in a minigame replace the event's choice, or modify it (a strong Strength gives easier puzzles or more time, keeping the SWOT coupling, GDD §1)?
- Can a player skip minigames and take an average outcome, for players who want the strategy game?
- These fit with event tiering ([GDD.md](../GDD.md) §9): a bigger tier could mean a harder minigame.

## 4. Choosing a software type

At the start, the player picks what kind of SaaS company they're building, each with its own pros and cons, for variability and replayability. Examples to explore (not decided): developer tools, HR software, a security product, consumer SaaS, vertical SaaS for one industry. Each could shift starting stats, sales cycle length, churn, which events are likely, and which track is the natural strength.

Open question: how many types, and does each need its own balance pass in the harness (likely yes: each is effectively a new starting position).

## 5. Upgradable offices that grow with the company

The office grows with the funding stage: a startup in a garage, then a Series A office, then Series B, C, D and beyond, each adding space and complexity (more functions, more seats, more to manage). This lines up with the progression arc ([GDD.md](../GDD.md) §5, Seed to exit) and with Heads of Function, where seats open as the company grows. Today's game ends at the Series A gate, so this depends on arc extension (GDD §9).

## 6. A timer for growth

A growth timer that pushes the player to move quickly while balancing risk: speed against safety. Open questions: is it a real-time clock, a deadline in quarters (such as months of runway, or an investor's deadline for the next round), or both? The game already has the runway forecast and the Series A gate as soft clocks; a timer should add pressure without making losses feel like a gotcha (GDD §1, pillar 3).

## How these relate

The office (1), the engine (2) and the growing offices (5) are one direction: a different kind of game, built on the current simulation. The minigames (3), software types (4) and growth timer (6) could each be tried in today's HTML game first, which would test them cheaply before any port.

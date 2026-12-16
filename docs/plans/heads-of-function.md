# Heads of Function: design notes

**Status: Open.** Notes, not a plan: the open questions below need answers before any code. Spun out of the backlog on 2026-08-25; moved here from Notion on 2026-12-16. Sequenced after allocation-outcome variability and event tiering ([ROADMAP.md](../ROADMAP.md)).

## The idea

The person in a seat (VP Sales, Head of Product, Head of CS, Head of Ops, and Head of People/HR) modifies that track's effectiveness each quarter. A great hire makes each allocation point go further; a vacant seat or a bad hire makes it go less far. Hiring and firing become real decisions with consequences, instead of the `engineer_quits`-style firedrill flavor they are today.

## Seats scale with company stage

The founder doesn't start with an executive bench. At Seed there are few or no Heads of Function: the player *is* the VP of everything, making direct calls on each track every quarter, as in Phase 0 today. As the company grows (toward and past Series A), more seats open and get filled.

This should shift the game's meta, not just add a modifier:
- **Early game (Seed):** direct control. The allocation choice *is* the outcome, through the existing formulas.
- **Later game (post-Series A):** indirect control. Once a track has a Head of Function, the player sets strategy (executive directives, below) and lives with how well the hire executes it.
- **The player stays accountable either way:** a bad Series B quarter from a weak VP Sales is still the player's loss. It mirrors the real founder → CEO arc: influence gets less direct, responsibility doesn't.
- **So hiring the right people matters:** it's what decides how much leverage the player keeps once direct control recedes.

## HR is a seat

Earlier backlog framing merged Heads of Function and Company Morale into one HR meta-system; that's dropped. **Head of People/HR is one more seat**, and its domain is **Company Morale**: a strong hire moves morale up over time (or protects it through a layoff, a crunch quarter or a forced pivot); a vacant seat or a weak hire lets it drift down under the same pressure. Morale gets an owner, the way tech debt is Product's job.

## Open questions (resolve before implementation)

- **Seat unlock schedule:** what opens a new seat: ARR milestones, headcount, quarter number, or a "hire for this seat" choice that's available earlier but costlier and riskier early? Leaning toward company stage (the GDD's progression arc) over a flat quarter count.
- **Hiring cost:** a one-time cost vs. an ongoing salary in G&A (probably the latter, so it shows in the P&L as a real tradeoff).
- **What makes a hire great or bad:** a weighted random roll (maybe by search effort or the comp package) vs. a short interview/decision scene. Meaningful without becoming its own mini-game.
- **Firing:** severance, a morale hit (worse without an HR seat, or when done badly), and a gap quarter where the track reverts to direct-control effectiveness until refilled.
- **Executive directives:** what "setting strategy" for a seat is mechanically. Working idea: an instruction for the quarter ("Sales: prioritize enterprise over volume") as a sub-layer within the track, like how `tracks.cs >= 3` gates better firedrill outcomes today, but an explicit choice each quarter.
- **Variance:** once variability ships, does a strong hire *narrow* their track's variance (a seasoned VP Sales is more consistent), or only shift the mean? Decide after variability's own questions; don't let this block it.
- **Event pools:** a strong Head of Function could unlock their own events (a strong VP Sales a shot at a whale enterprise deal; a strong CTO better outage-recovery options). A natural extension once event tiering ships.

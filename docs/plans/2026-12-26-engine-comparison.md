# Engine comparison: where the 3D game gets built

Date: 2026-12-26. Status: **decided: Unity (Brandon, 2026-12-26).** Nothing is built yet.

## What is decided

- The game goes 3D (Brandon, 2026-12-26), in the mixed art direction: [2026-12-26-art-direction.md](2026-12-26-art-direction.md).
- **It does not have to stay in a browser** (Brandon, 2026-12-26). The browser build was a proof of concept. A download is fine.
- Unreal is a candidate Brandon named.

## What the engine has to do

1. Draw the Cutaway office in 3D, then the founder's office and a walk-around office later.
2. Keep the balance testable: 200 seeded games per strategy per software type, run headless, with the default type matching today's numbers.
3. Be buildable mostly by AI agents, with Brandon directing and playtesting.
4. Fit what the studio already uses.

## The three candidates

| | Unreal | Unity | Godot |
|---|---|---|---|
| On this PC today | Not found under Program Files | Two editors installed (6000.6, 6000.7); one studio project (legion-builder) | Five studio projects (ember-wick and others) |
| Looks out of the box | Strongest | Good | Good for a stylised office; least polish for free |
| How agents build in it | C++ as text; Blueprints and levels are binary files an agent can't read or edit, so editor work falls to Brandon | C# as text; this workspace has a live Unity editor connection, so an agent can build scenes, run play mode and take screenshots | GDScript and scenes are all text files; no editor connection in this workspace, but the engine runs headless from the command line |
| Headless balance runs | Possible (commandlets or automation tests); slow to start, heaviest to set up | Good: batch mode and the test runner | Good: `--headless` runs a script directly |
| Project size and build time | Largest by far | Medium | Smallest |
| Browser later, if wanted | No supported export | Yes | Yes |

The Unreal column is from general knowledge, not checked against current Epic documentation. The "on this PC" row is from looking at this machine on 2026-12-26.

## The simulation and the harness

In any engine the quarter simulation is rewritten, since today it is JavaScript inside `index.html`. Two ways to keep the balance honest:

- **Port and pin (recommended):** rewrite the simulation as a plain module with no engine code in it, with the same seeded random streams, and check it against the HTML game's four pinned games to the cent. The HTML build stays as the reference until the new one matches.
- **Keep JavaScript as the model:** the engine only draws; the numbers still come from the HTML code. Less rewriting, but two runtimes to ship and debug.

## Recommendation

**Unity**, unless the Unreal look is the point for you.

- A low, bright dollhouse office does not need Unreal's rendering; its strengths are realism and scale, and this game is a stylised joke about SaaS.
- Unity is the one engine where an agent can do the editor work as well as the code in this workspace. In Unreal, most of the office-building would be yours by hand.
- Unity is already installed and already used by one studio game. Godot is the studio's most-used engine and the lightest option, and is the runner-up.

If you still want Unreal after this: it works, and the plan would be C++ for the simulation and all logic, with you doing the level and Blueprint work in the editor.

## First build, in whichever engine

1. The simulation ported as a plain module, matching the four pinned games.
2. A headless balance run reproducing today's win-rate table.
3. The Cutaway office drawn from game state, with allocation by dragging coffees onto teams.
4. The persuasion call as a close-up, played with props.

Then the cold-player playtest (Milestone 4).

## Questions for Brandon

1. **Engine: Unity, Unreal or Godot?** *Recommended: Unity.*
2. **What draws you to Unreal?** If it is the look, a picture or a game you have in mind would settle whether Unity can reach it. If it is wanting to learn Unreal, that is a fair reason and changes the answer.
3. **Port and pin, or keep the JavaScript as the model?** *Recommended: port and pin.*
4. **Does the new project live in this repository or a new one?** *Recommended: a new one, with this repository kept as the reference build and its live page left up.*

## Brandon's answers (2026-12-26)

- **Engine: Unity.** Brandon has also joined the beta of Unity Spark, Unity's prompt-based game generation. Planned use: the office, props and trying looks. The simulation is still ported by hand and pinned to the cent; a generated one would not reproduce the balance. No agent has used Spark yet.
- **Style: not set.** The first build is a grey-box Cutaway office (plain shapes), so no look is committed; the style is chosen on top of a working office.
- Questions 3 and 4 not answered; the recommendations stand as the working plan (port and pin; a new repository, with this one and its live page kept as the reference). Creating the repository still needs Brandon's go-ahead in the session that does it.

## Where the next session starts

1. Create the Unity project in a new repository (editors 6000.6 and 6000.7 are installed on Brandon's PC).
2. Port the simulation from `index.html` (`CONFIG`, `freshState`, `finishQuarterMath`, `computeProjectedQuarter`, the firedrills, the persuasion core, the three seeded random streams) as a plain C# module with no engine code.
3. Check it against the four pinned games (`GOLDEN` in `tools/harness.html`), then reproduce the win-rate table in [../STATUS.md](../STATUS.md) headless.
4. Grey-box the Cutaway office from game state, with drag allocation; then the call as a close-up; then the cold-player playtest.

# Software types: scoping pass

**Status: Decided and built** (2026-12-24), on the `software-types` branch. **Kept** (Brandon, 2026-12-24), with Industry software retuned so Product-led is less of a trap; not merged yet. Brandon took the recommendation on every question at the end (2026-12-23). Drafted 2026-12-23 for Milestone 5's first experiment ([2026-12-23-resume-plan.md](2026-12-23-resume-plan.md), Step 2a; the idea: [2026-12-21-simulation-vision.md](2026-12-21-simulation-vision.md) §4). What was built and how it tested: "As built" below.

## What this has to do

At the start of a game the player picks what kind of SaaS company they're building. Each type has its own pros and cons, so a second and third game plays differently from the first. It is the cheapest test of the vision's replayability idea: no new screens beyond a picker, no new systems.

Two bars it should clear:
- **A type changes how you play, not only how hard the game is.** If every type is the same game with more or less cash, the choice is a difficulty setting.
- **The default type is today's game, exactly.** Same starting numbers, same gate, same harness table. The tuned balance is not reopened by this.

## What the harness says the levers do

Before proposing types, each starting-position value was swept on its own (2026-12-23; `both` mode, 200 trials per strategy, seed 1, via `-Set`; the game file untouched). Wins, with bankruptcies in brackets:

| Change | Sales-led | Product-led | CS-led | Balanced |
|---|---|---|---|---|
| **Today** (control; matches [STATUS.md](../STATUS.md)) | 64% (17%) | 28% (38%) | 30% (28%) | 67% (14%) |
| Base churn 15% → 12% a quarter | 74% (11%) | 34% (30%) | 34% (22%) | 72% (10%) |
| Base churn 15% → 18% | 52% (22%) | 24% (45%) | 28% (31%) | 56% (19%) |
| Starting MRR $15K → $10K | 55% (31%) | 14% (68%) | 18% (62%) | 52% (32%) |
| Starting MRR $15K → $22.5K | 74% (5%) | 45% (8%) | 56% (2%) | 76% (2%) |
| Hosting cost 8% → 3% of revenue | 70% (10%) | 28% (26%) | 31% (16%) | 70% (8%) |
| Hosting cost 8% → 15% | 54% (32%) | 22% (60%) | 29% (48%) | 60% (26%) |
| Starting cash $1.6M → $1.4M | 24% (70%) | 4% (94%) | 8% (92%) | 26% (71%) |
| Starting cash $1.6M → $1.8M | 74% (0%) | 28% (1%) | 31% (0%) | 70% (0%) |
| Starting ARPA $500 → $250 or $2,000 | no change | no change | no change | no change |

What that shows:

1. **No starting number changes which strategy is best.** Every lever moves all four strategies in the same direction, and Sales-led and Balanced stay on top in every row. Types built only from starting numbers would be difficulty settings.
2. **Starting cash is a cliff, not a dial.** $200K either way swings bankruptcies between 0% and 70–94%. It should stay the same for every type.
3. **Starting MRR is the strongest safe lever, and the only one that narrows the strategy spread.** At $22.5K, CS-led wins 56% and Product-led 45%, because their thin cushion over the $1.2M ARR bar is what loses them games today.
4. **ARPA does nothing to outcomes today.** It only sets the customer count and the CAC and LTV figures on screen. "Fewer, bigger customers" has no mechanical meaning unless something is wired to it.
5. **Churn and hosting cost are gentle dials** (about 10 points of wins, or bankruptcies only), good for flavor within a type.

So a type that makes Product or Customer Success its natural track has to change **what a point in a track returns**, not only where the company starts.

## Proposed: three types, each a table of multipliers

Each type is one row in a new `COMPANY_TYPES` table. A type can set:
- **Starting position:** starting MRR, base churn, hosting cost share, starting Tech Debt and NPS. Not starting cash, not the gate.
- **Track returns:** a multiplier on each track's existing terms (Sales' bookings, Product's bookings and NPS lift, CS's churn reduction, upsell and referrals). The default type's multipliers are all 1.0.
- **Event weights:** a multiplier on a firedrill's weight by id, so a type's weak spot fires more often.

The types below are a direction, not numbers. The numbers come from the harness, the way starting cash took three tries.

| Type | The pitch | Leans toward | Pros | Cons |
|---|---|---|---|---|
| **Business software** (default) | A general-purpose tool sold to other companies. Today's game. | Any strategy, as today | No surprises; the one the hints are written for | None of the other types' edges |
| **Developer tools** | Engineers find it, try it and tell each other. | Product | Product points bring more bookings and more word of mouth; lower starting Tech Debt | A Sales point returns less (developers don't take sales calls); higher hosting cost (a free tier to carry); `outage` and `security_scare` fire more often |
| **Industry software** (vertical SaaS for one trade) | A few large customers who stay for years if looked after. | Customer Success | Lower base churn; stronger upsell and referrals; starts with more MRR | New bookings are slower (a small market, long sales cycles); `churn_risk_call` fires more often and costs more MRR when lost (each logo is a bigger share) |

Names are plain category labels, so nothing borrows from a real product. A fourth type (a security product, consumer SaaS) can follow if these three earn their keep.

## How it plays

- **A start screen**, which the game doesn't have today (it loads straight into quarter 1). Three cards, each with the pitch, two pros and two cons in words, and the type's natural track. The default is preselected and marked as the one for a first game.
- **The choice is for the whole game.** The type shows in the header beside "Founder mode", and on the end screen.
- **Play Again** returns to the picker with the last type selected.
- **The first-quarter hints are unchanged.** They describe how the game works, which is the same for every type.
- **The postmortem can name the type's weak spot** when it was the cause (a Developer tools company that died of outages). One line, only if cheap.

## How it would be built

Single file, no new game systems.

- `COMPANY_TYPES` beside `CONFIG`; `state.companyType`; `resetGame(seeds, typeId)`, with the default when no type is passed, so the harness and old seeds work unchanged.
- The track multipliers are read in **both** `finishQuarterMath()` and `computeProjectedQuarter()` (the preview must mirror the real math), and the event weights in `pickWeighted()`.
- Starting Tech Debt and NPS are literals in `freshState()` today; they move behind the type.
- **Harness:** `playGame()` takes a company type; the runner gains `-Types`; the balance report gets one table per type. A new pass/fail check: the default type reproduces today's results to the dollar on a fixed seed. The preview check runs for every type.
- Balance: 200 trials per strategy per type, `both` mode, before anything merges.

## As built (2026-12-24)

`CONFIG.companyTypes` in `index.html`; the picker is the new start screen; the harness gained `-Types` and an eighth check that pins the default type to the cent.

| Type | Starting position | Track returns (× the default) | Events |
|---|---|---|---|
| **Business software** (`business`, default) | Today's | All 1× | Today's |
| **Developer tools** (`devtools`) | Tech Debt 10 (not 20); hosting 12% of revenue (not 8%) | Sales bookings 0.65×, Product bookings 2.1×, word of mouth 1.75× | `outage` and `security_scare` 1.5× as likely |
| **Industry software** (`industry`) | Starting MRR $16.5K (1.1×); base churn 12% a quarter (not 15%) | Sales bookings 0.6×, Product bookings 1.5×, upsell 1.4×, referrals 1.5× | `churn_risk_call` twice as likely, and a lost account costs 6% of MRR (not 3%) |

**Results** (harness, `both`, 200 trials per strategy, seed 1). Wins, with bankruptcies in brackets:

| Type | Sales-led | Product-led | CS-led | Balanced | Random (bot) |
|---|---|---|---|---|---|
| Business software | 64% (17%) | 28% (38%) | 30% (28%) | 67% (14%) | 30% (8%) |
| Developer tools | 27% (68%) | **47%** (32%) | 30% (36%) | 41% (38%) | 18% (20%) |
| Industry software | 32% (61%) | 25% (38%) | **40%** (16%) | 35% (28%) | 16% (11%) |

- **The default is unchanged:** its table is identical to before, and the pinned check matches four seeded games to the cent.
- **Both new types meet the target** (question 4): the natural strategy is in the 30–50% band and is the best strategy; nothing is above 65%.
- **They are harder than the default overall,** because the default's Sales-led and Balanced sit at about 65%. A Sales-led plan in either new type goes bankrupt about two times in three.
- **Product-led in Industry software wins 25%,** close to its 28% in the default. The first build had it at 6%, with Product at 1× and CS-led at 48%; Brandon kept the types and asked for it to be less of a trap (2026-12-24). Raising Product's return alone lifted every strategy (CS-led to 66%), so upsell and referrals came down a step with it.
- **The random bot wins less** in the new types (18% and 16%, against 30%), so the choice of strategy matters more there than in the default.
- The numbers were chosen from four sweeps of 24 candidates; the first pass (Product 2.5×, starting MRR 1.2×) put the natural strategies at 72–75%.

Not built: the postmortem line naming a type's weak spot (left out; "only if cheap"). Not checked: the picker at a real phone width (the preview's phone emulation didn't narrow the page; the layout stacks and scrolls by design).

## Out of scope

- New firedrills written for one type (they belong with event tiering).
- Type-specific gates, starting cash, or track costs.
- Unlocking types by winning.
- Types changing the allocation tracks themselves.

## Done when

- [x] Brandon answers the questions below (2026-12-23: the recommendation on each)
- [x] Built behind the picker; the default type reproduces today's harness table exactly
- [x] Each new type harness-tested at 200 trials per strategy, against the target from question 4
- [x] The preview check passes for every type
- [x] Played by Brandon; keep / change / drop logged in the GDD decision log (keep, 2026-12-24)
- [ ] GDD and STATUS updated

## Questions for Brandon (answered 2026-12-23: the recommendation on each)

1. **How many types, and which?** *Recommended: three, as above (Business software as the default, Developer tools, Industry software).* A security product and consumer SaaS were also on your list.
2. **How deep does a type go?** Starting numbers only is a smaller build, but the sweep shows it only makes the game easier or harder. *Recommended: starting numbers plus track-return multipliers, so a type changes which strategy fits.*
3. **The Sales rule.** AGENTS.md says not to nerf the Sales bookings term directly. Developer tools would give a Sales point a lower return, in that type only; the default is untouched. *Recommended: allowed for non-default types, and the rule reworded to say it protects the default.* **Answered 2026-12-23 (Brandon): yes, a type may change what a Sales point returns.** The default type's Sales term stays as it is.
4. **What is "balanced" for a type?** *Recommended: the type's natural strategy lands in the 30–50% win band, and no strategy sits above about 65% (where Sales-led and Balanced are today).* The alternative is to let a type be plainly harder and label it so.
5. **One gate for every type?** *Recommended: yes, the same four bars.* It keeps the gate's grounding in real benchmarks and makes types comparable.
6. **How much does the picker reveal?** *Recommended: pros and cons in words, no numbers, with the default preselected for a first game.* Numbers on the cards would invite picking by spreadsheet before the player knows what the numbers mean.
7. **The names:** "Business software", "Developer tools", "Industry software". Edit freely.

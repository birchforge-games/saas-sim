# The persuasion minigame: scoping pass

**Status: Decided and built** (2026-12-24). **Kept** (Brandon, 2026-12-26) and merged to `main` (#9). Brandon's feedback on it: he had hoped for more of a minigame format of interaction than a set of menu choices, and the whole game needs an art design pass (how it looks as well as plays, with the popular Simulator games as a baseline, in the tongue-in-cheek direction); the next minigames wait on that session. Brandon took the recommendation on every question at the end and approved the lines as drafted (2026-12-24). What was built and how it tested: "As built" below. Drafted 2026-12-24 for Milestone 5's second experiment ([2026-12-23-resume-plan.md](2026-12-23-resume-plan.md), Step 2b; the idea: [2026-12-21-simulation-vision.md](2026-12-21-simulation-vision.md) §3). Nothing is built.

## What this has to do

Brandon's idea: minigames on the events the game already scripts, to keep the player engaged between quarters. This is the first one, on the customer-escalation firedrill (`churn_risk_call`): a speech/persuasion game where the player reads the customer and picks approaches to win them back. Played for laughs, with its own mechanic.

It is a test of one question: **is a firedrill more fun to play than to pick?** If yes, the puzzle (product bugs) and the reflex game (security breaches) follow. If no, it comes out and the events stay as choices.

Three bars it should clear:
- **Quick.** A firedrill is a 5-second choice today. The whole game targets 20–30 minutes.
- **No new balance surface.** Its results are the event's existing outcomes.
- **The harness still runs headless,** and the pinned default game doesn't move.

## The event today

"A major customer is on the line, threatening to churn." Three choices:

| Choice | Outcome |
|---|---|
| Founder jumps on the call | Cash −$15K, NPS +2. Always saves the account. |
| Hand it to Customer Success | Customer Success at level 3 or more: NPS +3, no cost. Otherwise the account is lost: MRR −3%, NPS −5. |
| Let it go | MRR −3%, NPS −3. |

(Industry software loses 6% of MRR instead of 3%.)

So the event already has three tiers of result: **won back clean** (NPS +3), **saved with a concession** (−$15K, NPS +2), and **lost** (MRR −3%, NPS −3 or −5).

## What the harness says is at stake

Measured 2026-12-24 (`both` mode, 200 trials per strategy, seed 1): the founder's call forced to each tier every time it comes up, with everything else unchanged.

| Company type | Event appears in | Wins if every call is won clean | ...saved with a concession (today) | ...lost |
|---|---|---|---|---|
| Business software | 29–34% of games | 65 / 29 / 31 / 68% | 65 / 28 / 30 / 68% | 65 / 26 / 30 / 66% |
| Industry software | 50–51% of games | 38 / 29 / 43 / 37% | 33 / 28 / 43 / 37% | 30 / 21 / 36 / 30% |

(Win rates are Sales-led / Product-led / CS-led / Balanced.)

What that shows:

1. **In the default game the outcome barely matters:** 0 to 3 points of win rate between winning every call and losing every call. The minigame can't unbalance the default, and it also can't be the reason a player wins.
2. **In Industry software it matters:** about 7 points between the best and worst result, and the event comes up in half of games. That type is where skill at the call would be felt.
3. **Most players won't see it in a given game.** In the default it appears in about one game in three. As an engagement feature that is thin; as a first test it means a playtest needs a way to trigger it on demand.

## Proposed: "Read the room"

A turn-based conversation, three exchanges long, about 30–45 seconds. No timer.

**The setup.** The customer is one of a few temperaments, picked at random and not shown: for example the Bean Counter (cares about price), the Burned Engineer (cares about reliability), the Ignored VIP (cares about attention) and the Shopper (already has a competitor's quote in hand). Each exchange, the customer says a line that hints at what they care about.

**The play.** The player answers each line with one of four approaches, the same four every time: **Apologize**, **Promise**, **Discount**, **Joke**. Each temperament loves one, tolerates one, shrugs at one and hates one. A patience bar moves with each answer, and the customer's reply says how it landed.

**The laughs** come from the lines: the customer's complaints, and what a badly chosen approach gets back (a joke to the Bean Counter; a discount to someone who only wanted a call returned). This is where the cheeky SaaS flavor text gets its first outing (GDD §9).

**The result** is where the patience bar ends, mapped onto the three tiers the event already has:

| Patience at the end | Result | Outcome |
|---|---|---|
| High | Won back clean | NPS +3 |
| Middle | Saved with a concession | Cash −$15K, NPS +2 (today's result for this choice) |
| Empty | Lost | MRR −3% (6% in Industry software), NPS −3 |

A Discount always costs a small concession even when it works, so "discount every time" isn't a free win.

**Why this mechanic.** It is deduction from tells, not timing: it works on a phone, it has no real-time pressure to clash with the planned reflex game, and it is the same skill the game is about (reading a situation and choosing). It borrows the idea of reading a face and choosing an approach, and nothing else, from the game that inspired it.

## The lines (draft for Brandon's edit)

Question 7's answer: lines first. Everything in this section is copy to edit freely; the build waits on it. One change from the sketch above: the fourth temperament is the **Old Friend** instead of the Shopper, so that each approach is loved by exactly one customer and hated by exactly one.

### How the scoring works

- Patience starts at 3. An approach the customer **loves** is +2, **tolerates** +1, **shrugs at** 0, **hates** −2.
- **Repeating an approach** counts one step worse each time (loves, then tolerates, then shrugs), so finding the right one isn't the whole game.
- **Discount** costs $5K each time it's used, whether or not it lands.
- After three exchanges: 6 or more is **won back clean** (7 in the first draft, which no answer without a repeat could reach); 1 to 6 is **saved with a concession**; 0 or less at any point is **lost**, and the call ends there.
- So a clean win needs no hated approach and at least one loved one. One hated approach can still be saved; two lose the account.

These numbers are a starting point for the harness, like every other constant in the game.

### The four approaches (the buttons)

| Approach | Line under the button |
|---|---|
| **Apologize** | Own it. No excuses. |
| **Promise** | Commit to a fix, with a date. |
| **Discount** | Take something off the bill. It costs you either way. |
| **Joke** | Lighten the mood. Risky. |

### The Bean Counter
Loves Discount · tolerates Promise · shrugs at Apologize · hates Joke

What they say (one per exchange):
1. "I've got your invoice open in one tab and your competitor's in another. Guess which tab is smaller."
2. "My CFO asked what your product does. I said 'costs money.' She didn't laugh either."
3. "Renewal is in nine days. I have a spreadsheet, and you are row 14."

What they answer:
- Discount: "Now we're speaking my language. It's a small language. Mostly numbers."
- Promise: "A roadmap. Fine. Put a date on it and I'll put it in the spreadsheet."
- Apologize: "Noted. Apologies don't have a cell format."
- Joke: "Was that a joke? I'll file it under 'waste.'"

Customer Success briefing (level 3+): "Your CS lead slides you a note: 'It's price. It is only ever price.'"

### The Burned Engineer
Loves Promise · tolerates Discount · shrugs at Joke · hates Apologize

What they say:
1. "Your status page said 'all systems operational.' I read that on my phone, in the dark, at 3 a.m."
2. "I wrote a script to work around your API. The script now has its own on-call rotation."
3. "I don't want to switch vendors. I want to stop explaining you in standup."

What they answer:
- Promise: "A root cause and a date? ...Go on."
- Discount: "A service credit. Sure. Cheaper downtime is still downtime, but sure."
- Joke: "Ha. I'd laugh, but the laugh would time out."
- Apologize: "'We're sorry for any inconvenience.' I have a mail filter for that sentence."

Customer Success briefing: "Your CS lead slides you a note: 'Don't say sorry. Say when it's fixed.'"

### The Ignored VIP
Loves Apologize · tolerates Promise · shrugs at Joke · hates Discount

What they say:
1. "Do you know how long my last ticket sat? I do. I named it. Its name is Gerald."
2. "We were your fourth customer. I still have the launch t-shirt. It no longer fits, emotionally."
3. "Your competitor's CEO texted me happy birthday. My birthday is in March. Still."

What they answer:
- Apologize: "...Thank you. That's all I wanted. That, and Gerald closed."
- Promise: "A named contact. All right. I'll believe it when they pick up."
- Joke: "Cute. Gerald isn't laughing."
- Discount: "You think this is about money? I'm insulted. And now it's also slightly about money."

Customer Success briefing: "Your CS lead slides you a note: 'Nobody has said sorry to this person since launch.'"

### The Old Friend
Loves Joke · tolerates Apologize · shrugs at Discount · hates Promise

What they say:
1. "Remember when it was just you answering support at midnight, with typos? I miss the typos."
2. "Every call now, somebody shares a slide that says 'synergy.' You used to be fun."
3. "I told my boss you were the scrappy ones. Yesterday your chatbot asked me to rate my 'journey.'"

What they answer:
- Joke: "There you are. I was starting to think they'd replaced you with a slide deck."
- Apologize: "It's fine. Just be a person about it."
- Discount: "I don't need a coupon. I need the old you. But okay."
- Promise: "You promised last time. I kept the email. It had a typo. I treasured it."

Customer Success briefing: "Your CS lead slides you a note: 'They liked us better when we were funny.'"

### The endings

| Result | Line |
|---|---|
| Won back clean | "They renewed. No concession, and a slightly better story to tell at the next board meeting." |
| Saved with a concession | "They're staying. It cost you a pricing concession and a little dignity." |
| Lost | "They thanked you for your time. It was the bad kind of thank you." |

## As built (2026-12-24)

In `index.html`: `CONFIG.persuasion` (the scoring), the copy tables (`PERSUASION_APPROACHES`, `PERSUASION_TEMPERAMENTS`, `PERSUASION_ENDINGS`), and the screen, drawn in the firedrill modal. The first choice on the churn-risk firedrill is now "Take the call yourself"; the other two are untouched.

- **Play it on demand:** open the game with `?firedrill=churn_risk_call` in the URL and the event fires in quarter 1.
- **A third random stream** (`rng.minigame`) picks the customer, so the other two streams and every replay are unchanged.
- **One change to the scoring:** a clean win is at 6 patience, not 7. At 7, the only way to win clean was loved, loved again, tolerated; at 6, loved + tolerated + shrugged-at also does it, which matches the rule "no hated approach and at least one loved one".
- **Small copy added in the build:** the label over each reply ("You apologize. They say:"), the "Hang up" button, the patience bar's caption, and the note when an approach is repeated.
- **Harness:** called directly, the choice keeps its old fixed result, so the pinned default game is unchanged. `-Call best|worst|random` makes the founder always take the call and play it that way. A ninth check plays every one of the 64 answer sequences for each customer: all end validly, and each customer can be both won clean and lost.

**Results** (`both`, 200 trials per strategy, seed 1; wins for Sales-led / Product-led / CS-led / Balanced):

| Company type | Minigame off (as before) | Every call played perfectly | Random answers | Every call played as badly as possible |
|---|---|---|---|---|
| Business software | 64 / 28 / 30 / 67% | 65 / 28 / 31 / 68% | 65 / 29 / 30 / 68% | 64 / 26 / 30 / 66% |
| Industry software | 32 / 25 / 40 / 35% | 36 / 28 / 42 / 36% | 33 / 27 / 41 / 36% | 29 / 20 / 36 / 30% |

- **The balance holds:** at most 2 points either way in the default game, and 4 to 8 points between perfect and worst play in Industry software, as the measurement predicted.
- **Random answers** win clean 28% of the time, save with a concession 55% and lose 17% (1,263 calls across both types). Button-mashing is roughly as good as the old fixed choice; reading the customer is better.
- For each customer, of the 64 possible answer sequences, 16 win clean, 36 save with a concession and 12 lose.

Checked in a browser: a full call against the Ignored VIP (Apologize, Promise, Joke) won clean, logged as "Take the call yourself (the Ignored VIP: won back clean)", NPS +3, and the quarter carried on; no console errors. Not checked: a real phone width.

## How it fits the event

- **It replaces one choice, not the event.** "Founder jumps on the call" becomes "Take the call yourself" and opens the minigame. "Hand it to Customer Success" and "Let it go" stay exactly as they are. Skipping the minigame is therefore built in: pick another option.
- **Customer Success still matters.** A Customer Success level of 3 or more gives a head start: the customer's temperament is named up front ("Your CS lead briefs you: he only cares about price"). That keeps the rule that a Strength changes what's available in a firedrill (GDD §1) without making the minigame pointless for a strong CS team.
- **The log and the review** show the result the same way as any firedrill choice.

## How it would be built

Single file, plain HTML/CSS/JS, in the firedrill modal.

- `showFiredrill()` gains an optional `minigame` on an option; choosing it renders the conversation in the same modal, and the result calls the same resolution path as a choice.
- Content is a small table: about 4 temperaments × 3 lines each, plus the replies for each approach. All original.
- **Randomness:** the temperament and lines draw from a new third seeded stream (`rng.minigame`), so the two existing streams and every replay stay as they are.
- **Harness:** `resolveFiredrill(0)` called directly (as the harness does) keeps today's fixed result for that choice, so the pinned default game and every existing number are unchanged. A new harness option plays the call at a set skill (always best, always worst, random picks) and reports the win rates, as in the table above.
- **A way to trigger it for a playtest:** a URL flag (`?firedrill=churn_risk_call`) that forces the event in quarter 1. Dev only.

## Out of scope

- The bug puzzle and the security reflex game (they wait on this one's verdict).
- Minigames scaling with event tiers (with event tiering).
- Raising how often `churn_risk_call` fires.
- Voice, art or animation beyond the patience bar and text.
- Any change to the other two choices or to the event's numbers.

## Done when

- [x] Brandon answers the questions below (2026-12-24: the recommendation on each)
- [x] Brandon edits or approves the lines (approved as drafted, 2026-12-24)
- [x] Built for `churn_risk_call` only; the harness passes with the default game still pinned
- [x] The harness reports win rates at best, worst and random play for each company type
- [x] Played by Brandon (forced with the URL flag); keep / change / drop logged in the GDD decision log (keep, 2026-12-26)
- [ ] GDD and STATUS updated

## Questions for Brandon (answered 2026-12-24: the recommendation on each)

1. **The mechanic.** *Recommended: "Read the room" as above: three exchanges, four approaches, a hidden temperament with tells, no timer.* The alternative closest to your reference is a rotating wheel with timing; I'd keep timing for the security-breach game so the three minigames feel different.
2. **Replace one choice or the whole event?** *Recommended: one choice ("Take the call yourself"), so the other two are the skip.* Replacing the whole event would make every player play it every time it fires.
3. **Can the minigame beat today's result?** Today the founder's call always costs $15K. *Recommended: yes, a clean win costs nothing, and a bad call can lose the account.* The harness says this moves default win rates by at most 3 points.
4. **What does Customer Success do?** *Recommended: at level 3 or more, the temperament is named up front.* The alternative is extra patience.
5. **Length.** *Recommended: three exchanges, about 30–45 seconds.* The event shows in about a third of default games, so it adds little to the 20–30 minute target.
6. **How often it's seen.** It appears in about one default game in three, and half of Industry software games. *Recommended: leave the frequency alone for this test and use the URL flag to playtest; revisit with event tiering.*
7. **The tone and the names** (Bean Counter, Burned Engineer, Ignored VIP, Shopper; Apologize, Promise, Discount, Joke). I'd draft the full lines for your edit before building. *Recommended: yes, lines first.*

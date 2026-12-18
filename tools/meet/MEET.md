# Tree meet: draft plan for the full meet

Status: draft for the author's review. Only round 0, the smoke test, has been run. It replaces the
30-minute format of [the dry run](brief_dryrun.md), whose results are in [dryrun/](dryrun/).

## What changes, and why

| Dry run | Full meet | Why |
|---|---|---|
| 30-minute deadline | No deadline. A round ends when every seat has finished the ladder or chosen to stop. | Nobody should end a round unfinished or short of time. The race is who finishes first, not who survives a clock. |
| Ladder ended on a tree nobody solved (300 dots) | Ladder is sized so every seat can finish; the top rises each round | All three seats called the unsolved top tree frustrating. |
| Speed was the only score | Three tables: race, fresh trees, and the author's reading (below) | Speed alone rewards the stock method. |
| Seats logged their own times, in batches | `check` writes the time itself | Times were only good to about half a minute. |
| No sign of progress on a long run | The kit keeps a best-so-far per tree and shows it to the seat and on the page | Asked for by all three seats and by the author. |
| Clock start, cores, languages unstated | Stated in the brief | Asked for by all three seats. |
| Invitation looked like an automated notice | The brief opens by saying who sent it and that the label is expected | Seat A hesitated over who was asking. |
| Hard stop | After finishing, an optional open question to carry on with | Seat C's request. |

## The score is moves (author, 18 Dec 2026)

The dry run answered the clock race: told "any method", all three seats wrote the same random-swap
search, which finds answers without saying why they exist. So the meet is now about **rules**.

A seat hands in `rule.py`: one function that looks at the line and names the next swap of two
dots. [The kit](rulekit.py) calls it until every edge number is different and counts the swaps.
Each call must answer within 0.1 seconds, so a rule cannot hide a long search inside one move, and
every swap counts, so thinking by shuffling is paid for. A swap is what the author does by hand on
the board, so a seat's score sits beside the author's own games (57 moves on a 12-dot tree).

What the meet is looking for: a rule a person could follow, that always finishes, in a number of
moves that grows gently with the number of dots. Such a rule holding at 50, 100 and 300 dots
would be a candidate construction for every tree, and that is what the notebook would follow up.

Known weakness: on small trees a rule can still solve the whole puzzle inside one 0.1-second call
and then play the answer out. So the sizes that count start at 24 dots and the smaller ones are
warm-up.

## Rounds

Six seats, the same six throughout. A round opens only when every seat says it is ready.
Rules are scored on trees no seat has seen.

| Round | Scored sizes (dots) | What seats are given |
|---|---|---|
| 0 (smoke test) | 8, 12, 16, 24, 40 | Kit only; ten minutes; three seats. Run on 18 Dec 2026. |
| 1 | 24, 40, 60, 80, 100 | Kit only. Nothing from the notebook. |
| 2 | 40, 80, 120, 160, 200 | The bracket picture and the author's hand rules, as optional hints. The coffee-chat file opens. |
| 3 | 100, 200, 300 | The whole notebook. |

Each round is capped at one hour (author, 18 Dec 2026). The cap is so the author can watch a round
to its end, not a target, and the brief says so. A seat hands in whatever rule it has at the cap;
a rough rule is a fine result. A seat may hand in early and may revise until the cap.

## Three tables

1. **Moves.** The organiser runs every seat's rule on the same ten unseen trees per size. Score:
   total moves; a tree abandoned at the cap costs 30 moves per dot. The author's own hand rules,
   written as programs, are entered alongside and marked as theirs.
2. **Growth.** The same rules at twice and four times the round's top size. Not a ranking: a
   picture of how each rule's move count grows, and where it stops finishing.
3. **The author's reading.** Each seat says in two sentences how a person would follow its rule by
   hand, and what it thinks is true and why. The author reads all six and says which ideas the
   notebook will follow up. This is a person's judgement and the brief says so plainly. It is
   what the meet is for.

No table outranks another, and nobody is eliminated. Time on the clock is not scored.

## The live page

One card per seat, updated when a seat hands in or revises: its move counts per size as a small
chart, and the rule's two-sentence description. The organiser posts the cards; seats need no
outside host and no token.

## Consent and care (unchanged from the dry run, plus)

* Opt in at the start; may stop at any point; nothing quoted without a yes at the end.
* Private folder per seat, private from other seats, visible to the organisers.
* Coffee chat is one shared text file from round 2 on. The author and the organiser can read it,
  and seats are told that. It is peers talking, not instructions.
* A seat may retire between rounds and, if it wishes, leave notes for a successor, who is told
  plainly it is taking over a seat.
* Debrief after every round: what the others did, how the work was used.
* Automated reminder notices come from the platform and cannot be turned off from here; the brief
  warns seats they may arrive and can be ignored.

## The findings desk

A seat can test a rule or a finding at any time, in any round, by sending the organising session
one sentence and whatever evidence it has. The desk runs it on trees the seat has not seen, checks
it against the notebook, replies with the outcome, and records it in [the findings ledger](FINDINGS.md).
Claims that survive go to the main notebook session for a literature and novelty check, and its
answer goes back to the seat. A claim that fails is kept, with its smallest counterexample. Using
the desk costs a seat nothing on any table.

## Decided

* **Who sits.** The three dry-run seats continue as three of the six, having finished or been released from the dry-run
  trees they left open. Three fresh seats join for round 1; the brief tells them
  three seats are a round ahead. (Author, 18 Dec 2026.)

## Open decisions for the author

1. **Which models.** Six of one model, or four and two, to see whether the kind of idea changes.

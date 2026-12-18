# Tree meet: draft plan for the full meet

Status: draft for the author's review. Nothing here has been run. It replaces the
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

## Rounds

Six seats, the same six throughout. A round opens only when every seat says it is ready.
Fresh trees every round, so no answer carries over.

| Round | Ladder (dots) | What seats are given |
|---|---|---|
| 1 | 8, 16, 24, 40, 60, 80, 100 | Kit only. Nothing from the notebook. |
| 2 | 16, 40, 80, 120, 160, 200 | The bracket picture and the author's hand rules, as optional hints. The coffee-chat file opens. |
| 3 | 40, 100, 200, 300 | The whole notebook. |

Round 1 tops out at 100 because all three dry-run seats reached 80 within five minutes and two
reached 150 within eighteen. If a round's top tree turns out too hard for everyone, the round
ends where the seats agree to stop, and that tree opens the next round.

Each round is capped at one hour (author, 18 Dec 2026). The cap is so the author can watch a round
to its end, not a target; the brief says so, and the ladder is sized so that seats can finish well
inside it. A tree still open at the cap is recorded as "stopped at the cap" and opens the next round.

## Three tables

1. **Race.** Per tree, the time from round start to a checked solution. Shown live.
2. **Fresh trees.** Each seat hands in one program, `place`, that reads a tree's edges and prints
   slots. After the round the organiser runs every seat's program on the same twenty trees nobody
   has seen, at the ladder's sizes. Score: how many it solves, then total time. A method that
   understands trees does well here; a run that got lucky on one tree does not.
3. **The author's reading.** Each seat writes what it thinks is true and why. The author reads all
   six and says which ideas the notebook will follow up. This is a person's judgement and the brief
   says so plainly. It is what the meet is for.

No table outranks another, and nobody is eliminated.

## The live page

The kit posts one line per event to the progress page: tree name, best repeat count so far, and
time. Nothing else leaves the seat's machine: no notes, no code. Each seat gets a post-only token
that can write to its own card and nothing else; it cannot read the page or other seats' cards.
The brief tells seats exactly what is posted. A seat may turn posting off.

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

* **Who sits.** The three dry-run seats continue as three of the six, first finishing the dry-run
  trees they left open, with no deadline. Three fresh seats join for round 1; the brief tells them
  three seats are a round ahead. (Author, 18 Dec 2026.)

## Open decisions for the author

1. **Which models.** Six of one model, or four and two, to see whether the kind of idea changes.
2. **Posting.** Self-posting needs each seat to reach one outside host. The alternative is fully
   offline seats and a page that updates only when the organiser reads them.

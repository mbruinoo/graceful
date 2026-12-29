# Referee A on ENDS11 (29 Dec 2026)

**Verdict: not passed as written. The walk (step 1) has a gap in its pruning rule. No counterexample to the statement
was found.** Repaired here for all 30 pairs with π = 0; for π = 1 only 3 of 35 pairs are repaired.

## The gap (`walk.cpp`, the dropping of sequences)

The write-up says an accepted earlier sequence with contained sets finishes whatever a later one needs. Two things break this.

1. **A kept sequence can have an extension that the walk does not accept.** That extension's words are then labelled one
   by one (`closes(nk, full)`). A labelling of one word says nothing about the other word, the same extension of a
   dropped sequence, which is never looked at. This happens: in pair (0,5), π = 0, with the writer's settings, sequences
   of 6 letter pairs below a sequence used for dropping are not accepted (e.g. front `djgdgd`, back, inner first,
   `dgdiji`; also `djiddd` / `dgdjdj`). For (0,5), π = 1, with THR=64 there are 367 such sequences.
   "A sequence that cannot yet be finished is never used to drop another" does not cover its accepted ancestors.
2. **`THR=4` makes the sets non-monotone.** The three-pair blocks are tried only when fewer than 4 places were found by
   the shorter ones. So a sequence with larger r1, r2 can get a *smaller* next set than one it contains. THR=64 removes this.

The induction is sound if no sequence used for dropping has any unaccepted stored descendant, and sets are monotone.

## Repair tried (`ends11_A/walkfix.cpp`)

THR=64; after a run, ban every dropping ancestor (4 or more letter pairs) of an unaccepted sequence from dropping, and
rerun until there is none (`bad-coverers 0`).

* π = 0: **30 of 30 pairs CLOSED, refused 0, bad-coverers 0** (`walkfix_pi0.txt`).
* π = 1: with the default R = 5 the pair (0,5) was still not clean after 22 rounds. With `RR=6` (places up to 6 kept for
  the middle) (0,5), (0,6), (0,7) close cleanly (`walkfix_pi1.txt`); (0,8) passed 10 minutes and I stopped. The other
  32 were not run. Probably finishes with more time or a better rule; that is not shown.

## What else was checked

* **Cut.** Conditions read and agree with tool 2; `cut` and `cut48` rerun: 0 open. They do not depend on q beyond 60
  (the smaller of d, q − g must be d ≤ 4). Sound, given step 1 and the base.
* **Base.** Rerun parts 0 and 17 of 32 (183,935 labellings, 0 missed) and all of (4,8) (26,126, 0 missed). The other
  30 parts were not rerun.
* **Whole words.** Writer's `assemble`, seeds 1 and 2: 2,000 right, 0 wrong.
* **My own search** (`own.cpp`: min-conflict swaps, tested from the definition). Every word with 22 to 26 nodes (524
  by two halves' count, each half reporting 524 as the list size) and every D pair: 45,340 built, **0 missed**.
  Random and repetitive words, 27 to 70 nodes: 26 cases it did not find were all built by the writer's construction and
  passed my own test. Control that must fail (`cacacac`, places 2 and 4): none found. 27 to 30 nodes not exhaustive.
* **Threshold.** Every word with 22 or more nodes has at least 10 nodes on each side (checked). OK.
* **Statement.** Matches the proof's reduction p ≤ q, p ≤ 4; no parity exclusions met.

## Small point

The walk has **65** pairs, not 39 (count the loop in `run.sh`; its last line also says "of 39").

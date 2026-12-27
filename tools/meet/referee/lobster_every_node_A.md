# Referee A: every node of a lobster, away from the extremes (row 345, 27 Dec 2026)

**Verdict: stands with repairs.** Both repairs are wording; no statement and no number changes. I found no counterexample to the Cut lemma, the Rules, Lemma W, Theorem 1 or Theorem 2, and I found no gap in the hand arguments of §2, §3, §5 and §6. Under test: [`lobster_every_node_27dec.md`](../../../notes/proofs/lobster_every_node_27dec.md). The argument was not too subtle for this pass.

## Repairs
1. **§2 "Free outer ends" against §5 "Pairs".** §5 says "X1 and Y have free outer ends". X1 (and Y) are proper parts of a side. Such a piece can be tied and stiff at the outer end although the side is not stiff (the break lies nearer to v), so the paragraph does not apply: its "reaching into the rest above" must mean covering the whole rest. The conclusion is still right, because the Cut lemma's *good* already contains the choice of the outer end. Say that in §5 (as §3 does), and say "covering the whole rest" in §2.
2. **Cut lemma, a hypothesis that is only implied.** Where M begins, its middle letters must include the letters h + 1, h + 2 (first letter of M + k₀ at most h + 1). "Any of several given letters inside the part left out" does not say this; the proof's "tied gives the pattern" needs it. Both uses satisfy it (§3: M begins at letter 1, h = 3; §5: B and three more letters fit in the part left out). My tests assume it.

## Weakest point
Theorem 2, row a, piece Y is exactly tight: Y_R ≥ N₁ + 296 − 7 = N₁ + 289, and the need is X̂_O + 19 ≤ N₁ + 289. I re-derived it and it holds. It rests on κ ≥ −7 (Lemma W), κ ≤ 5, and at most 15 nodes of B̂ on one side. Any widening of a window there breaks the row, though the constants could simply be moved.

## Size bounds and Corollaries (re-derived by hand)
(∗), the 24 and 400 nodes per side, the bounds of tools A and B (t ≥ 3·22 + 5 = 71 is tight), the seven groups of cuts, rows b, a, G, the eight cut equations of the table against the Stacking Lemma, h ≤ 23, the direction of "stiff after 23 includes stiff after 3": all correct. In row G the line "needed Y_R ≥ 522" is 526 when δ is 5 or 6; the text says so under "Pairs" and there is room (Y_R ≥ 1,383). Corollary 1 (range of the larger distance, 71 to R − 72), Corollary 2, and the sizes 428, 641, 3,601: correct.

**Statement D** is quoted correctly (n ≥ 22, exceptions of 22 and 25 nodes, pairs, "counted from the top" too). I did not re-check D.

## My programs ([`work_every_node_A/`](work_every_node_A/), `run.sh`), written before I opened `check_lobster_every/`

| what | how much | result |
|---|---|---|
| Rules 1, 2, 3 against the count with forced nodes, on the whole tree | all class-D pieces of 7 to 11 letters; at 11: 120,123,176 pairs, 91,704 excluded | 0 wrong |
| Cut lemma: union over all begins and asked values of the bad cuts of one parity | **all** side words of 10 to 15 letters (15: 913 million), pieces of 5 letters or more, 6 nodes or more a side | at most **2** bad (3 allowed) |
| the same, long sides: regular stretches with up to 2 changed letters, 20 to 40 letters, 3, 5, 23 left out | about 62 million non-stiff sides (random, not all) | at most 2 |
| Lemma W by my own search, contexts read outward | all 5 places of v off the spine | every context closes; 0 open |
| Theorem 1 literally (tools A, B), whole labelling tested; 73 or more nodes a side, t = 71, 72, R − 72, middle | 61,794 requests | 0 failed |
| just below: 72 nodes and t ≥ 70; 60 and 60 (same program) | 11,429 and 10,207 | 0 failed |
| Theorem 2 literally, windows from my search, whole labelling tested; sides from 1,200 nodes (n about 7,500 up), t = 1800, R − 1801, both sides of the N₁ = 157 switch | 2,261: rows b 427, a 1,214, G 620; v a leaf 701, a leg node 836, forked 724 | 0 failed |

* **Words whose tools fail that "stiff" does not exclude:** none found (the two Cut lemma rows and the end-to-end runs).
* **Not tested:** stiff sides (skipped everywhere, so I say nothing on whether the exclusion is needed). Theorem 2's exact "1,200 each side" goes with a long other side, since R ≥ 3,601 is needed.
* A first pass of my Rules test showed 58 failures of Rule 1; all had the far end on an extreme place of a tiny side, outside the hypothesis.
* My labeller gave up on some all-3 pieces until it was allowed to cut off longer pieces (4 letters of 3 give only q = 7 − p). No failure was left after that.

## Machine-only
* Statement D (computer-assisted, as stated).
* Lemma W (writer: two programs; mine is a third, independent one).
* The rest is by hand. My Cut lemma runs are tests only.

## The writer's checks
Run after my programs: `run.sh` reproduces 0 open, 0 wrong, 0 failed, at most 2 of four cuts bad, and the one builder give-up (149 of 150).

## What I read; what is not independent
* Read: the brief, the write-up, Statement D's file, `check_lobster_every/run.sh`. Not read: the writer's sources, `inner_25dec.md`, `new_trees_B_26dec.md`, the literature.
* Not independent: I took the method, the piece orders and the tables of rows from the write-up; my labeller builds long pieces with D's two tools (cut and block) in my own code. Every labelling is tested from the definition, so the builder cannot give a false pass.
* No literature check of novelty.

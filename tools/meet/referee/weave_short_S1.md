# Referee S1: Theorem 9 (WEAVE_SHORT.md), the machine part. 31 Dec 2026

Own programs, written from the text, in `work_weave_short/S1/`. I did not read or run `weave_short*.py`. After my counts differed I read the output file `weave_short_auto.out`.

## Verdict
* **Lemma 10 holds** by my check, but **item 1's count and item 3 are not reproduced** and need rewording (below).
* **Lemma 11 passes** an end-to-end test with its own final check.
* **One wrong sentence in section 4** ("the shares change by little (w large)"), with an easy repair.

## 1. Lemma 10 (`lem10.py`, `items.py`, `greedy.py`, `brute.py`, `item4.py`)
* The first half (the change of sums) is right.
* The digit step agrees with brute force over all x1 and directions on 3 digits (150 random a, b, h).
* Item 1: 192 states, 11,108 (set, phase) pairs, none empty. **Agrees.**
* Item 1, "54 smallest sets": **I get 64.** 112 distinct sets occur behind a marked digit; their inclusion-minimal ones number 64 (sizes 2 and 3), stable from the second window on. A family of 54 reachable sets cannot be contained in all 112.
* Item 2: **holds.** 14,148 = 54 x 262; with the 64 sets, 16,768 cases, none fails. All five free digits followed exactly from every set: no failure. The top digits of a, b, h are over-approximated (262 triples). "Contains one of them is enough" is right, since the image of a set grows with the set, *provided the family really covers every set*.
* Item 3: **with "from each of the smallest sets ... still contains one", I get 0 good windows for a = 111, not 43** (also 0 with only the size-2 sets). Each window fails at every one of the 64 sets. So the 43 is unsupported as written. My guess, not checked against the writer's code: the list of 54 is incomplete.
* Also, the initial set contains none of the smallest sets, so the first window cannot be counted (harmless).
* Item 4: **holds**, both cases (`item4.py`).

### A simpler and stronger replacement (please adopt, or show where the 54 come from)
Single states suffice; no sets and no look-ahead. Let W2 be the **8 states with all four carries 0** (borrows arbitrary). There is a set W0 of 72 states (and W1 of 72) such that, for every digit of (a, b, h): a free digit leads from W0 into W1, a free digit from W1 into W2, and a marked digit from W2 into W0. Each step needs only the current digit. The start state is in W0.
* End: from any state of W0 even **two** free digits with the top ranges reach the goal (18,864 cases, none fails).
* Separation: call a window good if from *every state of W0* each of the 16 demands can be met, ending in W0. Good windows: **454 of 729** for a = 111 (13,704 of all 19,683 windows). So item 3 and the separation argument go through, with more room.
* By hand: at a marked digit in a state of W2 all three digits of x1 are legal, and each demand forbids exactly one of them. But in 64 of the 216 (state, digit) cells only one of the three leads back into W0, so this is **not** a hand proof. What remains for the machine is a table of (72+72+8) x 27 cells, which is much smaller than the set automaton.

## 2. Lemma 11 end to end (`l11.py`, `t1.py`, `t2.py`, `big.py`)
Built: three base stages with mark-dependent directions, all moves of section 4, Lemma 10' (chains of intermediates, ordering, **the small extra pairs**, g1), and Lemma 10 solved by the W walk above.
Checked at the end, separately: removed edges are base edges; sums per stage exact; degrees at every changed or special node as in the table; graph followed through the three stages and the fan arcs y ~ w-2-y (taken from the text): no cycle, one whole cluster per piece with all its edges, one strand per long stretch at the right node, all other components paths with two strands.

k = 65, c = 7, **48 of 48** (12 case/side pairs, 4 seeds): two leaves only (both colourings); all clusters on one side; beta = 0, 1, 2, 3, 5; X all of degree 2 with beta = 1 (and beta = 0), also with 20-edge legs; clusters with out(D) = 2; short stretches of 19, 20, 21 edges. Up to 88 cluster nodes and about 80,000 changed edges. No separation retries.

**Degree 1001** (991 long stretches and 10 short legs at one node, 990 further leaves), k = 95 (chosen so that about 10^6 marks stay distinct), c = 14: both colourings **pass** (beta = 0 and 990; about 1.0 and 1.4 million changed edges).

## 3. Finding: the interval 3^(k-7)
The interval w/3^7 is a fixed share of w. The computed leaf absorbs (deg-2) = 999 times the jitter of the branch node, about +-0.23 w. **A larger w does not help.** With c = 7 one of my two full runs stopped with a position out of range; a small simulation (`drift.py`) puts the computed leaf out of its range in about a third of draws; with c = 10 or 14, never in 2,000.
This does not break the existence argument: for a fixed F the good event has probability bounded below independently of w. But the sentence should say so, or better: **intervals of length 3^(k-c), c depending only on F** (large enough that all drifts are small). Then "all but the seven highest digits" in Lemma 10' and the general-position text becomes "all but the c highest", which changes nothing as t grows.

## Not checked
The probability and independence argument of Lemma 10' and the general-position claim (the other referee's part); the fan's own arc structure; section 5; a whole tree.

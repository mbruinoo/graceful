# One big pile, 0 on a named node: a coarse scan (1 January 2027 UTC)

**Result.** No counterexample to Van Bussel's conjecture. Take a pile of k leaves at a node p and at most 7 other nodes, and name a node v other than p. **The only cases where v cannot carry 0 are the known ones**: D(k,b) at its middle and the far end of a bare path hung there ([README §15](../README.md), b = 1 to 5, in the classes of k where the divisor rule fails). Every other (rest, v, k) searched has a labelling: **Observation**, rests of up to 7 nodes, every k = 1 to 40, and k = 100, 101, 1000, 1001. So "from which k on" is k ≥ 1 at every size of rest. The pile's own leaves are covered too: p carries 0 at every k searched, and a leaf carries 0 when p does after the leaf is deleted (README §15, leaf peel).

![a caterpillar with a pile at p and v next to p: v on 0, p on the top number, one leaf near the middle, for 13 and 14 edges](../figures/zero_anywhere_scan.png)

N = top number = number of edges = (nodes in the rest) + k.

| what | status |
|---|---|
| **1.** No failure outside the exceptions (above) | **Observation**, bounds above; counts for rests of up to 4 nodes agree with a second search at k ≤ 25, 20, 13 for rests of 2, 3, 4 nodes |
| **2.** One pattern for all large k, each number a constant or N minus a constant: 656 of the 663 pairs (rest, v) that are never excepted | **Observation**, each pattern rebuilt at k = 30 to 60, 100, 101, 999 to 1002 |
| **3.** The other 7 have one pattern for N odd and one for N even, with a number near N/2 | **Observation**, each rebuilt at 12 values of N, two of them large |
| **4.** p on the top number needs v next to p (the edge of length N joins 0 and N) | by that one line |
| **5.** v next to p, rests of up to 5 nodes: 18 of 21 have p on N at both k = 40 and 41 | **Observation**, whole search at those two k |

## 1. How the search goes

Put p on x. The pile takes all numbers the rest leaves free, and its lengths are their distances from x. Write t for the distance from x to the nearer end, 0 or N. Each length l up to t occurs at two numbers, x − l and x + l; each length above N − t at none; the others at one. So the pile fits exactly when, for every length l:

> (nodes of the rest other than p at distance l from x) − (edges of the rest of length l) = 1 if l ≤ t, −1 if l > N − t, and 0 otherwise.

The two sides add up to 0, and t is at most the number of nodes of the rest. So **p is always within 7 of an end**, and only the rest has to be searched. Every labelling found was then rebuilt as a whole tree and checked (113,778 rebuilds, none wrong).

## 2. The exceptions met

15 shapes, all D(k,b) with b = 1 to 5, alone or with a bare path of L edges at the middle (b + 2 + L ≤ 7). They fail at k ≥ 10 as the rule says (for b = 1: when N is divisible by neither 3 nor 4). For rests of up to 6 nodes this was searched exhaustively for k ≤ 40, for rests of 7 for k ≤ 20; beyond that the excepted pairs were skipped, since README §15 has them as Proved.

## 3. Patterns

The seven pairs of item 3 (rest written as the parents of nodes 1, 2, …, with 0 for p; numbers listed for p, then nodes 1, 2, …):

| rest | v | N odd | N even |
|---|---|---|---|
| 0,1,2,3,3 | 1 | N 0 N−1 1 2 (N+1)/2 | N 0 N−2 2 4 (N+2)/2 |
| 0,1,1,3,4,4 | 2 | 1 N 0 3 N−2 (N−1)/2 N−4 | 1 N 0 2 N−1 N/2 N−2 |
| 0,1,2,1,4,5,5 | 3 | N−1 1 N 0 N−2 2 3 (N+1)/2 | N−1 1 N 0 N−3 3 5 (N+2)/2 |
| 0,1,2,3,1,5,5 | 3 | N−2 1 N−1 0 N (N−1)/2 (N+13)/2 N−9 | N−2 1 N 0 (N−4)/2 N−1 (N−2)/2 N/2 |
| 0,1,2,2,2,5,5 | 1 | N 0 N−1 1 2 3 4 (N+3)/2 | N 0 N−2 2 N−1 4 6 (N+4)/2 |
| 0,1,2,3,3,3,3 | 1 | N 0 N−1 1 2 3 (N+1)/2 N−2 | N 0 N−2 2 3 4 (N+2)/2 N−1 |
| 0,1,2,3,3,5,5 | 1 | N 0 N−1 1 2 (N+1)/2 (N+17)/2 N−8 | N 0 N−2 N−1 3 2 4 (N+2)/2 |

For these seven, no labelling at k = 40 has all its numbers within 12 of 0 or N. The first is the caterpillar in the picture. **So a proof that looks only for numbers near the two ends cannot cover every tree.**

The three pairs of item 5 that miss p on N at one of k = 40, 41: rests 0,1 (v = 1), 0,1,1,1 (v = 1), 0,1,0,3,3 (v = 1).

**Rests of 2 to 4 nodes.** A rest of 1 node is a leaf at p, so part of the pile. The last column counts labellings at k = 10, 11, 20, 21, 40 (leaves of the pile and identical branches not told apart; for v = p, with p on 0 only). The counts are constant, alternate with N, or grow with k; for v = p they grow fastest.

| rest | v | one labelling for all large k: p, then nodes 1, 2, … | how many |
|---|---|---|---|
| 0,1 | p | 0 2 1 | 6, 6, 11, 11, 21 |
| 0,1 | 1 | N-1 0 N | 2, 1, 2, 1, 2 |
| 0,1 | 2 | 1 N 0 | 1, 1, 1, 1, 1 |
| 0,1,1 | p | 0 N 1 N-1 | 36, 42, 121, 132, 441 |
| 0,1,1 | 1 | N 0 1 N-1 | 8, 7, 13, 12, 23 |
| 0,1,1 | 2 | 2 N 0 1 | 2, 1, 2, 1, 2 |
| 0,1,2 | p | 0 3 1 2 | 7, 7, 12, 14, 24 |
| 0,1,2 | 1 | excepted for some k: none | 0, 0, 0, 2, 0 |
| 0,1,2 | 2 | 1 N-1 0 N | 1, 1, 1, 1, 1 |
| 0,1,2 | 3 | N-1 1 N 0 | 1, 1, 1, 1, 1 |
| 0,1,0,3 | p | 0 N-2 N-1 N 1 | 56, 62, 184, 196, 668 |
| 0,1,0,3 | 1 | N 0 N-1 2 1 | 18, 12, 31, 23, 62 |
| 0,1,0,3 | 2 | 1 N 0 3 2 | 6, 6, 11, 11, 21 |
| 0,1,1,1 | p | 0 4 1 2 3 | 21, 21, 66, 66, 231 |
| 0,1,1,1 | 1 | N-1 0 1 N-2 N | 14, 7, 24, 12, 44 |
| 0,1,1,1 | 2 | 1 N 0 2 N-1 | 8, 7, 13, 12, 23 |
| 0,1,1,3 | p | 0 N N-2 2 1 | 40, 46, 128, 140, 455 |
| 0,1,1,3 | 1 | N 0 2 N-2 N-1 | 9, 8, 14, 16, 24 |
| 0,1,1,3 | 2 | excepted for some k: none | 0, 0, 0, 2, 0 |
| 0,1,2,1 | 2 | N-1 N 0 N-2 1 | 5, 3, 5, 3, 5 |
| 0,1,1,3 | 4 | N-2 1 N-1 N 0 | 2, 1, 2, 1, 2 |
| 0,1,2,2 | p | 0 4 1 2 3 | 14, 14, 40, 40, 128 |
| 0,1,2,2 | 1 | excepted for some k: none | 3, 0, 7, 0, 11 |
| 0,1,2,2 | 2 | 1 N-2 0 N-1 N | 1, 1, 1, 1, 1 |
| 0,1,2,2 | 3 | N-1 2 N 0 1 | 1, 1, 1, 1, 1 |
| 0,1,2,3 | p | 0 N 1 N-1 N-2 | 45, 53, 139, 153, 476 |
| 0,1,2,3 | 1 | N 0 N-1 1 2 | 7, 9, 13, 15, 22 |
| 0,1,2,3 | 2 | N-1 N-2 0 N 1 | 3, 4, 3, 4, 3 |
| 0,1,2,3 | 3 | 1 2 N 0 N-1 | 3, 4, 3, 4, 3 |
| 0,1,2,3 | 4 | 2 N-1 1 N 0 | 1, 1, 1, 1, 1 |

## Words

| handle | plain meaning | example |
|---|---|---|
| pile, k | k leaves at one node p | blue in the picture, k = 8 and 9 |
| rest | the tree without the pile; its size is counted without p | orange and black: 5 nodes |
| (rest, v) | a rest together with the node that gets 0 | the picture's v is next to p |
| excepted | D(k,b) at its middle, or the far end of a bare path hung there, with the divisor rule failing | 0,1,2 with v = 1 is D(k,1) |
| D(a,b) | a node joined to the middles of two stars with a and b leaves | |

## Programs

[`src/glue/zero_scan`](../src/glue/zero_scan): `sh run.sh DIR` (DIR outside the repository; one thread, about 10 minutes). `scan.cpp` (the search), `verify.py` (rebuilds every labelling), `check.py` (second search), `report.py`, `patterns.py`, `residues.py`, `tables.py`. Figure: `src/figs/zero_anywhere_scan.py`.

## Guess (written before any run)

1. At k ≥ 10 the only failures are D(k,b) at its middle (b = 1..5, in classes of m = k+b+2 given by the divisor rule) and the far end of a bare path hung there. Nothing else.
2. Everything else works from small k, about k ≥ 6 or less.
3. Most (rest, v) have one pattern for all large k with p on the top number; a few need p elsewhere near an end, and the neighbours of D(a,b) may need more than one pattern.

**Against the results.** 1: right. 2: too cautious; no size of rest needs k above 1. 3: half right. Most have one pattern, but p on the top number is only possible when v is next to p. The seven that need two patterns were not guessed.

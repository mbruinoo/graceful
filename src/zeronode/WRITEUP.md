# Which edges of a tree can be the longest one? (30 Dec 2026, helm, live with the author)

**The question is Van Bussel's** (MSc thesis, Toronto 2000: *m-edge-ubiquitously graceful*; still asked in the 2004 paper); see part A of the second pass. New here: the full list of exceptions to 16 nodes with a rule for each, and the conjecture below.

**Found (Observation).** Take an edge whose two ends both have further neighbours. In every tree of at most 16 nodes it can be the longest edge of a graceful labelling, **except** when
the odd-even law below forbids it, or when the tree is one of two small shapes (diameter at most 5). In 30,756 such edges of random trees with 16, 19, 26 and 37 nodes only the law ever forbade one (57 times).

![a 12-node tree, the edge the law forbids, and a labelling with another edge longest](../../figures/longest_edge.png)

**Why it matters.** 0 can sit on node v exactly when some edge at v can be the longest (the longest edge joins 0 and n - 1; replace every number x by n - 1 - x to swap its ends). So "which nodes can carry 0" (Van Bussel's question) becomes
a question about edges, with a nearly empty list of exceptions. **Conjecture (longest edge):** in a tree of diameter at least 6, an edge between two non-leaf nodes can be the longest unless the odd-even law forbids it. It implies the Graceful Tree Conjecture
(a tree of diameter at least 6 has at least four edges between non-leaf nodes and the law forbids at most one of them; diameter at most 5 is Classical, Hrnciar and Haviar 2001).
It does not yet give an induction step: a leaf hung on the edge takes over as the longest edge.

## The odd-even law (**Proved**: referee A stands, reader B's file [odd_even_B](../../notes/proofs/odd_even_B_30dec.md); the diameter 3 case is Van Bussel's Theorem 4.2, the count is Anick's)
*If n is even and exactly two nodes have an even number of edges, and they are neighbours, the edge between them is not the longest in any graceful labelling.*
Add up the lengths 1 + ... + (n-1). Modulo 2 a length |x - y| is x + y, so the sum is, modulo 2, the sum over the nodes of (number of edges) times (number). It is also the sum of all numbers 0 + ... + (n-1), the same amount. Subtract: the numbers on the nodes with an
even number of edges add up to an even number. If those are just the two ends of the longest edge, their numbers are 0 and n - 1, and n - 1 is odd. Contradiction. (The count is that of Anick 2016, Lemma 2 and Theorem 3, who used it for one node of even degree.)

## Leaf edges
An edge to a leaf l at v can be the longest exactly when v can carry 0 in the tree without l (delete l, or hang it with number n). So leaf edges are settled by smaller trees.

## Counts (edges between non-leaf nodes, up to symmetry)
| n | edges | forbidden by the law | two stars joined by a path, centres at most 3 edges apart | a star against a node with two legs of 2 | anything else |
|---|---|---|---|---|---|
| 8 | 48 | 7 | 2 | 1 | 0 |
| 10 | 336 | 18 | 2 | 1 | 0 |
| 11 | 888 | 0 | 6 | 0 | 0 |
| 12 | 2,393 | 55 | 5 | 1 | 0 |
| 13 | 6,419 | 0 | 7 | 0 | 0 |
| 14 | 17,376 | 158 | 7 | 1 | 0 |
| 16, 19, 26, 37 (random) | 12,385; 10,759; 5,326; 2,286 | 56; 0; 1; 0 | 0 | 0 | 0 |

One program for the "no" answers (`all.cpp`, exact search); every "yes" at 16 nodes and up is a labelling checked in the program (`big.cpp`, longest length first; 29 stubborn edges by CP-SAT, `settle.py`).
**Symmetric trees, chosen to be awkward** (`nasty.py`: a centre with one or two groups of equal branches, stars direct or on stems; 3,389 trees of 15 to 40 nodes): 8,841 edges, 74 forbidden by the law, every other one can be the longest
(the last 70 by CP-SAT). Tried because a star-slicing rule that held to 16 nodes broke on exactly such a tree at 29.

All of the first list of things not done (second program, referee for the law, reasons for the small shapes, literature) was done the same night: second pass below.

## Run
`python3 gen.py 12 > D/t12; ./all < D/t12 > D/q12.aa.o; python3 nonleaf.py D 12` (seconds; 14 nodes about two minutes on 4 cores). Random: `python3 rnd.py 37 150 4 | ./big > D/nl37`.

---

# Second pass (30 Dec 2026, worker on [the brief](../../notes/briefs/2026-12-30_longest_edge.md))

**Found.** A second program agrees with every "no" in the helm's table and extends the full count to 16 nodes. Two of the three families behind "the two small shapes" now have exact rules with a written reason, and the third is in print (Van Bussel 2000).
One consequence: the star against two legs of 2 is **not** an exception when the number of leaves is a multiple of 10, first at 16 nodes. The rules in part C are **Proved** (referee A stands; reader B's file [longest_shapes_B](../../notes/proofs/longest_shapes_B_30dec.md), entirely by hand: a parity argument replaces the 96 systems below).

## A. What is in print
* **The question has a name.** F. Van Bussel, *Towards the Graceful Tree Conjecture*, MSc thesis, Toronto 2000: a tree is *m-edge-ubiquitously graceful* if every edge can get the length m (the longest) in some graceful labelling.
  Theorem 4.2 (p. 106): for diameter 3 the middle edge can, unless both its ends have even degree (the odd-even law there). Theorem 4.3 (p. 107): for diameter 5 with both ends of the middle edge of degree 2, the middle edge can if and only if
  one of the two other stars has a single leaf. Question 5.5 (p. 144) asks for the rest for the middle edge; the 2004 paper (Discrete Math. 277, p. 216) asks which trees are not m-edge-ubiquitous. Both **Classical**.
* **His Table 4.4** (p. 138) counts the trees with an edge that can never be longest (leaf edges too), 6 to 14 nodes: 2, 2, 8, 6, 22, 9, 62, 16, 169. `second.cpp` gives **the same nine numbers**. That is a check from 2000 on our data.
* The parity count is Anick 2016 (Lemma 2, Theorem 3), as above.
* **Our own notes:** [`papers_read_1.md`](../../notes/papers_read_1.md) records the thesis's open problem; [`papers_read_4.md`](../../notes/papers_read_4.md) proposed this as a candidate ("edge-rotatability", 17 Dec).
* **Read:** the passages above, from the AI-made transcriptions on the author's Drive, located by a helper; two web searches under "prescribed edge longest" and "edge-ubiquitous / edge-centred" returned nothing further. **Not read for this:** Chung and Hwang 1981; MathSciNet.

## B. Second program
`second.cpp` lists every graceful tree on 0..n-1 by placing the lengths from the longest down, with no tree generator and no search per edge. Every column of the helm's table agrees for 8, 10, 11, 12, 13, 14 nodes.

| n | edges between non-leaf nodes | never longest | by the parity rule | two stars, centres 2 apart | two stars, centres 3 apart | star and two legs of 2 | anything else |
|---|---|---|---|---|---|---|---|
| 13 | 6,419 | 7 | 0 | 4 | 3 | 0 | 0 |
| 14 | 17,376 | 166 | 158 | 5 | 2 | 1 | 0 |
| 15 | 47,097 | 11 | 0 | 7 | 4 | 0 | 0 |
| 16 | 128,365 | 486 | 481 | 3 | 2 | 0 | 0 |

Refusals the parity rule also explains are counted only under the parity rule. The split is [`others.py`](others.py) (all of 6 to 16, no "?").

## C. The small shapes
![two stars two apart, and the star with two legs at 16 nodes](../../figures/longest_shapes.png)

**Centres 1 apart** (two stars joined by their centres): only the parity rule. With u on 0 and v on the top number N, the leaf numbers X at u must be unchanged by x -> N - x; such a set of a numbers exists unless a and b are both odd (N even, no fixed number N/2 to take), which is when the parity rule forbids it.

**Centres 2 apart** (path u - m - v, a leaves at u, b at v, edge u-m). **Rule:** it can be longest if and only if N = a + b + 2 has a divisor y < N such that, with k = N/y - 1, the number r = b + 1 - k satisfies 0 <= r <= y - 1, and y is even or r is even.
*Reason.* u is on 0, m on N, v on some y. The leaves at u take the numbers equal to their lengths, a set X. Let C be the numbers 1..N-1 not in X: v and its b leaves. The lengths still to be made are exactly the numbers of C other than N - y, plus N - y itself,
which the edge m-v makes. So N - y is in C and z -> |z - y| is a one-to-one map from C without y onto C without N - y. Follow this map. A value below y stays below y (z -> y - z), so below y the values sit in pairs z, y - z (or z = y/2).
Above y the map steps down by y, so no cycle lives there, and the only chain is the one that starts at N - y and ends at y: it is y, 2y, ..., ky = N - y. Hence N = (k + 1)y, and C is {y, 2y, ..., ky} together with r = b + 1 - k numbers below y closed under z -> y - z.
Such a set exists exactly when 0 <= r <= y - 1 and r is even or y/2 is available. Conversely each such C works. ∎
So if N is prime the edge is never longest (for a, b at least 1).

**Centres 3 apart** (middle edge): Classical, Van Bussel Theorem 4.3 above: longest if and only if a = 1 or b = 1.

**A star with a leaves against a node m with two legs of 2** (m - p - q and m - r - s). **Rule:** the edge can be longest if and only if a is odd or a is a multiple of 5.
*Reason.* With u on 0 and m on N = a + 5, the four numbers not used by the leaves of u are those of p, q, r, s, and they must equal as a set {N - p, N - r, |p - q|, |r - s|}. There are 24 ways to match the two lists and 4 choices of signs: 96 small linear systems.
[`legs.py`](legs.py) solves them: every system with a free unknown forces N to be even; the others give p, q, r, s as fixed fractions of N, and for odd N (a even) only fifths remain: (1, 4, 3, 2) N/5 and (3, 2, 1, 4) N/5. So a even needs 5 | N. For a even and N = 5t: p, q, r, s = t, 4t, 3t, 2t.
For a odd (N even): s = 1, p = N - 2, q = N/2 - 1, r = 2 when N >= 8, and 1, 2, 3, 5 when N = 6. ∎ (The 96 solves are machine work.)
The helm's table has one such tree for each even n to 14 (a = 2, 4, 6, 8). At 16 nodes a = 10 and the edge **can** be longest (lower picture); the full run at 16 shows no such refusal.

`shapes_check.py` (CP-SAT, knows nothing of the rules) agrees: centres 2 and 3 apart for a, b <= 12, two legs for a <= 36.

## D. The next longest edge
Longest uv, u on 0 and v on the top; the next longest (length n - 2) is then an edge uw with w on n - 2, or its mirror at v. **Expected before the run** (after seeing a few lines at 8 to 10 nodes): a second parity rule, and a short list of small shapes.

**The parity rule for pairs** (same count as above). uv longest and uw next is impossible if the nodes with an even number of edges are exactly {v, w} (n even), or exactly {w} or {u, v, w} (n odd): the numbers on those nodes would add to an odd number.

**Other impossible pairs (Observation, all trees to 16 nodes):**

| n | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|
| parity rule | 6 | 22 | 24 | 81 | 86 | 285 | 291 | 945 | 960 |
| other | 3 | 11 | 14 | 19 | 28 | 35 | 36 | 43 | 59 |

![the smallest kind of pair that never occurs](../../figures/next_longest.png)

**The list does not stay short, so D stops here**, as the brief says: it grows with n, and reaches diameter 8 (one tree for each n from 12). What it looks like: every such pair sits in a tree with **at most 7 non-leaf nodes**, and at 14 to 16 nodes with 5 or more leaves on one node. So these are bushy trees: a short skeleton with a big star.
On random trees ([`next_big.py`](next_big.py): 150 of 17 nodes, 60 of 24, 40 of 31; 1,499 pairs the parity rule allows) **every** pair occurs.
**Reading (a suggestion):** an induction that fixes the two longest edges would have to treat trees with a big star separately; away from them no obstruction but parity has shown up.

## Run
`g++ -O3 -march=native -pthread -o second second.cpp && ./second 14 D/no14` (4 threads; 13 under a second, 14 4 s, 15 33 s, 16 385 s). `python3 others.py D 14`, `python3 next.py D 14`, `python3 legs.py` (seconds), `python3 shapes_check.py 12` (35 s, needs ortools), `python3 next_big.py 17 150 1`, `24 60 2`, `31 40 3` (under 3 minutes each).

# Round 2: the k longest edges (30 Dec 2026)
**Found.** With the longest edge between two non-leaf nodes, the next longest was free of everything but parity in every tree tried that has 8 or more non-leaf nodes (all trees to 18 nodes; structured and random trees to 40).
**The same statement for the three longest edges Fails**: there is a tree with as many non-leaf nodes as you like where a consistent choice never occurs, with a short written reason. So there is no rule "the k longest edges are free once there are g(k) non-leaf nodes" as stated, already at k = 3.

**Expected, written before the first run:** k = 2: no refusal outside parity once there are 8 non-leaf nodes (17 and 18 nodes). k = 3: the same with a larger number, about 10; parity still the only other obstruction.

A *choice* of the k longest edges fixes the edges of lengths N, N-1, ... (N = n-1) and the numbers on their ends; x -> N - x is used once, to put the length N-1 at the end numbered 0.
"Parity" means: the numbers on the nodes with an even number of edges (or on all the others) are already fixed and add to the wrong parity.

## Two longest edges
| trees | which | choices | refusals outside parity |
|---|---|---|---|
| 17 nodes | all 38,044 with 8+ non-leaf nodes | 1.76 million | 13, **every one with a leaf edge as the longest** |
| 18 nodes | all 106,657 with 8+ non-leaf nodes | 5.40 million | 19, the same |
| 15 to 40 nodes | 2,940 symmetric trees of `nasty.py`, up to 25 choices each, longest inner | 45,789 | 0 |
| 30 and 40 nodes | 1,994 and 1,500 random trees, sampled, longest inner | 34,125 and 30,000 | 0 |
| 12 to 40 nodes | 61 paths, brooms, combs, spiders, longest inner | 3,002 | 0 |

The search finds labellings (each is checked); what it does not settle goes to CP-SAT, which gave the refusals above and "yes" to everything else. **Not done:** a second exact program for the refusals.

**Conjecture (two longest edges).** In a tree with at least 8 non-leaf nodes, let the longest edge join two non-leaf nodes. Then every choice of the longest and next longest edge that parity allows occurs in a graceful labelling.
Evidence: the table, and part D above to 16 nodes. The condition on the longest edge is needed: with a leaf edge longest there are refusals with up to 14 non-leaf nodes at 18 nodes (long paths hung on a big star, for one).

## Three longest edges: Fails
![the fork family at 15 nodes](../../figures/fork_refusal.png)

**The family.** A node c with L >= 2 legs of 2 nodes (c - p - q) and one more arm c - a - b, where b has two leaves x and y. n = 2L + 5, L + 3 non-leaf nodes. Choose b = 0, a = N, x = N - 1, y = N - 2. **No graceful labelling does this.**
**Proved** (referee A stands; reader B's file [fork_B](../../notes/proofs/fork_B_30dec.md), by hand). *Reason.* The numbers left for c and the legs are 1..N-3, and the lengths left are 1..N-3. Length N-3 is more than any difference inside 1..N-3, so it is the edge a - c, and c = 3.
Length N-4 is then too long for an edge at c (at most N-6), so it is a leg edge p - q, which must be {1, N-3}. Length N-5 is also too long for an edge at c, so it is a leg edge too: {1, N-4} or {2, N-3}. Either shares a node with {1, N-3}, and leg edges share none. ∎
Parity does not forbid it. The longest edge a - b joins two non-leaf nodes. `fork_family.py` (CP-SAT) says no for every L from 2 to 20 and yes for L = 1.

**Not broken:** the version where all three fixed edges join non-leaf nodes. Exhaustive to 18 nodes, every refusal of that kind has at most 8 non-leaf nodes. Coarse counts for k = 3 with only the longest inner: refusals with 8 non-leaf nodes at 13 to 18 nodes, and with 9 at 17 and 18; 4.4 million choices at 17 nodes, 13.6 million at 18.
The family above shows why that maximum creeps up. k = 4 was not run.

## What it would give
The two-edge Conjecture contains the longest-edge conjecture for trees with 8 or more non-leaf nodes, so it would make all of those graceful. What is left, at most 7 non-leaf nodes, is where [Younso 2611.01141](https://hexagonmath.org/2611.01141v1) applies
when there are enough leaves for the core ([`LITERATURE.md`](../../LITERATURE.md): its host marks it not human-checked; its estimates were not checked here). With at most 7 core nodes there are finitely many cores, so the two together would leave finitely many trees.
**It is not yet an induction**: nothing here gets a tree's choice from a smaller tree's. And the family shows that fixing more edges is not a free way to strengthen the hypothesis.

## Run (round 2)
`g++ -O3 -march=native -o klong klong.cpp`; `python3 gen.py 17 > t17; INNER=1 ./klong 3 8 < t17 > k3; python3 settle_k.py k3 -t 10 > s3; python3 k_sum.py s3`. On 4 cores: k = 2 at 17 nodes under 2 minutes, at 18 about 4 minutes; k = 3, 15 to 17 together under 3 minutes, 18 about 6.
`python3 fork_family.py 20` (under 1 minute). `nasty.py` and `rnd.py` as above, `./klong 2 8 25`.

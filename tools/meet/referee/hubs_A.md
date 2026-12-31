# Referee A: src/blurred/BELOW_SQRT.md (commit 4ae4c56)

**Verdict: the theorem stands. Small repairs to the wording around it (none to the proof).**

## Exact class
A root; sigma >= 1 hubs, each a neighbour of the root (the root has no other neighbours); at each hub at least one
piece; every piece a tree on exactly g >= 2 nodes (one g for the whole tree), any shape, any of its nodes joined to
the hub. n = 1 + sigma + kg. Then there is a bijection onto 0..n-1 with |e(t)| <= g+8 for all t, hence the k-th
shortest edge has length in [k-g-8, k+g+8]. Independent of n and of degrees, for fixed g.

## Attack on the proof (by hand)
Checked and found right: root-hub lengths N+1..N+sigma; piece i's edges in [N+1-(i+1)g, N-1-ig] (disjoint windows,
repeats inside a window allowed for); invariant D in [-1,1) (needs 0 <= Delta T <= 1, so: at least one piece per hub,
equal g, both colours present); U = i - T = (Q-j)/g non-decreasing; hub-piece lengths gT+[1,g] and N-gU+[1-g,0];
the counts +-3, +-4; total g+7 for t <= N and at most 8 for t > N; the step from e(t) to the k-th shortest edge.
Implicit, worth a line: after the last piece j stays sigma-1 (defines T*, U*).

## Own program
`work_hubs/chk.py`, written from the text before opening `below.py`; output `work_hubs/out.txt`. 20,418 trees,
n up to 100,000, g from 2 to 49,999, eight hub-degree styles, random and adversarial piece shapes (root colour
class of size 1 or g-1 chosen against the current D). Verified from the definition (one-to-one, tree, sorted
lengths, e(t) for every t): **no violation**; D stayed in [-1, 0.9998]; max |e|-g over all was -1 (at g=2).
Largest |e|: 1 at g=2, 5 at g=10, 26 at g=100, 1,333 at g=10,000.
Control, same verifier: hubs numbered forwards, or roots sent alternately to the two ends, gives |e| = 141..500
against an allowance of 10..13.

## Wording repairs
1. "The new numbering on the family above: <= 1" is false as written: the writer's own `below.out` has 5 (g=12) and
   18 (g=50). Say "<= 1 for pieces of 2, 3, 5 nodes in the runs".
2. "A search refutes this ... so there is no proven obstruction": rerun here (n=4021, 100 s, seed 1): error 2, hubs
   spread from 0.00 to 1.00 in mirror pairs, so the run reproduces. But one size cannot refute a statement about
   growth ("cost linear error"). Say "a search at n=4021 found no sign of it". "Two tight stretches" holds for the
   middle half of each hub's nodes; minima and maxima are far out.
3. "The exponent for every tree is not improved: stays 1/2" is correct and clearly worded. "Not done" (unequal
   sizes, other hub trees) is correct; add that g must be the same across all hubs, and that the bound grows with g,
   so pieces of size about sqrt n get nothing new from this.
4. Prior work: add that parts of the class are settled exactly (below).

## Prior work (about 10 minutes; nothing found that states this theorem)
- Chen, Lu, Yeh 1997, banana/firecracker trees: **not re-read here**; LITERATURE.md records it as read. One piece
  per hub, a star joined at a leaf, is a banana tree with equal stars.
- Sethuraman and Jesintha 2009, "All arbitrarily fixed generalized banana trees are graceful": **snippet** (search
  result only). Likely covers some one-piece-per-hub cases.
- Hrnciar and Haviar 2001, all trees of diameter at most 5 graceful: **read per LITERATURE.md**. Does not cover
  g=2 with end-rooted legs (diameter 6).
- Bermond and Sotteau 1976, symmetrical trees: **unread** (no entry found in LITERATURE.md).
- Adamaszek, Allen, Grosu, Hladky, arXiv:1608.01577; Letzter, Pokrovskiy, Williams, arXiv:2511.11331: **snippet /
  abstract-level**. Range-relaxed or many-distinct-lengths results, a different measure, with degree bounds or
  "almost all".
- A web search for radius-3 rooted trees with arbitrary degrees: **snippet**, nothing specific.

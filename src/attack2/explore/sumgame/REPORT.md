<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Sum game: report

**Main finding.** The sum-game statement ("every tree has a sum-game labelling") is a strengthening of three conjectures that are open in the literature. Dropping the growth order leaves a labelling that is exactly each of these:
- an *odd harmonious* labelling. Liang and Bai (2009) conjecture every tree has one.
- a *bigraceful* labelling in the sense of Ringel, Lladó and Serra (1996). They conjecture every tree is bigraceful.
- a *k-graceful* labelling for every k ≥ q. Yao, Cheng, Zhongfu and Yao conjecture every tree is k-graceful for some k > 1.

So a proof of the sum game would settle all three, and I did not find one. The statement holds for every tree I checked: all trees on **n ≤ 23** vertices (Observation). A stronger form, **"every leaf can be added last"**, also holds for all trees on n ≤ 19 (Observation). I found no counterexample. The nearby stronger statements, and the simple search-free rules I tried, all fail at small n (below).

Status words follow CLAUDE.md. Nothing is refereed and nothing was committed. Code is in `/home/user/graceful/src/attack2/explore/sumgame/`; binaries were removed.

---

### 1. Reformulation: labels must increase away from the root edge (Proved, argument below)
Take a tree T with q = n−1 edges and a root edge xy. A sum-game labelling is a labelling l with:
1. l(x) = l(y) = 0;
2. labels distinct within each side of the bipartition;
3. edge sums exactly {0, …, q−1};
4. **l(w) > l(w″) for every other vertex w**, where w″ is w's grandparent when the tree is rooted at the edge xy. For a child of x, w″ means y; for a child of y, it means x.

*Argument.* As in README Theorem 7: growth order holds iff every non-root edge has a larger sum than the edge next to it towards the root. For an edge pw with p the parent of w, that is l(p)+l(w) > l(p)+l(w″), which is l(w) > l(w″).

Two consequences:
- At time t every label already present is ≤ t−1. So "new R-vertex with label t on L_0" and "new L-vertex with label t on R_0" are always legal. **The game never gets stuck**; the only question is which trees it can build.
- Each label is at most the sum of its own edge, so every label is ≤ q−1.

### 2. Without the growth order it is a known open conjecture (Proved, argument below)
Let T be a tree with sides A and B. The following are equivalent:
- **(a)** injective a: A→ℤ≥0 and b: B→ℤ≥0 whose edge sums are {0..q−1} (a sum labelling without growth);
- **(b)** an odd harmonious labelling: f injective into {0..2q−1}, edge sums {1, 3, …, 2q−1};
- **(c)** a Ringel–Lladó–Serra bigraceful labelling: g into {1..q}, injective on A and on B, with g(y)−g(x) = {0..q−1};
- **(d)** a k-graceful labelling for some k ≥ q, equivalently for every k ≥ q.

*Argument.* All labels are ≤ q−1.
- (a)⇔(b): set f = 2a on A and 2b+1 on B. Conversely, odd edge sums force one side to carry all even labels and the other all odd ones.
- (a)⇔(c): set g = a+1 on A and g = q−b on B; the edge label is q−1−(a+b).
- (a)⇔(d): set h = a on A and h = k+q−1−b on B; the edge label is k+q−1−(a+b). Conversely, in a k-graceful labelling with k ≥ q, every edge joins a label ≤ q−1 to a label ≥ k. Those two groups are therefore the two sides.

**Literature (status as reported by Gallian, not by the original papers).** I opened Gallian's *Dynamic Survey of Graph Labeling*, 28th edition (30 Oct 2025), from a local text copy.
- §4.6 states Liang–Bai's conjecture that every tree is odd harmonious. Caterpillars and lobsters are known to be odd harmonious.
- The bigraceful paragraph (p. 64–65) records RLS's conjecture that all trees are bigraceful. Proved cases: lobsters, trees of diameter ≤ 5, and some others. RLS also proved that every tree becomes bigraceful after adding leaves at some vertex.
- §4.6 also records Seoud–Hafez: odd harmonious ⇔ bigraceful. This agrees with the equivalence above.
- §3.4 records the Yao et al. conjecture (unpublished) that every tree is k-graceful for some k > 1.

Web searches for "every tree is k-graceful for large k", for labellings with consecutive edge sums and distinct labels within each side, and for the status of the odd-harmonious tree conjecture found no proof. As far as I found, the growth (heap) version is not in the literature. Sequential and strongly c-harmonious labellings are much stronger, since they need labels distinct across both sides.

**What this means.** The sum game sits strictly between these open conjectures and Horton's growth conjecture. A short induction is not to be expected.

### 3. Proved results (arguments written; each construction machine-checked by an independent verifier)
- **Caterpillars.** Walk the spine v_0..v_s, where v_0 is a leaf. At each v_i, hang its leaves and then v_{i+1}, at consecutive times. Invariant: each side receives the labels 0, 1, 2, … in order. When v_{i+1} starts, its next time minus its label is λ_i + 1, which is exactly the next free label on v_i's side. This is Rosa's α-labelling read as sums, in growth order. Checked by `caterpillar.py` for all caterpillars on n ≤ 16.
- **Adding leaves at the root edge always helps (padding).** For any tree T and any edge xy, T plus suitably many new leaves at x and y has a sum-game labelling with root edge xy.
  - Place T's edges in any growth order.
  - Suppose the next edge (v, w) needs label t−l(v) on side s and that label is taken. Hang a padding leaf at time t on the root vertex on side s. The padding leaf takes label t on the other side, which is always free.
  - Padding never uses a side-s label, so t−l(v) eventually exceeds all of them and the edge can be placed.
  - This is the sum-game analogue of the RLS "add leaves" result. `padding.py` checks every tree and oriented edge for n ≤ 12; the most padding needed was 2(n−5).
- **Trivial extensions.**
  - A new leaf can always be added at L_0 or R_0 with the next sum.
  - It can also be added as the new sum-0 edge: shift the other side's labels up by 1, and growth order is preserved.
  - Conversely, if L_0 is a leaf, deleting it and shifting gives a labelling of T − L_0 in which its neighbour has label 0. So: T has a labelling whose root edge contains the leaf u ⇔ u's neighbour can carry label 0 in T − u.

### 4. Observations
| Statement | Bound | Tools |
|---|---|---|
| Every tree has a sum-game labelling | all trees, n ≤ 23 (14,828,074 trees at n = 23) | `sumfast.cpp`, which re-verifies every solution from scratch. `check.py` re-verifies all printed solutions and tree counts for n ≤ 16. `brute.py` plays every game for n ≤ 10. |
| **Every leaf can be the last vertex added** (equivalently: for every tree S and vertex v, some labelling of S lets a leaf be hung at v at the next time) | all trees and all leaves, n ≤ 19 | `LEAF=1 sumfast`; `check.py` at n = 13; `brute.py` n ≤ 10 |
| Any two leaves of T, in either order, can be the last two vertices added | n ≤ 14 | `LAST2=1 sumfast` (failures confirmed exhaustively); `brute.py` n ≤ 10 |
| Without the growth order: every vertex can have label 0 | n ≤ 13 | `nonheap.cpp`; `nonheap_check.py` brute force n ≤ 7 |
| Paths have the fewest plays: 16, 24, 32, 40 at n = 9..12. Medians are 960 to 29,380. Counts are of labelled plays, so automorphisms inflate them. | n ≤ 12 | `sumsolve count` |

### 5. Fails (smallest counterexamples)
- **A whole pendant path of length 2 as the last two vertices added.** Smallest: S(2,2,2) at n = 7, one leg (middle vertex, then its end) last. There are 3, 2, 3, 6, 7, 12, 12 ordered pairs at n = 7..14 (`sumfast`, confirmed by `brute.py`).
- **Three leaves in a prescribed order as the last three.** Smallest at n = 6: the caterpillar 0-1, 1-2, 1-3, 0-4, 4-5 with leaves 3, 5, 2 last (`lastk.cpp`, and a separate brute force over all label vectors).
- **Every vertex as L_0** (with growth order): first fails at n = 9, in 2 of 286 rooted classes (board report; confirmed by `brute.py`).
- **Every edge as the sum-0 edge, even without the growth order.** The middle edge v3v4 of the path P6 never works. Hand argument: by symmetry b2 = 1. The remaining sums a5, a1+1 and a5+b6 must be {2,3,4}. Every case repeats a label on one side (a1 = a5 or b6 = b2). Checked by `nonheap.cpp` and `nonheap_check.py`.
- **Search-free greedy rules** (`greedy.cpp`; only one implementation).
  - The best rule tries every root edge. At each time it extends the vertex with the most unbuilt subtree, breaks ties by highest label, and attaches the child with the smallest subtree.
  - It handles every tree on n ≤ 14. Its first miss is at n = 15: the tree 0-1, 1-2, 2-3, 3-4, 1-5, 5-6, 6-7, 0-8, 8-9, 9-10, 10-11, 8-12, 12-13, 13-14. That is two vertices joined through a centre, each carrying two legs of length 3.
  - Other rules first miss at n = 7..13.
- **Explicit spider rule** (centre = L_0, legs built in rounds, the order inside a round alternating or reversed): already fails for S(3,3), the path P7 rooted at its middle (`spiderrr.py`). It covers 1,404 of 7,313 spiders with n ≤ 25.

### 6. Dead ends
- **Leaf induction with one fixed labelling.** It needs the new leaf's neighbour to be "open" (its next label free), and that cannot be arranged in general.
- **Strengthening the hypothesis.** "Every vertex can be L_0" and "last three in order" fail quickly. Only "leaf last" and "two leaves last" survive, and neither carries itself from one size to the next: adding a leaf changes which vertices are open.
- **Label shifts.** Shifting all labels above a threshold on one side moves the wrong edges, so a leaf cannot be inserted mid-sequence that way.
- **Greedy rules and the spider round-robin** fail as listed above.
- **Search difficulty.** The computer finds labellings very easily: at most 680k search nodes for any tree up to n = 23. That suggests abundance, not a construction.

### 7. Not finished
- The n = 24 run (3 parts in parallel) hit the background time limit and was stopped. The bound stays at n ≤ 23.
- No literature check was made beyond the Gallian survey and the web searches above; the original papers were not read.

### Files in /home/user/graceful/src/attack2/explore/sumgame/
- **Search:** `sumsolve.cpp` (exhaustive; exist, leaf, vertex, edge and count modes) and `sumfast.cpp` (randomised restarts plus exhaustive fallback and self-verification; `LEAF=1`, `LAST2=1` and `PRINT=1` options, splits work with `part parts`).
- **Other tests:** `nonheap.cpp`, `lastk.cpp`, `greedy.cpp`.
- **Independent checkers:** `check.py`, `brute.py`, `nonheap_check.py`.
- **Constructions:** `caterpillar.py`, `padding.py`, `spiderrr.py`.

Commands:
```sh
g++ -O2 -o sumfast sumfast.cpp && ./sumfast 20     # LEAF=1 / LAST2=1 / PRINT=1 ./sumfast n
PRINT=1 ./sumfast 14 | python3 check.py 14
python3 brute.py 10
python3 caterpillar.py 16
python3 padding.py 12
```
Run logs are in the scratchpad only.

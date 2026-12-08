<!-- Helper hand-back, saved verbatim by the coordinator. -->

deep1 report: a machine for D, what it can reach, and where the induction breaks

**Short answer.**
- **D has a clean machine.** It is the two-stack picture with two depths instead of one.
- **Reachability:** within one walk, D does not make every vertex feedable. Across all buildable placements, every vertex of every tree on n ≤ 10 vertices is feedable.
- **Induction:** the best hypothesis found survives every rooted tree on ≤ 10 vertices. Its inductive step is proved in one case and breaks in the other two for one structural reason.

Everything is written up in `/home/user/graceful/src/attack2/explore/deep1/NOTES.md`, with scripts and outputs in the same directory. Nothing was committed.

### 1. Machine description of D (both points in one gap, "D0")

- **The state.** Call gap g a *comb gap (r, s)*, with s − r even and ≥ 0, when the brackets crossing it have exactly the lengths {r, r+2, …, s−2} ∪ {s, …, m}. An ordinary usable gap (Lemma IC) is the comb (r, r).
- **When D0 is legal.** D0 at g is legal iff g is a comb gap. The two new lengths are r (short) and s+1 (long).
- **Receivers**, in stack depths (A to the left of the gap, B to the right):
  - short bracket: A_r or B_{r−1} on X; A_{r−1} or B_r on Y;
  - long bracket: A_{s+1} or B_s on X; A_s or B_{s+1} on Y;
  - one short and one long, on different new points.
- **State afterwards.** All three gaps beside the new points are comb gaps, by one rule. Start from (r+2, s+2). Where the short bracket crosses a gap it pulls r back by 2; where the long bracket crosses it pulls s back by 2. For s = r, a gap crossed only by the long bracket gets (r+1, r+1).
- **Consequences.**
  - r and s never decrease.
  - Crosswise hanging (X on the right, Y on the left) gives a **D0 conveyor**: the middle gap keeps type (r, s). This is the D-analogue of Lemma C that the legmove report said was missing; its state is a comb, not an ordinary gap.
- **Status: Observation**, all placements m ≤ 8, 0 failures (`comb8.out`). A complete short argument from Lemma IC2 is written in NOTES §1; it has not been refereed.

### D across one old vertex z ("D1")

- **Rule (D1C).** When both gaps beside z are comb gaps, D1 is legal iff z's bracket lengths are exactly r, …, r+j−1 (j = deg z) and the brackets passing over z are exactly r+j, …, m. The new lengths are r and r+j+1.
- **Status: Observation**, m ≤ 8 (`d1table8.out`). The argument is in NOTES §1.
- **The state afterwards is not clean.** At least one adjacent gap is always a comb gap. For D1 across a vertex whose sides are not both combs, 40 moves at m ≤ 8 leave no comb gap nearby (`anyD.py`).

### How much these moves build

- **The "comb walk"** (L, D0 and D1C, every move touching the points just inserted, no restarts) builds every tree on n ≤ 14 vertices from some edge. Observation, cap 3 s, 0 not found.
- **One walk with any D of width ≤ 1** builds every tree on n ≤ 16 except exactly one: the H-tree H(2,2;6;2,2) at n = 15. That tree has no such walk (exhaustive search). Width ≤ 2 builds it, every other tree on n ≤ 15, and all 1,349 hard trees at n = 16, 17.
- **Without the walk restriction**, L + D(width ≤ 1) builds all 1,514 hard trees on 12–17 vertices.
- **L + D0 alone does not.** Exhaustive failures: 2 at n = 15 (S(2,2,10) and the H-tree), 1 at 16, 3 at 17. Every failure has a vertex carrying two legs of length 2 at the end of a long bare path.

### 2. Reachability

- **Without a target, nothing is unreachable.** In stack-index form every vertex can be reached: a pointer moves one step each time the vertex under the other pointer is fed. The real constraint is demand, i.e. how many children each vertex still needs.
- **Rotation lemma** (L-walk): when feeds alternate sides and are all cross moves at depth r, the vertex fed at step t is the one created at step t − (2r−1). So the walk grows 2r−1 paths in lockstep. Since r never decreases, the rotation never shortens.
  - This is the trapped leg: in a region of paths, the first leg to end kills the walk unless the vertex fed just before still has demand.
  - Status: short argument written, not refereed, so **Observation**; 23,610 steps on real placements, 0 failures.
- **Depth tax:** if a receiver v at depth r is the only vertex still needing children, none of its children can be fed by L until v has had r cross feeds; with D0 this drops to r−1.
- **What D adds at an ordinary gap:** it can feed a vertex one above or one below the receiver depth, but only together with a receiver or with that receiver's mirror on its own side. The eight possible pairs are listed in NOTES §2.
- **Every vertex feedable, across all buildable placements:**
  - With L + D, every vertex of every tree on n ≤ 10 vertices is an L-receiver in some buildable placement (**Observation**).
  - With L-buildable placements only, this **Fails** first at n = 8. Of the 17 failures up to n = 10, 15 are tips of legs. The smallest is the tip of leg v–a–b where b also carries a cherry and a 2-leg.
- **Within one walk:** the 9-vertex tree with centre 0 and branches 0–1–2–3, 0–7–8 and 0–4 (with leaves 5, 6), started from the leaf 3, has no one-walk build for any D width (exhaustive). It is built once moves at other gaps (restarts) are allowed.

### 3. Induction hypotheses

**Best hypothesis, R(T, v):** some LD-buildable placement of T has v as an L-receiver.
- **Observation** for every rooted tree on n ≤ 10 vertices. It implies every tree is LD-buildable (add one leaf at v).
- **Inductive step, by cases** for the vertex w we want as a receiver in the larger tree T':
  - *w has a leaf neighbour ℓ:* take R(T' − ℓ, w), feed w, and Lemma C keeps w a receiver. **This case is proved.**
  - *w is a leaf at u:* the new point is a receiver only when u is fed at depth r = 1 (L) or r = 2 (D0). The depth at which a vertex can be fed is not bounded, so this route fails. Smallest instance: u = centre of P5.
  - *w is bare* (not a leaf, no leaf neighbour): w would have to sit one label beyond the other receiver. That is a condition on labels, not on the tree.
- **Exact obstruction:** a feed hands the induction one receiver for free (the fed vertex). The other receiver is tied to label order and moves by one per feed. Prescribing two receivers does not close: feeding one moves the other off its vertex, so each step needs one more prescribed vertex.
- **Why walk-based forms fail:** r and s never decrease, the depth tax grows with r, and the rotation lemma forces subtrees to be braided 2r−1 at a time rather than nested.

**Other hypotheses, smallest counterexamples (each exhaustive):**

| Hypothesis on (T, v) | Status | Smallest example |
|---|---|---|
| v at label 0 in some graceful placement | Fails, n = 6 | v of degree 2 whose neighbours carry 2 and 1 leaves |
| v fed at depth 1 | Fails, n = 5 | centre of P5 |
| v fed at depth ≤ 2 | Fails, n = 9 | v with three children carrying 2, 2, 1 leaves |
| one walk from the single vertex v | Fails, n = 9 | the §2 example above, any D width |
| one walk from a prescribed edge, D width ≤ 1 | Fails, n = 9 | P9 from a middle edge |
| prescribed seed edge, free gaps, L only | Fails, n = 7 | S(2,2,2) from a tip edge |
| prescribed seed edge, free gaps, L + D | Observation, n ≤ 11 | all 3,957 tree–edge pairs pass |

I did not check the 0-rotatability literature for the first row.

**What remains to be proved.** Two directions, neither tested:
- **(a)** A guaranteed fresh gap of small depth next to any prescribed vertex in every buildable placement. Depth-1 gaps are exactly α-labellings (Rosa), which not every tree has, so this would have to use comb gaps or D1C windows.
- **(b)** An invariant in which the pair of receivers is a property of the tree, for example "v and a prescribed neighbour of v are the two receivers of one comb gap".

### Expectations recorded before the runs

E3 was wrong: I expected one L-walk to fail by n = 7–8, but it builds every tree up to n = 9. E5 was off by one: the walk from a prescribed edge first fails at n = 9, not 8. E1, E2 and E4 were right.

Main files are in `/home/user/graceful/src/attack2/explore/deep1/`:
- NOTES.md
- comb.py, d1table.py, rotation.py, rooted.py, bare.py, rdepth.py, edgewalk.py
- lfmu.cpp: lfind with switches for D width, walk mode and D1C

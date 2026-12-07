<!-- Helper hand-back, saved verbatim by the coordinator. -->

Building a tree one leaf at a time in bracket notation: report

## What was found

1. **Leaving every bracket in place works only at the two ends of the rail.** If no bracket may move, the only way to add a leaf is to lengthen the rail by one cell at an end and drop in the new longest bracket {1, n+1}. So the new leaf can only hang on the vertex labelled 1 or n (or one that the tree's symmetry treats the same). For n ≤ 12, every pair (T, v) where no labelling of T puts v at an end has one fixed shape. T is a **double hub** with a path of length L ≥ 0 hung from its middle, and v is the far end of that path. The double hub's middle must fail the arithmetic rule already in the notebook (Theorem H2 in `src/attack/anchors/PROOFS.txt`; README §16 and §19 credit it to Van Bussel 2004). There are 1, 1, 3, 3, 4, 5, 9 such cases (counted up to symmetry) at n = 6..12, and they match the rule's prediction exactly.
   - Status: **Observation** that there are no other cases, for n ≤ 12.
   - The leaf rule is short enough to state as **Proved**. A leaf ℓ can carry label 1 iff its neighbour can carry an end label in T − ℓ, because a leaf at label 1 must hang from the top bracket.

2. **The right distance is "insert a cell anywhere, count the brackets whose feet change" (I call it E).** With this distance:
   - every one-leaf extension of every tree is free from *some* labelling (E = 0, a clean gap insertion);
   - from a *fixed* labelling it can cost up to n − 5;
   - leaf-by-leaf building with at most **one** bracket re-hung per step reaches **every tree on n ≤ 13**.
   - With zero re-hangs per step (clean gap insertions only) it reaches every tree on n ≤ 11, but **Fails** at n = 12. The smallest misses are 4 trees there, including the spider S(5,3,3).

3. **Counting moves bracket by bracket along fixed rails (R) is much more rigid.**
   - Zero moves per step gives exactly the staircases, so exactly the caterpillars (Rosa).
   - At most one move per step **Fails** at n = 9. The smallest counterexample is the spider S(2,2,2,2).
   - At most two moves per step **Fails** at n = 13. The smallest counterexample has a centre of degree 4 whose four neighbours each carry 2 leaves, and it is the only miss at n = 13.

**Conjecture (bounded repair).** Every tree can be built from K₂ one leaf at a time. Each step inserts one cell anywhere on the rail, lets the brackets over it stretch, and re-hangs at most one old bracket. Evidence: all trees on n ≤ 13. I did not search the literature for this (no web access), so I am not claiming it is new. It weakens the clean-gap insertion of README §9–10 in two ways: it uses all graceful labellings rather than growth placements, and it allows one re-hang.

Code and logs are in `/home/user/graceful/src/attack2/explore/onestep/`. Nothing is committed, and binaries and `__pycache__` are deleted.

---

## Notation and the two distances

A placement on n labels is p_k for k = 1..n−1; bracket k joins p_k and p_k + k. An old placement P (tree T, n labels) is compared with a new placement Q (tree T + leaf, n+1 labels). The comparison is at the level of tree shapes: Q may be any labelling of the bigger shape, so vertex identities are not tracked.

- **R (rail moves).** Lengthen the rail at one end; that is the shift s ∈ {0,1}. R is the number of lengths k ≤ n−1 with Q_k ≠ P_k + s, minimised over s. The new longest bracket is forced to {1, n+1} and is not counted. In picture terms, R counts brackets that slide or jump along their own rail, which is Kotzig's move.
- **E (feet changed).** Insert a cell at any position x; old labels ≥ x move up one, and brackets over x stretch. E is the number of old brackets (as pairs of feet) that are not brackets of Q, minimised over x and Q.
  - E = 0 means Q is P with a gap opened plus one new leaf: a clean gap insertion (README Lemma 8), here for any graceful labelling.
  - E = 1 means a gap insertion plus one re-hung bracket. That is README §10's gap split in which one edge is moved.
- **A third distance I did not compute:** the number of vertices whose label changes. It needs vertex identities.

**E is the most informative of the two**, for three reasons:
- From the best labelling of T, every one-leaf extension has E = 0 (n ≤ 11).
- Building with E ≤ 1 per step reaches every tree on n ≤ 13.
- R penalises any interior insertion. Every bracket to the right of the new cell counts as "moved", so R mostly measures where the hub sits on the rail, not how hard the step is.

---

## 1. Pure extension (no bracket moves)

```
old (n=5)                     new (n=6): add cell 6, drop in bracket 5 = {1,6}
  4  |___________|              5  |______________|
  3  .  |________|              4  |___________|  .
  2  .  .  |_____|              3  .  |________|  .
  1  .  .  .  |__|              2  .  .  |_____|  .
     1  2  3  4  5              1  .  .  .  |__|  .
                                   1  2  3  4  5  6     new leaf 6 hangs on vertex 1
```

With s = 0 and Q_k = P_k for all k ≤ n−1, the only position for the length-n bracket is {1, n+1}. So the new vertex (n+1, or 1 when s = 1) hangs on the old vertex labelled 1 (or n). Hence **pure extension at v is possible iff v sits at an end, up to symmetry of T + leaf.**

"Some labelling of T puts v at an end" is 0-rotatability in the literature (labels 0..n−1, v at 0). README **anchors** are the stronger notion: v at label 1 *in a growth placement*. So anchors are a subset of 0-rotatable vertices.

| n | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|
| vertices never at an end | 1 | 1 | 4 | 3 | 5 | 5 | 9 |
| non-anchors (README §7) | | | 6 | | 19 | | 37 |

Most non-anchors can carry an end label but not in growth order; the path on 7 vertices is the README's example.

**Every case is a double hub with a tail.** DH(p,q) is the path c₁ – v – c₂ with p leaves on c₁ and q on c₂. Optionally a path of length L hangs at the middle, and the bad vertex is its far end. The (p,q,L) found:
- n=6: (2,1,0)
- n=7: (2,1,1)
- n=8: (2,1,2), (3,2,0), (4,1,0)
- n=10 adds (5,2,0)
- n=11 adds (7,1,0)
- n=12 adds (5,4,0), (6,3,0), (7,2,0), (8,1,0)

This is exactly the H2 rule's list for every n ≤ 12 (`check_rot_form.py`). In particular, when p + q + 2 is prime and p, q ≥ 1, the middle can never sit at an end.

Smallest case, DH(2,1) = S(3,1,1) on 6 vertices. The bad vertex is 4 in this labelling:
```
  5  |______________|        hub 1 carries leaves 5, 6
  4  |___________|  .        middle v = 4
  3  |________|  .  .        hub 2 carries leaf 3
  2  .  |_____|  .  .
  1  .  |__|  .  .  .
     1  2  3  4  5  6
```
I re-checked part 1 for n ≤ 10 with an independent Python search over networkx trees (`rotcheck.py`); the counts agree.

## 2. Minimal repair when pure extension fails

The data are exhaustive over all (labelling, vertex) pairs; `onestep dist n`.

| n → n+1 | R = 0 / 1 / 2 / 3 / 4 / 5 / 6 | E = 0 / 1 / 2 / 3 / 4 / 5 / 6 |
|---|---|---|
| 8→9 | 2244 / 2072 / 1566 / 134 | 4430 / 1444 / 138 / 4 |
| 9→10 | 10724 / 9380 / 13886 / 2114 / 76 | 23678 / 10822 / 1606 / 72 / 2 |
| 10→11 | 63040 / 59568 / 91322 / 21114 / 692 / 24 | 141430 / 78804 / 14996 / 506 / 22 / 2 |
| 11→12 | 391148 / 298366 / 712526 / 296006 / 13610 / 272 / 24 | 907086 / 610566 / 185856 / 8268 / 170 / 4 / 2 |

At n = 11, 53% of (labelling, leaf) pairs cost E = 0 and 89% cost E ≤ 1.

- **From the best labelling, an extension is always cheap.** For every tree T on n ≤ 11 and every v, the best labelling gives R ≤ 1 and E = 0. R = 1 occurs exactly at the double-hub cases of part 1. **Observation**, n ≤ 11.
- **From a fixed labelling, the worst leaf can cost a lot.** The maximum is R = E = n − 5 for n = 8..11 (3, 4, 5, 6). The worst case at n = 10 (E = R = 5) is a hub with 5 leaves joined to a vertex with two short arms:
  ```
    9  |__________________________|      hub 3 carries leaves 4..8, joined to 9;
    8  |_______________________|  .      9 also carries leaf 2 and the path 9-1-10.
    7  .  |____________________|  .      Adding a leaf at 2 needs 5 brackets re-hung.
    6  .  .  |_________________|  .
    5  .  .  |______________|  .  .
    4  .  .  |___________|  .  .  .
    3  .  .  |________|  .  .  .  .
    2  .  .  |_____|  .  .  .  .  .
    1  .  .  |__|  .  .  .  .  .  .
       1  2  3  4  5  6  7  8  9  10
  ```
- **No labelling is bad for every leaf.** Ends are always free, and every labelling has a non-end vertex costing R ≤ 3 and E ≤ 2 (n ≤ 11).

**The common repairs, in pictures.**

(a) **Clean gap insertion (E = 0).** Open a cell where the brackets passing over it are exactly the longest ones. They stretch by one, which frees one length, and the new leaf hangs by that length. This is how the smallest bad case DH(2,1) gets its leaf at v:
```
  5  |______________|          6  |_________________|
  4  |___________|  .          5  |______________|  .
  3  |________|  .  .    →     4  |___________|  .  .
  2  .  |_____|  .  .          3  .  |________|  .  .    new cell 2 hangs on 5 (old v=4) by length 3
  1  .  |__|  .  .  .          2  .  .  |_____|  .  .
     1  2  3  4  5  6          1  .  .  |__|  .  .  .
                                  1  2  3  4  5  6  7
```

(b) **Flip (the most common R = 1 repair).** The end graft puts the new leaf on the end hub. One old leaf of that hub then pivots its bracket over its own foot and lands on the mirror vertex 2ℓ − hub, which is the vertex that wanted the leaf. Any single-move transfer of a *leaf* is a flip, because the leaf must keep its foot. Example, leaf wanted at 5: bracket 2 goes 1–3 → 3–5, so leaf 3 hops from hub 1 to vertex 5:
```
  7  |____________________|           8  |_______________________|
  6  |_________________|  .           7  |____________________|  .
  5  |______________|  .  .           6  |_________________|  .  .
  4  |___________|  .  .  .     →     5  |______________|  .  .  .
  3  .  |________|  .  .  .           4  |___________|  .  .  .  .
  2  |_____|  .  .  .  .  .           3  .  |________|  .  .  .  .
  1  .  .  .  |__|  .  .  .           2  .  .  |_____|  .  .  .  .
     1  2  3  4  5  6  7  8           1  .  .  .  |__|  .  .  .  .
```

(c) **Slide or jump of a non-leaf bracket (R = 1).** This re-hangs a whole branch. By the slide rule (Lemma 1), the new feet must lie in different pieces.

(d) **Two moves (R = 2).** The common forms are jump + slide and jump + jump, and sometimes a mirror pair: two brackets reflected about a common centre.

Some 15–20% of E = 1 repairs are "end cell plus one re-hang". The rest insert the cell inside, under 3–8 stretched brackets.

## 3. Building leaf by leaf from K₂

`onestep chain N c R|E` counts the trees reachable with every step costing at most c.

| n | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|
| trees | 11 | 23 | 47 | 106 | 235 | 551 | 1301 |
| R ≤ 0 | 10 | 20 | 36 | 72 | 136 | (caterpillars) | |
| R ≤ 1 | 11 | 23 | **46** | 104 | 232 | 544 | |
| R ≤ 2 | all | all | all | all | all | all | **1300** |
| E ≤ 0 | all | all | all | all | all | **547** | **1290** |
| E ≤ 1 | all | all | all | all | all | all | **all** |

- **c = 0 with R gives exactly the staircases** (2^{n−2} placements), hence the caterpillars.
  - Allowed orders: after each step the two end vertices are the newest leaf and the vertex it hangs on. Each new leaf goes on one of those two, so you walk along the spine, either adding another leaf to the current spine vertex or stepping onto the newest leaf.
  - This is Lemma 6 used repeatedly.
- **c = 0 does *not* give growth placements.** Pure extension adds a new *longest* bracket each time, a shortest-first build in which every intermediate stage is graceful. A growth placement adds brackets *longest first* on the fixed rail 1..n, and its intermediate stages have holes (README §11, §23). The two coincide exactly on staircases (Theorem 9; debt 0 in §23). So a growth placement is the leaf-by-leaf build in which the intermediate stages are graceful *only after condensing*.
- **R ≤ 1 misses:**
  - n=9: S(2,2,2,2)
  - n=10: S(2,2,2,2,1), and the tree with a degree-4 vertex carrying three legs of length 2, adjacent to a hub with 2 leaves
  - n=11: S(2,2,2,2,2) and two relatives
  - n=12: 7 trees, all spider-like with legs of length 2
  
  The miss is caused by the path, not by any single step: every (T, v) has a one-move repair from *some* labelling, but those labellings are not themselves reachable this way.
- **R ≤ 2 misses at n = 13:** only the tree whose degree-4 centre has four neighbours each carrying 2 leaves.
- **E ≤ 0 misses** long-armed trees:
  - n=12: S(5,3,3), and three trees with two branch vertices and long arms
  - n=13: 11 trees, including S(5,4,3), S(6,3,3), S(8,2,2), S(5,3,3,1) and S(4,2,2,2,2)
  
  The reachable placement counts grow by about 3.1–3.2 per vertex (69,276 at n = 13).
- **E ≤ 1 reaches every tree, n ≤ 13,** and 6,942,062 of the 8,733,628 tree placements at n = 13.

I re-checked the chain counts with an independent Python brute force (`chaincheck.py`) for R and E with c = 0, 1 and n ≤ 8; they agree.

## 4. Subdividing an edge

I counted only genuine subdivisions: the new tree is not also T plus a leaf somewhere.
- From the best labelling: E = 1 always, which is a gap insertion with one bracket re-hung onto the new cell (README §10's "put x in the middle of an edge"). R is 1 or 2: R = 2 for 3 cases at n = 9 and 1 at n = 10. **Observation**, n ≤ 10.
- From a fixed labelling the worst edge costs E = 3, 4, 5 at n = 8, 9, 10.

So subdividing costs exactly one more re-hang than adding a leaf.

## 5. What is restatement and what is new

**Restatement:**
- Pure extension is Lemma 6, and R = 0 chains are Theorem 2 (Rosa).
- E = 0 steps are Lemma 8's clean cut, here without the growth requirement.
- E = 1 is a §10 gap split.
- The double-hub arithmetic is H2 / Van Bussel 2004.
- R moves are Kotzig moves (Observation D).
- The leaf rule for 0-rotatability is the §7 leaf rule with "growth" dropped.

**New information (Observation unless marked):**
- The vertices that can never sit at an end are exactly double-hub middles failing H2, plus pendant paths from them (n ≤ 12). The "if" direction follows from the classical rule and the leaf rule; "no other cases" is the Observation.
- For every (T, v) with T on n ≤ 11 vertices, some labelling extends with E = 0 and R ≤ 1.
- From a fixed labelling the worst leaf costs n − 5 (n = 8..11).
- Clean gap insertion over *all* graceful labellings builds every tree on n ≤ 11 and **Fails** at n = 12 (smallest misses include S(5,3,3)). Compare README §9: the growth-only version already misses S(2,2,2) at n = 7.
- R ≤ 1 per step **Fails** at n = 9 (S(2,2,2,2)); R ≤ 2 per step **Fails** at n = 13 (the degree-4 centre with four 2-leaf hubs).
- **Conjecture (bounded repair, E ≤ 1):** every tree has a leaf-by-leaf build from K₂ in which each step is a gap insertion plus at most one re-hung bracket. Evidence: all trees on n ≤ 13. This was not checked against the literature.
- Dead end: R is not a good measure of how hard a step is. It counts rail position, so it treats a hub sitting mid-rail as expensive.

## Files

All in `/home/user/graceful/src/attack2/explore/onestep/`:
- `onestep.cpp`, built with `g++ -O2 -fopenmp`; run it as `enum N`, `rot N`, `dist n [sub [pure]]` or `chain N c R|E`.
- Independent checks: `rotcheck.py`, `chaincheck.py`, `check_rot_form.py`.
- Helpers: `describe_rot.py`, `describe_tree.py`, `smallpic.py`.
- Logs: `rot12.txt`, `dist9.txt`, `dist10.txt`, `dist11.txt`, `chain12.txt`, `chainE12.txt`, `chain13.txt`.

The early E ≤ 1 and E ≤ 2 sections of `chain12.txt` come from a version with an off-by-one bug and should be ignored. `chainE12.txt` and `chain13.txt` hold the corrected runs.

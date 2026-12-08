<!-- Helper hand-back, saved verbatim by the coordinator. -->

No class of placements can carry the induction if the peeling rule leaves the adversary any choice.** In every "online" game the builder loses by n ≤ 7, and seeing up to 5 leaves ahead does not help. So hypothesis H has to depend on the whole target tree: at least the root or the order of insertion must be chosen knowing T. That is the "regression" in your brief, now made exact.

Three candidates of that kind survive an exhaustive check of all trees on n ≤ 15; every pure-D rule fails at n = 14. Nothing is proved and nothing was committed. Status words follow CLAUDE.md.

The full table (about 45 candidates) is in `/home/user/graceful/src/attack2/explore/tourney/TOURNEY.md`. The predictions written before any test are in `/home/user/graceful/src/attack2/explore/tourney/EXPECTED.txt`, with outcomes appended. Tools are in the same folder: `tourney.cpp` (exhaustive chain test), `online.cpp` and `lookahead.cpp` (the online games), `univ.cpp`, and `bigsearch.cpp` (large trees).

**How the tests worked**
- **Test 1 (builder knows the tree):** for every tree, is there a chain whose order of arrival, read backwards, obeys rule R, with every placement in class C? This is necessary for H.
- **Test 2 (online game):** the adversary picks each next leaf within R, and the builder must answer with a legal move. If the builder loses at n, no class whatsoever is closed under the induction step for that rule. A closed class would give the builder a winning strategy.

**Online results** (`online.out`, `look.out`)

| Adversary's freedom | Moves | Builder loses at |
|---|---|---|
| any leaf | L | n = 5 |
| deepest layer | L | n = 5 |
| any vertex on the path from the root to the last vertex (DFS) | L | n = 6 |
| root or last vertex | L | n = 7 |
| up to 2 or 3 steps above the last vertex | L | n = 6 |
| the same games, one leaf of lookahead plus D | LD | n = 5–7 |
| two new leaves ending a longest path | D only | n = 7 / 8 |
| any leaf, lookahead K = 0…5 | LD | n = 5, then n = 7 for every K ≥ 1 |
| deepest layer, lookahead K = 2 / 4 | LD | n = 8 / 9 |

- The only game the builder wins (to n = 14) is "parent ∈ {last, parent of last}", which only produces caterpillars.
- With K ≥ n − 2 the builder knows the whole tree but not the starting edge or the order. So "every order of arrival can be realised" **Fails** at n = 7.
- **"Some leaf v such that every graceful labelling of T − v extends"** **Fails** at n = 6 with L (`1-0 1-2 1-3 0-4 4-5`). With LD it **Fails** at n = 8 (the path P8). Restricting to placements that are themselves LD-buildable changes nothing up to n = 10.

**Test 1 highlights** (exhaustive, smallest counterexamples are in the table)
- **Survive n ≤ 15:**
  - DEEP LD from the centre: layer by layer, any order within a layer.
  - BFSF LD from some root: one fixed BFS order, children by decreasing subtree size.
  - ANY LD with ONESIDE: every vertex has all its descendants on one side of it.
  - DEEP LD with ROOT0: the root stays at label 0 throughout.
- **LPE D** (a leaf ending a longest path, D only) survives n ≤ 14. At n = 15 five trees hit the node cap; those are undecided, not failures.
- **Pure-D rules die at 14:**
  - DPE D (D on both ends of a longest path) survived n ≤ 13, then **Fails** at n = 14 on `1-0 1-2 1-6 0-7 0-12 2-3 3-4 4-5 7-8 8-9 9-10 10-11 12-13`.
  - DEEP D from the centre **Fails** at n = 14 on the same tree.
  - BFSF D from some root **Fails** at n = 13.
- **Fixing the root more tightly kills survivors:**
  - BFSF LD from the centre **Fails** at n = 14 (3 trees); from every root at n = 10.
  - DEEP LD from every root **Fails** at n = 10.
  - Root at 0 or at an end, for every root or the centre, **Fails** at n = 6 (a vertex that can never carry 0).
- **Every DFS rule fails:**
  - With L, at n = 7 on the spider S(2,2,2).
  - With LD from some root, at n = 13 on S(4,4,4) and S(3,3,3,3). Inside a leg, consecutive DFS vertices are adjacent, so D cannot help.
- **Other failures:**

  | Rule or class | Fails at |
  |---|---|
  | layer order with L only | n = 10 |
  | L only with longest-path ends | n = 12 |
  | SPINE with L or D | n = 7 |
  | ALPHA | n = 7 |
  | TPROOT (each feed at a gap whose two receivers are the root and the fed vertex) | n = 5 (P5) |
  | TPWALK (the gap's other receiver is the vertex fed in the previous step) | n = 10 |
  | sibling-pair D | n = 12 (no better than L alone) |
  | cousin D | n = 13 (spider 5,5,2) |
  | ONESIDE combined with layer order | n = 14 (spider 6,5,2) |

**Large trees** (random search, 20 s cap per tree, 4 trees in each of 4 families per size; every "not built" is a cap hit, not a proof that no chain exists). Trees built, out of 16 per size:

| Rule | n = 30 | n = 50 | n = 100 |
|---|---|---|---|
| ANY LD (baseline for the search itself) | 16 | 14 | 5 |
| DEEP LD | 16 | 10 | 3 |
| DEEP D | 15 | 6 | 2 |
| BFSF LD | 11 | 2 | 3 |
| BFSF D | 7 | 2 | 2 |
| DPE D | 6 | 1 | 2 |

At n = 100 almost everything that got built was a spider. The fixed-order rules fall off fast under this search, so their n ≤ 15 survival has no support at scale yet.

**Expected vs actual:** I expected DPE D to fail at 8–10 and BFSF LD and ONESIDE to fail early; all three survived much longer. I expected DFS LD to survive; it fails at 13. I expected long lookahead to rescue the online game; it does not.

**The two most promising survivors**
1. **DEEP LD from the centre: build the tree layer by layer outward from the centre, any order within a layer, L or D moves.**
   - Survives all trees n ≤ 15 (7,741 trees at 15, 9 s); "some root" gives the same. It is also the best large-tree performer after the unrestricted baseline.
   - The root is fixed by the tree, and the order is free only inside a layer. Since the online game with this rule is lost at n = 5–9, H cannot be a class of placements of a single ball around the centre.
   - It would have to be a statement about the ball of radius k together with the whole next layer: "the placement of B_k(centre) can absorb layer k+1, given in full". That is the natural next thing to formalise and test.
2. **ANY LD with ONESIDE: for some root, every vertex has all its descendants on one side of it, at every step.**
   - Survives all trees n ≤ 15. It is the only purely drawable, recursive class that did: a nested band picture where every subtree hangs to one side of its root.
   - Its weakness is that it needs a free peeling order: combined with layer order it fails at n = 14.
   - A runner-up for "order-universality": one fixed canonical BFS order from a well-chosen root (BFSF LD) also survives n ≤ 15. The builder only picks the root and the placements. But it fails from the centre at n = 14, and the large-tree search is weak.

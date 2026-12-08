# Tournament: which (peeling rule, class) could be the induction hypothesis?

**Main result: no class of placements, however it is chosen, can carry an induction when the peeling order leaves the adversary any real choice. Every such "online" game is lost by n ≤ 7, even when the builder sees up to 5 leaves ahead.** So the hypothesis must depend on the whole target tree. In practice the builder must choose the order of peeling, or at least the root, knowing T. Three rules survive the exhaustive test to n = 15, and all three are of that kind:

- layer order from the centre (DEEP LD C);
- one fixed canonical BFS order from some root (BFSF LD E);
- the drawable nested class ONESIDE (ANY LD ONESIDE E).

Pure-D rules all fail at n = 14. The diameter-ends rule DPE D and the layer rule DEEP D C are examples.

Status words follow CLAUDE.md. "Survives n ≤ N" means: **Observation**, every tree on n ≤ N checked exhaustively by `tourney.cpp`.
Nothing was committed.

## Terms

- **Moves.** L is single-leaf insertion (README Lemma IC). D is double-leaf insertion (`legmove/PROOF_IC2.txt`). LD means either move at each step.
  - A D step adds two leaves that are two consecutive R-peels read backwards. Both leaves hang on old vertices.
  - With D only, the seed is the edge when n is even and P3 when n is odd.
- **Test 1 (existential).** For every tree there is a chain whose arrival order, read backwards, obeys rule R, with every placement in class C. This is necessary for any hypothesis of the form (R, C).
- **Test 2 (online game).** The adversary chooses each next leaf, subject to R. The builder must answer with a legal move.
  - Losing at n means: **no class whatsoever** is closed under the induction step for that R and move set beyond n−1.
  - The losing argument: a closed class would be a winning strategy for the builder.
- **Roots.** E = some root works; A = every root works; C = the centre, or either centre when there are two.

### Rules

| Rule | Meaning |
|---|---|
| ANY | any leaf |
| LPE | a leaf ending a longest path |
| DPE | D on the two ends of a longest path, D only |
| DEEP | deepest leaf of a rooted tree, i.e. insertion layer by layer |
| BFSF | one fixed BFS order: children by decreasing subtree size, ties by canonical form |
| DFS | some DFS preorder |
| DFSH / DFSL | fixed DFS preorder, heavy child first / light child first |
| SPINE | a longest path first, then layers away from it |
| SIBF | D on two sibling leaves, forced whenever such a pair exists |
| SIBP | D only on sibling pairs, L anywhere |
| COUSIN | deepest leaves, D only on cousin pairs |

### Classes

| Class | Meaning |
|---|---|
| ALL | no restriction |
| ROOT0 | the root at label 0 throughout |
| ROOTEND | the root at label 0 or m throughout |
| ALPHA | an α-labelling at every step |
| ONESIDE | for every vertex, all its descendants lie on one side of it |
| TPROOT | each feed at a usable gap whose two receivers are the root and the fed vertex (two-pointer) |
| TPWALK | each feed at a gap whose other receiver is the vertex fed in the previous step |

## Test 1: existential chains (`tourney.cpp`, exhaustive, all trees)

The first counterexample listed under each failure is the first in gentrees order at the smallest failing n. It is not necessarily the only one.

| Candidate (R, moves, C, root) | Status | Smallest counterexample / notes |
|---|---|---|
| ANY L ALL | **Fails** n=12 (4 trees) | `1-0 1-2 0-6 2-3 3-4 3-5 6-7 7-8 7-10 8-9 10-11` (= README "no buildable placement") |
| ANY D ALL / ANY LD ALL | survives n ≤ 13 | already known to n ≤ 17 (`legmove/`) |
| LPE L | **Fails** n=12 | `1-0 1-2 1-6 0-8 2-3 3-4 3-5 6-7 8-9 9-10 10-11` |
| LPE LD | survives n ≤ 13 | |
| LPE D | survives n ≤ 14 | n=15: 5 trees **hit the node cap** (undecided, not failures), e.g. `1-0 1-2 1-4..1-11 0-12 2-3 12-13 13-14` |
| DPE D (both diameter ends at once) | **Fails** n=14 (7 trees, 4 of them capped) | `1-0 1-2 1-6 0-7 0-12 2-3 3-4 4-5 7-8 8-9 9-10 10-11 12-13` (not capped). Survived n ≤ 13. |
| DEEP L, root E or C | **Fails** n=10 | `1-0 1-2 0-5 2-3 3-4 5-6 5-8 6-7 8-9` |
| DEEP LD, root E | survives n ≤ 13 | |
| DEEP LD, root A | **Fails** n=10 | same tree, root 6 |
| **DEEP LD, root C** | **survives n ≤ 15** | 7,741 trees at n=15, 9 s |
| DEEP D, root E | survives n ≤ 13 | |
| DEEP D, root C | **Fails** n=14 (2 trees) | same tree as DPE at n=14 |
| BFSF L, root E | **Fails** n=10 | `1-0 1-2 0-5 2-3 3-4 5-6 5-8 6-7 8-9` |
| **BFSF LD, root E** | **survives n ≤ 15** | one fixed order per root; the builder chooses only the root and the placements |
| BFSF LD, root C | **Fails** n=14 (3 trees) | `1-0 1-2 0-6 0-11 2-3 2-5 3-4 6-7 6-10 7-8 8-9 11-12 11-13` |
| BFSF LD, root A | **Fails** n=10 | `1-0 1-2 0-5 2-3 3-4 5-6 5-8 6-7 8-9`, root 6 |
| BFSF D, root E | **Fails** n=13 (3 trees) | `1-0 1-2 1-5 0-6 0-11 2-3 3-4 6-7 6-10 7-8 8-9 11-12` |
| BFSF D, root C | **Fails** n=10 | `1-0 1-2 1-3 1-4 0-5 0-8 5-6 5-7 8-9` |
| BFSF LD ROOT0 / ROOTEND, root E | **Fails** n=13 (1 tree) | `1-0 1-2 1-5 0-8 2-3 2-4 5-6 5-7 8-9 8-12 9-10 9-11` |
| DFS L (any child order), root E | **Fails** n=7 | spider S(2,2,2) `1-0 1-2 0-3 0-5 3-4 5-6` |
| DFS LD, root E | **Fails** n=13 (2 trees) | S(4,4,4), S(3,3,3,3): within a leg, consecutive DFS vertices are adjacent, so D cannot help there |
| DFS LD, root A | **Fails** n=7 | S(2,2,2), root = centre |
| DFSH / DFSL L, root E | **Fails** n=7 | S(2,2,2) |
| DFSH LD, root E | **Fails** n=13 | S(4,4,4) |
| DFSL LD, root E | **Fails** n=7 | S(2,2,2) |
| DFSH / DFSL LD, root C | **Fails** n=7 | S(2,2,2) |
| SPINE L / SPINE D | **Fails** n=7 | S(2,2,2) |
| SPINE LD | survives n ≤ 13 | |
| SIBF (forced sibling D) | **Fails** n=4 | P4 `1-0 1-2 0-3`. Under the forced rule, P3 cannot be reached by L (its centre has two leaves), and the two end leaves of P4 are not siblings. As formalised, the rule is too blunt. |
| SIBP (sibling D, L anywhere) | **Fails** n=12 | no better than L alone |
| COUSIN LD, root E | **Fails** n=13 | `1-0 1-2 0-6 0-11 2-3 3-4 4-5 6-7 7-8 8-9 9-10 11-12` (spider 5,5,2) |
| ANY LD ROOT0, root E (some vertex sits at 0 throughout) | survives n ≤ 13 | |
| ANY LD ROOT0 / ROOTEND, root A or C | **Fails** n=6 | `1-0 1-2 1-3 0-4 4-5`: a vertex that can never carry 0 (Van Bussel type, README "Which vertices can carry 0") |
| DEEP LD ROOT0, root E | **survives n ≤ 15** | |
| DEEP LD ROOTEND, root E | survives n ≤ 13 | |
| DEEP D ROOT0 / ROOTEND, root E | **Fails** n=8 | `1-0 1-2 0-5 2-3 2-4 5-6 5-7` |
| LPE LD ROOT0, root E | survives n ≤ 13 | |
| DPE D ROOTEND, root E | **Fails** n=12 | `1-0 1-2 0-7 2-3 2-6 3-4 4-5 7-8 8-9 9-10 10-11` |
| ALPHA (L or LD) | **Fails** n=7 | S(2,2,2) has no α-labelling (classical) |
| **ANY LD ONESIDE, root E** | **survives n ≤ 15** | drawable nested-band class: each vertex's descendants all on one side of it |
| DEEP LD ONESIDE, root E | **Fails** n=14 | spider S(6,5,2) `1-0 1-2 0-7 0-12 2-3 3-4 4-5 5-6 7-8 … 10-11 12-13` |
| DEEP LD / D ONESIDE, root C | **Fails** n=6 / 7 | |
| BFSF LD ONESIDE, root E | **Fails** n=12 | |
| TPROOT (L), root E | **Fails** n=5 | `1-0 1-2 0-3 3-4` (P5) |
| TPWALK (L) | **Fails** n=10 | `1-0 1-2 0-5 2-3 3-4 5-6 5-8 6-7 8-9`; survived n ≤ 9 |

## Test 2: online games (`online.cpp`, `lookahead.cpp`; `online.out`)

| Game (adversary's freedom; builder's moves) | Builder loses at |
|---|---|
| ANY; L | n=5 |
| DEEP (parent at depth ≥ D−1); L | n=5 |
| DFS (parent on the root–last path); L | n=6 |
| parent ∈ {root, last}; L | n=7 |
| parent within 2 or 3 steps above the last vertex; L | n=6 |
| parent ∈ {last, parent of last}; L | **wins to n=14**. This only generates caterpillars, so it is not informative (README Lemma IC(iii)). |
| the same five free games with one-step lookahead plus D (LD2) | n=5, 5, 7, 7, 7 |
| DPE: two new leaves that end a longest path; D only | n=7 (odd) and n=8 (even) |
| ANY with lookahead K = 0, 1, 2, 3; L | n=5, 6, 7, 7 |
| ANY with lookahead K = 0…5; LD | n=5, 7, 7, 7, 7, 7 |
| DEEP with lookahead K = 2 / 4; LD | n=8 / n=9 |

With K ≥ n−2 the builder knows the whole tree but not the seed edge or the order. So "every arrival order is realisable" **Fails** at n=7 even with LD.

**Universally insertable leaf** (`univ.cpp`; `univ.out`). The candidate: "T has a leaf v such that *every* graceful labelling of T−v extends".

| Version | Status | Smallest counterexample / notes |
|---|---|---|
| L | **Fails** n=6 | `1-0 1-2 1-3 0-4 4-5`; best leaf extends 6 of 8 labellings |
| L, at n=10 | — | only 19 of 106 trees have such a leaf |
| LD (a leaf or a non-adjacent pair) | **Fails** n=8 | first: the path P8, best pair 16 of 24 |
| LD, restricted to LD-buildable labellings | **Fails** n=8 | same failures; buildability is no filter at this size |

## Large trees (`bigsearch.cpp`, randomised DFS, 20 s cap per tree, 4 trees per family; `big_summary.out`)

Every "not built" is a **cap hit, not a proof** that no chain exists. The ANY LD row is the baseline for the search's own power.

| rule | n=30 (16) | n=50 (16) | n=100 (16) |
|---|---|---|---|
| ANY LD (baseline) | 16 | 14 | 5 |
| DEEP LD (centre first) | 16 | 10 | 3 |
| DEEP D | 15 | 6 | 2 |
| BFSF LD | 11 | 2 | 3 |
| BFSF D | 7 | 2 | 2 |
| DPE D | 6 | 1 | 2 |

Per family: DEEP LD built 4/4 for uniform, thin, leafy and spider trees at n=30, and 3, 4, 0, 3 of 4 at n=50. At n=100 every rule built only spiders (2 or 3 of 4), plus 2 thin trees for the baseline. The fixed-order rules fall off fast under this search, so "survives n ≤ 15" for BFSF LD is not yet supported at scale.

## Expected vs actual (see `EXPECTED.txt`)

**Right:**
- Online games lose early.
- L-only rules fail at n ≤ 12.
- SIBF fails at once.
- ALPHA fails at 7.
- TPROOT fails at 5–6.

**Wrong:**
- DPE D was expected to fail at 8–10; it survived to 13 and failed at 14.
- DFS LD was expected to survive; it fails at 13 (spiders S(4,4,4)).
- BFSF LD from some root was expected to fail at 11–13; it survives to 15.
- ONESIDE was expected to fail at 8–10; it survives to 15.
- The ANY LD lookahead game was expected to win once the lookahead was large; it loses at 7 for every K.

## Files (all in this folder)

| File | What it does |
|---|---|
| `tourney.cpp` + `run.sh` | Test 1 |
| `cands*.txt` → `results1–5.txt` | Test 1 inputs and outputs |
| `online.cpp`, `lookahead.cpp` | Test 2 → `online.out`, `look.out` |
| `univ.cpp` | universally insertable leaf → `univ.out` |
| `bigsearch.cpp`, `genbig.py` (seed 1), `runbig.sh` | large trees → `big_*.out`, `big_summary.out` |

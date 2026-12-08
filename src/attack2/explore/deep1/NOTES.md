# deep1: a machine for D, what it can reach, and where a structural induction breaks

Working notes, 8 Dec 2026. Not committed. Status words as in CLAUDE.md. Every number below
comes from a script in this directory (commands at the end).

## What was found (summary)

1. **D with both points in one gap has a machine as clean as the two-stack one.** Call gap `g`
   a *comb gap* `(r, s)` (`s − r` even, `≥ 0`) when the brackets crossing it have exactly the
   lengths `r, r+2, …, s−2` and `s, s+1, …, m`. An L-gap is the comb `(r, r)`. Then D with
   both new points in gap `g` is legal **iff** `g` is a comb gap. The two new lengths are `r`
   (short) and `s+1` (long). The three gaps beside the two new points are again comb gaps,
   with types given by one rule: *start from `(r+2, s+2)`; where the short bracket crosses,
   it pulls `r` back by 2; where the long bracket crosses, it pulls `s` back by 2*. For
   `s = r` a gap crossed only by the long bracket gets `(r+1, r+1)`. So comb gaps play the role
   that usable gaps play in the two-pointer lemma, with **two depths** `r ≤ s` instead of one.
   Status: **Observation** (every placement `m ≤ 8`, `comb.py`, 0 failures). The argument in
   §1 is complete and short, from Lemma IC2, but not refereed.
2. **D across one old vertex (`mu = 1`) between two comb gaps** is legal iff the lengths of
   `z`'s brackets form an interval `[r, r+j−1]` (`j = deg z`) and the brackets passing over
   `z` are exactly `[r+j, m]`. The new lengths are `r` and `r+j+1`. **Observation** (`m ≤ 8`,
   `d1table.py`), argument in §1. Afterwards at least one gap next to a new point is a comb gap
   (`m ≤ 8`). That fails for D across `z` when the gaps beside `z` are not both combs (40
   moves at `m ≤ 8`, `anyD.py`).
3. **A single walk with these moves builds almost everything.** In the *comb walk* every move
   is at a comb gap, or across a vertex flanked by comb gaps, and touches the points just
   inserted; there are no restarts. It builds every tree on `n ≤ 14` vertices from some edge
   (**Observation**, `lfmu`, cap 3 s, 0 not found).
   * Allowing any D of width `mu ≤ 1` in the walk builds every tree on `n ≤ 16` except
     exactly one. The exception is the **H-tree** `H(2,2;6;2,2)` at `n = 15`: two vertices,
     each carrying two legs of length 2, joined by a bare path of 6 edges. It has **no** such
     walk (exhaustive).
   * Width `mu ≤ 2` builds the H-tree, every tree on `n ≤ 15`, and all 1,349 hard trees at
     `n = 16, 17`.
   * Without the walk restriction, L + D(`mu ≤ 1`) builds all 1,514 hard trees on 12–17
     vertices. L + D(`mu = 0`) does not (exhaustive failures: `S(2,2,10)` and the H-tree at
     n = 15, one tree at 16, three at 17).
4. **Reachability.** In the L-walk the obstruction is exact and rigid. An alternating walk of
   cross moves at depth `r` is a `(2r−1)`-periodic rotation: the vertex fed at step `t` is the
   one created at step `t − (2r−1)`. Because `r` never decreases, the number of legs in
   rotation never drops. A leg that ends kills the walk unless the vertex fed just before still
   has demand. Status: argument complete (§2), not refereed, so **Observation** (23,610 steps
   on real placements, `rotation.py`).
   * D at an L-gap reaches depths `r−1` and `r+1`, in fixed pairs (§2).
   * Over all LD-buildable placements, every vertex of every tree on `n ≤ 10` vertices can be
     fed by L (**Observation**).
   * Using L-buildable placements only, this **Fails** first at `n = 8`, and in 15 of the 17
     failures with `n ≤ 10` the vertex that cannot be fed is the **tip of a leg** (§2).
5. **Induction.** The best hypothesis found is R(T, v): *T has an LD-buildable placement in
   which v is an L-receiver* (**Observation**, every rooted tree with `n ≤ 10`). Its inductive
   step goes through by the conveyor (Lemma C) whenever v has a leaf neighbour. It breaks at
   leaves and bare vertices, for one structural reason: **a feed keeps the fed vertex as a
   receiver but moves the other receiver by one label, so the induction controls only one
   receiver.** The other hypotheses tried:
   * "one walk from the single vertex v": **Fails** at `n = 9` for every D width (§3);
   * "root at label 0": **Fails** at `n = 6`;
   * "root fed at depth 1": **Fails** at `n = 5`; "root fed at depth ≤ 2": **Fails** at `n = 9`;
   * "every edge can be the seed": holds for L + D on every tree-edge pair with `n ≤ 11`
     (**Observation**), and **Fails** for L alone at `n = 7` (`S(2,2,2)` from a tip edge).

## Expectations written before runs

* E1. L + D restricted to `mu = g2 - g1 = 0` (both points in one gap) builds all 4
  hard trees at n = 12 and most at n = 13-15. — RIGHT (all of 12–14; 111 of 113 at 15).
* E2. L + D with `mu <= 1` builds every hard tree n = 12..15. — RIGHT (and 16, 17).
* E3. One walk (every move at a gap touching the points just inserted), L only: fails already
  at n = 7 or 8 (beyond caterpillars it needs deep moves; guess lobsters only). — WRONG: the
  one-walk L machine builds every tree n ≤ 9 from some edge; first failure `S(2,2,5)` at
  n = 10; 6 failures at 12, 18 at 13.
* E4. One walk with L + D(mu <= 1): builds every tree n <= 12 from an edge. — RIGHT (to 14;
  first failure at 15).
* E5. "Every tree is built by one walk starting at the middle gap of ANY prescribed edge" fails
  by n = 8. — WRONG by one: first failures at n = 9.

## §1 The machine for D

### Comb gaps (both points in one gap, "D0")

Labels `0..m`; gap `g` is the slot before label `g`. Read the rail from the gap as two stacks:
`A_i` = label `g − i` (left, depth `i`), `B_j` = label `g − 1 + j` (right). A bracket from
`A_i` to `B_j` has length `i + j − 1` and crosses the gap; brackets inside one stack do not.

**Definition.** `g` is a comb gap `(r, s)`, `s − r ∈ {0, 2, 4, …}`, when its crossing set is
`{r, r+2, …, s−2} ∪ {s, …, m}`. (An empty crossing set, at the end gaps, is `(m+1, m+1)`.)
The picture: an upper interval of crossing lengths with a comb of single holes below it.

**Lemma CG.** D0 at gap `g` (new points `X` = label `g`, `Y` = `g+1`) is legal iff `g` is a
comb gap `(r, s)`; the new brackets have lengths `r` and `s+1`. The receivers, in the stacks of
the old placement:

| new bracket | on `X` | on `Y` |
|---|---|---|
| short, length `r`   | `A_r` or `B_{r−1}` | `A_{r−1}` or `B_r` |
| long, length `s+1`  | `A_{s+1}` or `B_s` | `A_s` or `B_{s+1}` |

One bracket is short and one long, on different new points; all 8 combinations occur. The
three new gaps `gL` (left of `X`), `gM` (between) and `gR` (right of `Y`) are comb gaps:

| crossed by | type |
|---|---|
| neither new bracket | `(r+2, s+2)` |
| short only | `(r, s+2)` |
| long only | `(r+2, s)`; for `s = r`: `(r+1, r+1)` |
| both | `(r, s)` |

Here `X`→left crosses `gL`; `X`→right crosses `gM, gR`; `Y`→left crosses `gL, gM`; `Y`→right
crosses `gR`. With one point (L at an L-gap) this is Lemma 2.1 of `band2/PROOF.txt`.

*Argument.* The stretch word of IC2 has `c_d = 2` on the crossing set `C` and `0` elsewhere.
With no `1`s, the IC2 form `0^a (1|20)* 2^b` reads `0^a (20)^k 2^b`, i.e. `C` is the comb
`(a+1, a+1+2k)`; the free lengths are `a+1 = r` and `m−b+2 = s+1`. After the move an old
crossing bracket has one end `≤ g−1` and the other `≥ g+2`, so it crosses all three new gaps,
with length `d+2`. An old non-crossing bracket lies inside one stack and crosses none of them.
`C+2 = {r+2, …, s} ∪ [s+2, m+2]` is the comb `(r+2, s+2)`. Adding `r` gives `(r, s+2)`; adding
`s+1` gives `(r+2, s)` (or `[r+1, m+2]` when `s = r`); adding both gives `(r, s)`. Which new
bracket crosses which new gap is read off the positions. ∎ Checked for every placement `m ≤ 8`
with every legal hanging (`comb8.out`, 0 failures).

Consequences.
* `r` and `s` never decrease, as `r` does not in Corollary 2.2.
* Crosswise hanging (`X` right, `Y` left) leaves `gM` of the same type `(r, s)`. This is a
  **D0 conveyor**, the analogue of Lemma C. The legmove report looked for a conveyor for D;
  it exists, but its state is a comb, not an L-gap.
* Hanging both new points on one side moves `k = (s−r)/2` up or down by one at `gM`.

### D across one vertex (`mu = 1`, "D1")

New points on both sides of the old vertex `z`.

**Lemma D1C.** If both gaps beside `z` are comb gaps, D1 is legal iff `z`'s bracket lengths are
exactly `r, r+1, …, r+j−1` (`j = deg z`) and the brackets passing over `z` are exactly
`r+j, …, m`. The new lengths are `r` and `r+j+1`.

*Argument.* The word has `2` on the brackets over `z` (set `C`), `1` on `z`'s brackets (`Z`)
and `0` elsewhere. The left gap has crossing set `p = C ∪ Z_left`, the right one
`q = C ∪ Z_right`. Suppose the word has a tile `20` at `d, d+1`.
* In a comb every element below its tail is isolated, so `d+1 ∉ p` gives `d+2 ∈ p`; likewise
  `d+2 ∈ q`. Since `Z_left ∩ q = Z_right ∩ p = ∅`, this forces `d+2 ∈ C`: after a `20` comes
  a `2`.
* Also `d−1 ∉ Z`: otherwise `d−1, d` are consecutive in `p` (or `q`) with `d+1` missing, which
  is impossible in a comb.

So every tile is `20` and `Z = ∅`, contradicting `deg z ≥ 1`. Hence the word is `0^a 1^j 2^b`.
∎ Checked for `m ≤ 8` (`d1table8.out`).

The post-state is not clean. Some of the four new gaps can be non-combs; `d1table8.out` lists
them by hanging. At least one is always a comb (`m ≤ 8`). For D1 across a vertex whose sides
are not both combs (tile words like `aBa`), 40 moves at `m ≤ 8` leave no comb gap beside the
new points (`anyD.py`). So D1C is the part of D1 worth keeping in the machine.

### The comb walk, and how much it builds

The state is a placement and the last inserted points. The moves are L at an L-gap, D0 at a
comb gap, and D1C across a vertex, each touching the last points. This builds all trees on
`n ≤ 14` vertices from some edge (`wc10..14.out`, 5,352 trees at 10–14, 0 not found; `n ≤ 9`
follows from the L + D0 walk). On the hard trees: 112 of 113 at 15 (the H-tree has none), all
at 16 and 17 (`hwc*.out`).

| moves | scope | not built |
|---|---|---|
| L only, one walk | all trees | first `S(2,2,5)`, n = 10; 6 at 12; 18 at 13 |
| L + D0, one walk | all trees | first `S(2,2,8)`, n = 13 |
| L + D(`mu ≤ 1`), one walk | all trees n ≤ 16 | only `H(2,2;6;2,2)`, n = 15 |
| L + D(`mu ≤ 2`), one walk | all n ≤ 15, hard 16–17 | none |
| L + D0, free gaps | hard trees 12–17 | 0, 0, 0, 2, 1, 3 (all exhaustive) |
| L + D(`mu ≤ 1`), free gaps | hard trees 12–17 | none |

The L + D0 failures are:
* `S(2,2,10)` and `H(2,2;6;2,2)` at n = 15;
* at n = 16, a cherry and a fork of two 2-legs joined by a bare path of 6 edges;
* at n = 17, `H(2,2;8;2,2)` and two relatives.

Every failure seen has a vertex with two legs of length 2 at the end of a long bare path.

## §2 Reachability

**Index form (exact).** In the L-walk (Lemma S, `lobster2/PROOF.txt`) every vertex keeps its
stack and its order. Each pointer moves by ±1 only when the vertex under the *other* pointer is
fed. Without a target every old vertex is reachable. With a target the cost is demand: moving a
pointer one step spends one child of the vertex under the other pointer. So reachability is
the rook walk of `lobster2` §2 with demand budgets, not a depth condition.

**Rotation lemma (L-walk).** If the feeds alternate sides and are all cross moves (so `r` is
fixed), the vertex fed at step `t` is the vertex created at step `t − (2r−1)`.

*Argument.* A vertex created at step `t'` lands at depth 1 on side `S`. With alternation the
pushes alternate sides, so after steps `t'+2, t'+4, …` its depth is `2, 3, …`. It reaches
depth `r` after step `t' + 2r − 2`, which pushed onto `S` and so fed the other side. Step
`t' + 2r − 1` feeds `S`, i.e. this vertex. ∎ (`rotation.py`: 23,610 steps, 0 failures.)

So an alternating cross walk at depth `r` grows exactly `2r − 1` paths in lockstep; for
`r = 1` this is the zigzag. The count `2r − 1` matches the `2t + 1` legs of the stacking
theorem of §13, where the walk starts at an end gap with `r = t + 1`; that match is a reading,
not checked further. Since `r` never decreases, the rotation never gets shorter. When a
scheduled tip has no demand, the only legal L feeds are of the vertex fed one step earlier
(twin, or a deep move); if that vertex has no demand either, the walk is dead.

**This is the trapped leg:** in a region of paths, the first leg to end kills the walk unless
all remaining legs end together.

**Depth tax.** Suppose at some moment `v` (a receiver at depth `r`) is the only vertex with
demand. Then no child of `v` can be fed by L until `v` has been fed `r` times by cross moves.
(A child put on `v`'s own side by a deep move never becomes a receiver this way.) D0 at an
L-gap lowers this to `r − 1`, because of the short receiver at depth `r − 1`.

**What D adds at an L-gap `(r, r)`.** By Lemma CG (both orientations), D0 feeds one of these
pairs:
* the same receiver twice: `{A_r, A_r}`, `{B_r, B_r}`;
* a receiver and the vertex one below the other side's receiver: `{A_r, B_{r+1}}`,
  `{B_r, A_{r+1}}`;
* a receiver and the vertex one above the other side's receiver: `{A_r, B_{r−1}}`,
  `{B_r, A_{r−1}}`;
* the two neighbours of one receiver on its own side: `{A_{r−1}, A_{r+1}}`,
  `{B_{r−1}, B_{r+1}}`.

So a vertex one above or one below the receiver depth can be fed. The price is that it is fed
together with a receiver of the other side, or with its mirror at depth `r ∓ 1` on its own
side. That is how a parked leg tip next to the receiver is reached without a third vertex
paying for the pointer step. At a comb `(r, s)` the long bracket reaches depth `s` or `s + 1`,
i.e. as deep as the comb is wide.

**Which vertices can ever be fed (all placements).** For each rooted tree `(T, v)`, the
question is whether some buildable placement of `T` has `v` as an L-receiver (`rooted.py`,
`bare.py`):

| n | rooted trees | not feedable, L-buildable placements | not feedable, LD-buildable placements |
|---|---|---|---|
| ≤ 7 | all | 0 | 0 |
| 8 | 115 | 1 | 0 |
| 9 | 286 | 4 | 0 |
| 10 | 719 | 12 | 0 |

The smallest case that L cannot feed (n = 8) is the tip `v` of the leg `v–a–b`, where `b` also
carries a cherry (a vertex with two leaves) and a leg of length 2: `((((()())(()))))`. Of the
17 such roots up to n = 10:
* 15 are leaf tips like this;
* one is bare (not a leaf, no leaf neighbour);
* one has a leaf neighbour.

With D, every vertex of every tree on `n ≤ 10` vertices is feedable (**Observation**).

**Within one walk the reach is limited.** Take the tree on 9 vertices with centre `0` and
branches `0–1–2–3`, `0–7–8` and `0–4` (with leaves 5, 6). It has no one-walk build starting
from the leaf `3`, for L + D of any width (`edgewalk.py`, exhaustive). The start is forced: the
zigzag `3, 2, 1, 0` at `r = 1`, which leaves receivers `1` (no demand) and `0` (two branches of
different shape due). Free gaps (restarts) build it.

## §3 Induction hypotheses tried

| hypothesis on `(T, v)` | result |
|---|---|
| `v` at label 0 in some graceful placement (no buildability asked) | **Fails**, n = 6: `v` of degree 2 whose neighbours carry 2 and 1 leaves (`((()())(()))`). Literature on 0-rotatability not rechecked here. |
| `v` fed at depth `r = 1` (an L-gap with `r = 1`, or D0 short at a comb with `r = 1`) | **Fails**, n = 5: centre of the path `P5`. |
| `v` fed at depth `r ≤ 2` | **Fails**, n = 9: e.g. `v` with three children carrying 2, 2, 1 leaves. With L only, `r ≤ 3` fails at n = 9. |
| one walk from the single vertex `v` | **Fails**, n = 9 (the §2 example), any D width; holds n ≤ 8. |
| one walk from a prescribed seed edge, D width ≤ 1 | **Fails**, n = 9: `P9` from either middle edge (width 2 fixes it). |
| prescribed seed edge, free gaps, L only | **Fails**, n = 7: `S(2,2,2)` from any tip edge. |
| prescribed seed edge, free gaps, L + D | **Observation**, every tree-edge pair n ≤ 11 (3,957 pairs). |
| R(T, v): `v` an L-receiver in some LD-buildable placement | **Observation**, every rooted tree n ≤ 10. |

R implies the conjecture that matters here (every tree is LD-buildable: add one leaf at `v`),
so it is the natural hypothesis.

**The inductive step.** Let `T'` be a tree and `w` a vertex; we want R(T', w) from R on
smaller trees.

* If `w` has a leaf neighbour `ℓ`: take R(T' − ℓ, w) and feed `w`; by Lemma C, `w` is again a
  receiver of the next gap. **This case of the step is proved** (Lemma C is Proved, README §15).
* If `w` is a leaf at `u`: R(T' − w, u) feeds `u`. But the new point `w` is a receiver of the
  next gap only when `r = 1` (Lemma C), or, with D0, when it is a short receiver at depth
  `r−1 = 1` (`r = 2`). The depth at which `u` can be fed is not bounded (rows 2–3 of the
  table), so this route fails; smallest instance: `u` = centre of `P5`.
* If `w` is bare (not a leaf, no leaf neighbour): whatever leaf `ℓ` (at `v`) is removed, `w`
  must be a receiver after `v` is fed. After a feed the receivers are `v`, the *other*
  receiver moved by one label (Lemma 2.1), and any gaps elsewhere that happen to survive
  (Lemma ST). So one needs a placement of `T' − ℓ` in which `w` sits one label beyond `v`'s
  partner: a condition on labels, not on the tree.

**Where it breaks, precisely.** A feed hands the induction exactly one receiver for free: the
fed vertex, by the conveyor. The second receiver is slaved to the label order and moves by one
per feed. Strengthening R to two prescribed receivers does not close: feeding one of them moves
the other off its vertex, so the hypothesis for `T'` would need three prescribed vertices for
`T`, and so on.

The walk-based forms avoid labels but die on depth:
* `r` (and `s`) never decrease along a walk;
* the depth tax grows with `r`;
* the rotation lemma forces subtrees grown in one walk to be braided `2r − 1` at a time rather
  than nested.

A subtree cannot be grown as a black box at a receiver of depth `r ≥ 2` unless its root has at
least `r − 1` children.

**What remains to be proved for a structural induction.** One of two things, neither tested:
* (a) A supply of fresh low-depth gaps (restarts) that exists in every buildable placement
  next to a prescribed vertex. Depth-1 L-gaps are exactly α-labellings (Rosa), which not every
  tree has, so this must use combs or D1C windows.
* (b) An invariant in which the *pair* of receivers is a tree property, e.g. "`v` and a
  prescribed neighbour of `v` are the two receivers of one comb gap".

## Files and commands (all in this directory)

```sh
python3 comb.py 8 > comb8.out          # Lemma CG: legality, receivers, post types, m <= 8
python3 d1table.py 8 > d1table8.out    # Lemma D1C and D1 post types, m <= 8
python3 d1scan.py 8; python3 anyD.py 8 # D1 windows by tile word; comb gap after any D
python3 rotation.py                    # rotation lemma on real placements
python3 bld.py 9                       # LD- and L-buildable placements m <= 9 (bld9.pkl)
python3 rooted.py 9; python3 bare.py 9; python3 rdepth.py 9 > rdepth9.out   # §2 table, §3 rows 1-3
python3 edgewalk.py 9 walk 1 LD        # one walk from a prescribed edge
python3 edgewalk.py 8 free 0 L         # prescribed seed edge, L only
python3 edgewalk.py 11 free 100 LD > edge_freeLD.out
g++ -O2 -o lfmu lfmu.cpp               # lfind + env MAXMU (D width), WALK, WALKEND, D1COMB
MAXMU=0 ./par.sh LD 5 ../legmove/hard15.txt h15_LD0.out          # L + D0, free gaps
WALK=1 MAXMU=1 ./par.sh LD 3 ../legmove/all15.txt w15_LD1.out    # one walk, width <= 1
D1COMB=1 WALK=1 MAXMU=1 ./par.sh LD 3 ../legmove/all14.txt wc14.out   # comb walk
```

`*.out` files from `lfmu` are raw run logs; `bld9.pkl` is a cache; `lfmu`, `lfmu2` are
binaries (`lfmu2` = the same source, built after `D1COMB` was added; `par2.sh` calls it).

# How far from graceful: defects, and comparing Younso's examples with ours

**What was found.**

1. **The author's count is right, and it is sharp only at the very end.** In a longest-first build of a target tree
   T, let d(node) be the least defect of any way of finishing the line (any labels for the dots not yet placed). The
   author's bound is d ≤ j, j = brackets still to place. Measured on every node of every tree on m ≤ 11 dots:
   **d ≤ min(j, max(1, k − 1))**, k = brackets already placed. The bound d = j is reached only for j ≤ 4; one bracket
   placed already costs 1 for some edges, and the defect a build is pushed into is limited by what has been placed as
   much as by what is still to come. **Observation** (all trees, m ≤ 11, 8.7 million dead ends at 11; §4).
2. **Dead builds are almost graceful.** Every line that a chain of sorted-gap inserts and near-miss moves reaches but
   cannot finish (class N, all trees on 11 and 12 dots with up to 8 dots missing, and on 10 dots with up to 4) has a completion with defect at most 1,
   apart from **3 lines** (two at 11 dots, one at 12) whose best completion has defect 2. Roughly half of the dead lines
   with 2 or more dots missing even have a graceful completion: the chain is what fails, not the line. **Observation**
   (§4.3).
3. **Cancelling one defect is not a local repair.** Lines with defect 1 (one length doubled, one missing) can be
   strict local minima under every swap and one-dot shift: smallest at 8 dots, the spider with legs 1, 3, 3 (§3).
   The share of defect-1 lines one move from a graceful line falls from 97% (m = 5) to 27% (m = 10); "within two
   moves" **fails** at m = 8 and "within three" at m = 10. The defect ≤ 1 lines of a tree fall apart into many pieces
   (210 of the 235 trees at 11 dots). At 30 dots only 3 of 20 canonical defect-1 lines are within two moves (§2, §5).
4. **One level higher the landscape has no traps.** For every tree on m ≤ 11 dots the lines with defect
   ≤ 2 form one connected piece under swaps and shifts, and from every defect-2 line a walk that never goes above
   defect 2 reaches a graceful line. So "allow one extra missing length, then descend" never gets stuck in this range.
   It is a search, not a repair: at 30 dots such a walk finds a graceful line for 17 of the 17 trees it was run on,
   but moves 25 to 30 of the 30 dots. **Observation** (all trees, m ≤ 11; 183 million lines of defect ≤ 2 at m = 11; sampled at 30 and 50 dots, §3, §5).

The idea of Part B, measuring how far a tree is from graceful and following the defect through a build, is the
author's (21 December 2026; quoted in §2). The quantity is classical: m − 1 − def(T) is the **gracesize** of T
(Rosa and Širáň, *Bipartite labelings of trees and the gracesize*, J. Graph Theory 19 (1995), not opened here; their
bound of about 5m/7 is described in [arXiv:1402.0196](https://arxiv.org/abs/1402.0196) as a bound on the α-size, which
bounds the gracesize from below; Letzter, Pokrovskiy and Williams, *On the gracesize of trees*,
[arXiv:2511.11331](https://arxiv.org/abs/2511.11331): gs(T) ≥ (1 − ε)n for large n). Status words: Observation (with
the bound), Fails (smallest counterexample), "argument written, not refereed". Nothing here is refereed. Every number
comes from a program in this folder (§6); expectations were written before the runs in [`expected.md`](expected.md).
Section 1 (Part A) compares Younso's examples with ours.

---

## 1. Younso's two-edge arm and our stuck trees

**Result.** Younso's counts are reproduced exactly with our code, and his 12-vertex target is **not** one of our four
12-dot trees without a single-insert chain: it has such chains, and in some of them y (the tip of the arm) is the last
dot added. His statement and ours have different quantifiers and neither implies the other. All 144 of his
separated joint insertions are *one-band moves*: the line after x alone has an **up band of width 1** (length M+1
doubled, M missing), and y then repairs it by our rule B2. None of them is our near-miss move N or its mirror, and
none is the two-leaf rule T4 (x is not a leaf); read backwards, his joint insertion is our pendant 2-path peel (P2,
[`src/unstick_multi`](../unstick_multi/core.cpp), FINDINGS rows 36–37).

Sources: A. Younso, *Graceful trees from prescribed path extensions*,
[hexagon:2612.01478v1](https://hexagonmath.org/2612.01478v1), 12 Dec 2026, p. 4, paragraph "A two-edge arm can
require separated simultaneous insertions"; A. Younso, *A ranked-degree obstruction to graceful leaf insertion*,
[hexagon:2612.01473v1](https://hexagonmath.org/2612.01473v1), Theorem 2. Both state that AI agents developed the
arguments; neither is refereed. All counts below are from [`younso.py`](younso.py), [`younso2.py`](younso2.py),
[`rootedarm.py`](rootedarm.py), [`younso_t2.py`](younso_t2.py) in this folder.

### 1.1 The counts

Predecessor P on 10 vertices: edges AB, BC, BD, Cu, Dr and four leaves at A. Target P + r–x–y on 12.

| quantity | Younso | here |
|---|---|---|
| graceful orders of P (bijections, the four leaves at A distinguishable) | 1,152 | 1,152 (48 up to permuting those leaves) |
| graceful first insertions of x at r | 384 | 384 |
| graceful second insertions of y at x after one of them | none | 0 |
| joint insertions in adjacent slots | none | 0 |
| initial orders admitting a joint insertion in separated slots | 144 | 144 |
| rooted types on 1..9 vertices, each with a witness (successive, or joint adjacent) | 486, all | 486, all (1, 1, 2, 4, 9, 20, 48, 115, 286) |

Extended past his range with the same two rules: on 10 vertices exactly **one** of the 719 rooted types has no
witness, and it is his P rooted at r; on 11 vertices none of the 1,842 has none. Allowing the joint insertion in any two
slots, every rooted type on 1..11 vertices has a witness. Successive insertion alone fails for 1, 1, 3, 2, 2, 2 rooted
types on 6..11 vertices.

### 1.2 Is his target one of our four? No.

The target has degree sequence 5, 3, 2, 2, 2, 2, 1⁶ and is isomorphic to none of the four 12-dot trees without a
single-insert chain (FINDINGS row 33; listed by [`src/unstick_repair/unstick.cpp`](../unstick_repair/unstick.cpp)
`./unstick 13 - v`). It has single-insert chains: 12 of its 692 graceful lines (up to automorphism) reduce to one
edge by single peels. In those chains the last dot added can be one of the four leaves at A, or **y itself** (96 of the
16,608 graceful bijections of the target end a chain with y). So y can be added last; what fails is adding x and
then y to a finished P.

### 1.3 What his joint insertions are, in our language

Split each of the 144 joint moves into "x alone" and then "y". Three shapes, 48 each:

| line after x alone (P + x, 11 dots) | shadow of x's gap in P | x-bracket | y-bracket | final slots of x, y |
|---|---|---|---|---|
| up band, 3 doubled, 2 missing | top set {4..9} plus row 2 | 4 | 2 | 2 apart |
| up band, 4 doubled, 3 missing | top set {5..9} | 4 | 2 | 2 apart |
| up band, 5 doubled, 4 missing | top set {6..9} plus row 4 | 6 | 4 | 4 apart |

* Every middle line is a one-band line with an up band of width 1, made exactly as rule B5 says (a sorted top set
  plus one block below it; [`src/bandfix/WRITEUP.md`](../bandfix/WRITEUP.md) §2), and y repairs it exactly as rule B2
  says (y-bracket e ≤ M). So each is a one-band, width-1, repaired-at-once move (`Uwi` in the bandfix tournament)
  **with the second leaf hung on the first**.
* None is the near-miss N (that makes a down band) or its mirror `Uwnim` (that needs a top-set shadow *and* the
  repair e = M; the one shape with a top-set shadow has e = M − 1). This fits the observation of
  [`src/pairrule/WRITEUP.md`](../pairrule/WRITEUP.md) that the second leaf of an N move never hangs on the first
  (m ≤ 12).
* T4 (two leaves peeled together) does not apply: x is not a leaf of the target. Read backwards, the joint insertion
  is the pendant 2-path peel P2 of [`src/unstick_multi`](../unstick_multi/core.cpp).
* The 96 moves with slots two apart are covered by his own two-slot test (p. 5); the 48 with slots four apart are not
  (that test decides only new ranks differing by one or two).

### 1.4 Quantifiers: neither statement implies the other

* **Younso (p. 4):** for this P and this r: for *every* graceful line of P and every graceful insertion of x at r,
  there is no graceful insertion of y at x (and no adjacent joint insertion). The line of P is arbitrary; the last
  two dots and their order are prescribed.
* **Ours (FINDINGS row 33):** for the tree T there is *no* sequence of graceful lines from one edge to a line of T,
  each a single insert of a leaf into the previous; the order of the dots is free, and every intermediate line must
  itself be built this way.
* Ours does not imply his: a line of P that is not chain-built is not covered by ours. His does not imply ours: his
  target has chains (§1.2), so "x then y onto P" failing says nothing about chains with another order. On his own
  target the two statements come apart in fact: his obstruction holds, ours does not.
* What ours does imply: if T has no chain, then for every way of writing T as a smaller tree plus a pendant 2-path,
  no chain-built line of the smaller tree takes x and then y. So the four 12-dot trees give further prescribed-arm
  obstructions of the restricted (chain-built) kind, not of his kind.

### 1.5 The 486 rooted types against our data

His 486 = 1 + 1 + 2 + 4 + 9 + 20 + 48 + 115 + 286, every rooted tree on 1 to 9 vertices (OEIS A000081), and the
reproduction agrees. Both questions first fail at a 12-vertex target: his has one bad rooted type at target size 12
and none at 13; ours (any chain of single inserts) has 4 bad trees at 12 dots and 11 at 13. With a second move added
both failures disappear in the ranges checked: his separated joint insertion rescues every rooted type to 11
vertices (target 13); our near-miss move rescues every tree to 16 dots (README §25).

### 1.6 His Theorem 2 donor (hexagon:2612.01473v1) as a defect example

The donor 12, 24, 03, 04 is our stuck 5-path line (FINDINGS row 47). With the new leaf on vertex 2, **every** insertion
gives a line with defect exactly 1 (one length doubled, one missing), for s = 0..4 padding leaves. The least number of
label swaps from such a line to a graceful line of the target is 2 at every gap when s = 0, so his two transpositions
are optimal there; for s = 1..4 exactly four gaps (1, 2, 4, 6) need one swap and the other s + 2 gaps need two. This is the cancellation question of
Part B in its smallest instance.

## 2. Defect: the easy direction, and cancellation of one defect

### 2.1 The author's idea and the definitions

In the author's words (21 Dec 2026): *"consider the construction of a tree of size n which we are not sure if it can
be gracefully labeled. at n-1 (ie before the last bracket is placed) it can at most affect 1 labelling. so, the tree
is at most 1 less than graceful. the n-1 tree is therefore at most 2 less than graceful. and so on."*

A **line** of a tree T on m dots is a bijection of its dots to the slots 0..m−1 (counted below up to automorphisms of
T, i.e. as a tree drawn on the slots). Its **defect** is the number of lengths in 1..m−1 that occur on no bracket,
equivalently m − 1 minus the number of distinct lengths. def(T) = least defect over all lines; T is graceful iff
def(T) = 0; m − 1 − def(T) is the gracesize. A *defect-1 line* has one length D doubled and one length M missing.

### 2.2 Easy facts (argument written, not refereed)

**F1 (adding a leaf costs at most one).** Take a line of T − ℓ on slots 0..m−2 with defect δ and length set S, the
parent of ℓ on slot p. Put ℓ on a new top slot m − 1: the old lengths do not change and ℓ's bracket has length
e = m − 1 − p. The new line has defect δ if e ∉ S (in particular if p = 0, e = m − 1) and δ + 1 if e ∈ S; in the
second case e is doubled and m − 1 is missing. A new bottom slot (every old slot moves up one, lengths unchanged)
gives length p + 1 instead. So **def(T) ≤ def(T − ℓ) + 1**, with +0 whenever some optimal line of T − ℓ has the parent
on an end slot or has e (or p + 1) among its missing lengths. For a graceful line of T − ℓ the top insert is graceful
exactly when p = 0 and the bottom insert exactly when p = m − 2: this is the classical end insert (README Lemma 6).

**F2 (consequences).** If every tree on m − 1 dots is graceful then every tree on m dots has def ≤ 1. With Fang's
verification of all trees on at most 35 vertices ([arXiv:1003.3045](https://arxiv.org/abs/1003.3045)), every tree on
36 dots has a line missing at most one length, and def(T) ≤ |T| − 35 for every T.

**F3 (chains).** If deleting k leaves one after another leaves a tree S, then def(T) ≤ def(S) + k (F1, k times). So
def(T) ≤ |T| − |S| for every subtree S in a known graceful class. Best subtrees from classical classes:
caterpillars (Rosa 1967; the largest caterpillar subtree has max over paths P of Σ_{v∈P}(deg v − 1) + 2 dots),
diameter ≤ 5 (Hrnčiar–Haviar 2001; the dots within distance 2 of an edge), any 35 dots (Fang). On uniform random
trees ([`b1bounds.py`](b1bounds.py), 200 trees each) the best of these gives def ≤ 1.0 on average at 36 dots, 14.3
at 50 (29% of the dots), 49 at 100 (49%), 809 at 1000 (81%). For large trees this is far worse than the gracesize
theorems above (defect at most about 2m/7 by Rosa–Širáň, o(m) by Letzter–Pokrovskiy–Williams).

**This is the trivial direction.** Defects only accumulate: F1 to F3 never remove a missing length, they only bound
how many pile up. The content of the conjecture is that the one missing length can always be cancelled. The rest of
this write-up measures how hard that cancellation is.

### 2.3 The canonical defect-1 line and its repair

The line F1 produces from a graceful line of T − ℓ, the leaf on the new top slot, parent on p ≥ 1, has e = m − 1 − p
doubled and m − 1 missing: a band touching the top, which no single insert of a further leaf repairs (README §25, B3
corollary). Here the tree is kept and the labels are changed. Moves: X = swap two dots, H = move one dot to another
slot (the dots in between shift by one), F = reverse a branch whose dots occupy an interval of slots. Bracket slides
(README §1) and the transfers of Hrnčiar and Haviar change the tree, so they are not moves on a fixed tree.

* **Moving the leaf alone** repairs iff the graceful line of T − ℓ has a sorted gap for ℓ on its parent (README §24,
  T2; exact). For e = 1 (parent on the second-highest slot) it always does: move ℓ to the bottom gap, its bracket
  becomes p + 1 = m − 1.
* **Distance to a graceful line of the same tree** (`repair m top`, all graceful lines of every T − ℓ, every parent
  slot; m = 11 shown, columns: one / two / three moves, more; last column: the leaf alone repairs):

| e = m−1−p | 1 move | 2 | 3 | more | leaf alone |
|---|---|---|---|---|---|
| 1 | 23,576 | 0 | 0 | 0 | 23,576 |
| 2 | 13,733 | 9,291 | 552 | 0 | 11,255 |
| 3 | 11,213 | 11,356 | 1,007 | 0 | 10,919 |
| 4 | 9,490 | 13,049 | 1,037 | 0 | 7,184 |
| 5 | 7,144 | 15,150 | 1,282 | 0 | 4,192 |
| 6 | 6,086 | 16,381 | 1,109 | 0 | 4,192 |
| 7 | 7,973 | 14,641 | 962 | 0 | 7,184 |
| 8 | 12,350 | 10,633 | 593 | 0 | 10,919 |
| 9 | 12,662 | 10,444 | 470 | 0 | 11,255 |

  The parent in the middle of the line is the hard case; the leaf move is symmetric in e ↔ m − e. **Observation**
  (m ≤ 11): every canonical line is within **three** swap/shift moves of a graceful line of the same tree; two do not
  suffice from m = 8 (6 lines at m = 8, e.g. e = 2).
* **Families where it is always one move** (every leaf, every graceful line of T − ℓ, every parent slot; m = 6..10):
  the star and the double stars with 1 or 2 leaves on one centre, at every m = 6..10, plus three sporadic trees (the
  path on 6 dots; on 8 dots a 4-edge path with three leaves at one end; D(4,4) on 10 dots); 4, 3, 4, 3, 4 trees at
  m = 6..10.

### 2.4 All defect-1 lines

`repair m all` (every defect-1 line of every tree; X and H moves):

| m | defect-1 lines | 1 move | 2 moves | 3 moves | more |
|---|---|---|---|---|---|
| 6 | 462 | 360 | 102 | 0 | 0 |
| 7 | 3,176 | 1,916 | 1,260 | 0 | 0 |
| 8 | 22,672 | 10,450 | 11,932 | 290 | 0 |
| 9 | 175,776 | 62,340 | 104,424 | 9,012 | 0 |
| 10 | 1,440,564 | 388,892 | 868,688 | 182,852 | 132 |

**Fails**: "every defect-1 line is within two moves" at m = 8, e.g. edges 0-6 0-5 0-4 2-5 1-3 5-7 2-3 (2 doubled,
7 missing); "within three" at m = 10, e.g. edges 0-8 0-7 3-9 1-6 1-5 1-4 6-9 5-7 2-3 (3 doubled, 9 missing). Of the
132 lines at distance four or more, 94 miss the longest length, 36 miss m − 2 and 2 miss m − 3. Branch reversals (F) add
little: 52 extra one-move repairs at m = 8 and 1,556 at m = 10 (`dlines m 99`). No exact one-move rule in the style of
B1–B5 was found beyond the leaf-move case above; a shift of a leaf is a peel followed by an insert, so it is decided
by T1, T2 and B1–B5 composed, but swaps of inner dots were not reduced to a rule.

Younso's Theorem 2 donor (§1.6) is the smallest instance: every insertion gives defect 1, and two swaps are needed
and suffice at s = 0.

## 3. The defect landscape (B3)

Every labelled tree on the slots counted once (`dlines m 99`; totals are Cayley's m^(m−2)):

| m | lines | defect 0 | 1 | 2 | 3 | largest defect |
|---|---|---|---|---|---|---|
| 6 | 1,296 | 40 | 462 | 666 | 127 | 4 |
| 7 | 16,807 | 164 | 3,176 | 8,492 | 4,589 | 5 |
| 8 | 262,144 | 752 | 22,672 | 101,484 | 108,279 | 6 |
| 9 | 4,782,969 | 4,020 | 175,776 | 1,191,768 | 2,128,792 | 7 |
| 10 | 100,000,000 | 23,576 | 1,440,564 | 14,049,536 | 38,448,684 | 8 |

The largest defect m − 2 is the path drawn in order (every bracket of length 1). Defect-1 lines are 12 to 61 times as
many as graceful ones (m = 6..10).

**Lines with no improving neighbour** (no swap or shift lowers the defect): at defect 1 these are the lines not one
move from graceful (2, 102, 1,260, 12,222, 113,436, 1,051,672 for m = 5..10); at defect 2 none up to m = 7, then 418,
25,678, 911,262 (m = 8, 9, 10); at defect 3 none up to m = 9, 1,236 at m = 10; none at defect 4 or more (m ≤ 10).
So plain descent stalls, mostly one step from the goal.

**Strict local minima** (every swap and shift neighbour has larger defect): none at defect ≥ 2 (m ≤ 10); at defect 1,
**2 lines at m = 8**, 6 at 9, 716 at 10, 17,606 at 11 (`basins m 1`). The smallest is a mirror pair on the spider with
legs 1, 3, 3: edges 1-3 0-3 3-7 0-6 6-5 7-2 2-4 (centre on slot 3; lengths 2, 3, 4, 6, 1, 5, 2: 2 doubled, 7 missing).
Every swap or shift of it misses two lengths or more.

**Connectivity** (`basins m L`: union of the lines with defect ≤ L, edges = one swap or shift):

| m | trees | defect ≤ 1 disconnected | closed level-1 basins (defect-1 pieces with no graceful neighbour), lines | defect ≤ 2 disconnected | closed level-2 basins |
|---|---|---|---|---|---|
| 5–7 | 3, 6, 11 | 0 | 0 | 0 | 0 |
| 8 | 23 | 1 (the spider above) | 2 | 0 | 0 |
| 9 | 47 | 3 | 6 | 0 | 0 |
| 10 | 106 | 63 | 772 basins, 838 lines (sizes 1 to 4) | 0 | 0 |
| 11 | 235 | 210 | 20,432 basins, 23,928 lines (sizes 1 to 8; 0.19% of defect-1 lines) | 0 | 0 |

**Fails**: "for every tree the defect ≤ 1 lines are connected" at m = 8 (spider with legs 1, 3, 3). **Observation**
(every tree, m ≤ 11; 183,085,008 lines at m = 11): the defect ≤ 2 lines of every tree are connected, and every defect-2 line has a
path to a graceful line through lines of defect ≤ 2. So defect is a usable potential if one extra missing length is
allowed as a buffer, and not if none is. The closed level-1 basins are few (under 0.2%), but they exist at every size
from 8 on and grow in number faster than the lines.

## 4. The longest-first picture (B4)

### 4.1 Definitions

For a target tree T on m dots: brackets m−1, m−2, … are placed in turn as edges of T in growth order (each joins a
placed dot to an unplaced neighbour at distance equal to the length; the first is an edge of T on slots 0 and m−1,
both orientations). A node after k brackets has j = m − 1 − k left. d(node) = least defect over **all** completions
(the unplaced dots on the free slots in any way, not only growth); d = 0 iff the partial line extends to a graceful
line of T. The author's bound d ≤ j holds because the placed lengths are distinct. d can only stay or rise going down
(every completion of a child completes the parent); `lf` checks both on every node and finds no violation.
*live* = some growth completion exists below the node.

### 4.2 Measured (`lf m`, all trees; `lfsum.py`)

| m | largest d at j = m−2, m−3, …, 1 | dead ends | d still 0 at the dead end | d > 0 at least ⌊(m−1)/2⌋ brackets before death |
|---|---|---|---|---|
| 8 | 1, 1, 2, 3, 2, 1 | 12,678 | 3.0% | 40% |
| 9 | 1, 1, 2, 3, 3, 2, 1 | 102,964 | 2.3% | 23% |
| 10 | 1, 1, 2, 3, 4, 3, 2, 1 | 916,218 | 1.8% | 32% |
| 11 | 1, 1, 2, 3, 4, 4, 3, 2, 1 | 8,705,234 | 1.4% | 26% |

* **d ≤ min(j, max(1, k − 1))** at every node of every tree, m ≤ 11 (**Observation**). The author's bound is attained
  only for j ≤ 4. The first bracket alone gives d = 1 when the chosen edge of T is the longest edge of no graceful
  line of T (20 of 4,700 first brackets at m = 11).
* **Dead paths are doomed early.** On a path that ends with no growth child, d had usually turned positive well before:
  median 3 brackets before the dead end at m = 10, 11, and in a quarter to a third of cases half the build earlier.
  Only 1.4% of dead ends at m = 11 still had a graceful completion.
* **d = 0 is not a guide for growth.** Many nodes with d = 0 have no growth completion (at m = 11, j = 5: 95,348 of
  428,950), and there are *traps*: nodes with d = 0 all of whose growth children have d > 0 (85,552 at m = 11) or which
  have no growth child at all (122,154). So "always choose a bracket that keeps a graceful completion possible" can
  fail; the invariant a growth search needs is *live*, which is README Conjecture B (Horton's edge search
  conjecture), not d = 0. Every tree has a live root (m ≤ 11, as known).

### 4.3 Dead lines of build chains

The same question for build chains (README §24–25: sorted-gap inserts T2 plus the near-miss move N). A partial line of
T with r dots missing is *dead* if no chain finishes it; its completions insert the missing dots anywhere, old dots
keeping their order. Lines and live/dead from [`../endgame/eg.cpp`](../endgame/eg.cpp) `--classify`; least defect of
a completion from [`chaindef.cpp`](chaindef.cpp). Dead lines, all trees on n dots, class N:

| n | r | dead | best completion defect 0 | 1 | 2 |
|---|---|---|---|---|---|
| 11 | 1 | 361,061 | 0 | 361,061 | 0 |
| 11 | 2 | 200,059 | 93,330 | 106,727 | 2 |
| 11 | 3..7 | 170,763 | 121,799 | 48,964 | 0 |
| 12 | 1 | 3,084,318 | 0 | 3,084,318 | 0 |
| 12 | 2 | 1,612,563 | 752,738 | 859,824 | 1 |
| 12 | 3 | 874,178 | 579,070 | 295,108 | 0 |
| 12 | 4..8 | 598,187 | 501,974 | 96,213 | 0 |

At r = 1 dead and defect 1 coincide (every graceful single insert is a T2 insert), as the endgame write-up found. At
n = 10 every dead line with r ≤ 4 has a completion of defect ≤ 1. **Observation** (all trees n ≤ 12, r ≤ 8): every
dead line has a completion with defect ≤ 1 except 3 lines; the smallest, on 11 dots, tree edges 1-0 1-2 0-5 0-8 2-3
2-4 5-6 6-7 8-9 9-10, line (dots by slot) 5 1 8 6 9 10 2 7 0, the two leaves 3, 4 missing. So in the author's sense
a dead build is almost always "at most 1 less than graceful", whatever the number of dots still missing; and with
2 or more missing it is often (47% at r = 2, 98% at r = 8, n = 12) not less than graceful at all: the line extends
to a graceful line and only the chain cannot reach it.

## 5. Big cases (B5)

`bigrepair N 20 seed 2 STEPS`: uniform random tree, random leaf ℓ, a graceful line of T − ℓ by annealing, ℓ on the
top slot; then the exact distance 1 or 2 (swaps and shifts), and otherwise a walk of random swaps that never goes
above defect 2 (equal or lower accepted, higher within the cap one time in ten).

| N | trees | graceful at once (p = 0) | distance 1 | distance 2 | walk capped at defect 2 reached graceful | failed | no line of T − ℓ found |
|---|---|---|---|---|---|---|---|
| 20 | 10 | 2 | 1 | 2 | 5 | 0 | 0 |
| 30 | 20 | 0 | 0 | 3 | 17 (median 46,558 accepted swaps; 25 to 30 of 30 dots moved) | 0 | 0 |
| 50 | 20 | 0 | 0 | 0 | 5 (41 to 50 of 50 dots moved) | 2 (10^8 proposals) | 13 (annealer cap) |

So the level-2 statement of §3 is usable as a search at 30 dots, but it does not repair: the graceful line it finds is
an unrelated line of the same tree. The local version (a defect-1 line is a few moves from a graceful line) is already
false at m = 10 and at 30 dots holds for 3 of 20 canonical lines within two moves.

**What a proof along these lines would need.** Not "every defect-1 line is near a graceful line" (false). The
surviving statement is about the landscape: *for every tree, the lines of defect ≤ 2 are connected under swaps and
shifts.* With F1 it would give a route: graceful line of T − ℓ, add ℓ (defect ≤ 1), walk inside defect ≤ 2 to a
graceful line of T. A proof would need a reason why any defect-2 line has a non-increasing path down, e.g. a
potential finer than the defect (which lengths are missing, which doubled) that strictly drops along some swap. No
such potential was found. One restriction is certain: the strict local minima at defect 1 (§3) have every swap and
shift neighbour at defect ≥ 2, so **no potential that refines the defect** (defect first, anything after) can be free
of local minima under these moves from m = 8 on; a working potential must sometimes prefer a line with more missing
lengths.

## 6. Programs and commands

All in `src/defect/`; compile with `g++ -O2 -fopenmp`. `core.h` (lines, defects, tree canonical forms, using
`../treegen.h`), `enumlines.h` (every line with defect ≤ K exactly once: lengths from m − 1 down, c_d brackets of each
length, union-find with rollback).

| command | what | time |
|---|---|---|
| `python3 younso.py`, `python3 younso2.py`, `python3 rootedarm.py 11`, `python3 younso_t2.py 4` | §1 | seconds to a minute |
| `./dlines m 99 [two] [ex]` | §2.4, §3 counts, traps, one- and two-move repair | m = 10: several minutes |
| `./repair m all`, `./repair m top` | §2.3, §2.4 distances | m = 10 / 11: seconds |
| `./basins m 1`, `./basins m 2` | §3 strict minima, components, closed basins | m = 11, L = 1: 40 s; m = 10, L = 2: 83 s; m = 11, L = 2: 25 min, 5 GB |
| `./lf m`; `python3 lfsum.py lfM.txt` | §4.2 | m = 11: 6 s |
| `../endgame/eg N --classify 8 --rowsmin 1 --noext < treesN.txt > cN.rows; ./chaindef treesN.txt 8 < cN.rows` | §4.3 (trees: `python3 ../gentrees.py N` in a-b form, as `../endgame/exact.sh` does) | n = 12: about 10 min, 5 GB of rows |
| `python3 b1bounds.py N 200 1` | §2.2 F3 | seconds |
| `./bigrepair N TREES SEED 2 STEPS` | §5 | N = 50: 70 s |

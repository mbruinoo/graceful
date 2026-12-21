# How far from graceful: defects, and comparing Younso's examples with ours

(Part B results go here; section 1 is the comparison with Younso.)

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

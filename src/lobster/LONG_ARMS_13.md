# Lopsided junctions: put the small stretch inside the big branch

**Found.** A junction whose one branch is a single short stretch S and whose other branch B is itself a junction of two long
stretches can have its root at almost every place, **however much bigger B is than S**, with one new order: S, with the
junction and its parent stretch inside it, goes into the gap just above B's parent stretch. Two short gaps are left, so
it cannot yet be stacked under further junctions.

**Status: Observation** (exact checks of each structure on random sizes; one real tree). No proof is written. This is
(b) of the brief, partly: not (a), and no reason (c) for a gap that must stay.

![the new order, and the places reached](../../figures/long_arms13.png)

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, junction, parent stretch, rough labelling, (a)-(d), root on top at z, root free | as in [reader B's file](../../notes/proofs/long_arms_8_B_29dec.md) §§0-2 | |
| S | a single end stretch | 100 nodes |
| B | a junction over two end stretches X ≥ Y, with its own parent stretch | 1,066 + 800 nodes |
| w | the most nodes on the parent stretch of the new junction; B's parent stretch is 4 w | w = 1 unit |
| N | the junction over S and B | |
| the new order | B built with its root on top (its parent stretch R_B at the top of Y's root part); into the gap above R_B goes S, root on top at t, with the junction u and the parent stretch R above it; B's root is set free inside R_B and joined to u | picture |
| gap (missed) | places the orders used here do not reach | |

## 1. What was measured

[`rows.py`](longarms13/rows.py) builds each labelling in exact fractions, assigns every cut edge a boundary, and
re-checks halfway and (a)-(d) with a margin of w/3 + w/20 (what a later junction would ask). Conditions of the runs:
2 S + 200 w ≤ X − Y ≤ Y − 2 S − 200 w and S from 2,000 w to 6,000 w.

| run | places built | trees with a missed place |
|---|---|---|
| 60 junctions, |B| / S up to 2,534 | 7,020 of 7,080 | 60 of 60, each only at \|B\| − 3w |
| control: without the new order | 301 of 2,360 | 20 of 20 |
| control: X − Y < S/2 | 2,166 of 2,316 | 20 of 20 |
| control: X > 4 Y | 1,579 of 2,360 | 20 of 20 |

**The two gaps** ([`hole.py`](longarms13/hole.py), place by place): within about 6 w of \|B\| (which is \|N\| − S − w), and
from −1 w to 2 w about \|B\| − S. Their widths did not change with the sizes (12 junctions). Putting S into **other** gaps of B's line
([`brute.py`](longarms13/brute.py)) filled the places tried near \|B\|, but none of those tried near \|B\| − S.

**Why the new order works.** The one edge of B that crosses the gap above R_B runs into the rest of Y. Its free end has to
move by the length of S and R, and Y has room for that. So S is compared with Y (2 S below X − Y and Y), and **from
above nothing is asked**: |B| / S has no bound.

**Score.** With w = 1, every place outside the gaps was built for S = 8, 12, 20, 40, 100 and 1,000
([`score.py`](longarms13/score.py)). So S may be about **8 w**, a handful of parent stretches. (The sizes the page's
lemmas need for real nodes are far larger, as before.)

**A real tree.** X = 1,066, Y = 800, S = 100 units, root at 600, a place built by the new order: 9 blocks, 118,268
nodes, an exact α-labelling tested from the definition ([`certs/r10.txt`](longarms13/certs/r10.txt),
[`realize.cpp`](longarms6/realize.cpp)).

## 2. What it does not give

* **No new whole tree by itself.** N with a free parent stretch at its top is already covered: S outweighs that stretch
  ([README §43.8](../../README.md)). The new order matters only when N is a branch under further junctions.
* **Not yet a branch.** With the two gaps kept (drawn 8 w wide on each side),
  [`above.py`](longarms13/above.py) puts N under a junction of page twelve's kind: the gaps survive in 1,220 to 2,654 of
  3,000 junctions. So no theorem of README §43.10's kind follows yet.
* **Many small stretches in a row** would each move the earlier ones' free ends again, so their lengths add up: by the
  same count each must outweigh all those above it, which §43.8 already asks. Not measured.
* **B a junction of junctions** was not tried. The same count asks that B's crossing edges have room S.

## 3. Next, if wanted

Name the second gap that fills the places near \|B\| and find a third for \|B\| − S; then N is a branch with no gap and
page twelve's proof takes it as one of kind F. Method: Kotzig 1973, Lemma 5, as before; the placing of one branch inside
the other was suggested in the brief. Prior work: as on [page six](LONG_ARMS_6.md#7-prior-work); no new search.

`sh src/lobster/longarms13/run.sh`

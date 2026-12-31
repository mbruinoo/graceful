# Long stretches alone are enough: C·√n·ln n

31 Dec 2026 · asked for as a sketch ([SORTING §6](SORTING.md), second point) · builds on [`WEAVE.md`](WEAVE.md) (W§) and [`SORTING.md`](SORTING.md) (Lemmas 12, 13) · program [`spread.py`](spread.py) ([output](spread.out)) · one writer; [referee A](../../tools/meet/referee/sorting_A.md): **the proof below breaks at one place** (a row of Lemma 13 can make an arc longer than a stretch), with a mend; **unrefereed** until reader B has written it out ([brief](../../notes/briefs/2026-12-31_spread_readerB.md))

**Better page:** [`spread_B.md`](../../notes/proofs/spread_B.md), reader B: stronger (every stretch at least 30000·√N, no bound on the degrees, no logarithm). **That theorem is Proved** ([fresh reader](../../notes/proofs/long_stretches_fresh_31dec.md)); this page is kept as a record.

## 0. The result

> **Theorem 11 (unrefereed; stands on WEAVE.md §§1–6 and Lemmas 12, 13).** *For every Δ there is C such that every tree with n nodes, all degrees at most Δ, and every [stretch](../../GLOSSARY.md#rows-a-tree-built-in-rows) of length at least C·√n·ln n, has an [α-labelling](../../GLOSSARY.md#alpha-labelling). So it is graceful.*

*Prior work:* Zhang, *A polynomial order bound in the number of leaves for alpha labelings*, [hexagon 2612.06107v1](https://hexagonmath.org/2612.06107v1), 22 Dec 2026 (proof not checked by us), needs no condition on stretches or degrees but allows only about n^(1/50001) leaves, so it does not contain this theorem.

**There is no condition on the number of leaves L.** It can be as large as √n/(C ln n), for example in a balanced binary tree with every edge replaced by a path of the same length: there C′·L·(ln L)² is long enough for the paths. [Theorem 10](SORTING.md) allowed about n^(1/5) leaves; it stays useful for trees whose stretches are very unequal (from C·L² on).

**The idea.** In Theorems 8 and 10 one longest stretch H takes everything the others leave, and that needs w of size L². *Here nobody takes the rest.* Every stretch gets its share of the strands in all rows, and small differences are passed on from each stretch to the next in the list. This is already the way of Theorem 7 (W§6); with exact planning and fast sorting its constants become small.

![a tree of 46 nodes with three stretches, built in rows](../../figures/weave.png)

*The picture of WEAVE.md again: each colour is one stretch. What matters here is how many strands of each colour cross a row.*

**Words.** *Share* c_i: the number of strands of stretch S_i in a row. *Upper part, long part, exchange row, cap, arc, strand:* as in WEAVE.md.

## 1. Proof

N = n−1. S₁, …, S_m are the stretches, λ_i their lengths, λ the smallest; Σλ_i = N, so m ≤ N/λ. L ≤ m for L ≥ 3. S_m is the one that ends in the leaf z₂. C₁, C₂, … depend on Δ only.

**Constants.** w = 3^k is the smallest power with w ≥ 30N/λ, w > 9L and k ≥ Δ+2. So w ≤ C₁N/λ. K = 20k²+2 (Lemma 12).

**Upper part** as in W§5, with all special nodes except z₂: the fan (at most w rows), at most L special rows, at most 2k+81 rows of Lemma 13 for N mod w, with K or K+1 stages between two of them. Its height is h ≤ w+(L+2k+81)(K+2) ≤ C₂·w·k². It has at most 2wh edges, the mirrored fan at most w². The long part has R stages, Rw = N−(these). From λ ≥ C√n ln n we get w ≤ C₁√n/(C ln n), so w²k² is as small as we like against N. So **R ≥ 1000·h and R ≥ C₃·m·K**, with C₃ as large as we need, if C is large. And λ ≥ 30N/w ≥ 30R.

**Shares.** Everything made so far has known lengths: the end strands of each stretch down to the long part, the arcs, and the caps of the mirrored fan. Go through S₁, …, S_(m−1). Give S_i its two end strands, then arcs, and as many caps as half the number of its strands. Stop when Λ_i := λ₁+…+λ_i is met as closely as possible by F_i, the length of all pieces given out up to now, if they all run through the long part. An arc more with its cap adds 2R+O(h). So

> |Λ_i−F_i| ≤ R+O(h), and Λ_i−F_i is even

(even because the ends of all stretches are on the right sides, W§5). S_i has c_i strands, an even number, with c_i(R+O(h)) ≥ λ_i−2R−O(h), so c_i ≥ 27. S_m gets what is left: an odd number, for the same reason at least 27, as Σλ_i = N is exactly the number of all edges.

**Passing on.** For i < m let e_i = (Λ_i−F_i)/2, so |e_i| ≤ R/2+O(h). As in W§6: an exchange row at r_i takes two strands from S_i and gives two to S_(i+1); one at r_i′ gives them back. This changes F_i by 2(r_i−r_i′) and no other F_j. So we need **r_i−r_i′ = e_i exactly.** Both rows between 0.2R and 0.8R; if |e_i| < R/50, two pairs with e_i+R/10 and −R/10. At most 4m rows, each pair can be moved along an interval of length at least R/20, and R ≥ C₃mK: so all can be placed at distances more than 10K from each other and from the ends. *Nothing has to be corrected afterwards.*

At each moment S_i has at least c_i−8 ≥ 19 strands, so there are arcs to choose: never join the pieces of the two ends of a stretch. The strands are brought to their places by Lemma 12 (an odd permutation: exchange the two strands of an arc that is not concerned). Caps as in W§6. All Λ_i are met exactly for i < m, and Λ_m = N. The rest is W§6. ∎

## 2. The first example

*Balanced binary tree, L leaves, all m = 2L−3 stretches of length ℓ.* N = mℓ. The condition ℓ ≥ C√N ln N says ℓ ≥ C²·m·(ln N)². Every stretch gets about w/m strands, a constant number. This goes through.

[`spread.py`](spread.py) makes the exact plan (numbers only; no tree is written out) for L = 8, 16, …, 128, all stretches equal, and for lengths between 1 and 5 times the shortest: **8 of 8 plans right.** Check: in each row the strands add up to w, no stretch below 10 (the smallest seen: 32), every length exact, rows more than 10K apart. The lengths of the pieces of the upper part are taken at random within their bounds there, and one is added to a length where the parity needs it (in a real tree the sides see to that).

*Not checked by program:* a whole tree. The parts are: the rows ([`weave_tree.py`](weave_tree.py) and both referees of WEAVE.md), sorting ([`sorting.py`](sorting.py)), the plan (here).

## 3. Where the bound comes from

* **√n:** the two fans have about w² edges, w is at least the number of stretches (up to a constant), and most edges must lie in the long part. A stretch in the fan is as long as the fan is high. Shorter stretches would need branch nodes *inside* the fan.
* **ln n:** L special rows one below the other, each with K stages for sorting. Many special nodes in one row would remove it.
* *A wall for this method:* some row has at least n/(diameter+1) nodes ([WEAVE_POWER §2](WEAVE_POWER.md)).

## 4. For the referee

1. c_i ≥ 27 for S_m: F_i counts all pieces, but not the pieces of the upper part that belong to no stretch yet. Is everything given out at the end?
2. R ≥ C₃mK and R ≥ 1000h from the one condition λ ≥ C√n ln n; also for few leaves (then w is a constant, k = Δ+2).
3. Exchange rows of S_(i−1), S_i and of S_i, S_(i+1): at most 8 strands of S_i away at the same time?
4. Everything that W§§4–6 says with "bounded" is used here with explicit sizes. Is one missing?

## 5. Next

(1) Branch nodes inside the fan. (2) Many special nodes in one row; Lemma 11 of [`WEAVE_SHORT.md`](WEAVE_SHORT.md) does this for a bounded number. (3) Short stretches together with many leaves: with (2) this is the way towards [Theorem V](VANISHING.md).

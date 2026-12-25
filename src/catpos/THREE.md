# The poor end: one short exact block round v, then at most two long pieces

**Found (24–25 Dec 2026).** In case (b) of [INNER2.md](INNER2.md) one fixed shape of cut was enough for every pair (node v, place t) tried from 80 to 6,000 nodes:

> **X | B | M₂ | Y** or **X | B | M₂ | M₃ | Y**. *B has at most 11 nodes and contains v; it is labelled exactly. M₂ and M₃ are long and use Statement A′. X and Y are the two ends of the word and use [Statement N](../../notes/proofs/aprime_24dec.md) (exact tables up to 25 nodes).*

It needs A′ with a **smaller slope than the proved one**: 7n/24 instead of 8n/25, better 0.28n or less. The slope 8/25 comes from the sizes in the computed base, not from the argument (§4).

![a tree in four pieces, and the labelling they give](../../figures/three_pieces.png)

*Layout L1 on a tree of 25 nodes; script [`three_pieces.py`](../figs/three_pieces.py), which tests the labelling.*

| Claim | Status |
|---|---|
| With slope 8/25, two long pieces are **not** always enough, with B or without | **Fails**: the family of §3, 18 of 84 pairs at 1,500 nodes and 5 of 84 at 3,000 (B to 11 nodes; not searched for the smallest one) |
| Three long pieces **without** B are always enough | open; the 8 fixed layouts tried **fail** on a family that persists with n (§3) |
| The shape above, slope 7/24, reaches every pair of case (b) from 80 nodes on | **Observation**, sampled, 80 to 6,000 nodes (§2) |
| Long X: if X has at least μ(M₂) nodes on the side O, one long piece is enough | **Conjecture**: inequalities by hand in §1, parity not written; 268 of 268 by program |
| A′ with threshold ⌊7n/24⌋ − 3 | **Conjecture**; hand part unchanged from 72 nodes, computed base only partly finished (§4) |
| Case (b) for all n | **Conjecture**; no complete argument |

No novelty claim; no new literature search. One program for everything in §2 and §3; nothing here is refereed.

## 1. The recipe and its inequalities

Notation of [aprime_24dec.md](../../notes/proofs/aprime_24dec.md) and INNER2.md. R = side of v and its size, O = the other side. x_R, x_O, y_R, … = nodes of a piece on a side; |·| = all its nodes. μ(m) = threshold of A′. Case (b) gives |X| ≤ t (or ≤ 17) and t ≤ (R − 1)/2, so t ≤ R − 1 − t.

"P < Q" means: P gets lower places than Q on both sides. Terms of the size of B (at most 11) are left out below; the programs carry them exactly.

| Layout | order, low to high | which cut fixes t | conditions |
|---|---|---|---|
| **L1** | M₂ < X < B < Y | m₂_R = t − x_R | μ(M₂) ≤ x_s ≤ m₂_s̄; x_s′ ≤ y_s̄′ |
| **L0** | M₂ < B < X < Y | m₂_R = t | μ(M₂) + x_s′ ≤ y_s̄′ |
| **L2** | M₃ < X < B < M₂ < Y | m₃_R = t − x_R | some d with x_s + μ(M₂) ≤ d ≤ x_s + m₂_s, μ(M₃) ≤ d ≤ m₃_s̄; (X + M₂)_s′ ≤ y_s̄′ |
| **L3** | M₃ < X < M₂ < B < Y | (M₂ + M₃)_R = t − x_R | some d with x_s ≤ d ≤ x_s + m₂_s − μ(M₂), μ(M₃) ≤ d ≤ m₃_s̄; m₂_s″ ≤ x_s″; (X + M₂)_s′ ≤ y_s̄′ |
| **L4** | M₃ < M₂ < X < B < Y | the same | μ(M₂) ≤ x_s ≤ m₂_s̄; μ(M₃) ≤ m₂_s ≤ m₃_s̄; (X + M₂)_s′ ≤ y_s̄′ |

s, s′, s″ are the sides of the left node at the cuts. Steps change sides, so each may be chosen freely by moving a cut one step; s̄ is the other side. L0 to L4 are the readable members; the program tries every order in which the pieces can be joined, and also found 21340, 21430, 1230, 2130 (heights of X, B, M₂, M₃, Y).

*How to read L1.* B|M₂: M₂ is below, so its first node must have depth = place of B's last node = x_s. A′ allows that depth together with the last node on depth 0 or 1. Then Y is asked for place x_s′ (+0 or 1), which N gives.

**Long X, by hand (sizes only).** *Let x_O ≥ μ(M₂) in L1, with s = s′ = O. Then all conditions hold.*
* x_O ≤ m₂_R = t − x_R is |X| ≤ t: that is case (b).
* x_O ≤ y_R = R − t: x_O ≤ |X| ≤ t ≤ R − t.

This holds for every slope. What it leaves out: the terms of size |B|, and the parity rule. What remains is x_O < μ(M₂) ≤ 3μ·(t − x_R): **X short.** There L0 and L2 to L4 are needed, and I have **no** hand argument that they cover it.

**Why B is needed.** If everything right of v is leafed, as in (0 0 1)^k 1^m 0, all nodes there with two neighbours are piece ends. With v a piece end as well, the parity rule fixes the parity of its place, and near the middle place t = (R − 1)/2 no other cut has room. With v *inside* B its place is no longer tied.

## 2. Tests

[`three/block.cpp`](three/block.cpp) tries all cuts and all orders of the shape and checks the exact integer conditions with the parity rule. It answers "do the conditions have a solution"; it does not build the labelling.

| pairs, slope 7/24 | nodes | pairs | not reached |
|---|---|---|---|
| case (b), random words of several kinds | 100, 200, 400, 800 | 400 each | **0** |
| what the 8 layouts without B missed (surplus 3 or more) | 500–820 | 102 | **0** |
| the same, sample | 300–420 | 1,500 | **0** |
| tight corner (§3) | 420 and 800; 1,500; 3,000 | 168; 84; 84 | **0** |
| worst curve of a climb at 7/24 | 600 to 6,000 | 28 | **0** |

*Expected* for the first row: a few misses at 100. *Wrong*, none. Words of Theorem U were left out of the first two rows.

**All pairs** (spine node v, t ≤ (R − 1)/2), words outside Theorem U, sorted by [`classify.py`](three/classify.py):

| nodes | pairs | not reached by the shape | Lemma 1 | N on both sides of v | **(b)** | **(a) middle** |
|---|---|---|---|---|---|---|
| 60 | 22,315 | 2,171 | 1,914 | 20 | 39 | 198 |
| 80 | 39,569 | 3,678 | 3,577 | 50 | **0** | 51 |
| 120 | 56,351 | 4,354 | 4,173 | 46 | **0** | 135 |
| 200 (stopped early) | 20,325 | 1,523 | 1,484 | 4 | **0** | 35 |

"Lemma 1" and "N on both sides" are the size conditions of INNER2.md; their parity exceptions were not tested here.

## 3. How much room there is

For large n a word becomes a curve: the share of side R among the nodes, between 1/3 and 2/3 in every stretch. μ(m) becomes μ·m and all parity terms vanish. *Room* = the least slack of the inequalities, as a fraction of n, for the best cuts. Found by climbing towards bad words, about 30 climbs each: **an upper bound for the true least room, not a proof that it is positive.**

| slope μ | X, B, two long pieces, Y ([`limB.cpp`](three/limB.cpp), size of X ≤ 0.95 t) |
|---|---|
| 0.32 = 8/25 | **−0.0047** |
| 7/24 | 0.0001 (one coarser climb with X up to t gave −0.0004) |
| 0.28 | 0.0027 |
| 0.26 | 0.0073 |

* **The tight corner:** share 1/3 on the first two thirds of the word, 2/3 after it, t = R/2, |X| about 0.2 t. There μ·3 against 1 is all the room there is.
* At |X| = t the room is 0 for every slope. That is the condition |X| ≤ t itself, not a defect.
* *Without B* and with slope 8/25, three long pieces had room 0.001 to 0.002 on every instance tried; the greedy cover needed 16 layouts and was still growing ([`rooms.cpp`](three/rooms.cpp), [`cover.cpp`](three/cover.cpp)). With slope 0.26: 0.0125 on 75 instances.
* *A fixed set of 8 layouts without B*, slope 7/24 ([`words.cpp`](three/words.cpp)): random words 1,299 of 106,806 missed near 150 nodes, 34 of 146,538 near 300, 0 of 156,720 near 600. Then the family above, short irregular beginning + long leafed stretch: 33 of 154,494 at 500 and 69 of 168,564 at 800, 92 of these 102 at t = (R − 1)/2. **It does not die out**; B repairs it.

## 4. A′ with a smaller slope

The hand part of A′ uses its threshold only through (M1) to (M4). For **μ(m) = ⌊7m/24⌋ − 3**:
* (M1) holds for every slope. (M2) Q − μ(m) ≥ m/24 + 8/3 ≥ 3. (M3) 5m/24 − 4.5 ≥ 0 from m = 22 on. (M4) μ(24) = 4 as before; μ(n) ≥ 18 from **72** nodes on, not 66.
* The Tail Lemma does not contain μ.

So the hand part runs from 72 nodes, and the base is 18 to 71. The text of the proof, read literally by reader B's program with the new threshold ([`slope/recipe.py`](three/slope/recipe.py)): 139,988 demands at 72 to 130 nodes, 0 failures.

*Base for 7n/24, how far it is* (a demand = one word, one place for one end; "left" = not settled by one cut, so a labelling was searched):

| nodes | left | labelled | open |
|---|---|---|---|
| 28 to 39, every word | 208,700 | 208,700 | **0** |
| 40 to 43 | | **not finished** | |
| 44, 46, 47, 51 | about 1.39 million | evenly spread sample of 3,612, all labelled | 0 in the sample; **the rest not run** (about 12 processor hours) |
| 45, 48 to 50, 52 to 71 (walk run to 150) | 0 | | **0** |
| words of the families C, Z, E, 24 to 110 nodes | 6 of 57,071 not by one cut | 6 | **0** |

So nothing speaks against 7n/24, but it is not a theorem: the base has these two holes, there is one program lineage (reader B's code with the threshold as a parameter), and no referee has read it.

*Smaller slopes.* The one-cut walk leaves nothing open from 74 nodes at 0.26 and from 97 at 0.24 (run to 107 and 115); below that, demands remain that need labelling. The number depends much on the slope: 0.284 leaves 106 demands at 44 to 100 nodes, 0.26 leaves 475 (a demand here = sizes of the sides, p and q; each stands for many words). q ≥ 4 is enough at 28, 29, 30 nodes for every word. For a slope below 7/24 the formula is below 4 at 24 nodes, so the shortest piece allowed in the hand part must grow (25 nodes at 0.28, 27 at 0.26), and with it the Tail Lemma by a few nodes. **Not done.**

## 5. What is missing

1. **Short X** (x_O < μ(M₂)): a hand argument that L0, L2, L3, L4 cover it, with slope 0.28 or 0.26. In the limit this is a finite question about a curve and three cuts.
2. **Parity and the terms of size |B|** in all layouts.
3. **A′ with slope 0.28 or less**: base and Tail Lemma.
4. **The middle (a).** 419 pairs of the table; with B up to 15 nodes 54 are left. 377 of them have small t (0 to 14), but 42 at 120 and 200 nodes have t near n/5, so this is **not** only a small-size effect. The shape has long pieces only on one side of B; for a node in the middle they should be on both sides. Not tried.
5. **The two parity cases.** (ii) "v is the only node with two neighbours of its piece" is what B is for: v is then not asked for in a piece of that kind. (i) "the rest is 0 1^k" still needs Theorem U or a second cut. Neither is written out.
6. **From which size.** If the lost terms are about 5 nodes, room 0.0027 (slope 0.28) means about 2,000 nodes and 0.0073 (slope 0.26) about 700. *Estimates, not computed.* The base from 25 nodes up to there is not run. By program the shape itself worked from 80 nodes on.

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| B | the short piece that contains v; all its labellings are listed | red in the picture |
| long piece M | a stretch of at least 24 nodes for which A′ is used | blue |
| slope | the factor in the threshold of A′: 8/25, 7/24, … | |
| room | how far the tightest inequality is from failing, as a part of n | 0.0027 at 2,000 nodes: about 5 nodes |
| poor, rich | few, many nodes of v's side in a stretch: share near 1/3, near 2/3 | 0 1 0 1 0 1: the bare nodes 0 are all on one side, together with all the leaves of the 1s. That side has 2/3 (rich), the other 1/3 (poor) |
| surplus | how much one side can lead the other in bare steps over a stretch | Theorem U: at most 1 |

## Commands

```sh
cd src/catpos/three; F="-O3 -march=native -std=c++17 -fopenmp"; for p in block words limB cover fullk; do g++ $F -o /tmp/$p $p.cpp; done   # rooms.cpp is included by the others
# tables: notes/proofs/check_aprime/tables 25 400 3 /tmp/aprime/T   (10 seconds)
export MM=27 CA=7 CB=24                                                   # threshold floor(CA n/CB) - 3
python3 corner.py 1500 | /tmp/block /tmp/aprime/T                         # tight corner; CA=8 CB=25 for the failures; BN=, KMAX=2, SHOW=1
python3 allpairs.py 80 40 1 | /tmp/block /tmp/aprime/T | python3 classify.py
SMIN=3 RADM=2 ALLMISS=1 TL=11 /tmp/words layouts_724.txt /tmp/aprime/T 800 820 1000000 5 4   # layouts without B
XC=0.95 MU=0.28 /tmp/limB 11 21                                           # room in the limit
cd slope; for p in small walk walklist settle fam; do g++ $F -o /tmp/aprime/s$p $p.cpp; done
/tmp/aprime/ssmall /tmp/aprime/T 28 43; /tmp/aprime/swalk /tmp/aprime/T 44 150; /tmp/aprime/swalklist /tmp/aprime/T 44 51 60000000 > l; /tmp/aprime/ssettle /tmp/aprime/T l   # about 12 processor hours; not finished
/tmp/aprime/sfam /tmp/aprime/T 110; python3 recipe.py few 72 78; python3 recipe.py 1500 72 130 1
```

No tables are in the scratch store: the largest list (about 1.39 million left-over demands at 44, 46, 47 and 51 nodes) is rebuilt by `walklist`.

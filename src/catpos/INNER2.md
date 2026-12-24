# The inner node: let its neighbour at the cut land anywhere

**Found (24 Dec 2026).** Conjecture H does not seem to need a new demand about an inner node. Asking for *v alone* reproduces itself under one cut, for all but about 2% of the pairs (node v, place), and what is left is described exactly.

> **Free-neighbour cut.** *Cut a word w = x|y, with v anywhere in y. Suppose u's side of y has no more nodes than z's side of x. Then every place v takes in y gives two places in w: the same place, and that place plus the number of nodes of x on v's side.*

*Why:* label y with v where we want it and **do not look at where u lands**. Whatever place that is, x has a labelling whose end z fits, because an end takes every place ([Statement N](../../notes/proofs/aprime_24dec.md), **Proved**, ledger row 258).

Status: the lemmas of §1 are argued here from N and are **not refereed**, so they count as **Conjecture** for now. That the rest can be cleared (§2) is an **Observation** on 1,413 words. No novelty claim; no new literature search.

![v is asked for, u lands anywhere, z answers](../../figures/inner_step.png)

*One tree, v on 5 both times, u on 4 or on 6. Both labellings are real ones; script [`inner_step.py`](../../src/figs/inner_step.py).*

Notation of [`aprime_24dec.md`](../../notes/proofs/aprime_24dec.md): z = last step of x, u = first step of y, words without 0 0 0. **R** = v's side and its size, **O** = the other side, r(·) = number of nodes on R.

## 1. By hand, from Statement N

**Lemma 1.** *Let x have at least 18 nodes and not be 0 1^k, let v be in y, and let Q (nodes of y on u's side) ≤ P (nodes of x on z's side). If v takes place t in y, it takes t and t + r(x) in w.*

*Proof.* Take a labelling of y with v on t; let u have depth d. Then d ≤ Q − 1 ≤ P − 1, so by N there is a labelling of x with z on place d. Put y on the lower places and x on the upper ones (joining rule): v stays on t. For the other place let d be the *place* of u, take x with z at depth d, and put x low: v goes to t + r(x). ∎ *(v may be any node of y, also a leaf.)*

**The condition only counts nodes of y.** If u is on O, then z is on R, Q = |y| − r(y) and P = R − r(y): the condition is **|y| ≤ R**. If u is on R it is, in the same way, **|y| ≤ O**. The mirror image holds for v in x.

So put K = max(R, O) ≥ n/2, and let y₀ be the longest end piece with its first step on the right side (O if K = R, otherwise R) and |y₀| ≤ K. Two steps have at most 4 nodes, so |y₀| ≥ K − 3. The rest has at least n − K ≥ (n − 1)/3 nodes, which is 18 or more from n = 55 on. Let x₀ be the same piece at the other end. If all places of v in y₀ are known, w gets all t < r(y₀) and all t ≥ R − r(y₀).

**Lemma 2 (what is left).** *Let n ≥ 55, and let every spine node of every shorter word with 16 or more nodes take every place, parity exceptions aside. Let v be a spine node, not reached on place t ≤ (R − 1)/2 (turn inside out if needed). Then, parity exceptions aside, one of these holds:*
* **(a) middle:** *v is in neither x₀ nor y₀. These are at most 6 nodes, and only if K ≤ n/2 + 3.*
* **(b) poor end:** *each of x₀, y₀ that contains v has at most t nodes on v's side, and between v and that end of the word there are at most max(t, 17) nodes.*

*Proof.* (a) |x₀| + |y₀| ≥ 2K − 6 ≥ n − 6. (b) Say v is in x₀. By Lemma 1, r(x₀) ≤ t. Let X be the part before v, |X| ≥ 18, with x_r and x_o nodes on the two sides. Cut just before v and use N for both pieces, v being the end of one:
* X on the lower places: v takes x_r + i whenever i < R − x_r and i < x_o. As x_r < r(x₀) ≤ t, this gives every t from x_r to |X| − 1 (up to R − 1 if x_o is larger).

So t ≥ |X|. ∎

*In words:* v can only fail near an end of the word, and only if that whole end half is poor in nodes of v's side. **If both x₀ and y₀ have at least R/2 nodes on v's side, only the middle is left.**

*Parity exceptions:* N fails for x = 0 1^k (even places only), and in y the node v may be the only node with two neighbours. Both need a piece with at most one bare step. They are **not** treated by hand.

**Tested** (`CK=1`): at 52 to 130 nodes every pair left over is of type (a), of type (b), or has such a nearly all-leafed piece; 0 others. At 44 nodes, below the bound of the lemma, 4 others.

**A smaller bound.** Referee A has an **Observation** by complete tables: N holds from 13 nodes on (fails at 12). With it Lemma 1 needs only 13 nodes in x, and Lemma 2 starts at n = 40 instead of 55 ((n − 1)/3 ≥ 13, K − 3 ≥ 17), with max(t, 12) in (b).

## 2. By program: the rest

For (a) and (b): blocks **X | M | Y** or **X | B | M | Y**. X and Y get what N gives; M gets what A′ (**Proved**) gives, closed under joins; B has at most 12 nodes, contains v, and comes from complete enumeration. Pieces to 25 nodes come from tables of labellings found. Parity rule built in. Words: random, built from up to 4 stretches of a repeated unit, and regular families; **those of [Theorem U](../../notes/proofs/wide_24dec.md) taken out**, as they are Proved.

![one tree in four pieces, and the labelling they give](../../figures/inner_blocks.png)

*Four pieces on a tree of 19 nodes; script [`inner_blocks.py`](../../src/figs/inner_blocks.py), which tests the labelling.*

| nodes | words | pairs (spine node, place) | left after the free-neighbour cut | after N on both sides of v | needs B | not reached |
|---|---|---|---|---|---|---|
| 44 | 257 | 168,279 | 6,485 | 2,473 | 157 | 0 |
| 52 | 271 | 245,721 | 7,708 | 2,867 | 136 | 0 |
| 64 | 293 | 400,727 | 11,082 | 4,255 | 228 | 0 |
| 80 | 251 | 532,445 | 12,291 | 5,000 | 86 | 0 |
| 100 | 194 | 647,834 | 10,103 | 4,002 | 60 | 0 |
| 130 | 147 | 827,170 | 11,790 | 4,999 | 209 | 0 |
| all | 1,413 | 2,822,176 | 59,459 (2.1%) | 23,596 (0.8%) | 876 | **0** |

* **Expected** 0 left from about 60 nodes with M in at most two pieces. **Wrong:** (01)…(01)(10)…(10), bare steps switching side once, v about a fifth from an end, t near R/2: 64 pairs left in 70 such words of 80 to 160 nodes. With M closed under joins: 0.
* **How many pieces does M need?** In that family ([`inner_flip.txt`](tables/inner_flip.txt), 14 words at each of about 80, 100, 120, 140, 160 nodes; [`inner_pieces.cpp`](inner_pieces.cpp), B up to 8 nodes) not reached with one piece: 272, 514, 772, 1,176, 1,604; with two: 1, 6, 12, 12, 33; **with three: 0 throughout.** In the table's words at 80 and 100 nodes three pieces also suffice (two leave 0 and 4); at 130 nodes two suffice. **Observation**; no reason known why three should be enough for all n.
* *The 59 pairs of the interim report* (outside Theorem U, 26 words, B to 11 nodes, M in two pieces): **all reached** with B to 12 nodes and M closed under joins, also without the free-neighbour cut. They were of two kinds: v in the middle on an extreme place, and the switching words above.
* *Adversarial:* about 1,600 words of 64 and 100 nodes, mutated to need B as often as possible (up to 111 pairs in one word): with B, 0 left.
* In words of Theorem U one pair was seen left (1^50 0, step 10, place 25). It is known there.
* **Built and tested from the definition** ([`inner_build.cpp`](inner_build.cpp); no free-neighbour cut, M a single A′ piece): 1,259 of 1,260 random pairs at 60 and 90 nodes right, 0 wrong, 1 not built (a word of Theorem U).

## 3. Statement N: the instances used

1. *Lemma 1:* x with 18 nodes or more, not 0 1^k, **every** place of its end z at the cut.
2. *N on both sides of v:* v as an end of one piece, its neighbour as an end of the other, one place each.
3. *X and Y in §2:* the end at the cut, one place each. For pieces to 25 nodes the tables are used, not N.

So N is needed in full, for all sizes. It became **Proved** during this unit (reader B, referee A).

## 4. What is missing for Conjecture H

1. A referee for §1.
2. **Hand argument for the poor end (b).** M has to carry its two end nodes at chosen depths a (at most x_r) and b (at most R − t − |X| + a, for M ending on O), with t − a nodes on R. A′ needs one of a, b to be 0 or 1. The natural claim to try is: three pieces by A′ are always enough. *Ends the route if* the number needed grows with n.
3. **The middle (a):** a bounded number of nodes; the difficult places are the extreme ones (0, 1 and the last two), and there B is needed.
4. The parity exceptions of §1.
5. **A base:** every word from 25 nodes to the size where the hand part starts. None was run here; referee A has 16 to 24. That size is **not known**: Lemmas 1 and 2 start at 55 (or 40), but points 2 to 4 have no hand argument yet and will set it.
6. **Leaves.** Lemma 1 covers them, but the counts in §2 are for spine nodes only. Conjecture H speaks of every node.

## 5. The candidates of the brief

* **V′: not needed on this route, truth still open.** At 24 nodes, first step on 0 or 1, v on t ≥ 4, 300 random words, 34,927 pairs: 0 impossible, 1,452 not found within the search limit. No parity rule was needed, as nothing was impossible. "All words at 24 to 28 nodes" was **not** run: the limit already leaves 4% open at 24. One fact by hand: with the first step on place 0, its spine neighbour can only be on 0 or 1. (If it is on 2 or higher, the sum 0 needs the first step's own leaf on place 0. The sum 1 needs an edge between a place 0 and a place 1. The first step has only these two neighbours, on 0 and on 2 or higher; the leaf has no other edge. So nothing makes the sum 1.)
* **Corner sum, dropped.** *Both ends anywhere with p + q ≥ μ(n) and (sum of the two depths) ≥ μ(n).* It looks true: at 18, 20 and 22 nodes every allowed pair with corner sum 4 or more exists; at sum 3, 1 impossible and 2 open ([`inner_corner.cpp`](inner_corner.cpp)). But it **does not reproduce itself** by one cut: 3.7% of its demands have none, at 80 and at 130 nodes alike; in the printed ones p and q are both near μ/2 ([`inner_corner_cut.cpp`](inner_corner_cut.cpp)). A form that passes a cut would settle point 2 of §4.

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| free-neighbour cut | a cut where only v's place is asked for; its piece's end node at the cut may land anywhere | the picture |
| x₀, y₀ | the two longest end pieces for which that works; each is about as long as the larger side | |
| middle, poor end | the two kinds of node left over, (a) and (b) | |
| B | short exact piece round v | at most 12 nodes |
| closed under joins | what A′ gives for M or for pieces of M joined together | |
| corner sum | the smaller of p + q and the sum of the two depths | first on 1, last on 3: at most 4 |

## Commands

```sh
cd src/catpos; sh inner_run.sh /tmp/inner                        # table of section 2, and the building; about a minute
PC=3 HS=1 FOUR=1 /tmp/inner/pieces /tmp/inner/T 5 2 8 < tables/inner_flip.txt   # pieces of M
/tmp/inner/corner /tmp/inner/T 22 22 3                           # corner sum: truth
/tmp/inner/corner_cut /tmp/inner/T 6 < /tmp/inner/w80            # corner sum: does it pass a cut
```

No large tables were made; nothing is in the scratch store. The 25-node tables rebuild in 10 seconds.

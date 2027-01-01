# The coarse tree: with equal pieces the step repeats with no growing condition; the supply of equal pieces is what runs out

Brief: [`2027-01-01_coarse_tree.md`](briefs/2027-01-01_coarse_tree.md). One writer, **not refereed**. Programs: [`src/coarse/`](../src/coarse/).

## Result first

1. **Equal pieces: yes, the coarse problem is the one we started with.** Cut a tree into pieces of s nodes with equal side sizes. If the pieces
   have α-labellings in which the two ends of every joining edge carry the same number inside their own pieces, then *any* graceful labelling
   of the coarse tree gives a graceful labelling of the whole tree (Lemma K). Nothing is asked of the coarse tree beyond graceful, so nothing
   grows when the step is repeated.
2. **The core is Classical.** It is [Koh, Rogers and Tan 1980, Theorem 2](papers_read_5.md) (one joining node per piece); letting each joining
   edge choose its own node costs nothing in their proof. For s = 2 it is the doubling of
   [Broersma and Hoede 1999](../LITERATURE.md). So this is the same idea as known work, and I stopped the theory there.
3. **What ends it as a route to all trees is supply, not the joints.** For given s a tree has at most one cut into equal pieces
   (Lemma U), and most trees have none. Beside one larger root piece, equal pieces cover less and less of a random tree: on average at most 75, 61, 47, 42% of the nodes
   at 24, 48, 96, 192 nodes, with the best of seven values of s for each tree and *all labelling conditions ignored*.
4. **Unequal sizes leave the class.** The coarse tree then needs prescribed unequal lengths instead of 1, …, m−1. This is the exact
   reason why [the piece layout](../src/layout/WRITEUP.md) "does not scale by itself".

![a tree of 20 nodes in four pieces, its coarse tree, and the linear diagram](../figures/coarse_tree.png)

*Two pieces are paths, two are forks; all have sides of 3 and 2 nodes. The edge 0–10 joins two nodes that are number 0 in their pieces.
Script, which re-checks the labelling: [`coarse_tree.py`](../src/figs/coarse_tree.py).*

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| piece | a connected part with an α-labelling, numbers 0, …, s−1, low side on 0, …, x−1 | path of 5 nodes numbered 0 4 1 3 2, x = 3 |
| joint | an edge of the tree between two pieces | 0–10 in the picture |
| coarse tree | one node per piece, one edge per joint | the path 3–0–2–1 in the picture |
| root piece | one piece of any size that holds the node v | a crowded node with its leaves |
| depth | number of nodes of its own side between a node and the gap that has every arc above it | in 0 4 1 3 2 the node on 2 has depth 0, the node on 0 depth 2 |

## 1. Equal pieces

**Lemma K** (argument below; not refereed). m pieces, each with s nodes and an α-labelling whose low side has x nodes. The two ends of each joint carry the
same number in their own pieces. The coarse tree has a graceful labelling g. Then the whole tree is graceful.

*Argument.* Cut the line 0, …, ms−1 into m windows of s. In the piece with coarse label g, the node numbered i goes to gs+i if i < x and to
(m−1−g)s+i if i ≥ x.

* *Numbers.* Window h holds the low side of piece h in its first x slots and the high side of piece m−1−h in the other s−x. Each slot is used once.
* *Lengths inside pieces.* An edge of length l in piece g gets |(m−1−2g)s + l|, with l = 1, …, s−1. For k = m−1−2g ≥ 0 these fill the stretch
  strictly between ks and (k+1)s. For k < 0 they fill the stretch strictly between (|k|−1)s and |k|s. As g runs, k takes m−1, m−3, …, −(m−1),
  so each of the m stretches is filled once. What is missing is exactly s, 2s, …, (m−1)s.
* *Joints.* Both ends sit at the same place of their windows, so the length is s|g−g′|. These are s, 2s, …, (m−1)s, once each. ∎

**With a root piece** (argument, not refereed; compare Koh, Rogers and Tan, Theorem 3). Let one more piece R have any size r and an α-labelling
with a low nodes. Now joints connect nodes on the same side (low or high) at the same *depth*. The coarse tree must be graceful with R on **0**.
Put R outermost (high side moved up by ms). Use coarse labels 1, …, m for the others. In the piece labelled g, with h = g−1, the low node i goes to
a+hs+(s−x)+i and the high node i to a+(m−1−h)s+i−x. A joint from R to piece g then has length gs, and the rest is as before.
If v is on 0 in R it is on 0 in the whole tree, so leaves can then be added at v at no cost.

* *Repeating.* Without a root piece nothing is carried along. With one, the next step must put the coarse root on 0, so the next root piece
  needs an α-labelling with its root on 0. That is one fixed condition; it does not grow.
* *Shared node instead of an edge.* Not worked out here; the nearest printed form is [Koh, Rogers and Tan, Theorem 4](papers_read_5.md),
  which needs equal label sets next to the shared node.

## 2. Unequal pieces

* **Equal sizes, unequal sides: some slack.** The proof of Lemma K uses equal sides only for the pieces with coarse labels g and m−1−g.
  So sides may differ between such pairs (this is their "beau-pair" condition). But then the coarse labelling must put pieces of equal
  sides on labels that add up to m−1. That is more than graceful, so the class is left.
* **Unequal sizes.** Lay pieces of sizes s₁, …, s_m one inside the other. The free lengths are s_m, s_m + s_{m−1}, … (Koh, Rogers and Tan,
  Corollary 7a), and the joints must take exactly these. The coarse problem becomes a labelling with prescribed unequal lengths, one exact
  equation per joint (their Theorem 5). [`src/layout`](../src/layout/WRITEUP.md) measured the price: for 3 to 7 stars at most 2, 2, 3, 3, 3 sizes stay free.
* **What pays.** One piece of any size, outermost (the root piece). A second unknown piece of a fixed share is excluded by the argument in
  [`two_holes.md`](two_holes.md) (unrefereed). I found nothing else that pays for unequal sizes.

## 3. Which trees can be cut

**Lemma U** (not refereed). If a tree can be cut into connected pieces of s nodes, the cut edges are exactly the edges with a multiple of s nodes on each
side. So for each s there is at most one such cut.
*Argument.* Each side of a cut edge is a union of pieces. An edge inside a piece splits it into parts of c and s−c nodes, with 0 < c < s, and its
sides are c and s−c plus multiples of s. ∎

* A node with s or more leaves lies in no piece of s nodes: two of its leaves cannot be in different pieces of size above 1. Such nodes
  must all lie in the root piece, together with every path between them. With crowded nodes spread over the tree the root piece takes nearly everything.
* The tools we have (leaves on v, legs at v, a hole) act at *one* node, so they repair one crowded node and not many.

## 4. Measured, only to kill

Expectations were written first: [`expected.md`](../src/coarse/expected.md).

| Question | Expected | Happened |
|---|---|---|
| trees with an equal cut that satisfies Lemma K | about 15% at even n, few at odd n | 30, 25, 18% at 8, 10, 12 nodes; 8.5% at 9; none at 11, 13 (primes) |
| with a root piece of any size | 90% | 98.5% of the 1,301 trees on 13 nodes; all trees to 9 nodes |
| trees with no α-labelling, with a root piece | half | 133 of 167 (7 to 13 nodes); 62 of 82 at 13 |
| share of a random tree covered beside one root piece | at most a third, falling | 75, 61, 47, 42% at 24, 48, 96, 192 nodes: higher than expected, and falling |

* The 98.5% says little about large trees: the root piece may be almost the whole tree, and finding its α-labelling is then the original difficulty.
* The random row: 60 trees per size, s from 2, 3, 4, 6, 8, 12, 16. For one fixed s the share also falls or stays flat, for example s = 2: 46, 44, 43, 41%; s = 8: 30, 25, 19, 17%.
  None of the 60 trees at 96 or at 192 nodes has an equal cut for these s. (The brief's sizes 50 and 100 were replaced by 48 and 96, which these s divide.)
* Lemma K, its root form and the unequal-sides remark were built literally on 2,000 random cases each, all graceful; 1,175 controls with unequal
  depths were all refused. This check shares no code with the tree count.

```sh
cd src/coarse
python3 check.py 2000                                    # the lemma, built literally
g++ -O2 -std=c++17 -o /path/outside/repo/coarse coarse.cpp   # then: LIST=1 coarse 13  (under 9 minutes)
python3 supply.py 60                                     # random trees
```

## 5. By the notebook's own score

It handles pieces of any size s, but only when they fill everything outside one root piece at once. It does not say that a smallest counterexample lacks some small piece
at one place. That is the weakness. A mixed version, in which equal pieces cover part of the tree and a *graceful but not α* part takes the
rest, was not tried.

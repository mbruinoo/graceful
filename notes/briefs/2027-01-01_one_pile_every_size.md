# Brief: one pile of leaves, at every size, with a small constant

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)): the trees from 36 nodes up, where "large" does not help. Model: Sonnet (a known route, constants, programs).

**The statement wanted.** *Let v be a node of a tree, and s the number of nodes that are not leaves at v (v included). If v has at least C·s leaves, the tree is graceful, with v on 0.* **No size asked, C small enough for real trees: C ≤ 100 is a success, C ≤ 10 a strong one.** Equivalently: every rooted tree with s nodes has different numbers in [0, (C+1)s], root 0, whose positive ones are, as a set, its edge lengths.

**Hits.** Lemma 1 of [Theorem F](../proofs/few_nonleaves_number_B.md) (method Folz; Liu, Younso before): C about 10⁴·2¹²⁰. Our [Theorem A in `src/leg3`](../../src/leg3/WRITEUP.md): a cubic in s, tested values 2 to 4 times s for s ≤ 12. [Liu, arXiv:2612.24069](https://arxiv.org/abs/2612.24069) Corollary 1.9: order s·log s, explicit; Liu also shows that all numbers above a linear bound cost a logarithm for a path. LITERATURE.md rows *many leaves at v* and *huge hub*. Look for anything newer first (15 minutes).

**Do.**
1. *What is true:* for every rooted tree with s ≤ 10 or so, the least top number M; the largest M over trees of each size; which trees are worst. Write your guess first. Then greedy or random builders for s = 20 to 1000.
2. *Where 2¹²⁰ comes from:* halvings along paths of up to 41 nodes (each halving doubles the step). Our swap hangs three nodes without halving (a, x − a, x − 2a). Can every branch be cut into pairs, paths of three and few halves, so that the number of halvings below any node is at most 1 or 2, or so that halves are at fixed remainders?
3. *Prove* the best C you can, for all s; an s·log s bound with a small constant is the second prize, a theorem for trees without some small piece the third.
4. A builder from the proof, run on a few thousand trees, each labelling checked.

**Ends** after about three hours, or when the best provable C stays above 1000 and no step to lower it is in sight.

**Report** `notes/one_pile.md`, answer first; program in `src/onepile/`; one picture `figures/one_pile.png` (a real tree of 30 to 50 nodes built by the rule, beside its linear diagram).

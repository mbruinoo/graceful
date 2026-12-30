# All but finitely many trees are A-cordial, for every abelian group A (reader B, 30 Dec 2026)

**Theorem.** Let A be a finite abelian group with k ≥ 2 elements and g cyclic factors. Put C = 144·k·ln(8k²) and K = max(5·10⁴·k·ln(32k²), 576·g·k·ln(16gk²), 2kC). **Every tree with at least (2k + 2)·K edges is A-cordial.** For A = Z_k it is also k-gracious. There is no condition on leaves or degrees. (k = 4: 1.25·10⁷ edges; k = 8: 5.5·10⁷.)

**Corollary.** For every abelian group A, all but finitely many trees are A-cordial. This is Conjecture 6.3 of [Erickson and others](https://arxiv.org/abs/2211.10044) (Definitions 2.2 and 6.2 there).
*A infinite:* number the nodes one at a time, each after a neighbour; only finitely many numbers would repeat a node number or an edge sum, so all node numbers and all edge sums can be made different. (A trivial: nothing to show.)

The proof adds one short argument to (S) from [`short_B_30dec.md`](short_B_30dec.md) (Proved): **(S)** *a tree with m edges and at most c leaves at every node is A-cordial (A = Z_k: also k-gracious) if m ≥ max(5·10⁴·k·ln(32k²), 576·g·k·ln(16gk²), 144·c·k·ln(8k²)).* (For differences the second term is not needed.)
First version of the argument: [`ALLTREES.md`](../../src/alltrees/ALLTREES.md); [referee A](../../tools/meet/referee/alltrees_A.md).

**Credit and prior work.** Putting leaves back on a cordial tree is the standard reduction: Hovey, *A-cordial graphs*, Discrete Math. 93 (1991) 183–194, Lemma 3 (as cited by Erickson and others); for abelian groups [Erickson and others](https://arxiv.org/abs/2211.10044), Lemma 4.1 (one leaf at a time, from a tree with tk nodes) and 4.3 (Z₂×Z₂). Trees are known to be Z_k-cordial for k ≤ 7: Cahit (k = 2), Hovey (3, 4, 5), [Driscoll, Krop and Nguyen](https://arxiv.org/abs/1604.02105) (6), [Driscoll](https://arxiv.org/abs/1909.12351) (7).
For Z₂×Z₂ exactly the paths of 4 and 5 nodes fail (Erickson and others, Theorem 6.1). The other regime, many labels for trees of bounded degree (Hovey's conjecture for k ≫ Δ), is announced by [Müyesser and Pokrovskiy](https://arxiv.org/abs/2509.05280).

## 0. The attack

No gap found in the argument. What was tried, before writing the proof:

**(a) A 2025 preprint says the conjecture is false.** [Cichacz, Krupińska and Woźniak](https://arxiv.org/abs/2507.15083) (v1; their Conjecture 1.5 is the 6.3 above).
* *Their counterexamples:* A = (Z_{m²})^k × (Z_m)^l with m > 2, and the trees C(a, b) with a ≡ −1 (mod m²), or C(a, 0, b) with a, b ≡ −1 (mod m²). (C(h₁, h₂, …): a path whose i-th node carries h_i leaves.)
* *What they need:* their Theorem 1.3 (Jamison and Kinnersley) is about **A-rainbow** numberings: every element on exactly one node, so **the tree has exactly |A| nodes**. Their new family (Theorem 2.6, three nodes on the path) has the same condition.
* *Why this does not contradict the Corollary:* A is fixed in "weakly A-cordial", and there are finitely many trees with |A| nodes. (C(a, 0, b) with a, b ≡ −1 never has |A| nodes: a + b + 3 ≡ 1 mod m².)
* *The obstruction stops at |A| nodes.* Take C(a, b) with tk nodes, k = |A|, a ≡ −1 mod the exponent of A, and hence b too; let p, q be the numbers of the two middle nodes. In an A-cordial numbering every element is on t nodes, and on t edges except one element z on t − 1. Adding up the edge sums gives ap + bq = −z, so z = p + q, the sum on the middle edge. So z is used at least once: t − 1 ≥ 1. At t = 1 that is impossible (their theorem); for t ≥ 2 nothing is contradicted.
* *Their shapes are A-cordial above |A|,* by the Lemma of section 2 with the path nodes on 0: C(a, b) as soon as it has more than k nodes, C(a, b, c) (with b = 0 too) more than 2k. By hand, for every abelian A.

![The double star C(8,8), numbered in Z3×Z3 with both middle nodes 00](../../figures/alltrees_B.png)

*C(8, 8) has 18 nodes, twice |Z₃×Z₃|; with 9 nodes, C(a, 7 − a) has no numbering for a = 2 and 5* ([script](../../src/figs/alltrees_B.py)).

**(b) (S) with a large c.** The statement of (S) puts no bound on c, and the argument below uses it with c = ⌊m/C⌋, far above k. (The reading of the proof of (S) for c ≥ k is referee A's; I used the statement.)

**(c) The count of inner nodes.** A node can lose its neighbours and become a leaf itself, be chosen twice, or end up in a star. Covered in section 3; tried by program on trees grown from many bunches.

**(d) The differences lemma at small k and even k,** where the element k/2 is its own negative: covered in section 2.

## 1. Putting back k leaves
Let T have k leaves at one node v, and let T′ be T without them. **If T′ is A-cordial (k-gracious), so is T.** Give the k leaves every element once. Every node count goes up by 1. The new edge values are x(v) + y, or ±(y − x(v)) for differences, with y running through A, so every edge count goes up by 1. Counts that differed by at most 1 still do; the counts required for k-graciousness all go up by exactly 1 when m goes up by k. ∎

## 2. Few inner nodes
An *inner node* is a node that is not a leaf. In a tree the i inner nodes are joined by i − 1 edges. For a tree with n nodes let N_a, a ∈ A, be n/k rounded up or down, adding to n, with N_0 = ⌈n/k⌉ (for differences: the counts of 0, …, n − 1 mod k).

**Lemma, sums.** *A tree with n nodes and i ≤ ⌈n/k⌉ inner nodes, that is n > (i − 1)k, is A-cordial.* (The tree with 2 nodes has no inner node and is cordial at once.) Give 0 to every inner node. An edge between inner nodes has sum 0, and an edge to a leaf has the leaf's number as its sum. Give the leaves the numbers N with i zeros taken off. The node counts are then N; the edge counts are N with one 0 taken off, which still differ by at most 1. ∎

**Lemma, differences (A = Z_k).** *If n ≥ 6k and i ≤ n/k − 3, the tree is k-gracious.* For k = 2 a difference is a sum. Let k ≥ 3. Colour the nodes top and bottom so that at least half of the leaves are top. Inner nodes get 0. A top leaf numbered y gives the value y, a bottom leaf the value −y. So it is enough that the numbers on the b ≤ n/2 bottom leaves are *symmetric*: y as often as −y.
If b is odd, one of them gets 0. The others get pairs {y, −y} with y ≠ −y, no number more than s = ⌊n/k⌋ times: this takes up to 2s·⌊(k − 1)/2⌋ leaves; for even k the element k/2 takes up to s more, used an even number of times. Together, at least 2s for k = 3 and at least (k − 1)s − 1 in general, and every even number up to that. As n ≥ 6k, this is at least n/2.
The top leaves get what is left of N (of 0 there is N_0 − i − 1 ≥ 0 at worst). The inner edges have value 0, i − 1 of them, and the leaf edges have the values of the leaf numbers, by symmetry. So the node counts are N and the edge counts are N with one 0 taken off, which are the counts of 1, …, n − 1. ∎

## 3. The theorem
"Good" means A-cordial, or k-gracious. Let T have m ≥ (2k + 2)K edges and suppose it is not good. We build T = T₀, T₁, …, none of them good, as long as T_j has m_j > K edges.
* Some node v_j of T_j has more than m_j/C leaves. Otherwise (S) applies with c = ⌊m_j/C⌋: then m_j ≥ C·c, and m_j > K covers the other terms.
* As m_j > K ≥ 2kC, we have m_j/C > 2k. Take leaves off v_j, k at a time, until fewer than k are left. By section 1 the new tree T_{j+1} is not good. More than m_j/C − k ≥ m_j/(2C) edges are gone.

So m_{j+1} ≤ m_j(1 − 1/(2C)), and the number J of rounds is at most 1 + 2C·ln(m/K). The last tree has at most K edges.

**T has few inner nodes.** Let w be an inner node of T that is not in the last tree. It was taken off in some round, as a leaf. It had at least two neighbours in T, so before that round one of them, u, had been taken off; u was a leaf then, and its neighbour was w. So w is one of the v_j. Hence T has at most (K + 1) + J inner nodes.

**This is at most n/k − 3,** where n = m + 1. Write m = tK, t ≥ 2k + 2. As 2C ≤ K/k, K + 1 + J ≤ K + 2 + (K/k)·ln t. So it is enough that tK/k − 3 ≥ K + 2 + (K/k)·ln t, that is t − ln t ≥ k + 5k/K. The left side grows with t ≥ 1. At t = 2k + 2 it is at least k + 1, as ln(2k + 2) ≤ k + 1; and 5k/K < 1. ✓

So section 2 applies and T is good, a contradiction. ∎

## 4. What rests on what
* **On (S)** ([`short_B_30dec.md`](short_B_30dec.md), Proved): section 3, so the Theorem and the Corollary. For groups with several cyclic factors this includes its section 6, steps 3 and 4; referee A of this file's argument did not re-referee them.
* **On nothing else in the repository:** sections 1 and 2, and with them the whole answer (a) to the preprint.
* **Machine-only computations: none.** The one numerical step (section 3) is written out above.
* **Not covered:** the exact list of exceptions for a given A (finite, all with fewer than (2k + 2)K edges); Hovey's conjecture for Z_k stays a finite check for each k; nothing about k near the size of the tree, so nothing about graceful labellings.

## 5. My own check
`sh notes/proofs/check_alltrees_B/run.sh` (a few seconds, python3, standard library) prints ALL PASSED. Written without reading the other check programs.

| what | result | control, which fails as it should |
|---|---|---|
| exact decision of C(a, b) with \|A\| nodes (Z₃, Z₅, Z₇, Z₉, Z₃², Z₉×Z₃, Z₃³, Z₄², Z₉²) | no numbering exactly when a ≡ −1 mod the exponent, as in their theorem | these are the failures |
| the same with t·\|A\| nodes, t = 2..6 (t = 2, 3 for Z₉²) | 2113 of 2113 have one, recounted | |
| "path nodes on 0" on two and three node paths, up to 9·10⁶ nodes | all right | path on 1: not cordial (one instance) |
| section 1 on random small trees | 584 sums, 500 differences right | |
| section 2 on random trees, k up to 27 (sums) and 15 (differences) | 1500 and 2100 right; the room on bottom leaves for k < 200 | one ± pair broken: 1567 of 1567 fail |
| section 3 carried out with small C and K, 41 trees | every inner node is in the last tree or chosen; bound holds; numbering right | K far below 2kC: bound breaks 20 of 20 |
| the inequality with the real constants, 16000 cases | holds | t = k: does not hold |

The theorem's own size is not run (it needs the construction of (S) on the last tree).

## Words
| word | meaning | example |
|---|---|---|
| A-cordial | nodes numbered by A, each edge gets the sum of its ends; no element is used two or more times oftener than another, on nodes or on edges | the picture |
| k-gracious | node numbers mod k as often as in 0..m, edge differences (top minus bottom) as often as in 1..m | a graceful labelling taken mod k |
| A-rainbow | A-cordial with exactly \|A\| nodes: all node numbers and all edge sums different | |
| exponent of A | the least e with e·a = 0 for all a | Z₉×Z₃: 9 |
| C(h₁, …, h_s) | a path of s nodes, the i-th with h_i leaves | C(8, 8): 18 nodes |
| inner node | a node that is not a leaf | a path of 5 nodes has 3 |
| c, C, K | at most c leaves at each node; C and K the two constants of the Theorem | |

# All but finitely many trees are A-cordial, for every abelian group A (30 Dec 2026)

**Theorem (first version, unrefereed).** Let A be a finite abelian group with k ≥ 2 elements. Put g for its number of cyclic factors, C = 144·k·ln(8k²) and K = max(5·10⁴·k·ln(32k²), 576·g·k·ln(16gk²), 2kC).
**Every tree with at least (2k + 2)·K edges is A-cordial, and k-gracious.** No condition on leaves or degrees. (k = 4: 1.2·10⁷ edges; k = 8: 5.5·10⁷.)

**Corollary.** For every abelian group A, all but finitely many trees are A-cordial: Conjecture 6.3 of [Erickson and others 2022](https://arxiv.org/abs/2211.10044) ("the set of trees is weakly A-cordial"). They proved it for Z₂×Z₂, where exactly the paths of 4 and 5 nodes fail; Z_k is known for k ≤ 7 (Cahit; Hovey; Driscoll, Krop and Nguyen for 6; [Driscoll](https://arxiv.org/abs/1909.12351) for 7), with no exceptions.

**A preprint that says the opposite.** [Cichacz, Krupińska and Woźniak 2025](https://arxiv.org/abs/2507.15083) write that the conjecture "is not true for general trees". Their trees (two stars joined by an edge or a path) have exactly |A| nodes, and the group grows with the tree. For one fixed A that is finitely many trees, so it does not touch the statement above, which is about each A separately, as in Definition 6.2 of Erickson and others. It does show that exceptions occur for many groups, and that trees with |A| nodes must be left out.

(A infinite: number the nodes one at a time; finitely many numbers are forbidden at each step, so all node numbers and all edge sums can be made different.)

It rests on one result of ours: [`short_B_30dec.md`](../../notes/proofs/short_B_30dec.md) (Proved): **(S)** a tree with m edges and at most c leaves at every node is A-cordial, and k-gracious, if m ≥ max(K₀, C·c), where K₀ is the maximum of the first two terms of K.

![inner nodes on 0](../../figures/inner_zero.png)

## Words
| word | meaning | example |
|---|---|---|
| good | A-cordial (sums), or k-gracious (differences, A = Z_k) | |
| inner node | a node that is not a leaf | a path of 5 nodes has 3 |
| N, M | wanted counts: N flat on A with total n and the larger count at 0; M is N with one 0 taken off. For differences: the counts of 0..n−1 and of 1..n−1 | n = 6, k = 4: N = 2,2,1,1; M = 1,2,1,1 |

## 1. Taking off k leaves
(The standard reduction: Hovey 1991; Erickson and others, Lemmas 4.1 and 4.3.) Let T have k leaves at one node v, and let T′ be T without them. **If T′ is good, so is T:** give the k leaves every element once. Every node count goes up by 1; the new edge values are x(v) + y, or ±(y − x(v)), with y running through A, so every edge count goes up by 1 too. ∎

## 2. Few inner nodes
**Lemma.** Let T have n ≥ 6k nodes, of which i are inner, with i ≤ n/k − 3. Then T is good.
*Proof, sums.* Give 0 to every inner node. An edge between inner nodes has sum 0 (there are i − 1 of them), and an edge to a leaf has the leaf's number as its sum. Give the leaves the numbers N with i zeros taken off (N₀ ≥ n/k ≥ i). The nodes then have the counts N, the edges N with one 0 taken off. ∎
*Differences (k ≥ 3; for k = 2 differences are sums).* Colour so that at least half of the leaves are top. Inner nodes get 0. A top leaf numbered y gives the length y, a bottom leaf the length −y. So it is enough that the numbers on the bottom leaves are symmetric: y as often as −y.
There are b ≤ n/2 bottom leaves. If b is odd, one of them gets 0. The others get pairs {y, −y} with y ≠ 0, −y, no number more often than s = ⌊n/k⌋: room for 2s·⌊(k−1)/2⌋ of them, plus s more on the element k/2 for even k, used in twos. For k ≥ 3 this is at least (k − 1)s − 1 (at least 2s for k = 3), and that is at least n/2 as n ≥ 6k.
The top leaves take what is left of N; at 0 that is at least n/k − 1 − i − 1 ≥ 0. Then the lengths of the leaf edges are counted exactly like the leaves' numbers, the i − 1 inner edges have length 0, and the counts are N and M. ∎

## 3. The theorem
Suppose T has m ≥ (2k + 2)K edges and is not good. Build T = T₀, T₁, T₂, …, none of them good, as long as T_j has m_j > K edges:
* by (S) some node v_j of T_j has more than m_j/C leaves (else (S) applies with c = m_j/C), and m_j/C > 2k;
* take off leaves at v_j, k at a time, until fewer than k are left. By §1 the new tree T_{j+1} is not good either. At least m_j/C − k ≥ m_j/(2C) edges are gone.

So m_{j+1} ≤ m_j(1 − 1/(2C)), and there are at most J = 1 + 2C·ln(m/K) rounds before the size is at most K.

**T has few inner nodes.** A node that was taken off was a leaf when it went. If it is an inner node of T, leaves had been taken off *at it* before, so it is one of the v_j. Hence T has at most (K + 1) + J inner nodes: those of the last tree, and the v_j.

**This is less than n/k − 3.** Write m = tK with t ≥ 2k + 2. As 2C ≤ K/k, we have K + 1 + J ≤ K + 2 + (K/k)·ln t. So it is enough that tK/k − 3 ≥ K + 2 + (K/k) ln t, that is t − ln t ≥ k + 5k/K. The left side grows with t; at t = 2k + 2 it is at least k + 1 (as ln(2k + 2) ≤ k + 1), and 5k/K < 1. ✓

By §2 T is good, a contradiction. ∎

**The picture.** A huge tree without k leaves at one node is good by (S). A huge tree that stays bad must lose a fixed share of its edges at a single node, round after round, so only about ln m nodes carry nearly all of it. Such a tree is a few inner nodes and a great many leaves, and then 0 on every inner node does it.

## 4. Checks and limits
`python3 src/alltrees/check_all.py` (a few seconds, from the definitions): §2 for sums on 720 random trees over 12 groups and for differences on 960 trees, k = 2..13; §1 on 720 trees; the inequality of §3 for k = 2..64 at 400 sizes each; controls fail (inner nodes on 1; one pair broken). The size in the theorem itself is not reached by the check.
* **What it does not do.** For cyclic A it leaves "no exceptions" (Hovey's conjecture) as a finite check for each k, as before. It says nothing about k above a cube root of the number of edges or so, and so nothing about graceful labellings themselves.
* The exact list of exceptions for a given non-cyclic A is not found; it is finite and has fewer than (2k + 2)K edges.
* **The other regime:** Müyesser and Pokrovskiy ([arXiv 2509.05280](https://arxiv.org/abs/2509.05280), section 6) announce Hovey's conjecture for k much larger than the largest degree; here k is fixed and the tree is large.
* **Who:** (S) by the session that wrote `BOUND.md` and by reader B; the argument here by the acting helm.

# Order C·k for trees with enough leaves in bunches (reader B, 31 Dec 2026)

Let A be an abelian group with k ≥ 2 elements and T a tree with i nodes that are not leaves. Let t_r be the number of leaves at the inner node r. Call r **heavy** if t_r ≥ 500·ln k, and put

**Q = Σ over heavy r of min(t_r, ⌊k / ln k⌋).**

**Theorem 4.** *If Q ≥ 10⁶·(i + k), then T is A-cordial.* The tree on the inner nodes is arbitrary; there is no bound on any degree and no condition on residues.

**How large k has to be.** The statement is true for every k ≥ 2, but **it covers no tree unless ⌊k/ln k⌋ > 10⁶, that is k ≥ 16,626,527.** Below that, Q ≤ 10⁶·(number of heavy nodes) ≤ 10⁶·i, so the hypothesis never holds. So no unnamed constant k₀ is needed. A covered tree has more than 10⁶·(i + k) nodes, and at least 10⁶·ln k heavy nodes.

This lowers the factor k·ln k of [`klnk_B`](klnk_B_30dec.md) to k **for this class only**. It is for sums (A-cordial), not differences (k-gracious).

![one covered shape and two uncovered ones at k = 10⁸](../../figures/linear_B.png)

([script](../../src/figs/linear_B.py))

## Covered and not covered
| tree (k = 10⁸; 500 ln k ≈ 9,211; ⌊k/ln k⌋ = 5,428,681) | Q against 10⁶·(i + k) | |
|---|---|---|
| any tree on 36,841,362 inner nodes, 5,428,681 leaves at each | 2.0·10¹⁴ ≥ 1.37·10¹⁴ | **covered**. Not by `klnk_B` (its 5Wk is 77 times Q); the degrees grow with k, so not by `constant_B` |
| 10⁸ inner nodes, one leaf at each | 0 | not covered (light bunches) |
| 10 inner nodes, any number of leaves | at most 5.5·10⁷ < 10¹⁴ | not covered (few bunches) |

**The √k family.** C·√k inner nodes with √k leaves each, joined in any way, is covered for C = 2·10⁶ and k = 4·10¹² (equality in the hypothesis), and for every larger square k. **C = 10⁶ is not enough.** "About √k nodes with about √k leaves" has about k leaves, so Q ≤ k: **not covered.**

Also not covered: many inner nodes with comparatively few leaves (Q < 10⁶·i), for instance long paths with a few large bunches.

## Words
| word | meaning | example |
|---|---|---|
| A-cordial | nodes numbered by A, each edge gets the sum of its ends; node counts of any two elements differ by at most 1, and so do edge-sum counts | |
| inner node | not a leaf | a path of 5 nodes has 3 |
| heavy, Q | as above; Q adds up the heavy bunches, each capped at ⌊k/ln k⌋ | k = 10⁸: a bunch of 10⁷ leaves counts 5,428,681, a bunch of 100 counts 0 |
| w_r | the capped weight of a heavy node | |
| pattern z of a leaf | minus the number on its neighbour: numbered y, the leaf's edge gets y − z | neighbour numbered 2, leaf numbered 5: z = −2, edge 7 |
| spread | every character sum of the weighted patterns is at most Q/100 | |
| demand a_y, b_l | how often a number, an edge sum, is still wanted beyond the flat part left to blocks | |
| open pattern | weight above 0 and room for λ more leaves | |

## 0. The attack
Done before writing the clean text. **No break found** in the statement or the steps.

| tried | outcome |
|---|---|
| Is there a range of k where the hypothesis holds but a "k large" step fails? | No: the hypothesis itself forces k ≥ 16,626,527, where every step holds. |
| Inner tree a star: one node with all the others as children | The cap is on the number used and on the sum made, so degrees never enter. |
| All leaf weight on one node, or on few | Impossible under the hypothesis: each weight is at most k/ln k. |
| Heavy nodes with t_r > ⌊k/ln k⌋: supply uses t_r, spread uses the cap | Consistent: w(z) ≤ Σ t_r ≤ c(z). |
| Groups with up to log₂ k factors, in the case of many inner nodes | `smaller_B`'s W then has order ln² k; the case i < Wk below allows that. |
| Sums of j distinct elements (first version: by character sums, binomials checked to 600) | Proved by hand below. |
| j = 2 or k − 2, where one sum may be missing; elementary 2-groups | Never needed: the other one of the two sets is the adjustable one. |
| Lemma with closed patterns that have large capacity | A closed pattern of positive weight is used at least 0.99·c(z) times. |
| A pattern used by several joins of one path | A path has at most λ joins and only open patterns are used. |
| The first version's examples | Both wrong as worded (referee A, repairs 1, 2). Corrected above. |
| Referee A's figure "0 of 3" for one leaf each | Concerns the first version's program, which was not rerun. No such claim is made here. |

## 1. The case i ≥ Wk
L = ln(32k⁴), g = number of cyclic factors of A (g ≤ log₂ k), W = ⌈max(4·10⁵·L, 400g·ln(16gk⁴))⌉. By [`smaller_B`](smaller_B_30dec.md), Theorem 1 (Proved), every tree with at least Wk inner nodes is A-cordial.

So from here on **i < Wk**, and k ≥ 16,626,527 (otherwise there is nothing to prove). Put κ = ⌈1000·i/k⌉ + 1, M₀ = 2κ + 4, λ = 2⌈log₅(M₀k)⌉ + 4. Here M₀ ≤ 2000W + 6 ≤ k², so λ ≤ 2 log₅(k³) + 6 ≤ 3.73 ln k + 6 ≤ 5 ln k. Hence **100λ ≤ 500 ln k**.

## 2. Numbering the inner nodes
Take them parents first. Give each a uniformly random element among the **allowed** ones: the element is so far on fewer than κ inner nodes, and (element + parent's number) is so far on fewer than κ inner edges. At most i/κ elements are used up on nodes and at most i/κ make a used-up sum, so at most 2i/κ ≤ k/500 are forbidden. Every element ends on at most κ inner nodes and κ inner edges.

**Spread.** For a heavy r let w_r = min(t_r, ⌊k/ln k⌋) and z_r = −x_r, x_r its number. Fix a character χ ≠ 1. Given the earlier choices, x_r is uniform on a set missing at most k/500 elements, and χ adds to 0 over A, so |E χ(x_r)| ≤ (k/500)/(k − k/500) = 1/499. So Σ w_r χ(x_r) is a drift of size at most Q/499 plus a martingale with steps at most 2w_r. By Azuma, its real part exceeds Q/300 in size with probability at most 2·exp(−Q²/(720000·Σw_r²)), and likewise its imaginary part. Σw_r² ≤ (k/ln k)·Q and Q ≥ 10⁶k, so the exponent is at least 1.38·ln k. Over 2(k − 1) events the failure is below 4k^(−0.38) < 1. As 1/499 + √2/300 < 1/100, **some numbering has |Σ_r w_r χ(z_r)| ≤ Q/100 for every χ ≠ 1.** Fix it.

## 3. Choosing the counts
T has n nodes and n − 1 edges. We may choose N* (how many nodes get each element) with all entries ⌊n/k⌋ or ⌈n/k⌉ and total n, and M* (the same for edge sums) with total n − 1. Write σ(N) = Σ_a N_a·a in A.

Over all edges the sums add to Σ_v deg(v)·x_v, which is Σ_r x_r·deg r + (sum of the leaf numbers). The node numbers add to Σ_r x_r + (sum of the leaf numbers). So the leaf patterns can fit only if **σ(M*) − σ(N*) = Φ, where Φ = Σ_r (deg r − 1)·x_r.**

**Sums of distinct elements** (k ≥ 10). *The sums of j distinct elements are all of A if j = 1, j = k − 1 or 3 ≤ j ≤ k − 3, and all of A but perhaps one element if j = 2 or k − 2.*
*Proof.* j = 1 is clear; j = k − 1 is the total minus one element. j = 2: g = a + b with a ≠ b fails only if 2a = g for every a, which fixes g; k − 2 is its complement. Let 3 ≤ j ≤ k − 3. The number of j-sets with sum g is (1/k)·Σ_χ χ(−g)·e_j(χ), where e_j is the coefficient of t^j in Π_a(1 + χ(a)t). For χ of order o ≥ 2 the product is (1 − (−t)^o)^(k/o), so |e_j| is 0, or C(h, m) with h = k/o ≤ k/2, m = j/o. It is enough that C(k, j) > (k − 1)·C(h, m). Put K = k − h ≥ k/2 and s = j − m. Since k − j = o(h − m) ≥ 3, one has 2 ≤ s ≤ K − 2. So C(k, j) ≥ C(h, m)·C(K, s) ≥ C(h, m)·C(K, 2), and C(K, 2) > k − 1 for k ≥ 10. ∎

**The choice.** N* is ⌊n/k⌋ everywhere plus one on a set of size n mod k; M* likewise for n − 1. These two sizes are consecutive mod k, so one of them is outside {0, 2, k − 2} and can be chosen to have any sum. Fix the other set, then adjust this one so that σ(M*) − σ(N*) = Φ.

## 4. The matching lemma
*A has k elements, M ≥ 1; demands a_y (numbers) and b_l (edge sums) lie in [M, 2M], Σa = Σb = d; each pattern z has an integer capacity c(z) and a weight 0 ≤ w(z) ≤ c(z), with w(z) > 0 only if c(z) ≥ 100λ, λ = 2⌈log₅(Mk)⌉ + 4. Q = Σw, |Σ_z w(z)χ(z)| ≤ Q/100 for χ ≠ 1, and Q ≥ 100d. Then there are d pairs (y, l) using each y a_y times, each l b_l times, with y − l = z at most c(z) times.*

*Proof.* Take a_y copies of y and b_l copies of l. Keep a set P of disjoint pairs of copies within the capacities, and enlarge it while |P| < d. Call z **open** if w(z) > 0 and P uses it at most c(z) − λ times. A closed z with w(z) > 0 is used more than c(z) − λ ≥ 0.99·c(z) times, so the closed weight is at most d/0.99 ≤ Q/99. Let ν be w on the open patterns, scaled to total 1. Then |ν̂(χ)| ≤ (Q/100 + Q/99)/(98Q/99) ≤ 1/40 = θ.

The k × k matrix ν(y − l) has row and column sums 1 and its other singular values are the |ν̂(χ)|. So for all S, U ⊆ A: |Σ_{y∈S, l∈U} ν(y − l) − |S||U|/k| ≤ θ·√(|S||U|).

Join a y-copy to an l-copy if y − l is open. There are free copies y₀, l₀. Let A₀ = {y₀}; if the set N(A_j) of copies joined to A_j has a free one, stop; else let A_{j+1} = {y₀} ∪ partners(N(A_j)). Then A_j ⊆ A_{j+1} and |A_{j+1}| = |N(A_j)| + 1. Let S be the elements occurring in A_j (so |A_j| ≤ 2M|S|) and T = S − supp ν; N(A_j) is all copies of elements of T.
* If |S| ≤ k/100: all ν-mass from S lands in T, so |S| ≤ |S||T|/k + θ√(|S||T|). If |T| < 10|S| the right side is below |S|. So |T| ≥ 10|S| and |N(A_j)| ≥ M|T| ≥ 5|A_j|.
* If |S| > k/100: with U = A − T no mass joins S to U, so |U| ≤ θ²k²/|S| ≤ k/16, and |N(A_j)| ≥ d − 2M|U| ≥ 7d/8, as d ≥ Mk.

While |S| ≤ k/100 we have 5^j ≤ |A_j| ≤ Mk/50. So a free copy is met, or some J ≤ ⌈log₅(Mk)⌉ − 2 (or J = 0) has |N(A_J)| > d/2. A free copy is reached with at most J + 1 joins. If none was met, search backwards from l₀ in the same way: a free y-copy is met, or some B_K within the same bound has more than d/2 joined copies, all paired, so B_{K+1} has more than d/2 l-copies and meets N(A_J). In every case there is a walk from y₀ to a free l-copy, alternating joins and pairs, with at most (J + 1) + (K + 1) ≤ λ joins. Take a simple path inside it, make its joins into pairs and drop the pairs it passed through. P grows by one; an open pattern gains at most λ, so it stays within c(z). ∎

## 5. The finish
All q = n − i leaves are unnumbered; leaf r′s neighbour gives its pattern. Let N = N* − (inner node counts) and M = M* − (inner edge counts). Then ΣN = ΣM = q. All entries of N, M lie in an interval of width κ + 1 whose top is ⌈n/k⌉. Let s = (least entry) − M₀, a = N − s, b = M − s.

* s ≥ 0: n > Q ≥ 10⁶(i + k), so n/k > 10⁶ + 10⁶·i/k, far above 1 + κ + M₀.
* a, b lie in [M₀, M₀ + κ + 1] ⊆ [M₀, 2M₀], and d = Σa = Σb = q − ks ≥ M₀k.
* d ≤ (3κ + 5)k ≤ 3000i + 11k, so 100d ≤ 10⁶(i + k) ≤ Q.

Apply the lemma with M = M₀, c(z) = number of all leaves with pattern z, w(z) = Σ w_r over heavy r with z_r = z. Then w ≤ c, and w(z) > 0 gives c(z) ≥ 500 ln k ≥ 100λ. Give each pair (y, l) its own leaf of pattern y − l and number it y: its edge gets l.

The q − d = ks leaves left have patterns adding to (all leaf patterns) − σ(a) + σ(b). The choice in section 3 says that all leaf patterns add to σ(N) − σ(M) = σ(a) − σ(b). So the leftover patterns add to **0**. By Erdős–Ginzburg–Ziv cut them into s blocks of k with pattern sum 0. By Hall (1952) each block can be numbered with every element once and every edge sum once. All counts are now N* and M*. ∎

## 6. What rests on what, by hand and by machine
* **Used:** [`smaller_B`](smaller_B_30dec.md) Theorem 1 (Proved), for i ≥ Wk only. Section 4 is [`klnk_B`](klnk_B_30dec.md)'s lemma (Proved) with another supply condition, written out. **[`constant_B`](constant_B_30dec.md) is not used.** Classical: Azuma, Erdős–Ginzburg–Ziv, Hall, the expander mixing bound.
* **By machine only: nothing** in the proof. The threshold 16,626,527 is arithmetic on a calculator; the theorem does not depend on its exact value.

**Method and prior work.** The frame is that of [`smaller_B`](smaller_B_30dec.md) and the augmenting paths are those of [`klnk_B`](klnk_B_30dec.md); new here are the capped numbering one node at a time and the choice of the counts. For trees of bounded degree with many labels see [Müyesser and Pokrovskiy](https://arxiv.org/abs/2509.05280) (announced there for sums); the conjecture that all but finitely many trees are A-cordial is Conjecture 6.3 of [Erickson and others](https://arxiv.org/abs/2211.10044). Reading record: [`LITERATURE.md`](../../LITERATURE.md). First version: [`LINEAR.md`](../../src/alltrees/LINEAR.md); referee A: [`linear_A.md`](../../tools/meet/referee/linear_A.md).

## 7. Check
`sh notes/proofs/check_linear_B/run.sh` (about ten seconds, one thread; python3 only) prints ALL PASSED. The programs are my own, written without reading the writer's or the referee's.

**The construction runs only at sizes far below the theorem's**, which starts above 10¹³ nodes: thresholds and constants are scaled down (κ with 10 for 1000, heavy from 5λ). The runs test the steps, not the statement.

| program | what it does | result |
|---|---|---|
| [`facts.py`](check_linear_B/facts.py) | the subset sums for all 69 abelian groups of order 10 to 48; the two inequalities to k = 400; the threshold; λ ≤ 5 ln k; the examples | all hold |
| [`run.py`](check_linear_B/run.py) | sections 2–5 on whole trees (paths, stars, random; with and without light nodes; groups of order 11 to 31, five not cyclic), Hall by his chain, every node and edge recounted | 48 of 48 A-cordial, up to 11,732 nodes |
| `run.py` | the lemma alone at its own constants, k = 101, 2⁷, 125, 401 | complete |

**Controls, which fail as they must:** no choice of counts (12 of 12); identity order in place of Hall (12 of 12); patterns in a subgroup of index 2 with demands needing the other coset; capacities one above λ; C = 10⁶ in the √k family.

**What the runs do not show:** augmenting paths have at most 2 joins here, so long paths rest on the written argument; the probability bound of section 2 is not measured.

No status is set here.

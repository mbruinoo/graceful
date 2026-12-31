# Order C·k for heavy bunches: no logarithm (31 Dec 2026)

**Status: first version, unrefereed.** A = any abelian group with k elements; k large (k ≥ k₀, a constant). The result is for **A-cordial** (sums); differences (k-gracious) are not done.
Write t_r for the number of leaves at the inner node r, i for the number of inner nodes. Call r **heavy** if t_r ≥ 500·ln k, and set **Q := Σ over heavy r of min(t_r, ⌊k/ln k⌋)**.

**Theorem 4.** If **Q ≥ 10⁶·(i + k)** then T is A-cordial. No bound on any degree, no condition on residues.

*In plain words.* If enough leaves sit in bunches of middling size or larger, the tree may be as small as a **constant times k** (README 46.3 asks for C·k·ln k). Example: any tree shape at all on the inner nodes, each with between 10⁶ and k/ln k leaves (and at least 500·ln k), about 10⁶·k leaves in all.
**The brief's candidate resisting family is covered** (about √k nodes with √k leaves each, joined at random, with C ≥ 10⁶): it does not resist, for large k.

**Not reached:** the target "every tree with at most k leaves per node and C·k nodes". Section 3 says what is left.

![left: bunches, covered; right: one leaf each, not covered](../../figures/linear_k.png)

## Words
| word | meaning |
|---|---|
| pattern z of a leaf | minus the number on its neighbour: numbered y, the leaf's edge gets y − z |
| supply c(z) | how many leaves have pattern z |
| heavy | an inner node with at least 500·ln k leaves |
| excess | what is wanted of a number or edge sum beyond a flat part that Hall blocks take |

## 0. Where ln k entered, and which uses were needed
| place in `klnk_B` | needed? |
|---|---|
| flat counts: random numbering, all k numbers at once (Bernstein) | **No.** Number one node at a time with a cap (§1). Any degrees. |
| the condition on the pattern sum (kept by probability 1/k²) | **No** for sums: choose which numbers and edge sums get the extra use (§1). |
| spread: all k characters (Hoeffding) | Only caps a bunch's weight at k/ln k. |
| **the margin λ ≈ length of an augmenting path** | **Yes. This is the logarithm that remains.** It costs nothing when every supply used is at least 100λ. |

## 1. Numbering the inner nodes
If i ≥ Wk, with W as in [`smaller_B`](../../notes/proofs/smaller_B_30dec.md), T is A-cordial by its Theorem 1. So let i < Wk, and κ := ⌈1000·i/k⌉ + 1.
Take the inner nodes parents first. Give each a **uniformly random number among those allowed**: number not yet used κ times, and (number + parent's number) not yet used κ times as an edge sum. At most i/κ numbers are full and at most i/κ make a full sum: **at most k/500 are forbidden**, whatever the degrees.
So every number is used at most κ times and every edge sum among inner nodes at most κ times.
**Spread.** For heavy r let w_r = min(t_r, ⌊k/ln k⌋) and z_r = −x_r. For a character χ ≠ 1, |E[χ(x_r) | earlier]| ≤ (k/500)/(k − k/500) = 1/499. So Σ w_r χ(x_r) is its drift, at most Q/499 in size, plus a martingale with steps at most 2w_r.
Azuma on real and imaginary part: each exceeds Q/300 with probability at most 2·exp(−Q²/(720000·Σw_r²)) ≤ 2·exp(−Q/(720000·k/ln k)) ≤ 2k^(−1.3). With 2k such events, with positive probability |Σ w_r χ(z_r)| ≤ Q/100 for all χ ≠ 1. Fix such a numbering.
**Targets.** For A-cordial we may choose *any* N* (nodes per element, summing to n, each ⌊n/k⌋ or one more) and M* (edges, n − 1). Counting every edge sum once, the edges' values add to Σ_r x_r·(deg r) + Σ(leaf numbers), the nodes' to Σ_r x_r + Σ(leaf numbers). So the leaf patterns fit exactly when
σ(M*) − σ(N*) = Φ := Σ_r (deg r − 1)·x_r. (σ = the sum, in A, of all entries with multiplicity.)
**This can always be arranged.** For k ≥ 10 the sums of j distinct elements of A are: all of A if j ∈ {1, k−1} or 3 ≤ j ≤ k−3; all of A but possibly one element if j ∈ {2, k−2}.
(3 ≤ j ≤ k−3: the number of j-sets with sum g is (1/k)·Σ_χ χ(−g)·e_j(χ); for χ ≠ 1 of order o, |e_j| is 0 or C(k/o, j/o) ≤ C(⌊k/2⌋, ⌊j/2⌋), and (k−1) times that is less than C(k, j) (j = 3: only o = 3 occurs, and (k−1)·k/3 < C(k,3)). j = 2: g = a + b with a ≠ b fails only if 2a = g for every a.)
The numbers of extra uses in N* and in M* are n and n−1 mod k, consecutive; so at least one of them lies in [1, k−1] outside {2, k−2}. Fix the other choice and adjust that one. ∎

## 2. Matching the excess, and the finish
**Lemma (the matching lemma of [`klnk_B`](../../notes/proofs/klnk_B_30dec.md), other supply condition).** Demands a_y, b_l in [M, 2M], Σa = Σb = d; capacities c(z); weights 0 ≤ w(z) ≤ c(z) with w(z) > 0 only if c(z) ≥ 100λ, λ = 2⌈log₅(Mk)⌉ + 4; Q = Σw with |Σ w(z)χ(z)| ≤ Q/100 (χ ≠ 1) and **Q ≥ 100·d**. Then the d pairs exist.
*Proof.* As there, with one change. A pattern with w > 0 is closed if used more than c(z) − λ times, so it is used at least 0.99·c(z) times. Hence Σ_closed w ≤ Σ_closed c ≤ d/0.99 ≤ Q/99. The open weights, normalised, have |ν̂(χ)| ≤ (Q/100 + Q/99)/(98Q/99) ≤ 1/40, the bound used there; the rest is unchanged (each augmentation raises a pattern by at most λ). ∎

**Finish.** All q = n − i leaves are free. N := N* − (inner numbers), M := M* − (inner edge sums); ΣN = ΣM = q, and all entries lie in a window of width κ + 2 around n/k. Let M₀ := 2κ + 4, s := (least entry) − M₀ ≥ 0 (as n ≥ Q ≥ 10⁶(i + k)), a = N − s, b = M − s.
Then a, b lie in [M₀, 2M₀] and d = q − ks ≤ (3κ + 6)k ≤ 3000i + 12k ≤ Q/100. Also M₀k ≤ k² for large k, so λ ≤ 3 ln k + O(1) and 100λ ≤ 500 ln k.
Apply the lemma with w(z) = Σ w_r over heavy r with z_r = z, and c(z) = all leaves with pattern z (≥ t_r ≥ 500 ln k when w(z) > 0). Give each pair (y, l) a leaf of pattern y − l, numbered y; its edge gets y − (y − l) = l.
The leaves left number q − d = ks, light ones included, and by the choice of targets their patterns add to 0. Cut them into blocks of k with pattern sum 0 (Erdős–Ginzburg–Ziv) and number each block by Hall 1952: each number once, each edge sum once. Every count is N* and M*. ∎

## 3. What is left, and the inequality that fails
1. **Light bunches.** Every leaf-bearer has fewer than 500·ln k leaves: for instance a random tree on C·k/2 nodes with one leaf at each. The inner numbering is still flat (§1), and the patterns are still spread.
 What fails is **supply c(z) ≥ 100λ**: here c(z) ≤ κ, a constant, while λ ≈ 2·log₅(Mk). Giving λ nodes the same number would restore it and unbalance that number by λ, which puts ln k back into M.
 **The missing lemma:** in a group of k elements, leaves with random patterns, each pattern on a bounded number of them but at least C·k in all, can take any demands in [M, 2M] (M constant). Not refuted. Augmenting paths as used here cannot prove it: a path of length ln k may ask one pattern more often than it has to give.
 The perfect-matching theorems for random subsets of groups (Müyesser and Pokrovskiy) are the likely tool; not tried. Bounded degree is already done (README 46.1).
2. **Few inner nodes, huge bunches.** C nodes with k leaves each: a weight is capped at k/ln k, so Q is too small.
3. **Many inner nodes, few leaves** (long paths with some large hubs): Q ≥ 10⁶·i fails.
4. **Differences.** Two colours give two conditions on fixed targets; not attempted.

## 4. Runs
`python3 check_linear.py` (A = Z_k). The sizes are **far below the theorem's** (which starts where 500·ln k ≤ k/ln k), so these runs test the steps, not the statement. It numbers inner nodes with a cap, chooses the targets, and matches the excess; at k = 32, C = 10 whole trees are labelled and recounted.
* **√k nodes-with-√k-leaves family (the brief's), k = 32, 64, 128, 256, with C = 3 and 10:** 23 of 24 done (augmenting paths of length at most 2; the failure is k = 32, C = 3, where there are too few patterns). Only the three trees at k = 32, C = 10 are labelled in full; the rest run the matching step.
* **One leaf each:** 2 of 3 at k = 32, C = 3; otherwise none. Most failures are at the step before the matching (the program's loose cap uses a number more often than the tree can absorb), so these runs **say nothing** about whether the missing lemma of section 3 is true.

# Order k·ln k: an augmenting path does the matching (30 Dec 2026)

**Read "order k·ln k" below as: for cyclic A, or a bounded number g of cyclic factors.** For all A at once W, and so 6Wk, is of order k·(ln k)² ([referee A](../../tools/meet/referee/klnk_A.md)). The g term comes only from section 4 of `smaller_B`.

**Status: first version, unrefereed.** A = any abelian group with k ≥ 2 elements (g cyclic factors), L = ln(32k⁴), **W = ⌈max(4·10⁵·L, 400·g·ln(16gk⁴))⌉** (as in [`smaller_B`](../../notes/proofs/smaller_B_30dec.md)).

**Theorem 3.** Let T have t_r leaves at each inner node r. If **Σ_r min(t_r, k) ≥ 5Wk** then T is A-cordial, and for A = Z_k also k-gracious. Nothing else is asked.

**Corollary (the point).** Every tree with **at most k leaves at each node and at least 6Wk nodes** is good. Hence **a smallest tree that is not good has fewer than 6Wk nodes**: for each A, "all trees are A-cordial" (and "all are k-gracious") is decided by trees of order **k·ln k** nodes, where it was k²·ln k.
*Proof.* A smallest failing tree has at most k − 1 leaves at each node, since k leaves at one node can be put back on a good tree ([`alltrees_B`](../../notes/proofs/alltrees_B_30dec.md) §1, Proved). So Σ min(t_r, k) is its number of leaves. It has fewer than Wk inner nodes (`smaller_B`, Theorem 1) and fewer than 5Wk leaves (Theorem 3). ∎

**Not obtained: "every tree from order k·ln k on".** The trees left over are those that fall *below* 6Wk nodes when leaves are taken off k at a time from one node. For them see section 4.

## Words
| word | meaning | example |
|---|---|---|
| good | A-cordial (A = Z_k: also k-gracious) | |
| bearer | an inner node with a leaf | |
| pattern z | a free leaf numbered y beside z makes the value y − z (for sums z is minus the neighbour's number) | |
| capped weight w_r | min(t_r, k) | a node with 3 leaves, k = 8: 3; with 100 leaves: 8 |
| excess a, l | how often each number, each value is wanted beyond a flat part that is left for blocks | |
| augmenting path | a chain that frees one y and one l by re-pairing others | |

## 1. The matching lemma
Let G have k elements. Given: demands a_y for numbers and b_l for values, all in [M, 2M] with M ≥ 1, Σa = Σb = d; for each pattern z a weight w(z) ≥ 0 and a capacity c(z) ≥ w(z); Q = Σ_z w(z). Suppose
1. **spread:** |Σ_z w(z)·χ(z)| ≤ Q/100 for every character χ ≠ 1 of G;
2. **supply:** Q ≥ 100·(d + λk), where λ = 2⌈log₅(Mk)⌉ + 4.

**Then there are d pairs (y, l), using each y a_y times and each l b_l times, with y − l = z at most c(z) times for each z** (and only where c(z) > 0).

*Proof.* Build the pairs one at a time. Keep a partial set within the capacities, and think of a_y copies of each y and b_l copies of each l. Call z **open** if it is used at most c(z) − λ times. The weight of the others is at most Σ c(z) over them < d + λk ≤ Q/100.
So the weights on open patterns, scaled to total 1 (call this ν), have |ν̂(χ)| ≤ (Q/100 + Q/100)/(99Q/100) ≤ 1/40 =: θ. Join a y-copy to an l-copy if y − l is open with w > 0.
Start from a free y-copy: A₀ = {it}. If a neighbour of A_j is a free l-copy, stop. Otherwise all neighbours N(A_j) are paired, and let A_{j+1} = the free y₀ with the partners of N(A_j), of size |N(A_j)| + 1.
Let S be the set of elements occurring in A, σ = |S|/k, and T = S − supp ν the elements they reach. Expander mixing for this Cayley graph: |Σ_{y∈S, l∈U} ν(y − l) − |S||U|/k| ≤ θ·√(|S||U|).
* *σ ≤ 0.01.* With U = T all the ν-mass from S is inside, so |S| ≤ |S||T|/k + θ√(|S||T|). This is false if |T| < 10|S|. So |T| ≥ 10|S|, hence |N(A)| ≥ M|T| ≥ 10M|S| ≥ 5|A|: **A grows five-fold.**
* *σ > 0.01.* With U = G − T no mass lies between, so |U| ≤ θ²k²/|S| ≤ k/16, and |N(A)| ≥ d − 2M|U| ≥ d − Mk/8 ≥ 7d/8.

So after at most ⌈log₅(Mk)⌉ + 2 steps the neighbourhood holds more than half of all l-copies, unless a free one was met. Do the same backwards from a free l-copy: more than half of all y-copies. Then there is either a free l in the first set, or a chain that joins the two searches
(the first search's neighbours N(A) and the second search's l-copies each are more than half of the l-copies, so they meet). Either way there is a walk y₀ → l (join) → y (its partner) → l → … → free l, hence a simple such path, with at most λ new joins.
Swap along it: its joins become pairs, the pairs it passed are dropped. One more pair; every demand still within bounds; each new join was open, so its pattern gains at most λ and stays within c(z). ∎

No probability and no rounding: the three totals that looked hard (y, l, pattern) are held by two exactly and by the slack λ.

## 2. Proof of Theorem 3
If T has at least Wk inner nodes, this is `smaller_B`, Theorem 1. So let the tree R of inner nodes have i < Wk nodes. As in `smaller_B` §3:
**Colours.** Differences: of the two colours of bearers take the one with the larger Σ min(t_r, k); call top the colour of *their leaves*, S = that set of bearers. Sums: S = all bearers, every leaf counts as top. Q := Σ_{r∈S} min(t_r, k) ≥ 5Wk/2.
Let E be (number of bottom leaves mod k) bottom leaves. **Number R ∪ E at random**; all other leaves are free. Bottom ones go into blocks of k (β blocks). N, M := what is then wanted from the top leaves.
**Conditions** (C1) bottom patterns add to 0, (C2) top patterns add to σ(N) − σ(M): both linear without constant, so together they have probability at least 1/k², as there.
**Flatness.** R ∪ E has at most (W + 1)k nodes; with Δ = ⌈√(3(W+1)L)⌉ all N_a, M_a are within Δ + 2 of q_t/k (q_t = number of top leaves), except with probability 4k·e^{−L} (Bernstein).
**Spread.** For r ∈ S the z_r are independent and uniform, w_r = min(t_r, k). For each χ ≠ 1, real and imaginary part of Σ w_r χ(z_r) are sums of independent terms of mean 0 and size ≤ w_r; by Hoeffding, |Σ| ≥ Q/100 has probability at most 4·exp(−Q/(80000k)) ≤ 4e^{−12L}. Union over k characters.
All failures add to less than 1/k²: fix such a numbering.
**Finish.** M₀ := 4(Δ + 2), s := min(all N_a, M_a) − M₀, a = N − s, l = M − s. Then a, l lie in [M₀, 2M₀], Σa = Σl = q_t − ks, and s > 0 as q_t ≥ Q. **Supply:** d ≤ 2M₀k, λ ≤ Δ, so 100(d + λk) ≤ 900(Δ + 2)k ≤ 5Wk/2 ≤ Q, as Δ + 2 ≤ W/360.
Apply the lemma with w(z) = Σ_{r∈S, z_r=z} w_r and c(z) = number of leaves of S with pattern z. Give each pair (y, l) its own leaf with pattern y − l, numbered y: its value is l.
The top leaves left number ks and, by (C2), their patterns add to 0; with the bottom leaves (C1) they are numbered in blocks by Erdős–Ginzburg–Ziv and Hall. All counts are right. ∎

## 3. It runs
`python3 check_klnk.py` (Z_k, sums and differences, the matching by augmenting paths exactly as in the lemma): k = 11, 31, 53, cores of 60, 120, 200 nodes (random, path, binary), bunches of about k/2, any size below k, half of them single, or a few of 6k: **215 of 216 whole trees labelled and recounted**, augmenting paths of at most 4 new joins.
These are far below 5Wk, where the lemma promises nothing: the program uses M₀ = 2 and, when stuck, every pattern that is not full; the one failure is such a step over-using a pattern. Cores of 15 nodes fail often (too few patterns).

## 4. What is left, and the lemma that fails
A tree of more than 6Wk nodes is **not** covered when Σ min(t_r, k) < 5Wk: then it has under Wk inner nodes, fewer than 5W nodes with k or more leaves, and huge bunches on those. (If it has at most i ≤ n/k − 3 inner nodes, "0 on every inner node" still does it.)
By the Corollary such a tree is good if a certain tree of under 6Wk nodes is, so only the finite check is missing.
**What fails:** condition 2 of the lemma, *supply*. A node with a huge bunch offers one pattern, however many leaves it has; its weight is capped at k. Example: a core that is a binary tree of about (ln k)² nodes, one leaf at each core leaf, and one node with about k·(ln k)² leaves.
The excess has about k entries to be paired, the hub can take only pairs with y − l = z_hub, and the rest of the tree has a few hundred leaves. (No counterexample: this is where the method stops.) Giving the hub the number 0 lets it swallow every y = l; what then remains is to number the light part so that its values repeat its node numbers, up to a few hundred places. Not solved.

# All of the j longest lengths: for each fixed j the path is lowest (1 January 2027 UTC)

*[Referee A](../tools/meet/referee/longest_lengths_A.md): no gap; for k = 3 the broom is the star, use the star alone; τ ≤ 1 (not < 1) at degree 3; step 5 is in print with |T|/2 in place of n − q ([Czabarka, Székely, Wagner](https://arxiv.org/abs/1512.06526), Lemma 5). **Use [reader B's clean version](proofs/longest_lengths_B.md) instead of the arguments below**: it has these repairs and a proved size n₀(j) of the form j^(O(j²)); the guess j^(Cj) below is not obtained.*

L_j(T) is the number of ways to put 0, …, n−1 on the nodes of T (each once) so that **all of the j longest lengths** n−1, …, n−j occur. j = n−1 counts graceful labellings.

**Result (argument below, not refereed).** **For every fixed j ≥ 2 there is a size n₀(j) such that from n₀(j) nodes on the path has the smallest L_j, and no other tree has as few.** The same holds for any fixed set of two or more long lengths n−i, i in I. For j = 3 it holds at every size from 6 nodes (by hand from 17, by a formula over all trees from 6 to 16).

This does not reach a fixed share of n, and so not [README §59](../README.md): n₀(j) grows fast with j. At the sizes that can be listed the path is lowest for *every* j.

![the three longest edges on a path and at a branch node, and the lead of the lowest other tree for every j](../figures/longest_lengths.png)

| what | status |
|---|---|
| **A.** Fixed j ≥ 2 (or a fixed set I of at least two long lengths), n ≥ n₀: path alone lowest | argument, unrefereed |
| **B.** j = 3, every n ≥ 6: path alone lowest | argument for n ≥ 17, unrefereed; formula over all trees of 6 to 16 nodes, which equals the direct count to 11 |
| **C.** Every j, all trees of 7 to 12 nodes (12 is new) | **Observation** |
| **C** for j ≤ 6 at 13, j ≤ 5 at 14, j ≤ 4 at 15 nodes | **Observation**, all trees |
| **D.** Cutting a leg of a spider in two never lowers L_j, for any j | **Observation**, all spiders of 7 to 12 nodes (and the smaller j above) |
| The ratio L_j / L_(j−1) is at least the path's | **Observation** for j < n/2, 7 to 12 nodes; **Fails** for most trees when j ≥ n−2, 9 to 12 nodes (details below) |
| A fixed share of n | open |

**Method and credit.** Inclusion and exclusion over the small forests the long edges can form, and counts of small trees inside a tree. That field is well studied ([Paths vs. stars in the local profile of trees](https://arxiv.org/abs/1512.06526), search summary; [Bubeck, Edwards, Mania, Supko](https://arxiv.org/abs/1601.01950), abstract; [Bollobás and Tyomkyn](https://arxiv.org/abs/1002.2768), search summary; Csikvári). None of these was read in full, so the lemma on paths of fixed length below may be known. Nothing was found on numberings in which given long lengths occur.

---

## The idea in one paragraph

An edge of length n−i joins a low number a to a high number n−1−b with a + b = i − 1. So the j longest edges sit on the first j and the last j numbers, and form one of finitely many small forests there. On a path only pieces that are paths fit, each in about 2n ways. Any other tree, if it is long enough, has **at least as many** paths of each small size, and **in addition** stars and brooms at its branch nodes. All corrections (pieces that overlap, a length occurring twice) are smaller than this addition by a power of n. If the tree is not long, it has nodes of very high degree, and the star alone wins.

## The argument for A

**Setting.** I is a fixed set of k ≥ 2 positive whole numbers, J its largest (for L_j: I = {1, …, j}, k = j). n ≥ 4J. Constants C depend on I only and may change from line to line. P is the path on n nodes, T another tree, M its largest degree. For a forest E without single nodes, N(E, T) is the number of one-to-one maps of E into T that send edges to edges. D_i is the set of pairs (low a, high b) with a + b = i − 1. Low and high numbers are different, as n ≥ 2J.

**1. Expansion.** "D_i is met" is 1 − Π over its pairs of (1 − "pair present"). Multiplying over i in I:

> (1) L_I(T) = Σ_E (−1)^(e−k) · N(E, T) · (n − r)!,

over the forests E with pairs from the D_i, at least one from each; e, c, r = e + c are its numbers of edges, pieces, nodes. Write s = e − k ≥ 0. Divided by (n−k−1)!, the factor (n−r)! becomes at most C·n^(−s−(c−1)).

**2. Two pieces that are always there.** Let i₁ < i₂ < … be the members of I.
* *Star:* low 0 joined to high i−1 for all i in I. Coefficient +1, connected.
* *Broom* (k ≥ 3): low 0 joined to high i₁−1, i₂−1, i₃−1; then go on from high i₃−1 to low i₄−i₃, to high i₅−i₄+i₃−1, and so on. Each new number is larger than the earlier ones of its kind, so this is a tree: a node with two single leaves and one leg of k−2 edges.

**3. If many stars.** L_I(P) ≤ C₁·n·(n−k−1)!, since N(E, P) ≤ (2n)^c. If Σ_z d(d−1)…(d−k+1) > C₁·n (sum over nodes z of degree d), the star numberings alone, all different, give L_I(T) > L_I(P). So from now on suppose not. Then **Σ_z d^k ≤ C₂n and M ≤ (C₂n)^(1/k).**

**4. Then T is long.** Suppose T has no path of 2k edges. Then some node w has all others within k steps. Let m_i be the number of nodes at distance i from w. By Hölder, m_(i+1) ≤ Σ of degrees at distance i ≤ m_i^(1−1/k)·(C₂n)^(1/k), so m_i ≤ (C₂n)^(1−(1−1/k)^i), and n = Σ m_i ≤ (k+1)(C₂n)^(3/4) since (1−1/k)^k ≥ 1/4. False for large n. So **T has a path of 2k edges.**

**5. Paths inside T.** *If T has a path p₀p₁…p_D with D ≥ 2q, at least n − q pairs of nodes are at distance q*, as many as on P. Hang T from p₀. A node at depth ≥ q is paired with the node q steps above it. A node v at depth t < q not on the path leaves it at some p_s with s < t; pair it with p_(s+i), i = q − (t−s) > 0; here s + i < 2q ≤ D. Only the q nodes p₀, …, p_(q−1) get no partner. All pairs differ: in the second kind neither node is above the other, and exactly one is off the path. ∎
Hence N(path with q edges, T) ≥ N(the same, P) for q ≤ k.

**6. How far counts can differ.** Let X_q = Σ d^q over the nodes of degree d ≥ 3 (branch nodes); X_q > 0 as T ≠ P. For a tree K with q ≥ 1 edges

> (2) |N(K, T) − N(K, P)| ≤ 6q·X_q and N(K, T) ≤ (q+1)·Σ_z d^q.

Second part: in each image take a node z of largest degree; the rest can be placed in at most d(z)^q ways. First part: images containing a branch node number at most (q+1)X_q in the same way. Images without one exist only if K is a path, and lie in the bare stretches left when the branch nodes are removed. There are at most X₁ stretches, so these images number between 2(n − |branch nodes| − qX₁) and 2n, against 2(n−q) on P.
By step 3: for q ≤ k, N(K, T) ≤ Cn and X_q ≤ X_k ≤ Cn. For q > k, N(K, T) ≤ C·n·M^(q−k) and X_q ≤ M^(q−k)·X_k.

**7. Forests.** For E with pieces H₁, …, H_c, N(E, T) is the product of the N(H_i, T) less the cases where images meet. By inclusion and exclusion it is the product plus a fixed combination of products of c′ < c counts N(K, T), where each K is a tree covered by some of the pieces, and the K's together have at most e edges.

**8. Comparing T with P in (1), divided by (n−k−1)!.**
* *e = k, full products.* If all pieces are paths, each factor for T is at least that for P (step 5). If not, the product for P is 0. So **every difference is ≥ 0**, and star and broom give at least Σ_z d(d−1)…(d−k+1) + 2Σ(d−2) over the branch nodes ≥ **c₀·X_k with c₀ > 0**. (Broom: a branch node has a node at k or more steps from it by step 4; take the leg that way and two of the other d−1 neighbours, (d−1)(d−2) ≥ 2(d−2) ways. For k = 2 the star alone gives Σ d(d−1) − 2(n−2) = Σ (d−1)(d−2), which is enough.)
* *e = k, the other products.* c′ ≤ c−1 factors, each at most Cn, differing by at most C·X_k: difference at most C·X_k·n^(c′−1)·n^(−(c−1)) ≤ **C·X_k/n**.
* *s ≥ 1.* Factors with q_i edges, Σ q_i ≤ k + s. The excesses (q_i − k)⁺ add up to at most s. So by step 6 the difference is at most C·X_k·M^s·n^(c′−1)·n^(−s−(c−1)) ≤ C·X_k·(M/n)^s ≤ **C·X_k·n^(−1/2)**.

There are finitely many E. So for large n the difference is at least (c₀ − C·n^(−1/2))·X_k > 0. ∎

**How large is n₀?** Not worked out. The constants count forests (about j! with one pair per length), ways to overlap, and c₀ ≥ (2j)^(−j). This suggests n₀(j) of the order j^(Cj), so j of order log n / log log n at best.

**Why it does not contradict the failures.** Sets with a short length can fail ([path_mean](path_mean.md): {1, n−1} at 7 to 11 nodes). A short edge can lie anywhere on the line, so its piece is usually separate from the others. Then the losses from overlapping pieces are as large as the gains, and step 8 breaks. At 11 nodes every set that fails contains 1 or 2.

## The argument for B (j = 3)

Write N for counts as above: S₃ star with 3 leaves, P₄, P₅ paths of 4 and 5 nodes, W₁, W₂ the spiders 1,1,2 and 1,2,2, B two joined nodes with two leaves each. (1) becomes

> L₃/(n−4)! = 2N(S₃) + 4N(P₄) − (6N(W₁) + 2N(P₅))/(n−4) + (2N(W₂) + N(B))/((n−4)(n−5)), for n ≥ 6.

The path has 8(n−3) − 4. The star has 2(n−1)(n−2)(n−3), more. Let T be neither. Drop the last, positive, term. For a node z of degree d let t be the number of nodes at distance 2 and t′ those of them that are not leaves; τ = t/(n−4), τ′ = t′/(n−4); for d ≥ 3, τ′ ≤ τ ≤ (n−1−d)/(n−4) < 1. Let p₄ = n−3+δ and p₅ be the numbers of paths of 4 and 5 nodes.
* N(S₃) = Σ d(d−1)(d−2), N(W₁) = Σ (d−1)(d−2)t.
* δ ≥ 0: p₄ = Σ (d_a−1)(d_b−1) over the edges between non-leaves, each term ≥ d_a + d_b − 3; with m non-leaves the sum is at least (n−2) + (m−2) − (m−1) = n−3, as the m−1 edges form a tree on the non-leaves.
* p₅ ≤ ½ Σ over non-leaves of (d−1)²t′ (the two inner neighbours of the middle, and 2xy ≤ x² + y²).
* Σ over non-leaves of (d−1)t′ ≤ 2p₄ − 2, since Σ (d−1)t = 2p₄ counts each path of 4 nodes from both sides, and the part with a leaf at distance 2 is at least 2 (both ends of a longest path).

Put together, with (d−1)² = (d−1) + (d−1)(d−2):

> L₃/(n−4)! − (8(n−3) − 4) ≥ δ(8 − 4/(n−4)) + R, where R = Σ over branch nodes of (d−1)(d−2)(2d − 6τ − 2τ′).

Terms with d ≥ 4 are positive. Terms with d = 3 are positive if τ < 3/4, and never below −4. Let n ≥ 17 and let z have degree 3 and τ ≥ 3/4. One neighbour w of z has h = degree − 1 ≥ t/3 ≥ (n−4)/4, so h ≥ 4; its own term is at least h(h−1)(2h−6) ≥ 24. If m such z belong to the same w, then each of them has the 2(m−1) further neighbours of the others at distance 3, so m − 1 ≤ (n−4)/8 ≤ h/2, and together they cost at most 4 + 2h < h(h−1)(2h−6). So R > 0. ∎ For 6 ≤ n ≤ 16 the formula was evaluated on every tree (`top3.py`).

## The pattern for larger j (all trees, 7 to 12 nodes)

* **Lead of the lowest other tree**, j = 1, 2, …, at 12 nodes: 1, 1.09, 1.15, 1.18, 1.24, 1.37, 1.54, 1.62, 1.70, 1.70, 1.54. It rises to about j = 0.8 n and then falls. For fixed j it shrinks towards 1 like 1 + const/n, as in A; at a fixed share of n it does not shrink at these sizes.
* **The next ratio** L_j/L_(j−1) is below the path's for some tree first at j = 4, 4, 5, 7, 8, 8 for n = 7, 8, 9, 10, 11, 12. From 9 nodes it is below for most trees from j = n−2 on. So the last few lengths give back part of the lead, never all of it.
* The lowest other tree nearly always has one branch node of degree 3.
* **Spiders.** Every splitting of a leg raises or keeps L_j, for every j. If this is true for all sizes, every spider has L_j at least the path's for every j, and is graceful. Since A is now settled for fixed j, splitting for fixed j and large n should be within reach of the same method; not done.

## What is missing for a share of n

With j a share of n there are more than j! forests in (1) and the signs cancel heavily, so the expansion is the wrong tool. Two things seem to be needed: a comparison that builds the numbers from outside in (0, n−1, 1, n−2, …, as `lead.cpp` does) and keeps the lead at each step, at least up to n/2, below which the next ratio has not failed; and a separate reason for the last part, where it does. Neither was found. README §48 (many different lengths for every tree) was not used.

## Words

| handle | plain meaning | example |
|---|---|---|
| D_i | the pairs of numbers n−i apart | n = 9: D₂ = {0, 7}, {1, 8} |
| piece | one connected part of the forest formed by the long edges | the star 0–8, 0–7, 0–6 in the picture |
| broom | a node with two single leaves and one longer leg | |
| lead | L_j of the tree divided by L_j of the path | 1.10 for j = 2 at 11 nodes |

## Guess written before running, and how it went

1. Fixed j, large n: right. 2. j = 3 from 6 nodes: right. 3. No fixed share of n from this route: right. 4. The next ratio first falls below at 0.50 to 0.73 of n: about right; "the lead falls from there" is **wrong**, it goes on rising to about 0.8 n. 5. Spiders: right to 12.

## Programs (new, in [`src/shiftorder/longest`](../src/shiftorder/longest))

`lead.cpp` (L_j for one tree; agrees with the path's graceful counts 32, 120, 296, 648, 1,328); `leadtab.py lead n J` (tables; n = 12 all j about a minute, `13 6`, `14 5`, `15 4`); `top3.py lead 16` (formula for L₃); `check3.py` (each inequality in the argument for B, on all trees to 12 nodes and 6,000 random ones of 17 to 60). Figure: `src/figs/longest_lengths.py`. For about a minute the figure script ran beside the big table; the counts are exact and do not depend on timing.

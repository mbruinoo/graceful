# Trees with hubs and equal pieces: the k-th shortest edge has length within g + 4 of k (reader B, 31 Dec 2026)

**Theorem.** Take a root. Join any number σ ≥ 1 of **hubs** to it. At each hub hang any number, at least one, of **pieces**: trees of exactly g ≥ 2 nodes, of any shape, each joined
to its hub by one edge from any of its nodes. The root has no other neighbours, and g is the same for all pieces. Then the n nodes can be numbered 0, 1, …, n−1, each number used once,
so that for every k the **k-th shortest edge has length between k − (g+4) and k + (g+4).**

The bound depends only on g: not on n, on the number of hubs or on how many pieces a hub has. With pieces of 2 nodes the error is at most 6 at every size. The graceful tree conjecture
asks for error 0. The proof is by hand, cites nothing and is a linear-time recipe.

**Reader B's check:** passed. The theorem of [`BELOW_SQRT.md`](../../src/blurred/BELOW_SQRT.md) (stated there with g + 8) is correct, and no gap was found in its proof. Its rule and numbering are the writer's and are
unchanged here; only the two counts are done a little more closely (g + 4). No status is set here. No computation is used in the proof.

![A tree of 22 nodes with three hubs and six pieces of 3 nodes, and its linear diagram](../../figures/hubs_B.png)

*A real case ([script](../../src/figs/hubs_B.py), numbered and re-checked by the check program): the k-th shortest edge has length within 1 of k.*

## 1. The numbering

Let there be k pieces, so n = 1 + σ + kg, and put N = kg. Number the hubs 0, …, σ−1 in any order, and list the pieces hub by hub in the **opposite** order: the pieces of hub σ−1 first,
those of hub 0 last. Write j for the place of a hub in the order of listing (j = 0, …, σ−1), so that the j-th listed hub has number **σ−1−j**. The root gets **n−1**.

The pieces use σ, …, n−2. Colour each piece in two colours so that every edge joins both (both colours occur, as g ≥ 2). One colour takes the next free numbers at the bottom
(upwards from σ), the other the next free numbers at the top (downwards from n−2). Before piece i (counted from 0) let P numbers be used at the bottom and Q at the top, so P + Q = ig.
Call the node of the piece that is joined to the hub its **contact**, and let ℓ be the number of earlier pieces whose contact went to the bottom. Let j be the place of the hub of piece i and T = (P + j)/g.

**Rule.** The contact of piece i goes to the bottom if ℓ < T, and to the top otherwise.

## 2. Two quantities that move slowly

Put D = ℓ − T. From one piece to the next, P grows by the size c of the colour just put at the bottom, 1 ≤ c ≤ g−1, and j by 0 or 1 (every hub has a piece). So T grows by ΔT, with 0 < ΔT ≤ 1.
D starts at 0. If D < 0 the contact goes down and D changes by 1 − ΔT, which lies in [0, 1); if D ≥ 0 it goes up and D changes by −ΔT, in [−1, 0). So **−1 ≤ D < 1** at every step, also after the last piece.

Put U = i − T = (Q − j)/g. Q grows by g − c ≥ 1 and j by at most 1, so **U never falls**. The number of earlier pieces with contact at the top is i − ℓ = U − D, so it is within 1 of U.

After the last piece, with j kept at σ−1, call the values T* and U*, and put Λ = gT*. Since T* + U* = k we have Λ = N − gU*.

## 3. The lengths

**Root to hub:** (n−1) − (σ−1−j) = N + 1 + j, so exactly N+1, …, N+σ, once each.

**Inside piece i:** one end is at the bottom, from σ+P, and the other at the top, from n−2−Q downwards. The length is between N + 1 − (i+1)g and N − 1 − ig.

**Hub to contact, contact at the bottom:** the contact is in [σ+P, σ+P+g−2], the hub at σ−1−j. The length is in **gT + [1, g−1]**.

**Hub to contact, contact at the top:** the contact is in [n−2−Q−(g−2), n−2−Q]. The length is N − (Q−j) minus at most g−2, so in **N − gU + [2−g, 0]**.

## 4. Counting

Let L(t) be the number of edges of length at most t. It is enough to show |L(t) − t| ≤ g+4 for t = 0, …, n−1.

**First, 0 ≤ t ≤ N.** No root edge counts.

*Edges inside pieces.* The intervals [N+1−(i+1)g, N−ig], i = 0, …, k−1, cut [1, N] into blocks of g numbers, and the g−1 edges of piece i have their lengths in block i (lengths may coincide; only their number is used).
Write t = mg + r with 0 ≤ r < g. The m lowest blocks count in full, one more block gives between 0 and g−1 if r > 0, and nothing else counts. So the number I(t) is between m(g−1) and m(g−1) + [r > 0](g−1), and

  |I(t) − t(g−1)/g| ≤ g − 1.

*Hub edges with contact at the bottom,* number B(t). Put x = t/g. A piece with T ≤ x − 1 has its hub edge counted, and a counted one has T < x. T rises, so the pieces with T ≤ y are the first m for some m, and among the first m
pieces the number of bottom contacts is T_m + D_m, where T_m, D_m are the values before piece m (after the last piece, T* and D). If m < k then y < T_m ≤ y + 1; if m = k then T_m = T* and T_{k−1} ≤ y, so T* ≤ y+1; and if m = 0 the number is 0.
With D in [−1, 1) and y = x−1 for the lower bound, y = x for the upper: min(x, T*) − 2 ≤ B(t) ≤ min(x, T*) + 2, that is

  |B(t) − min(t, Λ)/g| ≤ 2.

*Hub edges with contact at the top,* number H(t). Put y = (N−t)/g ≥ 0. A piece with U ≥ y has its hub edge counted, and a counted one has U ≥ y − (g−2)/g > y − 1. U rises, so the pieces with U ≥ z are those from some m on.
Their number of top contacts is (U* − D*) − (U_m − D_m), with D* the value of D at the end (a count of top contacts is U − D). Here D_m − D* > −2. If 0 < m < k then U_{m−1} < z and U rises by less than 1 in a step, so z ≤ U_m < z + 1.

* Lower bound, z = y. If 0 < m < k the number is more than U* − y − 3. If m = 0 (then y = 0) it is U* − D* > U* − 1. If no piece has U ≥ y it is 0, and U* < y + 1. It is never negative. So H(t) ≥ (U* − y)⁺ − 3.
* Upper bound, z = y − (g−2)/g. If 0 < m < k the number is less than U* − z + 2 < U* − y + 3. If m = 0 it is at most U* + 1, and z ≤ 0 gives y < 1, so this is less than U* − y + 2. If no piece has U ≥ z it is 0. So H(t) ≤ (U* − y)⁺ + 3.

Since U* − y = (t − Λ)/g,

  |H(t) − (t − Λ)⁺/g| ≤ 3.

*Total.* min(t, Λ) + (t − Λ)⁺ = t, so L(t) = I + B + H is within (g−1) + 2 + 3 = **g + 4** of t(g−1)/g + t/g = t.

**Second, N < t ≤ n−1.** All k(g−1) = N − k edges inside pieces count, and t − N of the σ root edges. Of the k hub–contact edges at least those counted at t = N do, and by the first case L(N) = (N − k) + B(N) + H(N) with |B(N) + H(N) − k| ≤ 5.
So the number of counted hub–contact edges is between k − 5 and k, and L(t) is between t − 5 and t. As g ≥ 2, 5 ≤ g+4. ∎

## 5. From counts to the k-th length

Exactly L(t) edges have length at most t, and |L(t) − t| ≤ E = g+4, a whole number. At t = k + E (if k + E ≥ n−1 there is nothing to show) at least k edges have length ≤ t, so the k-th shortest is at most k + E.
At t = k − E − 1 (if t < 0 there is nothing to show) at most k − 1 do, so the k-th shortest is at least k − E. ∎

## 6. What it does and does not reach

* New only when g is small against √n: the [bound for every tree](every_tree_B_31dec.md) is 4√n, and its general method, with this tree's root and hubs as cut nodes, pays about σ.
  For pieces of about √n nodes this theorem adds nothing.
* Needed by the proof: every hub has a piece (so that j grows no faster than the pieces), and all pieces have the same number of nodes (so that the blocks have equal length). Neither is claimed to be needed by the statement.
* **What the program shows** ([`hubs.py`](check_hubs_B/hubs.py), [output](check_hubs_B/hubs.out); written from the statement and rule before the writer's and referee's programs were opened; no step of the proof rests on it): All 4,017,448 numberings over every split of the pieces among the hubs and every choice of colour sizes,
  up to 14, 10, 8, 6, 5 pieces for g = 2, 3, 4, 5, 7; 6,000 random trees with g up to 100; fifteen trees with up to 500,000 pieces. In all of them the numbering is one-to-one, every interval in §3 holds and |e| ≤ g+4;
  the largest error seen is 1 at g = 2 and 24 at g = 100.
  Controls that must fail, and do: hubs numbered in the order of listing; every contact to the bottom; the rule without the hub's place j; contacts sent alternately.

## 7. Prior work

* **Exactly graceful members.** If all hubs carry the same number of pieces and the pieces are copies of one rooted tree with equal degrees on each level, the tree is *symmetrical*, hence graceful (Stanton and Zarnke 1973; often credited
  to Bermond and Sotteau 1976: see [README §22](../../README.md) on that attribution; neither read by me). One piece per hub, each a star joined at its centre, is a banana tree with equal stars (Sethuraman and Jesintha 2009, as
  recorded in the README; not re-read), and one path joined at its end per hub is a spider with equal legs. Here the number of pieces may differ from hub to hub and the pieces' shapes are free; the statement is approximate.
* Trees of diameter at most 5 are graceful (Hrnčiar and Haviar 2001; not re-read). With two or more hubs the trees here have diameter at least 6.
* **Without a rate, and for large n,** many distinct lengths give an even count: [section 5 of the every-tree proof](every_tree_B_31dec.md), with [Letzter, Pokrovskiy and Williams](https://arxiv.org/abs/2511.11331) (error εn) and, under a degree bound,
  [Adamaszek, Allen, Grosu and Hladký](https://arxiv.org/abs/1608.01577). What is added for this family is an error independent of n.
* With at most Δ edges at a node the [exact-blocks bound](exact_blocks_B_31dec.md) is about (Δ−2) log n; here the root and the hubs may have any degree.
* No statement of this theorem was found by referee A's short web search or in the notebook's record; no new search was made for this page.

## Words

| word | plain meaning | in the figure |
|---|---|---|
| hub | a node joined to the root that carries pieces | the three nodes numbered 2, 1, 0 |
| piece | a branch at a hub, g nodes | six of 3 nodes |
| contact | the node of a piece joined to its hub | 20, 4, 17, 8, 9, 11 |
| bottom, top | the free numbers at the low and the high end | the first piece takes 3 and 19, 20 |
| error | how far the k-th shortest length is from k | at most 1 |

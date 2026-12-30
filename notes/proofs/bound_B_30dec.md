# Trees with 5·10⁴·k·ln(32k²) edges are k-gracious, without Fourier analysis (reader B, 30 Dec 2026)

**Theorem 1.** Let k ≥ 2. Every tree with m edges and at most c leaves at every node is k-gracious if
  **m ≥ max( 5·10⁴·k·ln(32k²), 144·c·k·ln(8k²) ).**
If fewer than 1/9 of the nodes are leaves, the first term alone is enough.

**Corollary.** A smallest tree that is not k-gracious has fewer than max(5·10⁴·k·ln(32k²), 144·(k − 1)·k·ln(8k²)) edges. So for each k, "all trees are k-gracious" is true as soon as it is true for the finitely many trees below that size.

| k | 2 | 8 | 9 | 11 | 100 |
|---|---|---|---|---|---|
| edges, this file | 4.9·10⁵ | 3.1·10⁶ | 3.6·10⁶ | 4.6·10⁶ | 6.4·10⁷ |
| edges, Fourier proof, 10⁷k² ln(16k) | 1.4·10⁸ | 3.1·10⁹ | 4.0·10⁹ | 6.3·10⁹ | 7.4·10¹¹ |

The second term matters only for c above 347.

**Theorem 2 (sums, section 7; first version, unrefereed).** The same holds for sums mod k in place of differences (k-cordial trees), and for sums in any abelian group with k elements if at least 1/9 of the nodes are leaves.

**Method.** Number most of the tree at random and keep a set of separate nodes free. The counts still wanted from the free nodes are nearly flat. Place the small excess one by one; fill the flat part with blocks of k free nodes, by two classical theorems on sums (Erdős–Ginzburg–Ziv 1961, M. Hall 1952).
**Where it comes from.** First version: sections 8 and 9 of [`BOUND.md`](../../src/gracious/BOUND.md). Referee A: [section 8](../../tools/meet/referee/bound_sec8.md), [section 9](../../tools/meet/referee/bound_sec9new.md); both stand, and the repairs are written in.
**What is new here and was not read by referee A:** the swap lemma (section 2), which replaces Chatterjee's inequality; the constants that follow from it (5·10⁴ and 144 in place of 3·10⁵ and 180); section 7.
**Prior work.** Grannell, Griggs and Holroyd asked for every k and proved k ≤ 5 ([Discrete Math. 231 (2001) 199–219](https://doi.org/10.1016/S0012-365X(00)00318-6)). A theorem of this kind for k-gracious was not found in what we searched ([search record](../lit_large_trees_30dec.md)). For sums mod k the finite check is Hovey's own lemma,
as quoted by [Driscoll, Krop and Nguyen](https://arxiv.org/abs/1604.02105).
The earlier route, by a local limit theorem, is in [`bound_fourier_B_30dec.md`](bound_fourier_B_30dec.md); it also covers sums in every abelian group. The status is the helm's to set.

![a free node with two neighbours; the wanted numbers cut into a flat part and an excess; one block mod 5](../../figures/bound_B.png)

*The proof in one picture, k = 5* ([script](../../src/figs/bound_B.py)).

## Words
| word | meaning | example |
|---|---|---|
| top, bottom | the two colours of the nodes; every edge joins a top to a bottom node | in a path the nodes alternate |
| length | number of the top end minus number of the bottom end, mod k | top 1, bottom 3, k = 5: length 3 |
| free nodes I | q separate nodes of one colour, numbered last | the orange node |
| z | the number on the neighbour of a free node (section 6: on the first neighbour) | a free leaf beside a node numbered 1: z = 1 |
| class h | section 6: the second neighbour has the number z + h, h = 0 or 1 | z = 1, h = 1: neighbours 1 and 2 |
| wanted counts N, M | how often each number, each length is still needed from the free nodes | N₃ = 10: ten free nodes must get 3 |
| excess | the wanted counts above the flat part | the orange tips of the bars |
| type 0 pair, type 1 pair | two lengths {l, l}, or {l, l − 1}, for one free node of class 0, or 1; l is the pair's top | {3, 2} with top 3 |

## 1. Definitions
T is a tree with m edges and n = m + 1 nodes, coloured top/bottom. A numbering x of the nodes by Z_k is **k-gracious** if the nodes carry each remainder as often as 0, …, m do, and the lengths take each remainder as often as 1, …, m do.
*Either colouring will do:* if x is k-gracious for one colouring, then m − x is for the other, since v ↦ m − v permutes 0, …, m and every length is unchanged.
Put S = 0 + 1 + … + m = 1 + … + m. Let w(u) = deg u for a top node and −deg u for a bottom node; the sum of all lengths is Σ_u w(u)x(u). Sums and congruences are mod k unless said otherwise. Logarithms are natural; **L = ln(32k²) ≥ 4.85** and **W = n/k**, so W > 5·10⁴·L > 2.4·10⁵.

**Proof of the Corollary.** Let T be a smallest tree that is not k-gracious, with at least that many edges. By Theorem 1 with c = k − 1 some node v has k leaf neighbours. Delete these k leaves; the smaller tree has a k-gracious numbering. Put the leaves back with each remainder once.
Every node count rises by 1; the new lengths ±(a − x(v)) take each remainder once, so every length count rises by 1. The wanted counts also rise by exactly 1 each. So T is k-gracious, a contradiction. ∎

## 2. Four tools
**Erdős–Ginzburg–Ziv.** Among any 2k − 1 elements of Z_k some k add to 0. *So a list of sk elements with sum 0 can be cut into s blocks of k, each with sum 0:* take out blocks while at least 2k are left; the last k then add to 0 by themselves.

**Hall.** If z₁, …, z_k ∈ Z_k add to 0, the numbers 0, …, k − 1 can be ordered as y₁, …, y_k so that the differences y_i − z_i are again each of 0, …, k − 1 once.

**Swap lemma.** *Let y₁, …, y_D and l₁, …, l_D be in Z_k, where no value occurs more than β times among the y and none more than β′ times among the l. Then the y can be reordered so that no value occurs more than K = β + β′ + 2 times among the differences y_i − l_i.*
*Proof.* Suppose the value z₀ occurs more than K times, and let y_i − l_i = z₀. Call a value *full* if it occurs at least K − 1 times. There are at most D/(K − 1) full values. We look for an index j such that neither y_j − l_i nor y_i − l_j is full.
For each full value f, the first is f for at most β indices j (those with y_j = f + l_i), and the second for at most β′. So at most (β + β′)·D/(K − 1) < D indices are bad, and a good j exists. It is not i, since z₀ is full. Swap y_i and y_j. Two differences disappear, one of them a z₀; the two new ones have values that occurred at most K − 2 times, so they now occur at most K times.
So the total excess over K, summed over the values, has gone down. Repeat. ∎

**Tails.** X is a sum of independent terms with mean μ.
(T1) Terms in [0, 1]: P(X ≤ (1 − ε)μ) ≤ e^{−ε²μ/2} (Chernoff). (T2) Variance at most V, each term within B of its mean: P(|X − μ| ≥ t) ≤ 2·exp(−t²/(2(V + Bt/3))) (Bernstein).
(T3) Terms ≥ 0 whose squares have means adding to at most V₂: P(X ≤ μ − t) ≤ exp(−t²/(2V₂)), by the usual argument from e^{−x} ≤ 1 − x + x²/2.

## 3. The free nodes
*If at least n/9 nodes are leaves,* let I be the leaves of the commoner colour: q ≥ n/18 nodes. No two are adjacent. Go to section 5.

*If fewer than n/9 are leaves,* let Λ be their number and call a node *good* if it and both its neighbours have degree 2. As Σ(deg u − 2) over the nodes of degree ≥ 3 is Λ − 2, and deg u ≤ 3(deg u − 2) there, there are fewer than Λ such nodes, with total degree at most 3Λ. The nodes that are not good are the leaves, those of degree ≥ 3, and at most Λ + 3Λ nodes of degree 2
next to one of these: at most 6Λ < 2n/3. So more than n/6 nodes are good and of one colour. Two nodes of one colour have disjoint closed neighbourhoods unless they are at distance 2, and a good node has at most 2 nodes at distance 2. Choosing greedily gives a set I of **q ≥ n/18** good nodes of one colour whose closed neighbourhoods are disjoint. Go to section 6.

**In both cases choose the colouring so that I is top.** All neighbours of I are bottom, outside I.

## 4. The common frame
Number all nodes outside I (at random, with details below). N_y is the number of nodes numbered y still wanted, that is, the wanted count less the count outside I; M_l is the number of lengths l still wanted, less those of the edges that do not touch I. So ΣN_y = q, and ΣM_l = q or 2q, for free nodes with one or two neighbours.
**We must number I so that each y is used N_y times and the new lengths take each l exactly M_l times.** Then x is k-gracious.
Each remainder occurs among 0..m within 1 of n/k times, and among 1..m within 1 of m/k times.

## 5. At least n/9 leaves
Number the nodes outside I independently and uniformly. For u ∈ I let z_u be the number of its neighbour; giving u the number y makes the length y − z_u.

1. **Patterns.** Let n_z be the number of u ∈ I with z_u = z. It is Σ_p c_p·[x(p) = z] over the nodes p outside I, with c_p ≤ c the number of free leaves at p. Its mean is q/k, and the squares have means adding to Σc_p²/k ≤ cq/k. By (T3), P(n_z ≤ q/(2k)) ≤ e^{−q/(8ck)} ≤ 1/(8k²), as q ≥ n/18 ≥ 8ck·ln(8k²).
 So **all n_z ≥ q/(2k)**, with failure at most 1/(8k).
2. **Flatness.** Let Δ = √(2.2·W·L); then Δ ≤ 0.0067·W. The count of y outside I, and the count of l on the edges outside I, are sums of independent terms in {0, 1} (those edges form a forest, so their lengths are independent and uniform), with variance at most W. By (T2) each is Δ or more from its mean with probability at most 2e^{−L}, since 2.2/(2(1 + 0.0023)) > 1.
 The means are (n − q)/k and (m − q)/k. So **all N_y and M_l are within Δ + 1 of q/k**, with failure at most 4ke^{−L} = 1/(8k).
3. **Sum condition** (C): Σ_I z_u ≡ Σ_y y·N_y − Σ_l l·M_l. It has probability at least 1/k. Indeed Σ y·N_y = S − Σ_{r∉I} x(r). The lengths outside I add to Σ_{r∉I} w(r)x(r) + Σ_I z_u, because each free leaf's edge, left out here, counts −z_u in Σw(r)x(r). So Σ l·M_l = S − Σ_{r∉I} w(r)x(r) − Σ_I z_u,
 and (C) says Σ_{r∉I}(w(r) − 1)x(r) ≡ 0. The left side is uniform on a subgroup of Z_k, so it is 0 with probability at least 1/k.

As 1/(8k) + 1/(8k) < 1/k, some numbering has all three. Fix it.

4. **Excess.** Let s be the least of all N_y, M_l; s ≥ q/k − Δ − 1 > 0. Put a_y = N_y − s and b_l = M_l − s. All are between 0 and 2Δ + 2, and Σa = Σb = D := q − ks. Write down the D numbers y (each a_y times) beside the D lengths l (each b_l times) and use the swap lemma: no z occurs more than 4Δ + 6 times among the y − l.
 As 4Δ + 6 ≤ 0.02657·W < W/36 ≤ q/(2k) ≤ n_z, each pair (y, l) can have its own free node with z_u = y − l. Give it y; its length is l.
5. **The rest** is ks free nodes. Their z add to Σ_I z_u − Σ y·a_y + Σ l·b_l ≡ Σ_I z_u − Σ y·N_y + Σ l·M_l ≡ 0, by (C) (the two terms sΣy and sΣl cancel). By Erdős–Ginzburg–Ziv cut them into s blocks of k with sum 0, and number each block by Hall: it uses every number once and every length once. So each y is used a_y + s = N_y times, and each l is used M_l times. **Theorem 1 is proved in this case.** ∎

**Remark (adding k leaves).** The last step alone gives: if T has a k-gracious numbering x and p₁, …, p_k are nodes of one colour, repeats allowed, with Σx(p_i) ≡ 0, then T with a new leaf at each p_i is k-gracious. (By Hall give the leaf at p_i the number y_i with all y_i − x(p_i) different. All new lengths are these differences, or all are minus them.)

## 6. Fewer than n/9 leaves
**Merging.** Each u ∈ I has two neighbours v, w, both of degree 2, and these triples are disjoint. Fix h_u ∈ {0, 1} in advance, with h_u = 1 for n₁ = ⌈q/4⌉ of the u. Delete each u and identify its v with its w. The result T\* is a tree. Its m − 2q edges are exactly the edges of T that do not touch I.
Number the nodes of T\* independently and uniformly. A merged node with number z_u gives v the number z_u and w the number z_u + h_u; the other nodes keep their number. So the lengths of the edges not touching I are those of T\*, some shifted by a constant: **independent and uniform.**
A free node numbered y makes the two lengths y − z_u and y − z_u − h_u.

1. **Three properties of the numbering.** Let Δ = √(3·W·L) ≤ 0.0078·W.
 * *Flatness.* The count of y outside I is a sum over the nodes of T\* of independent terms in {0, 1, 2}. Its mean is (n − q)/k. A merged node adds at most 4/k to the variance and any other node 1/k, so the variance is at most (n − 3q + 4q)/k ≤ 4W/3, as 3q ≤ n. By (T2), as 3/(2(4/3 + 0.0052)) > 1, and in the same way for the lengths (variance at most W),
  **all N_y are within Δ + 1 of q/k and all M_l within Δ + 1 of 2q/k**, with failure at most 4ke^{−L} = 1/(8k).
 * *Patterns.* Let n_{z,h} be the number of u ∈ I with z_u = z and h_u = h. The merged nodes are different nodes of T\*, so this is binomial, with mean n₁/k ≥ W/72 for h = 1 and (q − n₁)/k ≥ W/24 − 1/k for h = 0. By (T1) with ε = 1/2 and ε = 1/10: **n_{z,1} ≥ W/144 and n_{z,0} ≥ 0.0374·W** for all z,
  with failure at most ke^{−W/576} + ke^{−W/5000} ≤ 2ke^{−10L} < 1/(8k).
 * *Sum condition* (C): Σ_I(2z_u + h_u) ≡ 2Σ_y y·N_y − Σ_l l·M_l. **It has probability exactly 1/k.** Again Σ y·N_y = S − Σ_{r∉I} x(r). The edges at I, left out, count −x(v) − x(w) = −(2z_u + h_u) in Σ_{r∉I} w(r)x(r), so Σ l·M_l = S − Σ_{r∉I} w(r)x(r) − Σ_I(2z_u + h_u). So (C) says Σ_{r∉I}(w(r) − 2)x(r) ≡ −S.
  In the numbers of T\* a merged node has the coefficient (−2 − 2) + (−2 − 2) = −8, and a leaf of T has −1 or −3. These have no common factor, so the left side is uniform on Z_k.

 As 1/(8k) + 1/(8k) < 1/k, some numbering of T\* has all three. Fix it. Write Σz for Σ_I z_u; so Σ_I h_u = n₁.

2. **Excess.** Let s = min(min_y N_y, min_l ⌊M_l/2⌋) − 6. Then s ≥ q/k − Δ − 7 > 0. Put a_y = N_y − s and b_l = M_l − 2s. So 6 ≤ a_y ≤ 2Δ + 8 and 12 ≤ b_l ≤ 3Δ + 15, and with D := Σa_y = q − ks ≥ 6k we have Σb_l = 2q − 2ks = 2D.
3. **Cut the excess lengths into D pairs.** A pair has a *type* h ∈ {0, 1} and a *top* t, both written on it, and consists of the lengths t and t − h. (For k = 2 the lengths alone would not tell the top.)
 * *Odd counts.* For j = 0, …, k − 2 let j ∈ J if b₀ + … + b_j is odd. Take one type 1 pair with top j + 1, that is {j + 1, j}, for each j ∈ J. From each l this takes 0, 1 or 2 copies, and an odd number exactly when b_l is odd: for l < k − 1 by the definition of J, and for l = k − 1 because Σb_l is even. Now all counts are even, and at least 10.
 * *Moves.* The move at j ∈ Z_k takes two type 1 pairs with top j + 1, so two copies each of j and j + 1. Make r moves, at j = 0, 1, …, r − 1 (mod k), where **k ≤ r < 2k** is chosen in step 4. Each j is used at most twice, so each length loses at most 8 copies.
 * The remaining counts are even and ≥ 0: cut them into type 0 pairs {l, l}.

 There are **t₁ = |J| + 2r** pairs of type 1, and 2k ≤ t₁ ≤ (k − 1) + 2(2k − 1) < 5k ≤ D. Among them each top occurs at most 1 + 4 = 5 times. Among the type 0 pairs each top occurs at most b_l/2 ≤ 1.5Δ + 7.5 times.
4. **The number of moves.** Let Z = Σ_y y·a_y − Σ(all tops). *We choose r so that t₁ ≡ n₁ and Z ≡ Σz (mod k).*
 * The lengths in a pair add to 2t − h, so Σ l·b_l ≡ 2Σ(tops) − t₁. Hence 2Z ≡ 2Σ y·a_y − Σ l·b_l − t₁ ≡ 2Σ y·N_y − Σ l·M_l − t₁ (the terms in s cancel), and by (C) **2Z ≡ 2Σz + n₁ − t₁**.
 * One more move replaces {j, j}, {j + 1, j + 1} by two pairs with top j + 1. So t₁ goes up by 2, the sum of the tops by 1, and Z down by 1.
 * *k odd:* t₁ = |J| + 2r ≡ n₁ holds for exactly one r in k ≤ r < 2k. Then 2Z ≡ 2Σz, so Z ≡ Σz.
 * *k even:* the lengths in a pair add to its type mod 2, so t₁ ≡ Σ l·b_l ≡ Σ l·M_l (mod 2), and (C) read mod 2 says Σ l·M_l ≡ n₁. So n₁ − |J| is even, and t₁ ≡ n₁ holds for exactly two values of r in k ≤ r < 2k, which differ by k/2. For both 2Z ≡ 2Σz, so Z − Σz is 0 or k/2; and the two values of Z differ by k/2. So exactly one of the two gives Z ≡ Σz. Take it.
5. **Give the pairs their numbers.** A pair (t, h) with the number y is served by a free node of class h with z_u = y − t: numbered y, it makes the lengths t and t − h.
 * *Type 1.* Choose the numbers of all type 1 pairs but one, using no value more than 5 times (there are fewer than 5k). Choose the number of the last one so that Σ_{type 1}(y − t) ≡ Σ_{h_u=1} z_u. No value y is used more than 6 ≤ a_y times. By the swap lemma (β = 6, β′ = 5), which does not change this sum, no z is asked for more than 13 times. And 13 < W/144 ≤ n_{z,1}.
 * *Type 0.* These pairs get the rest of the numbers y (each a_y times in all). By the swap lemma no z is asked for more than (2Δ + 8) + (1.5Δ + 7.5) + 2 = 3.5Δ + 17.5 ≤ 0.0274·W < n_{z,0} times.

 So each pair can have its own free node. The free nodes used now carry each y a_y times and make each length l b_l times.
6. **The rest.** In class 1, n₁ − t₁ free nodes are left, a multiple of k, and their z add to 0, by the choice of the last type 1 pair. In both classes together q − D = ks are left, and their z add to Σz − Z ≡ 0. So in class 0, too, a multiple of k is left, with sum 0.
 By Erdős–Ginzburg–Ziv cut each class into blocks of k with sum 0; there are s blocks in all. Number each block by Hall: it uses every y once and every y − z once. As h is the same in the whole block, it also takes every y − z − h once. So s blocks add s to each count of numbers and 2s to each count of lengths: a_y + s = N_y and b_l + 2s = M_l. **Theorem 1 is proved.** ∎

## 7. The same for sums
**Status of this section: first version, unrefereed.** Here an edge ab has the value x(a) + x(b) in an abelian group A with k elements, and wanted are node counts that differ by at most 1 and edge counts that differ by at most 1 (A-cordial trees; Hovey 1991 for Z_k). The finite check works as in section 1.

**At least n/9 leaves, any A.** Section 5 works with these changes. Let z_u be *minus* the number of the neighbour, so the new value is again y − z_u. Erdős–Ginzburg–Ziv and Hall's theorem hold in every finite abelian group, and the swap lemma as well. For the wanted counts take node counts ⌊n/k⌋ or ⌊n/k⌋ + 1, with 0 among the elements that have the larger one if there are any,
and the edge counts equal to them but one less at 0. Then Σ a·(count of a) is the same σ for nodes and edges, and it takes the place of S. With deg in place of w, (C) says Σ_{r∉I}(deg r − 1)x(r) = 0, of probability at least 1/k.

**Fewer than n/9 leaves, A = Z_k.** Section 6 works with z_u = −x(v) and −x(w) = z_u + h_u, for any wanted counts that differ by at most 1. (C) becomes Σ_{r∉I}(deg r − 2)x(r) ≡ σ(edges) − 2σ(nodes), with σ the sums of a·(wanted count of a). A leaf has coefficient −1, so again the probability is exactly 1/k. Steps 2 to 6 use only (C) and the counts. ∎

**Where it stops: fewer than n/9 leaves and A not cyclic.** The pairs {t, t − h} with h ∈ {0, 1} pair off odd counts along the path 0, 1, …, k − 1, which reaches all of Z_k. In a group that is not cyclic no single h reaches everything, and one would need several classes. Not attempted; for these groups the bound is that of the [Fourier proof](bound_fourier_B_30dec.md).

## 8. The attack: trying to break it
Written and committed before the clean proof. **No break found.** Section and step numbers are those of this file. → marks what is said or done differently from `BOUND.md` because of it.

**(1) Free nodes with two neighbours.**
* *Does numbering v and w together spoil the independence of the rest?* Identifying v with w and deleting u turns T into a tree T\*. Its edges are the edges of T away from I, and their values are those of T\* plus fixed constants. So they are independent and uniform, also when a neighbour v of one free node is joined to a neighbour of another.
* *Is the condition (C) ever out of reach?* A merged node has coefficient −8 and a leaf −1 or −3; these have no common factor, for every k, also when 2 or 3 divides k. So P(C) = 1/k exactly. Listed in full on small trees (`small.py`).
* *Do the pairs exist for every shape of the excess?* The odd excess lengths are paired off along the path 0, 1, …, k − 1, using each length at most twice. The moves use each length at most 8 times more. The excess is at least 12 everywhere.
* *k = 2:* the pair {1, 0} has two possible tops, 1 and 0, and they ask for different free nodes. → A pair carries its top as a label.

**(2) Even k.**
* 2Z ≡ 2Σz does not give Z ≡ Σz. The other half of the cases is real: with the other admissible number of moves the construction fails 60 times out of 60 (control in `small.py`).
* It is repaired by changing the number r of moves by k/2, which keeps t₁ mod k and shifts Z by k/2. Both values lie in k ≤ r < 2k. This needs t₁ ≡ n₁ mod 2, which is (C) read mod 2.
* → The sign in 2Z ≡ 2Σz + n₁ − t₁ is corrected here, as referee A noted.
* It is not enough that the leftover nodes as a whole add to 0: **each** class h must have a multiple of k nodes left and sum 0. Class 1 is arranged through one pair P; class 0 then follows.

**(3) c near k.**
* c enters in one place: how evenly the free leaves' patterns are spread (section 5, step 1). The variance there is at most cq/k, so q ≥ 8ck ln(8k²) is needed and is enough, up to c = k − 1. The proof never needs c < k; only the corollary does.
* When nearly all nodes are leaves, R is small and the numbers on R alone are far from "n/k each". Only N and M are used; their mean is q/k and their variance at most n/k, however small R is.

**(4) The outside inequality.** `BOUND.md` uses Chatterjee's inequality for random matchings, cited from memory. → It is not needed: the swap lemma of section 2 does the same without chance, in ten lines. I did not open Chatterjee's paper.

**(5) Constants.** The tightest places are the supply of free nodes against the demand of the excess, in section 5 (0.96 of what is allowed at 5·10⁴) and section 6 (0.73), and the patterns (equality at 144).

## 9. By hand and by machine
The proof is by hand for every k ≥ 2, and no computation is used. It rests on two classical theorems (Erdős–Ginzburg–Ziv; Hall) and on the tail bounds of section 2. One outside inequality of the first version is gone: the swap lemma replaces Chatterjee's.

## 10. Check
`sh notes/proofs/check_bound_B/run.sh` (12 seconds, 4 processes; python3 with numpy) prints ALL PASSED. The programs are my own; I did not open those of the first writer or of referee A, but I had read their reports. **Here the theorem's own size is within reach of a program.**

| program | what it tests | result | control, which must fail |
|---|---|---|---|
| [`whole.py`](check_bound_B/whole.py) | the proof carried out on whole trees with just over 5·10⁴·k·ln(32k²) edges, k = 2, 3, 4, 5, 6, 8, 9, 11, up to 4.5 million nodes, every number and length recounted. Five trees for each k: a path, long legs, a path with k − 1 leaves at every node, bunches of k − 1 leaves (just over n/9 leaves), a random tree | 40 of 40 k-gracious; the wanted counts are off by at most 0.56 of what is allowed | see `small.py` |
| [`small.py`](check_bound_B/small.py) | the swap lemma on 4000 lopsided lists; (C) by listing all numberings outside I, on 24 small trees; sections 5 and 6 on 240 random wanted counts, k = 2 to 11, each time with exactly one right r | all right; k·P(C) = 1 for two neighbours, ≥ 1 for leaves | max(β, β′) in the swap lemma; (C) broken: no solution in 42414 cases, and 60 of 60 constructions fail; even k with the other r: 60 of 60 fail |
| [`constants.py`](check_bound_B/constants.py) | every numerical condition, k ≤ 10⁵ and powers of ten to 10³⁰ | all hold | 3·10⁴ in place of 5·10⁴; 100 in place of 144 |
| [`steps.py`](check_bound_B/steps.py) | the construction itself, used by the others | | |

One sample numbering per tree; the probability bounds themselves are not measured. Section 7 was not run. Two failures on the way, both in test data: a comb whose last node had k leaves, and random wanted counts with fewer free nodes than step 5 asks for.

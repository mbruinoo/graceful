# Large trees are k-gracious, and A-cordial for every abelian group A: one short proof (reader B, 30 Dec 2026)

**Theorem.** Let k ≥ 2, and let T be a tree with m edges and at most c leaves at every node.
* **Differences.** If m ≥ max( 5·10⁴·k·ln(32k²), 144·c·k·ln(8k²) ), then T is k-gracious.
* **Sums.** Let A be **any** abelian group with k elements, a product of g cyclic groups. If m ≥ max( 5·10⁴·k·ln(32k²), 144·c·k·ln(8k²), 576·g·k·ln(16gk²) ), then T is A-cordial.

The third term is below the first unless g ≥ 85, so it plays no part for k < 2⁸⁵. If fewer than 1/9 of the nodes are leaves, the term with c is not needed.

**Corollary.** A smallest tree that is not k-gracious, or not A-cordial, has fewer edges than this bound with c = k − 1. So for each k, and for each A, "all trees" is a finite check. For k = 8, and for each of the three groups with 8 elements, the size is 3.1·10⁶ edges.

**Answer to the helm's question.** The proof without Fourier analysis carries over to sums in every abelian group; none resists. Hall's theorem and the Erdős–Ginzburg–Ziv theorem hold in all of them. One fixed h is not enough when A is not cyclic: we use one h for each cyclic factor, and one new step (section 6, step 4).

**Method and where it comes from.** As in [`bound_B_30dec.md`](bound_B_30dec.md): number most of the tree at random, place the small excess one by one, fill the flat rest with zero-sum blocks of k free nodes. First version for differences: [`BOUND.md`](../../src/gracious/BOUND.md), sections 8 and 9;
referee A: [section 8](../../tools/meet/referee/bound_sec8.md), [section 9](../../tools/meet/referee/bound_sec9new.md). New in this file: section 6, steps 3 and 4, for more than one factor; the case of sums; since read by [a referee](../../tools/meet/referee/bound_short.md) and in the [deciding read](../../tools/meet/referee/cordial_deciding.md). This file is complete in itself; the status is the helm's to set.
**Prior work.** Grannell, Griggs and Holroyd asked about k-gracious trees for every k and proved k ≤ 5 ([Discrete Math. 231 (2001) 199–219](https://doi.org/10.1016/S0012-365X(00)00318-6)). For A = Z_k the finite check is Hovey's own lemma, as quoted by [Driscoll, Krop and Nguyen](https://arxiv.org/abs/1604.02105).
Some small trees fail for other groups: the paths of 4 and 5 nodes for Z₂×Z₂ ([Pechenik and Wise 2012](https://eudml.org/doc/270879)). A theorem of this kind for large trees was not found in what we searched ([search record](../lit_large_trees_30dec.md)). The [Fourier proof](bound_fourier_B_30dec.md) gives the sums version from 10⁷k² ln(16k) edges.

![three ways to use each of the lengths 0 to 3 twice: four doubles, a full cycle of pairs, every second pair twice](../../figures/short_B.png)

*The new step in one picture, for a factor Z₄* ([script](../../src/figs/short_B.py)). The middle and the right use the same lengths and the same number of pairs, but the sums of their tops differ by 2, the element of order 2. This trade repairs the last mismatch.

## Words
| word | meaning | example |
|---|---|---|
| value of an edge | sums: x(a) + x(b). Differences: number of the top end minus number of the bottom end | top 1, bottom 3, k = 5: difference 3 |
| free nodes I | q separate nodes of one colour, numbered last | half the leaves of a comb |
| z | the number on the neighbour of a free node (section 6: on the first neighbour), with a minus sign for sums | sums mod 5, a free leaf beside a node numbered 1: z = 4 |
| e₁, …, e_g; e₀ = 0 | the generators of the cyclic factors of A, of orders d₁, …, d_g | Z₂×Z₄: (1, 0) of order 2, (0, 1) of order 4 |
| class i | section 6: a free node numbered y makes the values y − z and y − z − e_i | class 0: the same value twice |
| type i pair with top t | two values {t, t − e_i}, for one free node of class i | Z₄: {3, 2} has type 1 and top 3 |
| wanted counts N, M | how often each number, each value is still needed from the free nodes | N₃ = 10: ten free nodes must get 3 |
| excess | the wanted counts above the flat part | |
| σ(N) | Σ_a N_a·a, an element of A | Z₄, N = (1, 1, 1, 1): σ = 2 |

## 1. Definitions
T is a tree with m edges and n = m + 1 nodes, coloured in two colours, top and bottom, so that every edge joins a top to a bottom node. A = Z_{d₁} × … × Z_{d_g} with all d_i ≥ 2 and k = d₁⋯d_g elements; x numbers the nodes by A. We treat two versions together.
* **Sums.** The value of an edge ab is x(a) + x(b). T is **A-cordial** if for some x the node counts of any two elements differ by at most 1, and so do the counts of the edge values (Hovey 1991 for Z_k).
* **Differences.** A = Z_k, g = 1, e₁ = 1, and the value of an edge is x(top) − x(bottom). T is **k-gracious** if for some x the nodes carry each remainder as often as 0, …, m do, and the values take each remainder as often as 1, …, m do.
 *Either colouring will do:* if x is k-gracious for one colouring, then m − x is for the other, since v ↦ m − v permutes 0, …, m and every value is unchanged.

**The counts we aim at,** N\* for nodes and M\* for edges. Differences: those of 0..m and 1..m. Sums: N\*_a is ⌊n/k⌋ or ⌊n/k⌋ + 1, with total n and with 0 among the elements that have the larger count, if there are any; M\* is N\* with 1 taken off at 0. Its entries differ by at most 1 too. In both versions
  **σ(N\*) = σ(M\*)**, each N\*_a is within 1 of n/k, and each M\*_a within 1 of m/k.

Let w(u) = deg u, except that w(u) = −deg u for a bottom node in the version for differences. Then the sum of all edge values is Σ_u w(u)x(u).
Put **L = ln(32k²) ≥ 4.85** and **W = n/k**, so W > 5·10⁴·L > 2.4·10⁵. As 2^g ≤ k, g < 0.73·L.

**Proof of the Corollary.** Let T be a smallest failing tree with at least that many edges. By the Theorem with c = k − 1 some node v has k leaf neighbours. Delete these k leaves; the smaller tree has a good numbering. Put the leaves back with each element once. Every node count rises by 1, and so does every edge count, since the new values take each element once.
Differences: the wanted counts rise by exactly 1 each. Sums: counts that differ by at most 1 still do. So T does not fail, a contradiction. ∎

## 2. Four tools
**Erdős–Ginzburg–Ziv.** *Among any 2k − 1 elements of A some k add to 0.* This is the classical theorem for Z_p, p prime. It passes from a subgroup B with b elements and from A/B with a elements to A: from 2ab − 1 elements one can take out, one after the other, 2b − 1 disjoint sets of a elements whose sum is in B (before the last one, 2ab − 1 − (2b − 2)a = 2a − 1 elements are left);
b of these 2b − 1 sums add to 0. *So a list of sk elements with sum 0 can be cut into s blocks of k, each with sum 0:* take out blocks while at least 2k are left; the last k then add to 0 by themselves.

**Hall** (*A combinatorial problem on abelian groups*, Proc. AMS 3 (1952) 584–587). *If z₁, …, z_k ∈ A add to 0, the elements of A can be ordered as y₁, …, y_k so that the differences y_i − z_i are again each element of A once.*

**Swap lemma.** *Let y₁, …, y_D and l₁, …, l_D be in A, where no value occurs more than β times among the y and none more than β′ times among the l. Then the y can be reordered so that no value occurs more than K = β + β′ + 2 times among the differences y_i − l_i.*
*Proof.* Suppose the value z₀ occurs more than K times, and let y_i − l_i = z₀. Call a value *full* if it occurs at least K − 1 times. There are at most D/(K − 1) full values. We look for an index j such that neither y_j − l_i nor y_i − l_j is full.
For each full value f, the first is f for at most β indices j, and the second for at most β′. So at most (β + β′)·D/(K − 1) < D indices are bad, and a good j exists. It is not i, since z₀ is full. Swap y_i and y_j. Two differences disappear, one of them a z₀; the two new ones have values that occurred at most K − 2 times, so they now occur at most K times.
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
Number all nodes outside I. Let N be N\* less the counts of these nodes, and M be M\* less the counts of the values of the edges that do not touch I. So ΣN_y = q, and ΣM_l = q or 2q, for free nodes with one or two neighbours.
**We must number I so that each y is used N_y times and the new edges take each value l exactly M_l times.**
If v is a neighbour of a free node numbered y, let z = x(v) for differences and z = −x(v) for sums: **in both versions the edge has the value y − z**, and in Σ_{r∉I} w(r)x(r) this edge counts −z. So with σ(N\*) = σ(M\*) =: S,
  σ(N) = S − Σ_{r∉I} x(r),  σ(M) = S − Σ_{r∉I} w(r)x(r) − (the sum of the z over all edges at I).

## 5. At least n/9 leaves
Number the nodes outside I independently and uniformly. For u ∈ I let z_u be the z of its one edge.

1. **Patterns.** Let n_z be the number of u ∈ I with z_u = z. It is Σ_p c_p·[the z of p is z] over the nodes p outside I, with c_p ≤ c the number of free leaves at p. Its mean is q/k, and the squares have means adding to Σc_p²/k ≤ cq/k. By (T3), P(n_z ≤ q/(2k)) ≤ e^{−q/(8ck)} ≤ 1/(8k²), as q ≥ n/18 ≥ 8ck·ln(8k²).
 So **all n_z ≥ q/(2k)**, with failure at most 1/(8k).
2. **Flatness.** Let Δ = √(2.2·W·L) ≤ 0.0067·W. The count of y outside I, and the count of the value l on the edges outside I, are sums of independent terms in {0, 1} (those edges form a forest, so their values are independent and uniform), with variance at most W. By (T2) each is Δ or more from its mean with probability at most 2e^{−L}, since 2.2/(2(1 + 0.0023)) > 1.
 The means are (n − q)/k and (m − q)/k. So **all N_y and M_l are within Δ + 1 of q/k**, with failure at most 4ke^{−L} = 1/(8k).
3. **Sum condition** (C): Σ_I z_u = σ(N) − σ(M). By section 4 it says Σ_{r∉I}(w(r) − 1)x(r) = 0. The left side is uniform on a subgroup of A, so it is 0 with probability at least 1/k.

As 1/(8k) + 1/(8k) < 1/k, some numbering has all three. Fix it.

4. **Excess.** Let s be the least of all N_y, M_l; s ≥ q/k − Δ − 1 > 0. Put a_y = N_y − s and b_l = M_l − s. All are between 0 and 2Δ + 2, and Σa = Σb = D := q − ks. Write down the D numbers y (each a_y times) beside the D values l (each b_l times) and use the swap lemma: no z occurs more than 4Δ + 6 times among the y − l.
 As 4Δ + 6 ≤ 0.02657·W < W/36 ≤ q/(2k) ≤ n_z, each pair (y, l) can have its own free node with z_u = y − l. Give it y; its edge has the value l.
5. **The rest** is ks free nodes. Their z add to Σ_I z_u − σ(a) + σ(b) = Σ_I z_u − σ(N) + σ(M) = 0, by (C). By Erdős–Ginzburg–Ziv cut them into s blocks of k with sum 0, and number each block by Hall: it uses every number once and every value once. So each y is used a_y + s = N_y times, and each l is used M_l times. **The Theorem is proved in this case.** ∎

## 6. Fewer than n/9 leaves
**Classes and merging.** Each u ∈ I has two neighbours v, v′, both of degree 2, and these triples are disjoint. In advance divide I into classes: n_i = ⌈q/(4g)⌉ nodes in class i for i = 1, …, g, and the other n₀ ≥ 3q/4 − g nodes in class 0. Delete each u and identify its v with its v′. The result T\* is a tree. Its m − 2q edges are exactly the edges of T that do not touch I.
Number the nodes of T\* independently and uniformly. For a merged node belonging to u in class i, let z_u be the z of its number; v gets that number, and v′ gets the number whose z is z_u + e_i. The other nodes keep their number. So the values of the edges not touching I are those of T\*, some shifted by a constant: **independent and uniform.**
**A free node of class i numbered y makes the two values y − z_u and y − z_u − e_i.**

1. **Three properties of the numbering.** Let Δ = √(3·W·L) ≤ 0.0078·W.
 * *Flatness.* The count of y outside I is a sum over the nodes of T\* of independent terms in {0, 1, 2}, with mean (n − q)/k. A merged node adds at most 4/k to the variance and any other node 1/k, so the variance is at most (n − 3q + 4q)/k ≤ 4W/3, as 3q ≤ n. By (T2), as 3/(2(4/3 + 0.0052)) > 1, and in the same way for the values (variance at most W),
  **all N_y are within Δ + 1 of q/k and all M_l within Δ + 1 of 2q/k**, with failure at most 4ke^{−L} = 1/(8k).
 * *Patterns.* Let n_{z,i} be the number of u in class i with z_u = z. It is binomial, as the merged nodes are different nodes of T\*. For i ≥ 1 its mean is at least W/(72g). By (T1) with ε = 1/2, **n_{z,i} ≥ W/(144g) > 13**, with failure at most gk·e^{−W/(576g)} ≤ 1/(16k) for all these together, as W ≥ 576g·ln(16gk²).
  (For g = 1, W ≥ 5·10⁴L is enough.) For i = 0 the mean is at least W/24 − g/k, and with ε = 1/10 **n_{z,0} ≥ 0.0374·W**, with failure at most ke^{−W/5000} ≤ ke^{−10L} < 1/(16k).
 * *Sum condition* (C): **Σ_I 2z_u + Σ_{i≥1} n_i e_i = 2σ(N) − σ(M).** *It has probability exactly 1/k.* The z over all edges at I add to the left side. So by section 4, (C) says Σ_{r∉I}(w(r) − 2)x(r) = −S. Write this in the numbers of T\*. A leaf of T has the coefficient −1 (sums), or −1 or −3 (differences). A merged node has 0 (sums), or (−2 − 2) + (−2 − 2) = −8 (differences).
  For sums a coefficient −1 occurs, and for differences −8 and one of −1, −3 have no common factor. So the left side is uniform on A.

 As 1/(8k) + 1/(8k) < 1/k, some numbering of T\* has all three. Fix it. Write Σz for Σ_I z_u.

2. **Excess.** Let s = min(min_y N_y, min_l ⌊M_l/2⌋) − 6g. Then s ≥ q/k − Δ − 1 − 6g > 0. Put a_y = N_y − s and b_l = M_l − 2s. So 6g ≤ a_y ≤ 2Δ + 2 + 6g and 12g ≤ b_l ≤ 3Δ + 3 + 12g, and with D := Σa_y = q − ks ≥ 6gk we have Σb_l = 2q − 2ks = 2D.
3. **Cut the excess values into D pairs.** A pair has a *type* i ∈ {0, …, g} and a *top* t ∈ A, both written on it, and consists of the values t and t − e_i. (The values alone need not tell the top: for d_i = 2, {t, t − e_i} has two.)
 * *Odd counts.* Join each a ≠ 0 in A to a − e_i, where i is the first coordinate of a that is not 0. This is a tree on A: every a leads down to 0. Each a has at most g + 1 neighbours in it. As Σb_l is even, some set J of its edges has an odd number of edges at a exactly when b_a is odd (go from the outer ends of the tree towards 0). Take the edges in J as pairs: the edge from a to a − e_i has type i and top a.
  Now all counts still to be used are even.
 * *Parity cycles, only for k even and d_i odd.* If the number of type i pairs so far does not have the parity of n_i, take the d_i pairs of type i with tops 0, e_i, 2e_i, …, (d_i − 1)e_i. They use each of these d_i values twice.
 * *Cycles, for each i with d_i even.* Take either the **full cycle**, the d_i pairs of type i with tops 0, e_i, …, (d_i − 1)e_i; or the **half cycle**, the d_i/2 pairs with tops e_i, 3e_i, 5e_i, …, (d_i − 1)e_i, each taken twice. Both consist of d_i pairs and use each of these d_i values twice. Step 4 chooses.
 * *Moves.* For i = 1, …, g and r_i different elements a of A, take two pairs of type i with top a + e_i, where **1 ≤ r_i ≤ k**. They use a and a + e_i twice each. Step 4 fixes r_i.
 * What is left is even; cut it into type 0 pairs {l, l}.

 *There is enough:* a value is used at most g + 1 times by J, at most 2 times for each i by the cycles, and at most 4 times for each i by the moves, together at most 7g + 1 ≤ 12g ≤ b_l.
 *Counts:* let t_i be the number of type i pairs. For i ≥ 1 each top occurs at most 1 + 2 + 2 = 5 times among them, so 2 ≤ t_i ≤ 5k, and Σ_{i≥1} t_i ≤ 5gk < D. Among the type 0 pairs each top occurs at most b_l/2 ≤ 1.5Δ + 1.5 + 6g times.
4. **The choices.** Let Z = σ(a) − (the sum of all tops). *We choose the r_i and the cycles so that t_i ≡ n_i (mod k) for all i ≥ 1, and Z = Σz.*
 * *What (C) gives.* The values in a type i pair add to 2t − e_i, so σ(b) = 2·(sum of the tops) − Σ t_i e_i. As σ(a) = σ(N) − sσ_A and σ(b) = σ(M) − 2sσ_A, with σ_A the sum of all elements of A, we get 2Z = 2σ(N) − σ(M) − Σt_i e_i, and by (C)
  (★) 2Z = 2Σz + Σ_{i≥1}(n_i − t_i)e_i.
 * *The numbers t_i.* A choice of r_i changes t_i by 2r_i and no other t_j with j ≥ 1. For k odd, 2r_i takes every remainder mod k once as r_i runs through 1, …, k; so r_i can be chosen. For k even we need that n_i − t_i is even; then r_i can be chosen as well. If d_i is odd, the parity cycle has arranged this, and moves do not change it.
  If d_i is even, look at the i-th coordinate of (★) modulo 2: it says n_i − t_i ≡ 0.
 * *The sum.* Now t_i ≡ n_i mod k for all i ≥ 1. As ke_i = 0, (★) says **2(Z − Σz) = 0**. So Z − Σz has in each coordinate i either 0 or, if d_i is even, possibly d_i/2. For k odd it is 0.
  Trading the full cycle of i for the half cycle keeps all values used and all t_j. The tops of the full cycle add to Σ_{j<d_i} j·e_i, those of the half cycle to Σ_{j odd} 2j·e_i. The difference is Σ_{j odd} j·e_i − Σ_{j even} j·e_i = (d_i/2)e_i. So the trade changes Z by exactly (d_i/2)e_i. Make it for each i whose coordinate is d_i/2, and **Z = Σz.**
5. **Give the pairs their numbers.** A pair of type i with top t and number y is served by a free node of class i with z_u = y − t: numbered y, it makes the values t and t − e_i.
 * *Types i = 1, …, g.* Choose the numbers of all type i pairs but one, using no value more than 5 times (there are fewer than 5k). Choose the number of the last one so that the y − t of all type i pairs add to the sum of the z_u in class i. No value y is used more than 6 times for each i, so at most 6g ≤ a_y times in all.
  By the swap lemma (β = 6, β′ = 5), which does not change this sum, no z is asked for more than 13 times in class i. And 13 < n_{z,i}.
 * *Type 0.* These pairs get the rest of the numbers y (each a_y times in all). By the swap lemma no z is asked for more than (2Δ + 2 + 6g) + (1.5Δ + 1.5 + 6g) + 2 = 3.5Δ + 5.5 + 12g ≤ 0.0275·W < n_{z,0} times.

 So each pair can have its own free node. The free nodes used now carry each y a_y times and make each value l b_l times.
6. **The rest.** In class i ≥ 1, n_i − t_i free nodes are left, a multiple of k, and their z add to 0 by step 5. In all classes together q − D = ks are left, and their z add to Σz − Z = 0. So in class 0, too, a multiple of k is left, with sum 0.
 By Erdős–Ginzburg–Ziv cut each class into blocks of k with sum 0; there are s blocks in all. Number each block by Hall: it uses every y once and every y − z once. As the class is the same in the whole block, it also takes every y − z − e_i once. So s blocks add s to each count of numbers and 2s to each count of values: a_y + s = N_y and b_l + 2s = M_l. **The Theorem is proved.** ∎

## 7. The attack: trying to break it
Written and committed before the clean proof. **No break found, and no group resists.** Section and step numbers are those of this file. The question was whether the proof without Fourier analysis does sums in every abelian group.

**(1) Where a group that is not cyclic could resist.** With one fixed h, pairs {t, t − h} connect only the elements of one coset of the group generated by h. Then the odd excess counts cannot all be paired off. In [`bound_B_30dec.md`](bound_B_30dec.md) I stopped there. → One class of free nodes for each cyclic factor connects everything.

**(2) How many pairs of each type.** The number t_i of type i pairs must agree with the number n_i of free nodes of class i mod k, for every i at once, but there is only one sum condition.
* k odd: 2 can be divided by, and each t_i is adjusted separately.
* k even: moves change t_i by 2, so its parity must be right. For factors of even order (C) read modulo 2A gives exactly these parities, one per factor. For factors of odd order (C) says nothing. → There a full cycle of pairs in that direction, an odd number of them, changes the parity. Example: Z₂ × Z₃, in the tests.

**(3) The sum.** (C) gives 2Z = 2Σz only, so Z − Σz can be any element of order at most 2. There are 2^j of them for j factors of even order. In Z₂ × Z₂ the trick of the cyclic case (k/2 more moves) does nothing, as (k/2)·e_i = 0.
→ Replaced by a trade: in one coset of e_i, take the full cycle of d_i pairs, or every second pair of it twice. Both use the same lengths and the same number of pairs, and Z differs by (d_i/2)e_i. These elements generate everything of order at most 2. With one wrong choice the construction fails, 9 times of 9 (control).

**(4) Does a class i ever have no pair to adjust its sum with?** Each class needs its own leftover sum 0. → The number of moves is taken from 1, …, k, not 0, …, k − 1, so t_i ≥ 2.

**(5) Many factors.** With g factors the classes have about q/(4g) nodes. For g as large as log₂ k that could be too few for each to have all patterns. → A third term 576·g·k·ln(16gk²) in the bound. It is below the first term unless g ≥ 85, so unless k ≥ 2⁸⁵ (`constants.py`).

**(6) Leaves with sums.** For free leaves (C) needs σ(edge counts) = σ(node counts), which is arranged by the choice of the wanted counts. With another choice it can be out of reach: if all deg − 1 outside I are divisible by some d | k, the left side takes only values in dA.

**(7) Differences.** They are the case A = Z_k, g = 1 of the same text. Only the meaning of z and the coefficients in (C) differ: −8, −1, −3 for differences, 0 and −1 for sums.

## 8. By hand and by machine
The proof is by hand, for every k and every A; no computation is used. It rests on Hall's theorem, the Erdős–Ginzburg–Ziv theorem and the tail bounds of section 2. The numerical conditions: W/(144g) ≥ 4·ln(16gk²) > 13; 3.5·0.00775 + (5.5 + 12·0.73L)/W < 0.0275; W/18 > Δ + 1 + 6g. All use only W ≥ 5·10⁴L, W ≥ 576g·ln(16gk²), L ≥ 4.85 and g < 0.73L.

## 9. Check
`sh notes/proofs/check_short_B/run.sh` (about half a minute, 4 processes; python3 with numpy) prints ALL PASSED. The programs are my own. **The theorem's own size is within reach of a program.**

| program | what it tests | result | control, which must fail |
|---|---|---|---|
| [`whole.py`](check_short_B/whole.py) | the proof carried out on whole trees of just over the theorem's size, up to 3.5 million nodes, every number and value recounted. Differences for k = 2, 3, 4, 6; sums in Z₂, Z₃, Z₄, Z₅, Z₆, Z₂×Z₂, Z₂×Z₃, Z₂×Z₄, Z₂×Z₂×Z₂, Z₃×Z₃. Five trees each: a path, long legs, a path with k − 1 leaves at every node, bunches of k − 1 leaves, a random tree | 70 of 70 right; the wanted counts are off by at most 0.68 of what is allowed | see `small.py` |
| [`small.py`](check_short_B/small.py) | sections 5 and 6 on 220 random wanted counts in 23 groups with up to 16 elements, among them Z₂⁴, Z₄×Z₄, Z₂×Z₂×Z₃; the left side of (C) for sums, by listing all numberings of 118 small trees | all right; uniform on A each time | (C) broken: fails 14 of 14; full and half cycle exchanged for one i: fails 9 of 9 |
| [`constants.py`](check_short_B/constants.py) | every numerical condition, 16854 cases (k, g), k up to about 2³⁰⁰⁰ | all hold; the third term matters from g = 85 on | 3·10⁴ in place of 5·10⁴; 100 in place of 144; no third term |
| [`group.py`](check_short_B/group.py) | the construction itself, used by the others | | |

One sample numbering per tree; the probability bounds themselves are not measured. For groups with 18 elements the construction also worked, but my search for Hall's orderings became slow, so the test stops at 16.

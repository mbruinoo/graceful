# All but finitely many trees are A-cordial

*Internal draft, 30 December 2026. No author line yet. Sent nowhere, announced nowhere; the repository it lies in is public.*

> **For the author (delete before any use).**
> **What is proved.** Pick any finite system of "numbers that wrap round" (an abelian group A with k elements). Every large enough tree can be labelled so that each number sits on equally many nodes, and occurs equally often as the sum on an edge (up to one in both). This was an open conjecture of 2022 (Conjecture 6.3 of Erickson and others). "Large enough" is about k² ln k nodes for counting mod k, with one more factor ln k for a general group.
> **The idea.** A tree with many nodes that are not leaves is numbered at random and then repaired, using one leaf per parent to take up what is short (§3, §4). A tree with few such nodes is easy: give them all 0 (§5).
> **Who has checked it.** The proof here is copied from a file that an AI referee and an AI second reader passed (status Proved). **No person has checked any line.** The conjecture itself (sums), and the same for differences, is also machine-checked in Lean, by a different argument and without the size.
> **Check first, in this order:** (1) §3, the case with many parents of leaves; (2) §4, steps 3 and 4 (the pairs and the two cycles); (3) the appendix on Hall's theorem (one AI referee, and read by the acting helm; the theorem itself is also proved in Lean).
> **Not claimed:** nothing about graceful labellings (there k must be larger than the tree). The search for earlier proofs found none, but had no list of citing papers.

**Abstract.** For an abelian group A, a tree is *A-cordial* if its nodes (vertices) can be labelled by A so that the elements are used equally often, up to one, both on the nodes and as sums on the edges (Hovey 1991). We prove that for every finite abelian group A of order k, every tree with at least about k² (ln k)² nodes is A-cordial (k² ln k if A is cyclic). Hence all but finitely many trees are A-cordial, which was conjectured by Erickson et al. For cyclic groups every large tree is also k-gracious in the sense of Grannell, Griggs and Holroyd. The proof is elementary.

## 1. Introduction

Throughout, A is a finite abelian group with k ≥ 2 elements, written additively, and T is a tree with n nodes and m = n − 1 edges. A labelling x : V(T) → A gives the edge uv the *sum* x(u) + x(v). It is **A-cordial** if the numbers of nodes carrying any two elements differ by at most 1, and likewise the numbers of edges [H]. For A = Z_k one says *k-cordial*. Cahit [C] introduced the case k = 2 as a weakening of graceful labellings, and Hovey conjectured that all trees are k-cordial for every k. This is known for k ≤ 7 [C, H, DKN, D].

Colour the nodes of T *top* and *bottom* so that every edge joins two colours. Then an edge also has a *difference*, the label of its top end minus that of its bottom end. T is **k-gracious** [GGH] if it has a labelling by Z_k in which the nodes carry each residue as often as 0, 1, …, m do, and the differences take each residue as often as 1, 2, …, m do. Grannell, Griggs and Holroyd asked whether every tree is k-gracious for every k, and proved it for k ≤ 5.

Not all trees are A-cordial: for A = Z₂×Z₂ exactly the paths of 4 and 5 nodes fail [PW; EFK, Theorem 6.1]. Erickson et al. conjectured [EFK, Conjecture 6.3] that for every abelian group A all but finitely many trees are A-cordial.

Let A = Z_{d₁} × … × Z_{d_g}, all d_i ≥ 2, have k ≥ 2 elements, and put L = ln(32k⁴) and W = ⌈max(4·10⁵L, 400g·ln(16gk⁴))⌉. (The second term matters only for enormous k.) An *inner* node is a node that is not a leaf.

**Theorem 1.** *Every tree with at least Wk inner nodes is A-cordial, and k-gracious when A = Z_k.* There is no condition on leaves or degrees.

**Theorem 2.** *Every tree with at least (Wk + 4)k nodes is A-cordial, and k-gracious when A = Z_k.*

**Corollary.** *For every abelian group A, all but finitely many trees are A-cordial.* This is [EFK, Conjecture 6.3]. (For an infinite group, number the nodes one at a time, each next to an earlier one: only finitely many elements would repeat a node number or an edge sum.)

The Corollary has also been machine-checked in the Lean proof assistant, by a different argument with much larger sizes (`lean/Cordial/Small.lean`; restated in `lean/Cordial/SecondStatement.lean`); so has the statement that for each k all but finitely many trees are k-gracious (`lean/Cordial/Gracious.lean`).

**Sizes for small k.** The size in Theorem 2 is of order k² ln k for a bounded number g of cyclic factors (k² (ln k)² for all A at once, as g can be log₂ k), but its constant is large. A different finish, not given here, gives every tree with at least (2k + 2)K edges, K = max(5·10⁴k ln(32k²), 576gk ln(16gk²), 288k² ln(8k²)), which is of order k³ ln k and **smaller for every cyclic group of order below 1359**:

| k (cyclic) | 2 | 4 | 8 | 1000 | 10000 |
|---|---|---|---|---|---|
| Theorem 2, nodes | 1.0·10⁷ | 5.8·10⁷ | 3.0·10⁸ | 1.24·10¹³ | 1.6·10¹⁵ |
| the other finish, edges | 2.9·10⁶ | 1.25·10⁷ | 5.5·10⁷ | 9.2·10¹² | 1.2·10¹⁶ |

**Related work.** The reduction "take k leaves off one node" is Hovey's [H, Lemma 3; EFK, Lemma 4.1]. For cyclic groups, bounded degree and k large compared with Δ, Müyesser and Pokrovskiy [MP, §6] state that their methods confirm Hovey's conjecture; details are not given there. That regime has about as many labels as nodes; ours has far more nodes than labels.

A 2025 preprint of Cichacz, Krupińska and Woźniak [CKW] observes that the conjecture of [EFK] is not true for general trees, and gives families of caterpillars: two stars with their centres adjacent or joined through one node, the numbers of leaves at the two centres being −1 modulo the exponent of the group. The obstruction used there is for labellings of a tree with exactly |A| nodes, on which each element must be used once. For a fixed group A there are only finitely many trees of that size. Members of these families with more than 2|A| nodes are A-cordial: label the two or three inner nodes 0 (the argument of §5 for sums needs only that there are no more than ⌈n/|A|⌉ inner nodes). So, as far as we can see, those examples are compatible with the conjecture in the form "all but finitely many" and with Theorem 1.

**What is left.** We checked all trees with up to n nodes for several non-cyclic groups by computer (two programs agree on every failure):

| group | checked n ≤ | sizes at which trees fail |
|---|---|---|
| Z₂² | 14 | 4, 5 |
| Z₂³ | 23 | 7, 8, 9 |
| Z₄×Z₂ | 23 | 8, 9 |
| Z₃² | 23 | 9, 10 |
| Z₆×Z₂ | 22 | 12, 13 |
| Z₂⁴ | 22 | 15, 16, 17 |
| Z₄×Z₄, Z₄×Z₂², Z₈×Z₂ | 22 | 16, 17 |

![two stars that are not cordial](../../src/alltrees/fig_exceptions.png)

*Figure 1. Some failing trees for Z₂³.*

Some failures on |A| nodes are known: if the exponent of A is more than 2, two stars joined through a middle node on |A| nodes are not A-cordial exactly when the exponent divides one of the two centre degrees (Jamison and Kinnersley, as quoted in [CKW, Theorem 1.3]).

**Conjecture.** *Every tree with at least |A| + 2 nodes is A-cordial.*

For each group in the table there is a failing tree with |A| + 1 nodes, so the bound would be best possible for these. For cyclic groups this conjecture is weaker than Hovey's conjecture.

## 2. Definitions and tools

T has n nodes and m = n − 1 edges and is coloured in two colours, top and bottom. A numbering x gives each node an element of A.
* **Sums:** the value of edge ab is x(a) + x(b). **A-cordial:** node counts of any two elements differ by at most 1, and so do value counts.
* **Differences** (A = Z_k, g = 1, e₁ = 1): the value is x(top) − x(bottom). **k-gracious:** node counts are those of 0, …, m mod k, value counts those of 1, …, m. Either colouring will do, as x ↦ m − x turns one into the other.

**Counts aimed at**, N\* for nodes and M\* for values. Sums: N\*_a ∈ {⌊n/k⌋, ⌈n/k⌉}, total n, and N\*₀ = ⌈n/k⌉. Differences: the counts of 0, …, m. In both, **M\* is N\* with 1 taken off at 0**; so σ(M\*) = σ(N\*) =: S, each N\*_a is within 1 of n/k and each M\*_a within 1 of m/k.

σ_A is the sum of all elements of A; 2σ_A = 0. Note g ≤ log₂ k < 0.37·L.

**On a tree**, if the node numbers are independent and uniform, then so are the number of one node together with all edge values: each edge fixes the next number. So the values are independent and uniform. This stays true if some values are shifted by constants.

**Erdős–Ginzburg–Ziv.** *Among any 2k − 1 elements of A some k add to 0.* (Classical for Z_p; it passes from a subgroup B and from A/B to A: take out disjoint sets of |A/B| elements with sum in B until 2|B| − 1 are found.) So **a list of sk elements with sum 0 can be cut into s blocks of k with sum 0.**

**Hall** (Proc. AMS 3 (1952) 584). *If z₁, …, z_k ∈ A add to 0, the elements of A can be ordered y₁, …, y_k so that the y_i − z_i are again each element once.* So **a block of k free leaves with pattern sum 0 can be numbered with every element once and every value once** (for a leaf of value y − z; also for a leaf of value z − y).

![five leaves added at once](../../figures/add_leaves.png)

*Figure 2. One block of five leaves, modulo 5.*

**Swap lemma.** *y₁, …, y_D and l₁, …, l_D in A, no value more than β times among the y nor more than β′ times among the l. Then the y can be reordered so that no value occurs more than K = β + β′ + 2 times among the y_i − l_i.*
*Proof.* Let z₀ occur more than K times, y_i − l_i = z₀. Call a value full if it occurs at least K − 1 times; there are at most D/(K − 1). We want j with neither y_j − l_i nor y_i − l_j full. For a full f the first equals f for at most β indices j, the second for at most β′. So at most (β + β′)D/(K − 1) < D indices are bad. A good j is not i. Swap y_i, y_j: the two new differences occurred at most K − 2 times, so now at most K, and z₀ has lost one. The total excess over K falls. ∎

**Tails.** (Chernoff) X binomial with mean μ: P(X ≤ (1 − ε)μ) ≤ e^{−ε²μ/2}. (Bernstein) X a sum of independent terms, variance ≤ V, each within B of its mean: P(|X − EX| ≥ t) ≤ 2·exp(−t²/(2(V + Bt/3))).

## 3. Theorem 1, many bearers: b > i/20
Put w = i/k ≥ W. R is the tree of inner nodes, coloured as in T.
Call an inner node with a leaf a **bearer**, and let b be the number of bearers. A *free* leaf is one numbered last.

![a path of four inner nodes with bunches of leaves](../../figures/smaller_B.png)

*Figure 3. One leaf per parent (orange) takes up what is short; the other leaves go in blocks of k (here 3).*

**Colours.** Differences: of the two colours of bearers take the commoner, and call *top* the colour of the leaves at those bearers; J is one leaf at each of them. Sums: there is no colour; treat every leaf as top, z = −x(parent), and J is one leaf at every bearer. Either way q := |J| ≥ b/2 > i/40, and **the parents in J are different**. For differences a top leaf at v has value y − x(v), so z = x(v); a bottom leaf has value x(v) − y = −(y − z) with z = x(v).

Let E be a set of bottom leaves of size (number of bottom leaves mod k). Number R ∪ E independently and uniformly. All other leaves are free. The free bottom leaves, βk of them, will be β blocks; so every number and every value is already known to get β from them. Let ν, μ be the node and value counts of R ∪ E, and N = N\* − ν − β, M = M\* − μ − β (added to every entry): **what is wanted from the top leaves.** Then ΣN = ΣM = number q_t of top leaves.

**Two conditions.** (C1) the patterns of the free bottom leaves add to 0. (C2) the patterns of all top leaves add to σ(N) − σ(M).
Here σ(N) − σ(M) = σ(μ) − σ(ν), since σ(N\*) = σ(M\*) and β·σ_A cancels. So (C1), (C2) are linear in the numbers on R ∪ E with no constant term: **they hold together with probability at least 1/k².**

**Supply.** n_z = number of parents in J with pattern z is binomial with mean q/k ≥ w/40. So P(n_z ≤ w/80) ≤ e^{−w/320}.
**Flatness.** R ∪ E is a tree with at most i + k nodes. So each ν_a and μ_a is binomial, variance at most w + 1. With Δ = √(2.3·w·L) ≤ 0.0025·w, Bernstein gives 2e^{−L} for a deviation of Δ. So all N_a and M_a are within Δ + 2 of q_t/k, with failure at most 4k·e^{−L} = 1/(8k³).

The failures add to less than 1/k², so some numbering has (C1), (C2), all n_z ≥ w/80 and flat N, M. Fix it.

**Finish.** s = least of all N_a, M_a. It is at least q_t/k − Δ − 2 > w/40 − Δ − 2 > 0. Excess a = N − s, l = M − s, each entry at most 2Δ + 4, with Σa = Σl = q_t − ks. Write out the excess numbers y (each a times each y) and the excess values v. By the swap lemma no difference y − v occurs more than 4Δ + 10 ≤ w/80 times. So each pair (y, v) can have **its own leaf of J with pattern y − v**; number it y; its value is v.
The top leaves left number ks, and their patterns add to (all top patterns) − σ(a) + σ(l) = (all top patterns) − σ(N) + σ(M) = 0, by (C2). Cut them into blocks (EGZ) and number each (Hall). The free bottom leaves likewise, by (C1). Node counts are now ν + β + N = N\*, value counts μ + β + M = M\*. ∎

## 4. Theorem 1, few bearers: b ≤ i/20
**Free nodes in the core.** Every leaf of R is a bearer. Let X = bearers and nodes of degree ≥ 3 in R. R has at most b leaves, hence fewer than b nodes of degree ≥ 3, and their degrees add to at most 3b. So |X| ≤ 2b and the degrees in X add to at most 5b. Call a node of R **good** if neither it nor a neighbour is in X: it has degree 2, its two neighbours too, and none of the three has a leaf. At most 7b ≤ 7i/20 nodes are not good. The components of R − X that join two parts of X are fewer than |X| ≤ 2b paths (the others would end in a leaf of R, which is in X); the good nodes are these paths without their ends. Colours alternate along a path, so **each colour has at least (13i/20 − 2b)/2 ≥ 11i/40 good nodes.**
Take any leaf w₀ and call its colour top. A good node has at most two other nodes at distance 2. So greedily we get a set I of **q = ⌈i/11⌉ good top nodes with disjoint closed neighbourhoods**, as 11i/120 ≥ i/11. Each u ∈ I has neighbours v, v′, and no bearer is among u, v, v′.

**Classes and merging.** Split I into classes: for j = 1, …, g, n_j nodes, the least multiple of k that is at least q/(4g); class 0 the other n₀ ≥ q − q/4 − gk ≥ q/2 (as q ≥ 4gk). So **Σ n_j e_j = 0**. Delete each u ∈ I and identify its v, v′: the result R\* is a tree, and its edges are the edges of R not touching I.

**Leaves set aside.** E: top leaves, containing w₀, with |E| ∈ {1, …, 2k} and |E| ≡ number of top leaves (mod 2k). E′: bottom leaves, |E′| ∈ {0, …, 2k − 1}, likewise. All other leaves are free. (Sums: no colours; E alone, taken from all leaves in the same way, and all leaves count as top.) The free leaves of each colour form an even number of blocks, so β, the number of leaf blocks, is even and β·σ_A = 0.

**The numbering.** Number R\*, E, E′ independently and uniformly. For the merged node of u in class j, v gets its number, and v′ the number whose pattern is z_u + e_j, where z_u is the pattern of v (z = x(v) for differences, −x(v) for sums). **A free node u of class j numbered y makes the two values y − z_u and y − z_u − e_j.**
N = N\* − ν − β and M = M\* − μ − β, where ν, μ count the numbers and values on everything outside I except the free leaves: **what is wanted from I.** ΣN = q and ΣM = 2q.

**Three conditions.** (C1), (C1′): the patterns of the free leaves of each colour add to 0. (C2): 2·Σ_{u∈I} z_u = 2σ(N) − σ(M).
(C1), (C1′) are linear without constant in the numbers on the bearers, so they hold together with probability at least 1/k². Neither involves w₀. In (C2), rewritten as 2Σz_u + 2σ(ν) − σ(μ) = S, the number y on w₀ appears as 2y in 2σ(ν), as y in σ(μ) (its edge has value y − z, and z does not involve y), and nowhere else: **total coefficient 1.** So for every choice of the other numbers exactly one of the k values of y satisfies (C2). **All three hold with probability at least 1/k³.**

### Step 1. Flatness and patterns
Δ = √(3·w·L) ≤ 0.0028·w.
* **Numbers.** ν_a is a sum over the nodes of R\* ∪ E ∪ E′. A merged node of class 0 contributes 0 or 2 (variance ≤ 4/k), of class j ≥ 1 contributes 0 or 1 (variance ≤ 2/k), any other node 0 or 1. So the variance is at most (i + q + 4k)/k ≤ 4w/3, and each term is within 2 of its mean. Bernstein: P(|ν_a − Eν_a| ≥ Δ) ≤ 2e^{−L}, as 2(4w/3 + 2Δ/3) ≤ 3w.
* **Values.** They are independent and uniform on the tree R\* ∪ E ∪ E′ (§2); variance at most w + 4; the same bound.

So **all N_a are within Δ + 1 of q/k and all M_a within Δ + 1 of 2q/k**, with failure at most 4k·e^{−L} = 1/(8k³).
* **Patterns.** n_{z,j} = number of u in class j with z_u = z is binomial. For j = 0 the mean is at least q/(2k) ≥ w/22, so P(n_{z,0} < w/25) ≤ e^{−0.12²·w/44}. For j ≥ 1 it is at least w/(44g), so P(n_{z,j} < w/(88g)) ≤ e^{−w/(352g)}. As w ≥ 400g·ln(16gk⁴), over all gk events the second sum to at most 1/(16k³); the first k events are far smaller. So **n_{z,0} ≥ w/25 and n_{z,j} ≥ w/(88g) ≥ 13.**

The failures add to less than 1/k³. Fix a numbering with everything, and write Σz for Σ_I z_u.

### Step 2. Excess
s = min( min_a N_a, min_a ⌊M_a/2⌋ ) − 6g ≥ q/k − Δ − 1 − 6g > 0. Put a = N − s and l = M − 2s (entrywise), D = Σa = q − ks. Then 6g ≤ a_c ≤ 2Δ + 2 + 6g, 12g ≤ l_c ≤ 3Δ + 3 + 12g, D ≥ 6gk and Σl = 2D.

### Step 3. Cut the excess values into D pairs
A pair has a *type* j ∈ {0, …, g} and a *top* t; it consists of the values t and t − e_j.
* **Odd counts.** Join each c ≠ 0 to c − e_j, j the first coordinate of c that is not 0. This is a tree on A with at most g + 1 edges at a node. Σl is even, so some set of its edges has odd degree exactly where l_c is odd. Take each as a pair (type j, top c).
* **Parity cycle** (k even, d_j odd): if the number of type j pairs so far differs in parity from n_j, add the d_j pairs of type j with tops 0, e_j, …, (d_j − 1)e_j. Each element of ⟨e_j⟩ is used twice.
* **Moves.** For each j ≥ 1, for r_j different elements c (1 ≤ r_j ≤ k), add two pairs of type j with top c + e_j. r_j is chosen in step 4.
* **Cycles** (d_j even): take either the *full cycle*, tops 0, e_j, …, (d_j − 1)e_j, or the *half cycle*, tops e_j, 3e_j, …, (d_j − 1)e_j each twice. Both have d_j pairs and use each element of ⟨e_j⟩ twice. Step 4 chooses.
* Every count is now even; cut the rest into type 0 pairs {c, c}.

*Enough values:* one value is used at most g + 1 times by the first item, 2 times per j by cycles and 4 times per j by moves: at most 7g + 1 ≤ 12g ≤ l_c.
*Counts:* t_j = number of type j pairs. For j ≥ 1 a top occurs at most 1 + 2 + 2 = 5 times, so 2 ≤ t_j ≤ 5k, and Σ_{j≥1} t_j ≤ 5gk < D. Among type 0 pairs a top occurs at most l_c/2 ≤ 1.5Δ + 1.5 + 6g times.

![three ways to use each of the lengths 0 to 3 twice](../../figures/short_B.png)

*Figure 4. The trade of step 4 for a factor Z₄: the full and the half cycle use the same values, and their tops differ in sum by 2.*

### Step 4. The choices
Let Z = σ(a) − (sum of all D tops). **Choose so that t_j ≡ n_j (mod k) for all j ≥ 1, and Z = Σz.**
The values of a pair add to 2t − e_j, so σ(l) = 2·(sum of tops) − Σ t_j e_j. Also σ(a) = σ(N) − sσ_A and σ(l) = σ(M) − 2sσ_A. Hence 2Z = 2σ(N) − σ(M) − Σ t_j e_j, and by (C2) and Σn_j e_j = 0:

(★)  2Z = 2Σz + Σ_{j≥1} (n_j − t_j) e_j.

* **The t_j.** r_j changes t_j by 2r_j and no other t_{j′}, j′ ≥ 1. For k odd, 2r_j runs over all residues mod k. For k even, 2r_j runs over all even ones, so we need n_j − t_j even. If d_j is odd, the parity cycle has seen to it. If d_j is even, the j-th coordinate of (★) mod 2 says n_j − t_j ≡ 0.
* **The sum.** Now k divides n_j − t_j, so (★) says 2(Z − Σz) = 0: each coordinate of Z − Σz is 0, or d_j/2 with d_j even. The tops of the full cycle add to (d_j(d_j − 1)/2)e_j, those of the half cycle to (d_j²/2)e_j: they differ by (d_j/2)e_j. **Trade full for half for each j with coordinate d_j/2.** Values and t_j stay, and Z = Σz. ∎

### Step 5. Give the pairs their nodes
A pair (type j, top t) with number y goes to a node u of class j with z_u = y − t: its values are t and t − e_j.
* **j ≥ 1.** Choose numbers for all type j pairs but one, using none more than 5 times (there are at most 5k pairs), and the last so that Σ(y − t) over type j equals Σ_{class j} z_u. A number is then used at most 6 times per j, at most 6g ≤ a_y in all. By the swap lemma (β = 6, β′ = 5; the sum stays) no pattern is asked for more than 13 ≤ n_{z,j} times.
* **j = 0.** These pairs get the other excess numbers, D − Σ_{j≥1} t_j of them. By the swap lemma no pattern is asked for more than (2Δ + 2 + 6g) + (1.5Δ + 1.5 + 6g) + 2 ≤ w/25 ≤ n_{z,0} times.

The nodes used now carry each number y exactly a_y times and make each value c exactly l_c times.

### Step 6. The rest
In class j ≥ 1, n_j − t_j nodes are left, a multiple of k, with pattern sum 0. In all, q − D = ks nodes are left, and their patterns add to Σz − Z = 0. So class 0 also has a multiple of k left, with sum 0. Cut each class into blocks (EGZ): s blocks. Number each by Hall: every number y once and every y − z once; the class is the same within a block, so every y − z − e_j once too. The s blocks add s to each number count and 2s to each value count: a + s = N, l + 2s = M.
Finally the free leaves, in blocks by (C1), (C1′). **Theorem 1 is proved.** ∎

## 5. Theorem 2: few inner nodes
Let n ≥ (Wk + 4)k. If i ≥ Wk, use Theorem 1. If not, then i < Wk ≤ n/k − 4, so **i ≤ n/k − 3**, and also n ≥ 6k.

![all inner nodes numbered 0](../../figures/inner_zero.png)

*Figure 5. All inner nodes numbered 0, modulo 5.*

**Sums.** Give 0 to every inner node (there are i ≤ N\*₀ zeros to spend). Give the leaves the counts N\* with i zeros taken off. Inner edges have value 0 and a leaf edge has the leaf's number: value counts are N\* less one 0, which is M\*. ∎

**Differences, k = 2:** a difference is a sum, and the counts agree, so this is the case above.
**Differences, k ≥ 3.** Colour so that at least half of the leaves are top. Inner nodes get 0. A top leaf numbered y has value y, a bottom leaf −y. So it is enough that the numbers on the bottom leaves are **symmetric** (y as often as −y): the values on the leaf edges are then the leaf numbers, and the value counts are M\* as before.
There are b′ ≤ n/2 bottom leaves. If b′ is odd, one gets 0. The others get pairs {y, −y} with y ≠ −y, no number more than h = ⌊n/k⌋ times; for even k the element k/2 takes up to h more, an even number of times. So any even number of leaves up to 2h·⌊(k−1)/2⌋ (plus h rounded down to even, for even k) can be served. This is at least 2h for k = 3 and (k − 1)h − 1 in general, and either is at least n/2 as n ≥ 6k (k = 3: 2⌊n/3⌋ ≥ n/2 from n = 8; k ≥ 4: (k − 1)(n − k + 1)/k − 1 ≥ n/2, which at n = 6k reads 2k − 5 − 1/k > 0, and the left side grows faster in n).
The one 0 among the bottom leaves and the i inner zeros fit in N\*₀ ≥ i + 3; no other number exceeds h. The top leaves take what is left of N\*. ∎

**Not covered by the method:** trees with fewer than Wk inner nodes and fewer than about (i + 4)k nodes. Below (Wk + 4)k nodes nothing here says that a tree fails; it is where the argument stops. Nothing follows for graceful labellings, which need k above the size of the tree.

## Appendix: proof of Hall's theorem

It suffices to show: *if the statement holds for a list z, it holds for the list z′ that agrees with z outside two positions p, r, has z′_p = c arbitrary, and z′_r = z_p + z_r − c.* For it holds for z = 0 (take y = w), and positions 1, …, k − 1 can then be corrected one at a time against position k.

So suppose each index i carries a pair (y_i, w_i) with y_i − w_i = z_i, both entries running through A. Remove the pairs of p and r. Two first entries u₀, u₁ and two second entries v, v′ are now unused, and U := u₀ + u₁ = v + v′ + z_p + z_r. Give index i₀ = p the pair (u₀, u₀ − t₀), where t₀ = c. If u₀ − t₀ is v or v′, give r the two entries left over; its difference is then z′_r, and we are done. Otherwise the second entry b₀ = u₀ − t₀ belongs to another index i₁ ≠ r. Take its pair away, releasing its first entry u₂; now i₁ lacks a pair, and needs difference t₁ = z_{i₁}. Give it (u₁, u₁ − t₁), and continue: at step x the index i_x receives (u_x, b_x = u_x − t_x), and if b_x is not v or v′ it is taken from its holder i_{x+1}, who releases u_{x+2}.

![the chain](../../figures/cordial_hall_chain.png)

*Figure 6. One run of the chain in Z₇.*

The unused second entries are always v and v′. When the chain stops, at step x, the index r receives u_{x+1} and the remaining one of v, v′. By induction u_{x+2} = b_x + t_{x+1} = u_x − t_x + t_{x+1}, and therefore

  u_x + u_{x+1} = U − c + t_x, that is, **u_{x+1} = U − c − b_x**.

So at the end r gets the difference u_{x+1} − (v + v′ − b_x) = U − c − v − v′ = z_p + z_r − c, as required.

**The chain stops.** Suppose that steps 0, …, s − 1 each took the pair of an index not seen before, and that at step s the value b_s is held by an index seen before. That index is i_ρ for some ρ < s, and it holds (u_ρ, b_ρ); so b_s = b_ρ. The elements u₀, …, u_{s+1} are all different: u₀ and u₁ were unused, and u₂, …, u_{s+1} are the first entries of different indices other than p and r. But the identity above gives u_{s+1} = U − c − b_s = U − c − b_ρ = u_{ρ+1}, with ρ + 1 ≤ s: a contradiction. So every step that does not end the chain takes a new index, and there are only k − 2 of them. ∎

## References

* [C] I. Cahit, Cordial graphs: a weaker version of graceful and harmonious graphs, *Ars Combin.* 23 (1987) 201–207.
* [CKW] S. Cichacz, B. Krupińska, M. Woźniak, On rainbow caterpillars in elementary p-groups, [arXiv:2507.15083](https://arxiv.org/abs/2507.15083) (2025).
* [D] K. Driscoll, All trees are seven-cordial, [arXiv:1909.12351](https://arxiv.org/abs/1909.12351).
* [DKN] K. Driscoll, E. Krop, M. Nguyen, All trees are six-cordial, *Electron. J. Graph Theory Appl.* 5 (2017) 21–35; [arXiv:1604.02105](https://arxiv.org/abs/1604.02105).
* [EFK] W. Q. Erickson, D. Herden, J. Meddaugh, M. R. Sepanski, I. Echols, C. Hammon, J. Marchena-Menendez, J. Mohn, B. Radillo-Murguia, I. Ruiz-Bolanos, Klein cordial trees and odd cyclic cordial friendship graphs, [arXiv:2211.10044](https://arxiv.org/abs/2211.10044) (2022).
* [EGZ] P. Erdős, A. Ginzburg, A. Ziv, Theorem in the additive number theory, *Bull. Res. Council Israel* 10F (1961) 41–43.
* [GGH] M. Grannell, T. Griggs, F. Holroyd, Modular gracious labellings of trees, *Discrete Math.* 231 (2001) 199–219.
* [H] M. Hovey, A-cordial graphs, *Discrete Math.* 93 (1991) 183–194.
* [Ha] M. Hall, A combinatorial problem on abelian groups, *Proc. Amer. Math. Soc.* 3 (1952) 584–587.
* [MP] A. Müyesser, A. Pokrovskiy, On the Graham–Sloane harmonious labelling conjecture, [arXiv:2509.05280](https://arxiv.org/abs/2509.05280).
* [O] J. E. Olson, On a combinatorial problem of Erdős, Ginzburg and Ziv, *J. Number Theory* 8 (1976) 52–57.
* [PW] O. Pechenik, J. Wise, Generalized graph cordiality, *Discuss. Math. Graph Theory* 32 (2012) 557–567.

---

## Editor's notes (not part of the paper)

**Source of §§2–5.** Copied by program from [`smaller_B_30dec.md`](../../notes/proofs/smaller_B_30dec.md) (reader B; Proved; referee A [`smaller_A.md`](../../tools/meet/referee/smaller_A.md)); only figures, two definitions in §3 and one section reference were added. Its check: `sh notes/proofs/check_smaller_B/run.sh` (not re-run for this draft). No computation is used in the proof.

**The appendix** is new with this draft: one referee agent found no gap, no second reader. [`check/short_proof.py`](check/short_proof.py) runs its chain on 1.46 million lists (`python3 short_proof.py rest`).

**Lean.** `Cordial.conjecture_6_3` and `Cordial.all_large_trees_gracious` (acting helm's second run recorded in [`lean/STATEMENTS.md`](../../lean/STATEMENTS.md)). It does not check the lines of this draft or its sizes.

**The smaller sizes for k < 1359** are [`alltrees_B_30dec.md`](../../notes/proofs/alltrees_B_30dec.md) on [`short_B_30dec.md`](../../notes/proofs/short_B_30dec.md) (two AI readers, [deciding read](../../tools/meet/referee/cordial_deciding.md)). A journal would want that proof cited or included; including it does not fit in ten pages.

**The bounded-degree theorem** (every Δ: trees of degree at most Δ with C(Δ)·k nodes; README 46.1, [`constant_B_30dec.md`](../../notes/proofs/constant_B_30dec.md)) should be **a separate paper**: it prescribes arbitrary evenly spread counts, uses its own finish, and its size is linear in k with an astronomical constant.

**Set aside** (unrefereed, superseded): [`draft_gadget_unrefereed.md`](draft_gadget_unrefereed.md) (check `check/many_inner.py`) and [`draft_fallback_k5.md`](draft_fallback_k5.md).

**The gadget version compared with the paper's proof.** Same statement, same skeleton (one supply leaf per parent, other leaves in blocks by Hall), same order k² ln k. It differs in three places. (1) Few bearers: the paper uses one kind of free node per cyclic factor, odd-count pairs, cycles and a trade; the gadget version uses one kind and relabels the middle of a five-node path, which is shorter and needs no factor-by-factor case work and no g term in W. (2) Constants: the paper has 4·10⁵, the gadget version a lazy 10⁸. (3) The paper's proof has a second reader and its program ran some trees at the theorem's own size; the gadget version has neither. If a later reader passes the gadget lemma, it is the candidate for a shorter §4, and it would also serve the bounded-degree theorem.

**Before this leaves the house.** A human reader; [Ha], [H], [C], [EGZ], [O] have not been opened; a search of papers citing [EFK] and [CKW].

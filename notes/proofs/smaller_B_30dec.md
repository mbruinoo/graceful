# All trees from about k² ln k nodes on are A-cordial, for every abelian group A (reader B, 30 Dec 2026)

Let A = Z_{d₁} × … × Z_{d_g} be an abelian group with k ≥ 2 elements (all d_i ≥ 2). Put

**L = ln(32k⁴),  W = ⌈ max( 4·10⁵·L, 400·g·ln(16gk⁴) ) ⌉.**

**Theorem 1.** Every tree with at least **W·k nodes that are not leaves** is A-cordial; for A = Z_k it is also k-gracious. There is no condition on leaves or degrees.

**Theorem 2.** Every tree with at least **(W·k + 4)·k nodes** is A-cordial; for A = Z_k also k-gracious.

**Corollary.** For every abelian group A, all but finitely many trees are A-cordial. This is Conjecture 6.3 of [Erickson and others](https://arxiv.org/abs/2211.10044) (Definitions 2.2 and 6.2 there). *A infinite:* number the nodes one at a time, each after a neighbour; only finitely many elements would repeat a node number or an edge sum. *A trivial:* nothing to show.

| k (cyclic) | 2 | 4 | 8 | 1000 | 10000 |
|---|---|---|---|---|---|
| (Wk + 4)k nodes | 1.0·10⁷ | 5.8·10⁷ | 3.0·10⁸ | 1.24·10¹³ | 1.6·10¹⁵ |
| [older size](alltrees_B_30dec.md), edges | 2.9·10⁶ | 1.25·10⁷ | 5.5·10⁷ | 9.2·10¹² | 1.2·10¹⁶ |

The size here is of order k² ln k for cyclic A or a bounded number g of factors (for all A at once k² (ln k)², as g can be log₂ k), the older one of order k³ ln k. The constant here is worse: **it is the smaller size only from k = 1359 on.** It has not been squeezed.

**Method and credit.** Number most of the tree at random, place the small excess on a few *free nodes* one by one, and number all other free nodes in blocks of k by the theorems of Hall and of Erdős–Ginzburg–Ziv. A theorem of this kind for large trees was, to our knowledge, not in the literature ([search record](../lit_large_trees_30dec.md)). Grannell, Griggs and Holroyd asked about k-gracious trees and proved k ≤ 5 ([Discrete Math. 231 (2001)](https://doi.org/10.1016/S0012-365X(00)00318-6)); trees are known to be Z_k-cordial for k ≤ 7 (Cahit; Hovey 1991; [Driscoll, Krop and Nguyen](https://arxiv.org/abs/1604.02105); [Driscoll](https://arxiv.org/abs/1909.12351)). Some small trees fail: the paths of 4 and 5 nodes for Z₂×Z₂ ([Pechenik and Wise](https://eudml.org/doc/270879)).
First version: [`SMALLER.md`](../../src/alltrees/SMALLER.md), Theorem 1 and 2; referee A: [`smaller_A.md`](../../tools/meet/referee/smaller_A.md).

This file is the whole proof of the headline: it uses no other file of the repository. It does **not** restate the bounded-leaves theorem of [`short_B`](short_B_30dec.md) or the answer to the 2025 preprint in [`alltrees_B`, section 0](alltrees_B_30dec.md); those stay where they are.

![a path of four inner nodes with bunches of leaves; one leaf per parent is orange, the others are coloured in blocks of three](../../figures/smaller_B.png)

*The idea, in Z₃ with sums: one leaf per parent takes whatever is still short; the other leaves, however unevenly they hang, go in blocks of k* ([script](../../src/figs/smaller_B.py)).

## Words
| word | meaning | example |
|---|---|---|
| A-cordial | nodes numbered by A, each edge gets the sum of its ends; no element is used two or more times oftener than another, on nodes or on edges | the picture |
| k-gracious | node numbers mod k as often as in 0..m, edge differences (top minus bottom) as often as in 1..m (m edges) | a graceful labelling taken mod k |
| value | what an edge gets: sum, or top − bottom | |
| inner node; R; i | a node that is not a leaf; the tree of inner nodes; their number | a path of 5 nodes has i = 3 |
| bearer; b | an inner node with a leaf; their number | the picture: b = 4 |
| pattern z | what a free node numbered y sees: its value is y − z | sums, a leaf beside a node numbered 1: z = −1 |
| free leaf, block | k free leaves of one colour whose patterns add to 0, numbered together | blue, green, violet |
| σ(N) | Σ_a N_a·a in A, for counts N | Z₄, N = (1,1,1,1): σ = 2 |
| class j, pair of type j | section 4: a free node with two edges; the two values {t, t − e_j} it makes | e_j: generator of the j-th cyclic factor, e₀ = 0 |

## 0. The attack
Done before writing the clean text. **No break found.**

| tried | outcome |
|---|---|
| The first version solves three conditions by putting "0 on every node". That does not make every number 0: a merged node's second half gets ±e_j (referee A). | Replaced by something shorter (section 4): the leaf w₀ enters only the third condition, with coefficient 1. No special numbering is needed. |
| Theorem 2: is there a tree that is in neither case? | No: n ≥ (Wk + 4)k and i < Wk give i < n/k − 3. |
| k-gracious for even k, k = 2; bottom leaves too few to be made symmetric | Section 5; every k ≤ 300 also checked by program. |
| A group with many factors; factors of odd order inside a group of even order | Section 4, step 4; the second case needs the parity cycle (control: fails without it). |
| Very uneven bunches; one giant bunch; all patterns equal at a node | Only one leaf per parent is used as supply, so bunch sizes never enter. |
| The least supply: b just above i/20 (case A), just below (case B), evenly spread | Inside the constants. At 1/100 of the theorem's size the first **does** fail for differences with k ≥ 6 (too few leaves of one pattern). |
| The numerical conditions | All hold on 18534 pairs (k, g); they are also checked by hand in the text. |

The other three wording repairs of referee A are in: the sizes of E, E′; the pattern bound and the multiples of k in case B (section 4 is written out, not cited); and what is not covered (end of section 5).

## 1. Definitions and counts
T has n nodes and m = n − 1 edges and is coloured in two colours, top and bottom. A numbering x gives each node an element of A.
* **Sums:** the value of edge ab is x(a) + x(b). **A-cordial:** node counts of any two elements differ by at most 1, and so do value counts.
* **Differences** (A = Z_k, g = 1, e₁ = 1): the value is x(top) − x(bottom). **k-gracious:** node counts are those of 0, …, m mod k, value counts those of 1, …, m. Either colouring will do, as x ↦ m − x turns one into the other.

**Counts aimed at**, N\* for nodes and M\* for values. Sums: N\*_a ∈ {⌊n/k⌋, ⌈n/k⌉}, total n, and N\*₀ = ⌈n/k⌉. Differences: the counts of 0, …, m. In both, **M\* is N\* with 1 taken off at 0**; so σ(M\*) = σ(N\*) =: S, each N\*_a is within 1 of n/k and each M\*_a within 1 of m/k.

σ_A is the sum of all elements of A; 2σ_A = 0. Note g ≤ log₂ k < 0.37·L.

**On a tree**, if the node numbers are independent and uniform, then so are the number of one node together with all edge values: each edge fixes the next number. So the values are independent and uniform. This stays true if some values are shifted by constants.

## 2. Tools
**Erdős–Ginzburg–Ziv.** *Among any 2k − 1 elements of A some k add to 0.* (Classical for Z_p; it passes from a subgroup B and from A/B to A: take out disjoint sets of |A/B| elements with sum in B until 2|B| − 1 are found.) So **a list of sk elements with sum 0 can be cut into s blocks of k with sum 0.**

**Hall** (Proc. AMS 3 (1952) 584). *If z₁, …, z_k ∈ A add to 0, the elements of A can be ordered y₁, …, y_k so that the y_i − z_i are again each element once.* So **a block of k free leaves with pattern sum 0 can be numbered with every element once and every value once** (for a leaf of value y − z; also for a leaf of value z − y).

**Swap lemma.** *y₁, …, y_D and l₁, …, l_D in A, no value more than β times among the y nor more than β′ times among the l. Then the y can be reordered so that no value occurs more than K = β + β′ + 2 times among the y_i − l_i.*
*Proof.* Let z₀ occur more than K times, y_i − l_i = z₀. Call a value full if it occurs at least K − 1 times; there are at most D/(K − 1). We want j with neither y_j − l_i nor y_i − l_j full. For a full f the first equals f for at most β indices j, the second for at most β′. So at most (β + β′)D/(K − 1) < D indices are bad. A good j is not i. Swap y_i, y_j: the two new differences occurred at most K − 2 times, so now at most K, and z₀ has lost one. The total excess over K falls. ∎

**Tails.** (Chernoff) X binomial with mean μ: P(X ≤ (1 − ε)μ) ≤ e^{−ε²μ/2}. (Bernstein) X a sum of independent terms, variance ≤ V, each within B of its mean: P(|X − EX| ≥ t) ≤ 2·exp(−t²/(2(V + Bt/3))).

## 3. Theorem 1, many bearers: b > i/20
Put w = i/k ≥ W. R is the tree of inner nodes, coloured as in T.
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
* **Values.** They are independent and uniform on the tree R\* ∪ E ∪ E′ (section 1); variance at most w + 4; the same bound.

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

**Sums.** Give 0 to every inner node (there are i ≤ N\*₀ zeros to spend). Give the leaves the counts N\* with i zeros taken off. Inner edges have value 0 and a leaf edge has the leaf's number: value counts are N\* less one 0, which is M\*. ∎

**Differences, k = 2:** a difference is a sum, and the counts agree, so this is the case above.
**Differences, k ≥ 3.** Colour so that at least half of the leaves are top. Inner nodes get 0. A top leaf numbered y has value y, a bottom leaf −y. So it is enough that the numbers on the bottom leaves are **symmetric** (y as often as −y): the values on the leaf edges are then the leaf numbers, and the value counts are M\* as before.
There are b′ ≤ n/2 bottom leaves. If b′ is odd, one gets 0. The others get pairs {y, −y} with y ≠ −y, no number more than h = ⌊n/k⌋ times; for even k the element k/2 takes up to h more, an even number of times. So any even number of leaves up to 2h·⌊(k−1)/2⌋ (plus h rounded down to even, for even k) can be served. This is at least 2h for k = 3 and (k − 1)h − 1 in general, and either is at least n/2 as n ≥ 6k (k = 3: 2⌊n/3⌋ ≥ n/2 from n = 8; k ≥ 4: (k − 1)(n − k + 1)/k − 1 ≥ n/2, which at n = 6k reads 2k − 5 − 1/k > 0, and the left side grows faster in n).
The one 0 among the bottom leaves and the i inner zeros fit in N\*₀ ≥ i + 3; no other number exceeds h. The top leaves take what is left of N\*. ∎

**Not covered by the method:** trees with fewer than Wk inner nodes and fewer than about (i + 4)k nodes. Below (Wk + 4)k nodes nothing here says that a tree fails; it is where the argument stops. Nothing follows for graceful labellings, which need k above the size of the tree.

## 6. By hand and by machine
The proof is by hand, for every k and every A. **No computation is used.** Cited: Hall 1952, Erdős–Ginzburg–Ziv, Chernoff, Bernstein. The numerical conditions, all from w ≥ W, L ≥ 6.2, g < 0.37L: Δ ≤ 0.0028w; 4Δ + 10 ≤ w/80 (case A); 3.5Δ + 5.5 + 12g ≤ w/25 and w/11 > Δ + 1 + 6g (case B).

## 7. Check
`sh notes/proofs/check_smaller_B/run.sh` (about a minute and a half, 4 processes, under 4 GB each; g++ and python3, standard library) prints ALL PASSED. The programs are my own, written without reading the writer's or the referee's.

| program | what it does | result |
|---|---|---|
| [`whole.cpp`](check_smaller_B/whole.cpp) | sections 3 and 4 carried out on whole trees, every number and value recounted from the definition; 11 families (paths, stars, combs, spiders, long binary trees, giant bunches, bearers at the i/20 limit) | 284 of 284 right. **130 are at the theorem's own size** (k = 2 to 5 all families, sums and differences; Z₂², Z₂×Z₃; some with k = 8, 9, up to 4.4·10⁸ nodes); the rest, groups up to 27 elements, at 1/100 of it (the fewest-bearers family at 1/5) |
| `whole.cpp hall` | the Hall ordering alone | 66000 sequences, 22 groups |
| [`lemmas.py`](check_smaller_B/lemmas.py) | section 5 | 3450 trees right; room for symmetric numbers for all k ≤ 300 |
| [`constants.py`](check_smaller_B/constants.py) | the numerical conditions and the table of sizes | 18534 pairs (k, g) hold |

**Controls, which must fail:** without (C1) 18 of 18; without (C2) 24 of 24; identity order in place of Hall 16 of 18; no full/half trade 10 of 12 and no parity cycle 5 of 12 (each is needed only for about half of all numberings); one ± pair of bottom leaves turned 267 of 267; 10⁵ for 4·10⁵ and 100 for 400 break a condition.

**What the runs do not show:** the probability bounds are not measured (one sample numbering per tree, resampled until the conditions hold); no run for k between 10 and 1359 is at the theorem's size.

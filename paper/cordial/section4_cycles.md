# The earlier §4: one kind of free node per cyclic factor

*Internal draft, moved out of [`draft.md`](draft.md) on 30 December 2026, not public reading matter. The paper now uses the gadget proof, which needs no g term in W. This text is [`smaller_B_30dec.md`](../../notes/proofs/smaller_B_30dec.md)'s §4 (status Proved). Notation from §§2–3 of the draft, with A = Z_{d₁} × … × Z_{d_g}, e_j its j-th generator, and W = ⌈max(4·10⁵L, 400g·ln(16gk⁴))⌉.*

## Theorem 1, few bearers: b ≤ i/20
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

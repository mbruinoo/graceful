# All but finitely many trees are A-cordial (gadget version, set aside)

> **Unrefereed (one referee agent, no second reader). Not the paper's proof; that is in [`draft.md`](draft.md).**

*Internal draft, 30 December 2026. Not public. No author line yet. Sent nowhere.*

> **For the author (delete before any use).**
> **What is proved.** Pick any finite system of "numbers that wrap round" (an abelian group A with k elements). Every large enough tree can be labelled so that each number sits on equally many nodes, and occurs equally often as the sum on an edge (up to one in both). This was an open conjecture of 2022 (Conjecture 6.3 of Erickson and others). "Large enough" is about k² ln k nodes.
> **Which proof this draft uses.** A new one, written today: a tree with many nodes that are not leaves can be labelled at random and then repaired (§5); a tree with few of them is trivial, give them all 0 (§3). **It is unrefereed:** a second reader has not yet passed it. An older, longer proof with two AI readers is kept behind it (notes at the end).
> **Check first, in this order:** (1) Theorem A, case A (§5): one leaf at each parent is all the supply needed; (2) the gadget bookkeeping in Lemma 3 (§4); (3) the appendix on Hall's theorem.
> **Machine-checked:** the whole theorem (sums, every finite abelian A) is now in Lean with no hypothesis (`lean/Cordial/Small.lean`, `Cordial.conjecture_6_3`); sizes much weaker than on paper; second rebuild not yet done. It does not check the lines of this draft, and it does not cover differences.
> **Read by AI only:** everything here. No person has checked any line.
> **Not claimed:** nothing about graceful labellings (there k must be larger than the tree). The search for earlier proofs found none, but had no list of citing papers.

**Abstract.** For an abelian group A, a tree is *A-cordial* if its nodes (vertices) can be labelled by A so that the elements are used equally often, up to one, both on the nodes and as sums on the edges (Hovey 1991). We prove that for every finite abelian group A of order k, every tree with at least 2·10⁸k² ln(32k⁴) edges is A-cordial. Hence all but finitely many trees are A-cordial, which was conjectured by Erickson et al. The proof also works with differences in place of sums; for cyclic groups, every large tree is then k-gracious in the sense of Grannell, Griggs and Holroyd. The proof is elementary. For trees of bounded degree the size is linear in k.

## 1. Introduction

Throughout, A is a finite abelian group with k ≥ 2 elements, written additively, and T is a tree with n nodes and m = n − 1 edges. A labelling x : V(T) → A gives the edge uv the *sum* x(u) + x(v). It is **A-cordial** if the numbers of nodes carrying any two elements differ by at most 1, and likewise the numbers of edges [H]. For A = Z_k one says *k-cordial*. Cahit [C] introduced the case k = 2 as a weakening of graceful labellings, and Hovey conjectured that all trees are k-cordial for every k. This is known for k ≤ 7 [C, H, DKN, D].

Colour the nodes of T *top* and *bottom* so that every edge joins two colours. Then an edge also has a *difference*, the label of its top end minus that of its bottom end. T is **k-gracious** [GGH] if it has a labelling by Z_k in which the nodes carry each residue as often as 0, 1, …, m do, and the differences take each residue as often as 1, 2, …, m do. Grannell, Griggs and Holroyd asked whether every tree is k-gracious for every k, and proved it for k ≤ 5.

Not all trees are A-cordial: for A = Z₂×Z₂ exactly the paths of 4 and 5 nodes fail [PW; EFK, Theorem 6.1]. Erickson et al. conjectured [EFK, Conjecture 6.3] that for every abelian group A all but finitely many trees are A-cordial.

**Theorem 1.** *Let A be a finite abelian group of order k. Every tree with at least 2·10⁸k² ln(32k⁴) edges is A-cordial.*

**Theorem 2.** *Every tree with at least 2·10⁸k² ln(32k⁴) edges is k-gracious.*

Both follow from a statement with no condition on the size of the tree beyond its *inner* nodes (nodes that are not leaves).

**Theorem A.** *Put W = 10⁸ ln(32k⁴). Every tree with at least Wk inner nodes is A-cordial, and k-gracious when A = Z_k.* The constant is far from best possible.

For an infinite abelian group, label the nodes one at a time, each next to an earlier one; only finitely many elements would repeat a node label or an edge sum. So Theorem 1 proves the conjecture for every abelian group.

**Theorem 3.** *For every Δ there is C(Δ) such that every tree of maximum degree at most Δ with at least C(Δ)·k nodes is A-cordial for every abelian group A of order k, and is k-gracious.*

Theorem 3 uses each label only a bounded number of times. It is incomparable with Theorem 1: the size is linear in k, but the degree is bounded and C(Δ) is very large.

**Related work.** The reduction "take k leaves off one node" is Hovey's [H, Lemma 3; EFK, Lemma 4.1]. For cyclic groups, bounded degree and k large compared with Δ, Müyesser and Pokrovskiy [MP, §6] state that their methods confirm Hovey's conjecture; details are not given there. That regime has about as many labels as nodes; ours has far more nodes than labels.

A 2025 preprint of Cichacz, Krupińska and Woźniak [CKW] observes that the conjecture of [EFK] is not true for general trees, and gives families of caterpillars: two stars with their centres adjacent or joined through one node, the numbers of leaves at the two centres being −1 modulo the exponent of the group. The obstruction used there is for labellings of a tree with exactly |A| nodes, on which each element must be used once. For a fixed group A there are only finitely many trees of that size. Members of these families with more than 2|A| nodes are A-cordial: label the two or three inner nodes 0 (Lemma 2(a)). So, as far as we can see, those examples are compatible with the conjecture in the form "all but finitely many" and with Theorem 1.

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

**Conjecture 4.** *Every tree with at least |A| + 2 nodes is A-cordial.*

For each group in the table there is a failing tree with |A| + 1 nodes, so the bound would be best possible for these. For cyclic groups Conjecture 4 is weaker than Hovey's conjecture.

## 2. Tools

**Hall's theorem** [Ha]. *If z₁, …, z_k ∈ A add to 0, there are two orderings y₁, …, y_k and w₁, …, w_k of the elements of A with y_i − w_i = z_i.* That is: the y_i are all different, and so are the y_i − z_i. A proof is in the appendix.

**Erdős–Ginzburg–Ziv** [EGZ]. *Among any 2k − 1 elements of A some k add to 0.* (This is the theorem of [EGZ] for groups of prime order; for a subgroup B of order b with quotient of order a, one takes 2b − 1 disjoint sets of a elements with sum in B, one after the other out of 2ab − 1 elements, and b of these sums add to 0. See also [O].) Consequently a list of sk elements with sum 0 can be cut into s blocks of k elements, each with sum 0.

**Tail bounds.** We use the inequalities of Chernoff (a binomial variable with mean μ is at most μ/2 with probability at most e^{−μ/8}) and Bernstein (a sum of independent terms within B of their means, with total variance at most V, differs from its mean by t or more with probability at most 2 exp(−t²/(2(V + Bt/3)))).

**Swap lemma.** *Let y₁, …, y_d and l₁, …, l_d be in A, no value occurring more than β times among the y_i, nor more than β among the l_i. Then the y_i can be reordered so that no value occurs more than 2β + 2 times among the differences y_i − l_i.*

*Proof.* Let K = 2β + 2 and suppose z₀ = y_i − l_i occurs more than K times. Call a difference *full* if it occurs at least K − 1 times; there are at most d/(K − 1) full ones. Call j bad if y_j − l_i or y_i − l_j is full. Each full value accounts for at most β indices j in either way, so at most 2βd/(K − 1) < d indices are bad. Swap y_i with y_j for a good j (note j ≠ i). One difference z₀ disappears, and each new difference was used at most K − 2 times before, so now at most K times. The total excess over K has decreased. ∎

## 3. Leaves in blocks, and trees with few inner nodes

A tree is called *good* if it is A-cordial (Theorem 1), or k-gracious with A = Z_k (Theorem 2). Colour the nodes *top* and *bottom*. When a set of nodes is still unlabelled and each of them sees one and the same label x on all its neighbours, its **pattern** is z = x for differences and z = −x for sums. Then a top node labelled y gives its edges the value y − z; a bottom leaf gives y − z for sums and z − y for differences.

**Lemma 1 (blocks).** *Let P be a set of leaves of one colour, |P| = tk, whose neighbours are labelled and whose patterns add to 0. Then P can be labelled so that each element is used t times as a label and t times as a value.*
*Proof.* Cut P into t blocks of k with pattern sum 0 (EGZ). By Hall a block can be labelled so that the y are all of A and the y − z are all of A. ∎

![five leaves added at once](../../figures/add_leaves.png)

*Figure 2. One block of leaves, modulo 5.*

**Lemma 2.** *Let T have i inner nodes. (a) If n > (i − 1)k, then T is A-cordial. (b) If n ≥ 6k and i ≤ n/k − 3, then T is k-gracious.*

*Proof.* (a) Let N : A → ℕ add to n, with entries n/k rounded up or down and N(0) = ⌈n/k⌉ ≥ i. Label all inner nodes 0 and give the leaves the remaining labels. An edge between inner nodes has sum 0 and an edge to a leaf has the leaf's label as its sum. So the edge counts are N with one 0 removed.
(b) For k = 2 differences are sums. Let k ≥ 3, let N count the residues of 0, …, n − 1, and choose the colouring so that at least half of the leaves are top. Label the inner nodes 0. A top leaf labelled y gives the difference y, a bottom leaf −y. So it suffices to make the labels on the b ≤ n/2 bottom leaves symmetric (y as often as −y). If b is odd, one gets 0. The others get pairs {y, −y} with y ≠ −y, no label more than s = ⌊n/k⌋ times, which serves up to 2s⌊(k − 1)/2⌋ leaves; for even k the element k/2 serves up to s more, an even number of times. So at least (k − 1)s − 1 ≥ n/2 bottom leaves can be served. The top leaves get what is left of N. ∎

![all inner nodes labelled 0](../../figures/inner_zero.png)

*Figure 3. Lemma 2(a) modulo 5.*

**Theorem A implies Theorems 1 and 2.** Let T have n ≥ 2·10⁸k² ln(32k⁴) nodes and i inner nodes. If i ≥ Wk, use Theorem A. If not, i ≤ n/k − 3 and Lemma 2 applies. ∎

## 4. The finishing lemma

**Setting.** I is a set of independent top nodes, the *free* nodes, all of degree δ ∈ {1, 2}, each with a pattern z_u. All other labels, including those still to be given to the set-aside leaves of §5, are accounted for in advance, and A_y, B_l ∈ ℤ say how often the label y and the value l are still wanted from I and its edges. So ΣA_y = q := |I| and ΣB_l = δq, and a free node labelled y uses the label y once and the value y − z_u δ times.

If δ = 2, a **gadget** is a path v – u₁ – c – u₂ – w with u₁, u₂ free, c of degree 2, and v, c, w carrying the same label; so u₁ and u₂ have the same pattern z, the *pattern of the gadget*.

**Lemma 3.** *Suppose that* (Φ) Σ_l l·B_l = δ(Σ_y y·A_y − Σ_{u∈I} z_u), *and that for a number μ with 200 ≤ μ < q/k all |A_y − q/k| and |B_l − δq/k| are at most μ/2. Suppose there is a set J of free nodes in which every element is the pattern of at least 4μ + 2 nodes, and, if δ = 2, disjoint gadgets, away from J, with at least 12 of each pattern. Then I can be labelled (relabelling some nodes c) so that the wanted counts are met exactly.*

*Proof.* **Gadgets (δ = 2).** A free node takes one value on two edges, so we first make every B_l even. *Using a gadget with shift h and values l, l′* means: relabel c so that the pattern it shows is z + h, and label u₁ with z + l and u₂ with z + l′. The four edges get the values **l, l − h, l′, l′ − h**, and no other edge of the tree changes. A and B are updated accordingly (also for the old and new label of c).

![a gadget](../../figures/constant_B_gadget.png)

*Figure 4. Changing the middle node changes two edge values and nothing else.*

Let I′ be the free nodes not yet labelled and Θ = Σ_l l·B_l − 2(Σ_y y·A_y − Σ_{I′} z_u). By (Φ), Θ = 0 at the start. A direct computation shows that using a gadget changes Θ by 4h for differences and by 0 for sums. (For differences: Σl·B_l changes by −(2l + 2l′ − 2h), Σ_{I′}z_u by −2z, and Σy·A_y by −(2z + l + l′) − h.) So we use shifts that add to 0.

Let O be the set of l with B_l odd. Since ΣB_l is even, |O| is even, and Θ = 0 gives σ_O := Σ_{l∈O} l ∈ 2A. Split O into halves D, D′ and let F₀, F₁, …, F_{k−1} be a list in which each element outside O occurs once, each element of D twice, and no element of D′. With g₀, …, g_{k−1} the elements of A, the number s₀ := ΣF_i − Σg_i = σ_O − 2σ(D′) lies in 2A; choose e with 2e = s₀. Put d_i = F_i − g_i, except d₀ = F₀ − g₀ − s₀. Then Σd_i = 0, so by Hall there are two orderings p and p − d of A (p_i and p_i − d_i each run through A). Use k gadgets, the i-th with shift h_i = −d_i and values p_i − d_i and g_i. Its four values are p_i − d_i, p_i, g_i, g_i + d_i. Over all i these are three copies of A together with the list F, in which F₀ is replaced by F₀ − s₀; and Σh_i = 0. Hence the only B_l still odd are those at F₀ and F₀ − s₀ (none if s₀ = 0).

Two more gadgets repair these: one with shift e and values F₀, F₀ − e gives F₀, F₀ − e, F₀ − e, F₀ − s₀; one with shift −e and two equal values gives only pairs. Total shift 0, so again Θ = 0, and now every B_l is even. Let B̂_l = B_l/2 and τ = Σy·A_y − Σ_{I′}z_u − Σl·B̂_l. Then Θ = 0 says 2τ = 0. Use a last gadget with shift τ and values 0 and −τ: its values are 0, −τ, −τ, 0, so all B_l stay even, and a direct computation shows that τ becomes 0.

**Which gadgets.** For the first k gadgets, with their shifts and values prescribed, choose the pattern z one gadget at a time so that none of the two new labels z + l, z + l′, the old pattern z and the new pattern z + h has already occurred 9 times in the same role. This excludes at most 4k/9 < k patterns. The other three take any pattern. So at most 12 gadgets of a pattern are needed, each count A_y moves by at most 60, and each B_l by at most 20 (over the first k gadgets the four values are three copies of A and the list F). Hence afterwards |A_y − q/k| ≤ μ/2 + 60 ≤ μ, and B̂_l = B_l/2 satisfies |B̂_l − q/k| ≤ μ. Gadgets not used are simply two free nodes each.

**The finish.** For δ = 1 let I′ = I and B̂ = B; then τ := Σy·A_y − Σ_{I′}z_u − Σl·B̂_l is 0 by (Φ). In both cases now ΣA_y = ΣB̂_l = |I′|, τ = 0, and each node of I′ has to receive a pair (y, l): the label y and the value l, with z_u = y − l. Let s = min over all A_y and B̂_l, at least q/k − μ > 0. Write out the *excess*: each y repeated A_y − s times and each l repeated B̂_l − s times. No element occurs more than 2μ times in either list, so by the swap lemma they can be paired so that no difference y − l occurs more than 4μ + 2 times. Give each pair its own node of J of pattern y − l.

Exactly ks nodes of I′ remain. Their patterns add to 0, because τ = 0 and the parts s·σ(A) cancel. Cut them into s blocks of k with zero sum (EGZ) and label each by Hall, with y running through A and y − z_u running through A. Each block uses every label once and every value δ times. All counts are met. ∎

## 5. Many inner nodes: proof of Theorem A

Let R be the tree of inner nodes, with i ≥ Wk nodes, and put w = i/k ≥ W and L = ln(32k⁴). A **bearer** is a node of R with at least one leaf; let there be b of them. Let N* and M* be the wanted node and edge counts: for sums, N* has entries n/k rounded up or down with N*(0) largest, and M* is N* with one 0 removed; for differences, the counts of 0, …, m and of 1, …, m, where m = n − 1. In both cases σ(N*) = σ(M*) =: S, where σ(N) = Σ_a N(a)·a. For k-graciousness either colouring may be called top, since x ↦ m − x turns a labelling for one into one for the other.

We label a part of T at random, then apply Lemma 3 to the free nodes and Lemma 1 to a set P of leaves. A block of k leaves in P lowers every A_y and every B_l by 1, whatever the labels, as long as the patterns add up to 0. So after labelling a tree F ⊂ T, with t = |P|/k blocks still to come, the wanted counts are
  A_y = N*(y) − (number of nodes of T that F accounts for with label y) − t,
  B_l = M*(l) − (number of edges of T that F accounts for with value l) − t.
No bearer is ever merged or relabelled, so the patterns on the set-aside leaves stay as they are.

### Case A: b > i/20

The leaves of a bearer have the other colour. Call top the colour of the leaves of at least half the bearers, and let J be one top leaf at each of those: |J| ≥ b/2 > i/40, **with different neighbours**. Let I be all top leaves (δ = 1). Among the bottom leaves set aside a set E of fewer than k, so that the rest P is a multiple of k. Label the tree F = R ∪ E, which has fewer than i + k nodes, independently and uniformly. We want:

1. the patterns of P add to 0, and (Φ) holds. Both say that a homomorphism A^F → A vanishes (the constant terms cancel, since σ(N*) = σ(M*)), so **both hold with probability at least 1/k²**;
2. every element is the pattern of at least w/80 nodes of J. The patterns of J are independent and uniform, so by Chernoff this fails with probability at most k·e^{−w/320};
3. |A_y − q/k| ≤ Δ + 1 and |B_l − q/k| ≤ Δ + 1, where q = |I| and Δ = √(3wL). The counts on F of a label, or of a value (F is a tree, so its edge values are independent and uniform), have variance at most w + 1, and the means of A_y, B_l are within 1 of q/k. By Bernstein this fails with probability at most 4k·e^{−L} = 1/(8k³).

The failures add to less than 1/k², so some labelling of F has all three. Apply Lemma 3 with μ = 2Δ + 200: here q/k ≥ w/40 > μ and 4μ + 2 ≤ w/80, because w ≥ 10⁸L. Then label P by Lemma 1. ∎

### Case B: b ≤ i/20

Now R has long bare paths. Take a leaf w₀ of T and call its colour top. Let X consist of the bearers and the nodes with at least three neighbours in R. Every leaf of R is a bearer, so |X| ≤ 2b, and the degrees in R of the nodes of X add to at most 5b. Call a node of R **deep** if no node within distance 2 of it (itself included) is in X. At most 12b ≤ 3i/5 nodes are not deep. The deep nodes lie on fewer than 2b paths of R − X, on which the colours alternate, so at least (2i/5 − 2b)/2 ≥ 3i/20 of them are bottom. Choose bottom deep nodes greedily at pairwise distance at least 5; each choice excludes at most 5, so we get at least i/40 **centres**. Make half of them the middle c of a gadget, and for each other centre take one neighbour as a free node; these last free nodes form J. So I, the set of all these free nodes, is top, δ = 2, q = |I| ≥ i/40, and there are at least i/80 gadgets and |J| ≥ i/80.

Let H be R with the free nodes removed, the two neighbours of each node of J identified, and v, c, w identified in each gadget. H is a tree. Set aside a set E of leaves of T, containing w₀, with at most k of each colour, so that the other leaves of each colour form sets P₁, P₂ with sizes divisible by k. Label F = H ∪ E independently and uniformly. We want:

1. the patterns of P₁ and of P₂ add to 0, and (Φ) holds. These are three affine conditions on the labels of F, and they can be met together: label every node of F by 0 except w₀. The patterns are then 0, and (Φ) comes down to one equation x(w₀) = S − tσ(A), where t = (|P₁| + |P₂|)/k. So **all three hold with probability at least 1/k³**;
2. every element is the pattern of at least w/160 nodes of J, and of at least w/160 gadgets. This fails with probability at most 2k·e^{−w/640};
3. |A_y − q/k| ≤ Δ + 1 and |B_l − 2q/k| ≤ Δ + 1 with Δ = √(12wL). F stands for at most i + 2k nodes of T, each node of F for at most 3, so the count of a label has variance at most 4w, and the count of a value at most w + 2. Bernstein gives failure probability at most 1/(8k³).

The failures add to less than 1/k³. Apply Lemma 3 with μ = 2Δ + 200 (q/k ≥ w/40 > μ, 4μ + 2 ≤ w/160, and w/160 ≥ 12), then label P₁ and P₂ by Lemma 1. ∎

![random labels, then a few free nodes changed](../../figures/mod_step.png)

*Figure 5. The idea on 21 nodes modulo 4: label at random, then repair on separated nodes.*

## 6. Bounded degree: exactly balanced copies

We prove Theorem 3: chance is replaced by cutting the tree into pieces and labelling equal pieces together. Let T have maximum degree Δ and n ≥ C(Δ)·k nodes, and let L be its number of leaves. **If L ≥ n/20**, let the free nodes I be the leaves of one colour, the larger class, and δ = 1; J = I. **If L < n/20**, call a node deep if every node within distance 2 of it has degree 2. At most 10L < n/2 nodes are not deep, so deep nodes at pairwise distance at least 5 can be chosen, at least n/36 of one colour; make half of them middles of gadgets and take a neighbour of each other one as a free node (the set J); δ = 2. In both cases colour so that I is top; |I| ≥ n/40.

Let H be T − I with the two neighbours of each node of J identified, and v, c, w identified in each gadget. With w(r) = deg r for sums and ±deg r for differences (+ for top), summing all edge values shows that (Φ) is equivalent to
  Σ_{r∉I} (w(r) − δ)·x(r) = S − δS, (Φ′)
where S = σ(N*) = σ(M*) as in §5. Let c_a = Σ_{r∈a}(w(r) − δ) for a node a of H, so that (Φ′) reads Σ_a c_a x_a = S − δS; here |c_a| ≤ max(Δ + 2, 12). If L ≥ n/20 the right side is 0. Otherwise it is −S, and the c_a have no common divisor: a leaf has coefficient −1 or −3, a node merged from two has 0 or −8.

**Balanced names.** *There are maps t, b from a set of 2k names to A such that t, b and t − b each take every element exactly twice.* (Apply Hall's theorem in A × Z₂ to the list in which each (g, 0) occurs twice; it adds to 0.) So 2k copies of a two-coloured forest can be labelled with each node position and each edge running through every element exactly twice: top nodes get t(name), bottom nodes b(name) for differences and −b(name) for sums.

**Reserve and cut.** The c_a take at most 2Δ + 7 nonzero values. For each value taken at least twice put two such nodes in a set F; for each value taken once put that node in E. So |E| + |F| ≤ f := 4Δ + 14. Let s be large (below). Cutting H from the bottom up, delete a set Z of at most f + n/(s + 1) nodes, containing E and F, so that every component of H − Z has at most s nodes. The *shape* of a component records it as a rooted tree with, at each node, its colour, c_a, the number of nodes of T it stands for, whether it belongs to J or to a gadget, and its number of free leaves. There are at most N(Δ, s) shapes.

**Copy.** Of each shape take as many groups of 2k components as possible and label each group by balanced names. Let W consist of Z and the fewer than 2k left-over components of each shape, so |W| ≤ f + n/(s + 1) + 2ksN. With ε₀ = 1/(10⁵(f + 1)(Δ² + 3)), s = ⌈2/ε₀⌉ and n ≥ 4ksN/ε₀ we get |W| ≤ 2ε₀n. The groups use each label equally often, give each value equally often, and contribute 0 to Σc_a x_a.

![copies of one piece](../../figures/balanced_copies.png)

*Figure 6. Copies of one piece that balance each other, modulo 5.*

**The rest, one node at a time.** Let λ = ⌈2(f + 1)(Δ² + 3)|W|/k⌉ + 1. The *load* of a label is the number of nodes of T in W carrying it; the load of a value is the number of edges of H with an end in W and that value. Let g be the gcd of the c_a, a ∈ F (g = 0 if F is empty). Choose labels on E so that the right side of (Φ′) minus their contribution lies in gA; this is possible because (Φ′) is solvable (right side 0, or coefficients without common divisor). All other c_a are multiples of g. Label W − (E ∪ F) node by node, avoiding labels of load at least λ and labels that would give, to an edge towards a labelled neighbour, a value of load at least λ. At most (3 + Δ²)|W|/λ < k labels are forbidden. Finally F: what remains of (Φ′) asks Σ_F c_a x_a to be a given element of gA. Take a uniformly random solution. Each x_a is uniform on A, since a has a partner a′ in F with the same coefficient (add x to one, subtract it from the other). So each node of F is forbidden with probability at most 1/(2(f + 1)), and some solution avoids all. Hence every load is at most μ′ = λ + 2(f + 1)(Δ + 3) ≤ n/(1000k).

**Conclusion.** The groups contribute equally to every label and value, so |A_y − q/k| ≤ μ′ + 1 and |B_l − δq/k| ≤ μ′ + 1. Each position of a group runs through every element, so every element is the pattern of at least n/(90k) nodes of J and, if δ = 2, of at least 12 gadgets. Lemma 3 applies with μ = n/(400k), which is at least 200 and at least 2μ′ + 2, and has 4μ + 2 ≤ n/(90k). ∎

## Appendix: proof of Hall's theorem

It suffices to show: *if the statement holds for a list z, it holds for the list z′ that agrees with z outside two positions p, r, has z′_p = c arbitrary, and z′_r = z_p + z_r − c.* For it holds for z = 0 (take y = w), and positions 1, …, k − 1 can then be corrected one at a time against position k.

So suppose each index i carries a pair (y_i, w_i) with y_i − w_i = z_i, both entries running through A. Remove the pairs of p and r. Two first entries u₀, u₁ and two second entries v, v′ are now unused, and U := u₀ + u₁ = v + v′ + z_p + z_r. Give index i₀ = p the pair (u₀, u₀ − t₀), where t₀ = c. If u₀ − t₀ is v or v′, give r the two entries left over; its difference is then z′_r, and we are done. Otherwise the second entry b₀ = u₀ − t₀ belongs to another index i₁ ≠ r. Take its pair away, releasing its first entry u₂; now i₁ lacks a pair, and needs difference t₁ = z_{i₁}. Give it (u₁, u₁ − t₁), and continue: at step x the index i_x receives (u_x, b_x = u_x − t_x), and if b_x is not v or v′ it is taken from its holder i_{x+1}, who releases u_{x+2}.

![the chain](../../figures/cordial_hall_chain.png)

*Figure 7. One run of the chain in Z₇.*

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

**Status.** §§3 and 5, and Lemma 3 in the form used here, are **new**; one referee agent found no gap (second pass), no second reader yet, so they count as unrefereed. Theorem A is the statement of [`SMALLER.md`](../../src/alltrees/SMALLER.md) (Theorem 1 there, unrefereed, constant 4·10⁵ with another finish); the proof written here uses its idea of one supply leaf per parent, with the gadget in place of the classes. §6 is the refereed bounded-degree argument rewritten on Lemma 3; a referee agent found a gap in an earlier form of the rewrite, repaired by choosing gadgets by pattern.

**Since writing.** A reader B file for the statement of Theorem A, with smaller constants and its own finish, is now in [`smaller_B_30dec.md`](../../notes/proofs/smaller_B_30dec.md); this draft's writer saw only its opening and did not check this text against it.

**Fallbacks.** (i) [`draft_fallback_k5.md`](draft_fallback_k5.md): peel leaves, then Chebyshev; size 5·10⁷k⁵; its §§3–5 passed one referee agent. The one-count form of its §3 step was found independently by the Lean unit, machine-checked with (S) as a hypothesis ([`lean/STATEMENTS.md`](../../lean/STATEMENTS.md)). (ii) Two AI readers: [`alltrees_B_30dec.md`](../../notes/proofs/alltrees_B_30dec.md) on [`short_B_30dec.md`](../../notes/proofs/short_B_30dec.md), [deciding read](../../tools/meet/referee/cordial_deciding.md); size of order k³ ln k (5.5·10⁷ edges for k = 8, against about 1.5·10¹¹ here). (iii) Theorem 3: [`constant_B_30dec.md`](../../notes/proofs/constant_B_30dec.md), which also prescribes arbitrary evenly spread counts.

**Constants.** 10⁸ is chosen so that every inequality can be read off; SMALLER.md has 4·10⁵. For every k up to several hundred thousand, (ii) gives a smaller size.

**Check.** [`check/many_inner.py`](check/many_inner.py): §§3–5 on whole trees, recounted; no failures on Z₂, Z₃, Z₄, Z₂², Z₅, Z₆, Z₈ and Z₂³ (sums, and differences for the cyclic ones); the run on Z₃², the slowest, was stopped unfinished. [`check/short_proof.py`](check/short_proof.py): the fallback and the appendix (1.46 million Hall lists). Both run far below the theorem's size, so the inequalities of §5 rest on reading. §6 has no new program.

**Before this leaves the house.** A second referee; [Ha], [H], [C], [EGZ], [O] have not been opened; a search of papers citing [EFK] and [CKW].

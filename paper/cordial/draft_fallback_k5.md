# All but finitely many trees are A-cordial (fallback version, size k⁵)

> **Fallback only; the current draft is [`draft.md`](draft.md).** A referee agent passed §§3–5 and the appendix. **§6 here has a gap** (for k much larger than the size constant the gadgets can move one count too far); the current draft repairs it.

*Internal draft, 30 December 2026. Not public. No author line yet. Sent nowhere.*

> **For the author (delete before any use).**
> **What is proved.** Pick any finite list of "numbers that wrap round" (an abelian group A with k elements). Every large enough tree can be labelled so that each number sits on equally many nodes, and each edge sum occurs equally often. This was an open conjecture of 2022 (Conjecture 6.3 below).
> **Which proof this draft uses.** A **new, shorter one, written today, that no referee has read**. It has three parts you can check by hand: taking off many leaves at once (§3), one five-node gadget (§4), and Chebyshev's inequality (§5). The earlier proof, which two AI readers passed, is longer and gives a much smaller size; it is kept as the fallback (files at the end).
> **Check first, in this order:** (1) Theorem 1's last step in §3 (ten lines; if it is wrong, the whole shortcut fails); (2) the bookkeeping of the gadget in §4; (3) the appendix on Hall's theorem, also new.
> **Read by AI only:** everything. No person has checked any line. A program carries the construction out on 154 whole trees (up to 100,000 nodes, far below the theorem's size) and recounts every number; all pass, and it fails when one gadget is left out.
> **Not claimed:** nothing about graceful labellings (there k must be larger than the tree). The search for earlier proofs found none, but had no list of citing papers.

**Abstract.** For an abelian group A, a tree is *A-cordial* if its nodes (vertices) can be labelled by A so that the elements are used equally often, up to one, both on the nodes and as sums on the edges (Hovey 1991). We prove that for every finite abelian group A of order k, every tree with at least 5·10⁷k⁵ edges is A-cordial. Hence all but finitely many trees are A-cordial, which was conjectured by Erickson et al. The same holds with differences in place of sums; in particular every large tree is k-gracious in the sense of Grannell, Griggs and Holroyd. The proof is elementary. For trees of bounded degree the size is linear in k.

## 1. Introduction

Throughout, A is a finite abelian group with k ≥ 2 elements, written additively, and T is a tree with n nodes and m = n − 1 edges. A labelling x : V(T) → A gives the edge uv the *sum* x(u) + x(v). It is **A-cordial** if the numbers of nodes carrying any two elements differ by at most 1, and likewise the numbers of edges [H]. For A = Z_k one says *k-cordial*. Cahit [C] introduced the case k = 2 as a weakening of graceful labellings, and Hovey conjectured that all trees are k-cordial for every k. This is known for k ≤ 7 [C, H, DKN, D].

Colour the nodes of T *top* and *bottom* so that every edge joins two colours. Then an edge also has a *difference*, the label of its top end minus that of its bottom end. T is **k-gracious** [GGH] if it has a labelling by Z_k in which the nodes carry each residue as often as 0, 1, …, m do, and the differences take each residue as often as 1, 2, …, m do. Grannell, Griggs and Holroyd asked whether every tree is k-gracious for every k, and proved it for k ≤ 5.

Not all trees are A-cordial: for A = Z₂×Z₂ exactly the paths of 4 and 5 nodes fail [PW; EFK, Theorem 6.1]. Erickson et al. conjectured [EFK, Conjecture 6.3] that for every abelian group A all but finitely many trees are A-cordial.

**Theorem 1.** *Let A be a finite abelian group of order k. Every tree with at least 5·10⁷k⁵ edges is A-cordial.*

**Theorem 2.** *Every tree with at least 5·10⁷k⁵ edges is k-gracious.*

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

Together: **k new leaves can be added at nodes whose labels add to 0, using every label once and every edge value once.**

![five leaves added at once](../../figures/add_leaves.png)

*Figure 2. Hall's theorem on leaves, modulo 5.*

**Swap lemma.** *Let y₁, …, y_d and l₁, …, l_d be in A, no value occurring more than β times among the y_i, nor more than β among the l_i. Then the y_i can be reordered so that no value occurs more than 2β + 2 times among the differences y_i − l_i.*

*Proof.* Let K = 2β + 2 and suppose z₀ = y_i − l_i occurs more than K times. Call a difference *full* if it occurs at least K − 1 times; there are at most d/(K − 1) full ones. Call j bad if y_j − l_i or y_i − l_j is full. Each full value accounts for at most β indices j in either way, so at most 2βd/(K − 1) < d indices are bad. Swap y_i with y_j for a good j (note j ≠ i). One difference z₀ disappears, and each new difference was used at most K − 2 times before, so now at most K times. The total excess over K has decreased. ∎

## 3. Reduction to trees with few leaves at each node

A tree is called *good* if it is A-cordial (for Theorem 1), or k-gracious, with A = Z_k (for Theorem 2). An *inner* node is a node that is not a leaf.

**Lemma 1.** *Let T have k leaves at one node v, and let T′ be T without them. If T′ is good, so is T.*
*Proof.* Give the new leaves every element once. Each node count rises by 1. The new edge values are x(v) + y, or ±(y − x(v)), with y running through A, so each edge count rises by 1. ∎

**Lemma 2.** *Let T have i inner nodes. (a) If n > (i − 1)k, then T is A-cordial. (b) If n ≥ 6k and i ≤ n/k − 3, then T is k-gracious.*

*Proof.* (a) Let N : A → ℕ add to n, with entries n/k rounded up or down and N(0) = ⌈n/k⌉ ≥ i. Label all inner nodes 0 and give the leaves the remaining labels. An edge between inner nodes has sum 0 and an edge to a leaf has the leaf's label as its sum. So the edge counts are N with one 0 removed.
(b) For k = 2 differences are sums. Let k ≥ 3, let N count the residues of 0, …, n − 1, and choose the colouring so that at least half of the leaves are top. Label the inner nodes 0. A top leaf labelled y gives the difference y, a bottom leaf −y. So it suffices to make the labels on the b ≤ n/2 bottom leaves symmetric (y as often as −y). If b is odd, one gets 0. The others get pairs {y, −y} with y ≠ −y, no label more than s = ⌊n/k⌋ times, which serves up to 2s⌊(k − 1)/2⌋ leaves; for even k the element k/2 serves up to s more, an even number of times. So at least (k − 1)s − 1 ≥ n/2 bottom leaves can be served. The top leaves get what is left of N. ∎

![all inner nodes labelled 0](../../figures/inner_zero.png)

*Figure 3. Lemma 2(a) modulo 5.*

**Proposition.** *Every tree with at least K = 2·10⁷k⁴ edges in which every node has fewer than 2k leaf neighbours is good.*

The Proposition is proved in §§4 and 5.

**Proof of Theorems 1 and 2.** Let T have m ≥ 5·10⁷k⁵ edges. As long as some node v has at least 2k leaf neighbours, delete k⌊d/k⌋ of them, where d is their number; let T′ be the tree left at the end. Suppose T is not good. By Lemma 1, T′ is not good, so by the Proposition T′ has fewer than K edges, hence at most K nodes.

Each step deletes at least 2k nodes, so there are at most (n − 1)/(2k) steps. Let w be an inner node of T that is not in T′. It was deleted at some step, as a leaf. It had two neighbours in T, so one of them, u, had been deleted before; u was a leaf then, and its neighbour was w. So w is one of the nodes v at which a step deleted leaves. Therefore T has at most K + (n − 1)/(2k) inner nodes. Since n ≥ 2k(K + 3), this is at most n/k − 3. By Lemma 2, T is good. ∎

## 4. Free nodes and the finishing lemma

**Free nodes.** Let every node of T have fewer than 2k leaf neighbours or, for Theorem 3, let T have bounded degree. Let L be the number of leaves and n ≥ 1000k. We choose a set I of q independent top nodes, the *free* nodes, which will be labelled last.

* **Case A: L ≥ n/20.** I is the set of leaves of one colour, the larger one. So q ≥ n/40. Put δ = 1.
* **Case B: L < n/20.** Call a node *deep* if all nodes at distance at most 2 from it, itself included, have degree 2. At most 2L nodes have degree other than 2, and their degrees add to at most 4L; hence at most 10L < n/2 nodes are not deep. Choose deep nodes greedily at pairwise distance at least 5. Each choice excludes at most 9 deep nodes, so more than n/18 are chosen, and at least n/36 of one colour; call these *centres*. For k + 3 centres m, lying on a path v – u₁ – m – u₂ – w, make a **gadget**, with u₁ and u₂ free. For every other centre take one neighbour u as a **single** free node. So q ≥ n/40. Put δ = 2.

Choose the colouring so that I is top. (For Theorem 2 either colouring may be used, since x ↦ m − x turns a k-gracious labelling for one into one for the other.)

**The merged tree H.** Delete I. In case B identify the two neighbours of each single node; in each gadget identify v, m and w. H is a tree, and its edges are the edges of T that do not meet I. A labelling z of H labels all nodes outside I. A free node u then sees one value on its neighbours; its **pattern** is z_u = x(r) for differences and z_u = −x(r) for sums, r a neighbour. **In both versions, a free node labelled y gives each of its δ edges the value y − z_u.**

**Targets.** Let N* and M* be the wanted node counts and edge counts, adding to n and n − 1: for sums, N* has entries n/k rounded up or down with N*(0) largest, and M* is N* with one 0 removed; for differences, the counts of 0, …, m and of 1, …, m. In both cases σ(N*) = σ(M*) =: S, where σ(N) = Σ_a N(a)·a ∈ A.

Once H is labelled, let A_y = N*(y) minus the number of nodes outside I labelled y, and B_l = M*(l) minus the number of edges of H with value l. We must label I so that each y is used A_y times and each l is taken on B_l edges. Note ΣA_y = q and ΣB_l = δq.

**Condition (Φ):** Σ_l l·B_l = δ(Σ_y y·A_y − Σ_{u∈I} z_u). It is necessary: it says that the values on the edges at I can add up correctly. Put w(r) = deg r for sums, and w(r) = ±deg r for differences (+ for top). Summing all edge values as Σ_r w(r)x(r) shows that (Φ) is equivalent to
  Σ_{r∉I} (w(r) − δ)·x(r) = S − δS. (Φ′)

**Lemma 3 (finishing).** *Let H be labelled so that (Φ) holds. Let μ be a number with 8k + 16 ≤ μ/2 and μ < q/k, such that all |A_y − q/k| and |B_l − δq/k| are at most μ/2, and every element of A is the pattern of at least 4μ + 2 free nodes (in case B: single nodes). Then I can be labelled with exactly the counts A and B.*

*Proof.* **Gadgets (case B only).** A single node takes one value on two edges, so we first make every B_l even. A gadget has v, m, w labelled alike, with pattern z. *Using it with shift h and values l, l′* means: relabel m so that its pattern becomes z + h, and label u₁ with z + l, u₂ with z + l′. The four edges get the values **l, l − h, l′, l′ − h**, and no other edge of T changes. Then A and B are updated: A_y falls by one for each of the two new labels and is corrected for the old and new label of m.

![a gadget](../../figures/constant_B_gadget.png)

*Figure 4. Changing the middle node changes two edge values and nothing else.*

Let I′ be the free nodes not yet labelled and Θ = Σl·B_l − 2(Σy·A_y − Σ_{I′} z_u). By (Φ), Θ = 0 at the start. A direct computation shows that using a gadget changes Θ by 4h for differences and by 0 for sums. (For differences: Σl·B_l changes by −(2l + 2l′ − 2h), Σ_{I′}z_u by −2z, and Σy·A_y by −(2z + l + l′) − h.) So we use shifts that add to 0.

Let O be the set of l with B_l odd. Since ΣB_l is even, |O| is even, and Θ = 0 gives σ_O := Σ_{l∈O} l ∈ 2A. Split O into halves D, D′ and let F₀, F₁, …, F_{k−1} be a list in which each element outside O occurs once, each element of D twice, and no element of D′. With g₀, …, g_{k−1} the elements of A, the number s₀ := ΣF_i − Σg_i = σ_O − 2σ(D′) lies in 2A; choose e with 2e = s₀. Put d_i = F_i − g_i, except d₀ = F₀ − g₀ − s₀. Then Σd_i = 0, so by Hall there are two orderings p and p − d of A (p_i and p_i − d_i each run through A). Use k gadgets, the i-th with shift h_i = −d_i and values p_i − d_i and g_i. Its four values are p_i − d_i, p_i, g_i, g_i + d_i. Over all i these are three copies of A together with the list F, in which F₀ is replaced by F₀ − s₀; and Σh_i = 0. Hence the only B_l still odd are those at F₀ and F₀ − s₀ (none if s₀ = 0).

Two more gadgets repair these: one with shift e and values F₀, F₀ − e gives F₀, F₀ − e, F₀ − e, F₀ − s₀; one with shift −e and two equal values gives only pairs. Total shift 0, so again Θ = 0, and now every B_l is even. Let B̂_l = B_l/2 and τ = Σy·A_y − Σ_{I′}z_u − Σl·B̂_l. Then Θ = 0 says 2τ = 0. Use a last gadget with shift τ and values 0 and −τ: its values are 0, −τ, −τ, 0, so all B_l stay even, and a direct computation shows that τ becomes 0.

In total k + 3 gadgets were used. Each changes an A_y by at most 4 and takes at most 4 from the B_l, so afterwards |A_y − q/k| ≤ μ and |B̂_l − q/k| ≤ μ.

**The finish (both cases).** In case A put I′ = I and B̂ = B, and τ = 0 by (Φ). In both cases now ΣA_y = ΣB̂_l = |I′| and Σ_{I′} z_u = Σy·A_y − Σl·B̂_l. Each node of I′ has to receive a pair (y, l): the label y and the value l, with z_u = y − l. Let s = min over all A_y and B̂_l, which is at least q/k − μ > 0. Write out the *excess*: each y repeated A_y − s times and each l repeated B̂_l − s times. No element occurs more than 2μ times in either list, so by the swap lemma they can be paired so that no difference y − l occurs more than 4μ + 2 times. Give each pair its own node of I′ of pattern y − l.

Exactly ks nodes of I′ remain. Their patterns add to 0, because the parts s·σ(A) cancel. Cut them into s blocks of k with zero sum (EGZ). By Hall, each block can be labelled so that its labels y are all of A and its values y − z_u are all of A. So each block uses every label once and every value δ times. All counts are met. ∎

## 5. A random labelling of H: proof of the Proposition

Let n ≥ 2·10⁷k⁴, and label the nodes of H independently and uniformly from A. Put ε = 1/(1000k). We show that with positive probability the following hold.

**(F) Flatness:** |A_y − q/k| ≤ εn + 1 and |B_l − δq/k| ≤ εn + 1 for all y, l. The number of nodes outside I labelled y is a sum over the nodes a of H of independent variables, each 0 or the number s_a ≤ 3 of nodes of T merged into a; its mean is (n − q)/k and its variance at most 3n/k. Since H is a tree, the values on its edges are independent and uniform, so the number of edges of H with value l has mean (n − 1 − δq)/k and variance at most n/k. By Chebyshev's inequality, each of these 2k counts is εn or more from its mean with probability at most 3/(kε²n). So (F) fails with probability at most 6/(ε²n) ≤ 0.15/k.

**(P) Patterns:** every element is the pattern of at least q/(2k) free nodes (in case B, single nodes). In case A let c_r ≤ 2k − 1 be the number of free leaves at r. The number of free leaves with pattern p is Σ_r c_r·[r has pattern p], with mean q/k and variance at most Σc_r²/k ≤ 2q. It is at most q/(2k) with probability at most 2q/(q/2k)² = 8k²/q. In case B the q − 2(k + 3) single nodes have independent uniform patterns; the mean number with pattern p is at least 3q/(4k), and Chebyshev gives probability at most 16k/q. As q ≥ n/40, (P) fails for some p with probability at most 320k³/n ≤ 0.01/k.

**(Φ′).** The left side of (Φ′) is a homomorphism from the labellings of H to A. In case A, δ = 1 and the right side is 0, so (Φ′) holds with probability at least 1/|image| ≥ 1/k. In case B, H has a node that is a leaf of T; its coefficient w − 2 is −1, or −3 for a bottom leaf with differences. A merged node of a single has coefficient 0 (sums) or −8 (differences). Since 8 is prime to 1 and to 3 (and some coefficient is −1 for sums), the homomorphism is onto A, and (Φ′) has probability exactly 1/k.

As 0.15/k + 0.01/k < 1/k, some labelling of H satisfies all three. Now apply Lemma 3 with μ = 2εn + 2: indeed 8k + 16 ≤ μ/2, μ < n/(40k) ≤ q/k, and 4μ + 2 = n/(125k) + 10 ≤ n/(80k) ≤ q/(2k). Lemma 3 labels I, and T is good. ∎

![random labels, then a few free nodes changed](../../figures/mod_step.png)

*Figure 5. The idea on 21 nodes modulo 4: label at random, then repair on separated nodes.*

**Remark.** With Bernstein's inequality in place of Chebyshev's, and more care in §3, the bound 5·10⁷k⁵ can be lowered to about k³ ln k. We do not do this here.

## 6. Bounded degree: exactly balanced copies

We prove Theorem 3. Only the labelling of H changes: instead of chance, H is cut into pieces and equal pieces are labelled together. Let T have maximum degree Δ, let I, H and (Φ) be as in §4, and let c_a = Σ_{r∈a}(w(r) − δ) for a node a of H, so that (Φ′) reads Σ_a c_a z_a = S − δS. Here |c_a| ≤ max(Δ + 2, 12).

**Balanced names.** *There are maps t, b from a set of 2k names to A such that t, b and t − b each take every element exactly twice.* (Apply Hall's theorem in A × Z₂ to the 2k elements (g, 0), which add to 0.) So 2k copies of a two-coloured forest can be labelled with each node position and each edge running through every element exactly twice: top nodes get t(name), bottom nodes b(name) for differences and −b(name) for sums.

**Reserve and cut.** The c_a take at most 2Δ + 7 nonzero values. For each value taken at least twice put two such nodes in a set F; for each value taken once put that node in E. So |E| + |F| ≤ f := 4Δ + 14. Let s be large (below). Cutting H from the bottom up, delete a set Z of at most f + n/(s + 1) nodes, containing E and F, so that every component of H − Z has at most s nodes. The *shape* of a component records it as a rooted tree with, at each node, its colour, c_a, the number of nodes of T it stands for, whether it is a single or a gadget, and its number of free leaves. There are at most N(Δ, s) shapes.

**Copy.** Of each shape take as many groups of 2k components as possible and label each group by balanced names. Let W consist of Z and the fewer than 2k left-over components of each shape, so |W| ≤ f + n/(s + 1) + 2ksN. With ε₀ = 1/(10⁵(f + 1)(Δ² + 3)), s = ⌈2/ε₀⌉ and n ≥ 4ksN/ε₀ we get |W| ≤ 2ε₀n. The groups use each label equally often, give each value equally often, and contribute 0 to Σc_a z_a.

![copies of one piece](../../figures/balanced_copies.png)

*Figure 6. Copies of one piece that balance each other, modulo 5.*

**The rest, one node at a time.** Let λ = ⌈2(f + 1)(Δ² + 3)|W|/k⌉ + 1. The *load* of a label is the number of nodes of T in W carrying it; the load of a value is the number of edges of H with an end in W and that value. Let g be the gcd of the c_a, a ∈ F (g = 0 if F is empty). Choose labels on E so that the right side of (Φ′) minus their contribution lies in gA; this is possible because (Φ′) is solvable (z = 0 in case A, gcd 1 in case B). All other c_a are multiples of g. Label W − (E ∪ F) node by node, avoiding labels of load at least λ and labels that would give, to an edge towards a labelled neighbour, a value of load at least λ. At most (3 + Δ²)|W|/λ < k labels are forbidden. Finally F: what remains of (Φ′) asks Σ_F c_a z_a to be a given element of gA. Take a uniformly random solution. Each z_a is uniform on A, since a has a partner a′ in F with the same coefficient (add x to one, subtract it from the other). So each node of F is forbidden with probability at most 1/(2(f + 1)), and some solution avoids all. Hence every load is at most μ′ = λ + 2(f + 1)(Δ + 3) ≤ n/(1000k).

**Conclusion.** The groups contribute equally to every label and value, so |A_y − q/k| ≤ μ′ and |B_l − δq/k| ≤ μ′. Each position of a group runs through every element, so every element is the pattern of at least n/(50k) free nodes (case A) or single nodes (case B). Lemma 3 applies with μ = n/(400k). ∎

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

**Which proof.** §§3–5 are new today and **unrefereed**: the deletion of at least 2k leaves per step (one count in place of logarithmically many rounds), the use of the §4 gadget with a *random* labelling (in place of g kinds of free node, parity cycles and trades), and Chebyshev. §6 is the refereed bounded-degree argument, rewritten on top of Lemma 3. The appendix is new and unrefereed.

**Credit inside the project.** The one-count form of the §3 step (each step removes at least 2k leaves and loses at most one inner node) was found independently the same day by the Lean unit, which has it machine-checked with (S) as a hypothesis ([`lean/STATEMENTS.md`](../../lean/STATEMENTS.md), [`Cordial/Main.lean`](../../lean/Cordial/Main.lean)).

**Fallback (refereed, two AI readers).** [`alltrees_B_30dec.md`](../../notes/proofs/alltrees_B_30dec.md) on [`short_B_30dec.md`](../../notes/proofs/short_B_30dec.md), [deciding read](../../tools/meet/referee/cordial_deciding.md). It gives all trees with at least (2k + 2)·K edges, K = max(5·10⁴k ln(32k²), 576gk ln(16gk²), 288k² ln(8k²)), g the number of cyclic factors: 5.5·10⁷ edges for k = 8, against 1.7·10¹² here. The §3 step of this draft should also work with the fallback's Bernstein finish and give 2kK; not written out.

**Theorem 3, fallback.** [`constant_B_30dec.md`](../../notes/proofs/constant_B_30dec.md), which also prescribes arbitrary evenly spread counts. **One paper or two?** One: once Lemma 3 is there, Theorem 3 costs a page and uses the same Hall and gadget. If a referee wants it short, §6 is the part to cut.

**Check.** [`check/short_proof.py`](check/short_proof.py) (`sh check/run.sh`): §§3–5 and the appendix on 154 whole trees to 100,000 nodes over 14 groups (sums; differences for cyclic ones), 1.46 million Hall lists, 800 peeled trees. Control: leaving out the last gadget fails. It runs below the theorem's size, so the three inequalities of §5 are checked by reading only. §6 has no new program.

**Before this leaves the house.** A referee for §§3–5 and the appendix; [Ha], [H], [C], [EGZ], [O] have not been opened; a search of papers citing [EFK] and [CKW] (not reachable from here).

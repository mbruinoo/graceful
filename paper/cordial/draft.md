# All but finitely many trees are A-cordial

*Internal draft, 30 December 2026. No author line yet. Sent nowhere, announced nowhere; the repository it lies in is public.*

> **For the author (delete before any use).**
> **What is proved.** Pick any finite system of "numbers that wrap round" (an abelian group A with k elements). Every large enough tree can be labelled so that each number sits on equally many nodes, and occurs equally often as the sum on an edge (up to one in both). This was an open conjecture of 2022 (Conjecture 6.3 of Erickson and others). "Large enough" is about k² ln k nodes, for every such system.
> **The idea.** A tree with many nodes that are not leaves is numbered at random and then repaired, using one leaf per parent (§3), or a few widely spaced inner nodes (§4), to take up what is short. A tree with few such nodes is easy: give them all 0 (§5).
> **Who has checked it.** §§2, 3 and 5 are copied from a file that an AI referee and an AI second reader passed (status Proved). §4 is a shorter proof: an AI referee attacked it and an AI second reader passed it with repairs of wording, applied here, and read once more by the acting helm. **No person has checked any line.** The conjecture itself (sums), and the same for differences, is also machine-checked in Lean, by a different argument and without the size.
> **Check first, in this order:** (1) §3, the case with many parents of leaves; (2) §4, the gadgets that make the counts even, and the finish; (3) the appendix on Hall's theorem (one AI referee, and read by the acting helm; the theorem itself is also proved in Lean).
> **Not claimed:** nothing about graceful labellings (there k must be larger than the tree). The search for earlier proofs found none, but had no list of citing papers.

**Abstract.** For an abelian group A, a tree is *A-cordial* if its nodes (vertices) can be labelled by A so that the elements are used equally often, up to one, both on the nodes and as sums on the edges (Hovey 1991). We prove that for every finite abelian group A of order k, every tree with at least about k² ln k nodes is A-cordial. Hence all but finitely many trees are A-cordial, which was conjectured by Erickson et al. For cyclic groups every large tree is also k-gracious in the sense of Grannell, Griggs and Holroyd. The proof is elementary.

## 1. Introduction

Throughout, A is a finite abelian group with k ≥ 2 elements, written additively, and T is a tree with n nodes and m = n − 1 edges. A labelling x : V(T) → A gives the edge uv the *sum* x(u) + x(v). It is **A-cordial** if the numbers of nodes carrying any two elements differ by at most 1, and likewise the numbers of edges [H]. For A = Z_k one says *k-cordial*. Cahit [C] introduced the case k = 2 as a weakening of graceful labellings, and Hovey conjectured that all trees are k-cordial for every k. This is known for k ≤ 7 [C, H, DKN, D].

Colour the nodes of T *top* and *bottom* so that every edge joins two colours. Then an edge also has a *difference*, the label of its top end minus that of its bottom end. T is **k-gracious** [GGH] if it has a labelling by Z_k in which the nodes carry each residue as often as 0, 1, …, m do, and the differences take each residue as often as 1, 2, …, m do. Grannell, Griggs and Holroyd asked whether every tree is k-gracious for every k, and proved it for k ≤ 5.

Not all trees are A-cordial: for A = Z₂×Z₂ exactly the paths of 4 and 5 nodes fail [PW; EFK, Theorem 6.1]. Erickson et al. conjectured [EFK, Conjecture 6.3] that for every abelian group A all but finitely many trees are A-cordial.

Let k ≥ 2 be the number of elements of A, and put L = ln(32k⁴) and W = ⌈4·10⁵L⌉. An *inner* node is a node that is not a leaf.

**Theorem 1.** *Every tree with at least Wk inner nodes is A-cordial, and k-gracious when A = Z_k.* There is no condition on leaves or degrees.

**Theorem 2.** *Every tree with at least (Wk + 4)k nodes is A-cordial, and k-gracious when A = Z_k.*

**Corollary.** *For every abelian group A, all but finitely many trees are A-cordial.* This is [EFK, Conjecture 6.3]. (For an infinite group, number the nodes one at a time, each next to an earlier one: only finitely many elements would repeat a node number or an edge sum.)

The Corollary has also been machine-checked in the Lean proof assistant, by a different argument with much larger sizes (`lean/Cordial/Small.lean`; restated in `lean/Cordial/SecondStatement.lean`); so has the statement that for each k all but finitely many trees are k-gracious (`lean/Cordial/Gracious.lean`).

**Sizes for small k.** The size in Theorem 2 is of order k² ln k for every abelian group of order k, but its constant is large. A different finish, not given here, gives every tree with at least (2k + 2)K edges, K = max(5·10⁴k ln(32k²), 576gk ln(16gk²), 288k² ln(8k²)), where g is the number of cyclic factors of A (A = Z_{d₁} × … × Z_{d_g} with all d_i ≥ 2, so g = 1 for cyclic A and g ≤ log₂ k). This K is of order k³ ln k and **smaller for every cyclic group of order below 1359**:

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
* **Differences** (A = Z_k): the value is x(top) − x(bottom). **k-gracious:** node counts are those of 0, …, m mod k, value counts those of 1, …, m. Either colouring will do, as x ↦ m − x turns one into the other.

**Counts aimed at**, N\* for nodes and M\* for values. Sums: N\*_a ∈ {⌊n/k⌋, ⌈n/k⌉}, total n, and N\*₀ = ⌈n/k⌉. Differences: the counts of 0, …, m. In both, **M\* is N\* with 1 taken off at 0**; so σ(M\*) = σ(N\*) =: S, each N\*_a is within 1 of n/k and each M\*_a within 1 of m/k.

σ_A is the sum of all elements of A; 2σ_A = 0.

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
**Free nodes.** Let X be the bearers and the nodes with three or more neighbours in R; call a node of R *deep* if no node within distance 2 of it is in X. Leaves of R are bearers, so |X| ≤ 2b, the degrees in X add to at most 5b, and at most 12b nodes are not deep. The deep nodes lie on fewer than 2b paths of R − X. Call the colour of some leaf w₀ *top*. At least (i − 12b − 2b)/2 ≥ 3i/20 deep nodes are bottom, so greedily we find ⌈i/40⌉ + ⌈i/250⌉ of them at pairwise distance at least 5: at most 5 bottom deep nodes are within distance 4 of a chosen one, itself included, so at least 3i/100 are found, and that is enough. At ⌈i/40⌉ of these take one neighbour as a free node: the **singles** J. Each other one, m, lies on a path v – u₁ – m – u₂ – v′; make u₁, u₂ free and call the path a **gadget**. The set I of free nodes is top, independent, of degree 2, and q = |I| ≥ i/40. Delete I from R and identify the two neighbours of each single, and v, m, v′ in each gadget. The result H is a tree.

**Random numbers.** Set aside leaves E (top, with w₀, |E| ≤ k) and E′ (bottom, |E′| < k) so that the other leaves of each colour form blocks of k; let β be the number of blocks. Number H, E, E′ independently and uniformly, identified nodes alike. A free node sees one number x beside it; its **pattern** is z = x (differences) or −x (sums), and numbered y it gives *both* its edges the value y − z. Let N = N\* − ν − β and M = M\* − μ − β, where ν, μ count the numbers and values carried by H, E, E′ in T (an identified node of H counts as the two or three nodes of T it stands for): what is wanted from I. So ΣN = q, ΣM = 2q. With Δ = √(7wL) we want:
1. the patterns of the free leaves of each colour add to 0, and **(Φ)** Σl·M_l = 2(Σy·N_y − Σ_I z);
2. every element is the pattern of at least w/50 singles and at least 12 gadgets;
3. all |N_y − q/k| and |M_l − 2q/k| are at most Δ + 1.

(1) has probability at least 1/k³: the leaf conditions are linear in the numbers on the bearers, and (Φ) reads 2Σz + 2σ(ν) − σ(μ) = S + βσ_A, in which the number on w₀ has total coefficient 2 − 1 = 1. (2) fails with probability at most 2k·e^{−w/2000} (Chernoff). (3): a node of H stands for at most 3 nodes of T and H ∪ E ∪ E′ is a tree, so the counts have variance at most 3w + 6 (numbers) and w + 2 (values); by Bernstein the failure is at most 4k·e^{−L} = 1/(8k³). Hence some numbering has all three.

**A gadget** of pattern z is used with *shift* h and values l, l′: renumber m so that its pattern is z + h, and number u₁, u₂ with z + l, z + l′. The four edges get **l, l − h, l′, l′ − h** and no other edge changes.

![a gadget](../../figures/constant_B_gadget.png)

*Figure 4 (modulo 8). Changing the middle number changes two edge values and nothing else.*

Update N and M, let I′ be the free nodes still unnumbered, and put Θ = Σl·M_l − 2(Σy·N_y − Σ_{I′}z). It starts at 0, and a use changes it by 4h (differences) or 0 (sums); so it stays 0 if the shifts add to 0.

**Making every M_l even.** The set O of l with M_l odd has even size, and ΣO ∈ 2A as Θ = 0. Cut O into halves D, D′; let f₁, …, f_k list the elements outside O once, those of D twice, those of D′ never, and let a₁, …, a_k be the elements of A. Then s₀ = Σf_i − Σa_i = ΣD − ΣD′ is in 2A; let 2e = s₀. The d_i = f_i − a_i, with s₀ taken off d₁, add to 0, so by Hall some ordering p_i of A has the p_i − d_i again all of A. Use k gadgets, the i-th with shift −d_i and values p_i − d_i, a_i. They take p_i − d_i, p_i, a_i, a_i + d_i: three copies of A and the list f with f₁ replaced by f₁ − s₀. So only f₁ and f₁ − s₀ are still odd (nothing if s₀ = 0). One gadget with shift e and values f₁, f₁ − e takes f₁, f₁ − e, f₁ − e, f₁ − s₀; one with shift −e and two equal values takes pairs. The shifts add to 0 and every M_l is now even.

Put M̂ = M/2 and τ = Σy·N_y − Σ_{I′}z − Σl·M̂_l; then 2τ = −Θ = 0. A last gadget with shift τ and values 0, −τ takes 0, −τ, −τ, 0 and makes τ = 0.

For the first k uses pick patterns one at a time so that none of z + l, z + l′, z, z + h has occurred 9 times in the same role (at most 4k/9 < k are excluded). So 12 gadgets per pattern suffice, each N_y moves by at most 60 and each M_l by at most 20.

**Finish.** Now ΣN = ΣM̂ = |I′|, τ = 0, and each node of I′ needs a number y and a value l with y − l its pattern. Let s be the least of all N_y, M̂_l; s ≥ q/k − Δ − 61 > 0. Write each y N_y − s times and each l M̂_l − s times. No y occurs more than 2Δ + 122 times, no l more than 1.5Δ + 72, so by the swap lemma they pair up with no difference y − l occurring more than 3.5Δ + 196 ≤ w/50 times: each pair gets **its own single of pattern y − l**. The ks nodes left have patterns adding to −τ = 0. Cut them into s blocks of k with sum 0 (EGZ) and number each by Hall, every y once and every y − z once. That uses each number s more times and each value 2s more times, as wanted. Finally cut the free leaves of each colour into blocks of k with pattern sum 0 (EGZ) and number each block by Hall. ∎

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

**Source.** §§2, 3 and 5 were copied by program from [`smaller_B_30dec.md`](../../notes/proofs/smaller_B_30dec.md) (reader B; Proved; referee A [`smaller_A.md`](../../tools/meet/referee/smaller_A.md)). §4 is [`section4_gadget.md`](section4_gadget.md) with the six repairs of [its second reader](../../tools/meet/referee/section4_gadget_B.md) ([referee A](../../tools/meet/referee/section4_gadget_A.md)); the second reader's program ran the section on whole trees (64 of 64; the full size only for k = 2, 3). Neither check was re-run for this draft. No computation is used in the proof.

**The appendix** is new with this draft: one referee agent found no gap, no second reader. [`check/short_proof.py`](check/short_proof.py) runs its chain on 1.46 million lists (`python3 short_proof.py rest`).

**Lean.** `Cordial.conjecture_6_3` and `Cordial.all_large_trees_gracious` (acting helm's second run recorded in [`lean/STATEMENTS.md`](../../lean/STATEMENTS.md)). It does not check the lines of this draft or its sizes.

**The smaller sizes for k < 1359** are [`alltrees_B_30dec.md`](../../notes/proofs/alltrees_B_30dec.md) on [`short_B_30dec.md`](../../notes/proofs/short_B_30dec.md) (two AI readers, [deciding read](../../tools/meet/referee/cordial_deciding.md)). A journal would want that proof cited or included; including it does not fit in ten pages.

**The bounded-degree theorem** (every Δ: trees of degree at most Δ with C(Δ)·k nodes; README 46.1, [`constant_B_30dec.md`](../../notes/proofs/constant_B_30dec.md)) should be **a separate paper**: it prescribes arbitrary evenly spread counts, uses its own finish, and its size is linear in k with an astronomical constant.

**Set aside** (superseded): [`section4_cycles.md`](section4_cycles.md), the earlier §4 (Proved; W needed a second term in g, giving k² (ln k)² for general groups); [`draft_gadget_unrefereed.md`](draft_gadget_unrefereed.md) (check `check/many_inner.py`); [`draft_fallback_k5.md`](draft_fallback_k5.md).

**Before this leaves the house.** A human reader; [Ha], [H], [C], [EGZ], [O] have not been opened; a search of papers citing [EFK] and [CKW].

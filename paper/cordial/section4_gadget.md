## 4. Theorem 1, few bearers: b ≤ i/20

*Candidate replacement for §4 of [`draft.md`](draft.md). Notation and tools are those of its §§2–3. **Constant: none extra.** W = ⌈4·10⁵L⌉ suffices, so the term 400g·ln(16gk⁴) in the definition of W can be dropped (§3 does not use it). Referee A on the argument it shortens: [report](../../tools/meet/referee/section4_gadget_A.md). No second reader of this text yet.*

Now R consists mostly of long bare paths. We number R at random after setting aside some nodes of degree 2, called *free*; each of them then sees one number on both sides, so its two edges get equal values. Values that are still short an odd number of times are repaired by changing the number in the middle of a short path.

**Free nodes.** Let X be the set of bearers and of nodes with at least three neighbours in R, and call a node of R *deep* if no node within distance 2 of it is in X. Every leaf of R is a bearer, so |X| ≤ 2b and the degrees of the nodes of X add to at most 5b. Hence at most 12b ≤ 3i/5 nodes are not deep. The deep nodes lie on fewer than 2b paths of R − X, along which the colours alternate. Take any leaf w₀ of T and call its colour *top*. Then at least (2i/5 − 2b)/2 ≥ 3i/20 deep nodes are bottom. Choose bottom deep nodes greedily at pairwise distance at least 5; each choice excludes at most 5, so we get ⌈i/40⌉ + ⌈i/250⌉ of them.
* For ⌈i/40⌉ of these, take one neighbour as a free node. Call these the **singles** J.
* Each of the other ⌈i/250⌉, say m, lies on a path v – u₁ – m – u₂ – w. Make u₁ and u₂ free. This path is a **gadget**.

The set I of all free nodes is top, independent, of degree 2, and q = |I| ≥ i/40. Delete I from R and identify the two neighbours of each single, and v, m, w in each gadget. The result H is a tree whose edges are the edges of R that miss I.

**The random numbering.** Set aside leaves E (top, containing w₀, |E| ≤ k) and E′ (bottom, |E′| < k) so that the other leaves of each colour come in whole blocks of k; let β be the number of blocks. Number H, E, E′ independently and uniformly; identified nodes get the same number. A free node has a **pattern** z (z = x for differences, −x for sums, x the number beside it), and if numbered y it gives both its edges the value y − z. Let A = N\* − ν − β and B = M\* − μ − β, where ν and μ count the numbers and values on H, E, E′: **what is wanted from I.** Then ΣA = q and ΣB = 2q. We want:
1. the patterns of the free leaves of each colour add to 0, and **(Φ)** Σ_l l·B_l = 2(Σ_y y·A_y − Σ_I z);
2. every element is the pattern of at least w/50 singles and of at least 12 gadgets;
3. with Δ = √(7wL): all |A_y − q/k| ≤ Δ + 1 and all |B_l − 2q/k| ≤ Δ + 1.

*(1) has probability at least 1/k³.* The leaf conditions are linear in the numbers on the bearers. Since σ(M\*) = σ(N\*), (Φ) reads 2Σz + 2σ(ν) − σ(μ) = S + β·σ_A, where the number on w₀ enters 2σ(ν) twice and σ(μ) once: total coefficient 1.
*(2)* The patterns are independent and uniform. By Chernoff it fails with probability at most 2k·e^{−w/2000}.
*(3)* A node of H stands for at most 3 nodes of T, so a count of a number has variance at most 3w + 6, and a count of a value (H ∪ E ∪ E′ is a tree) at most w + 2. By Bernstein it fails with probability at most 4k·e^{−L} = 1/(8k³).

The failures add to less than 1/k³, so some numbering has all three. Fix it.

**Using a gadget.** Let its pattern be z. To use it with *shift* h and values l, l′, renumber m so that it shows the pattern z + h, and number u₁ with z + l and u₂ with z + l′. Its four edges get **l, l − h, l′, l′ − h**, and no other edge of T changes.

![a gadget](../../figures/constant_B_gadget.png)

*Figure. Modulo 8. Changing the middle number changes two edge values and nothing else.*

Take the numbers and values used off A and B (and give back the old number of m), let I′ be the free nodes still unnumbered, and put Θ = Σl·B_l − 2(Σy·A_y − Σ_{I′}z). At the start Θ = 0 by (Φ). One use changes Θ by 4h for differences and by 0 for sums, so it is enough that the shifts add to 0.

**Making every B_l even.** Let O = {l : B_l odd}. It has even size, and Θ = 0 gives ΣO ∈ 2A. Cut O into halves D, D′, and let f₁, …, f_k list the elements outside O once, those of D twice and those of D′ not at all. With a₁, …, a_k the elements of A, the element s₀ = Σf_i − Σa_i = ΣD − ΣD′ lies in 2A; take e with 2e = s₀. The numbers d_i = f_i − a_i, except d₁ = f₁ − a₁ − s₀, add to 0, so by Hall there is an ordering p₁, …, p_k of A with the p_i − d_i again all of A.
* Use k gadgets, the i-th with shift −d_i and values p_i − d_i and a_i. Its values are p_i − d_i, p_i, a_i, a_i + d_i. Together: three copies of A, and the list f with f₁ replaced by f₁ − s₀. So the only values still wanted an odd number of times are f₁ and f₁ − s₀ (none if s₀ = 0).
* Use one with shift e and values f₁, f₁ − e: it takes f₁, f₁ − e, f₁ − e, f₁ − s₀. Use one with shift −e and two equal values: it takes only pairs.

The shifts add to 0, so Θ = 0, and every B_l is even. Put B̂ = B/2 and τ = Σy·A_y − Σ_{I′}z − Σl·B̂_l; then 2τ = −Θ = 0. Use one last gadget with shift τ and values 0, −τ: it takes 0, −τ, −τ, 0, so all B_l stay even, and τ becomes 0.

**Which gadgets.** For the first k uses choose the pattern one gadget at a time so that none of z + l, z + l′, z, z + h has already occurred 9 times in the same role; this excludes at most 4k/9 < k patterns. So 12 gadgets of each pattern are enough, every A_y moves by at most 60 and every B_l by at most 20.

**The finish.** Now ΣA = ΣB̂ = |I′|, τ = 0, and each node of I′ needs a number y and a value v (on both edges) with y − v its pattern. Let s be the least of all A_y and B̂_v; it is at least q/k − Δ − 61 > 0. Write out the **excess** numbers (each y, A_y − s times) and the excess values (each v, B̂_v − s times). No number occurs more than 2Δ + 122 times, no value more than 1.5Δ + 72 times. By the swap lemma they can be paired so that no difference y − v occurs more than 3.5Δ + 196 ≤ w/50 times. So each pair gets **its own single of pattern y − v**, numbered y.
The nodes of I′ left number ks. Their patterns add to Σ_{I′}z − σ(A) + σ(B̂) = −τ = 0. Cut them into s blocks of k with sum 0 (EGZ) and number each by Hall: every number once, and every y − z once. So each number is used s more times and each value 2s more times, which is exactly what was wanted. Finally number the free leaves in blocks by Hall. ∎

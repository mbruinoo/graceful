## 4. Theorem 1, few bearers: b ≤ i/20

*Candidate replacement for §4 of [`draft.md`](draft.md); notation from §§2–3. **No extra constant:** W = ⌈4·10⁵L⌉ suffices and the term in g can go. [Referee A](../../tools/meet/referee/section4_gadget_A.md) on the argument; no second reader of this text.*

**Free nodes.** Let X be the bearers and the nodes with three or more neighbours in R; call a node of R *deep* if no node within distance 2 of it is in X. Leaves of R are bearers, so |X| ≤ 2b, the degrees in X add to at most 5b, and at most 12b nodes are not deep. The deep nodes lie on fewer than 2b paths of R − X. Call the colour of some leaf w₀ *top*. At least (i − 12b − 2b)/2 ≥ 3i/20 deep nodes are bottom, so greedily we find ⌈i/40⌉ + ⌈i/250⌉ of them at pairwise distance at least 5. At ⌈i/40⌉ of these take one neighbour as a free node: the **singles** J. Each other one, m, lies on a path v – u₁ – m – u₂ – w; make u₁, u₂ free and call the path a **gadget**. The set I of free nodes is top, independent, of degree 2, and q = |I| ≥ i/40. Delete I from R and identify the two neighbours of each single, and v, m, w in each gadget. The result H is a tree.

**Random numbers.** Set aside leaves E (top, with w₀, |E| ≤ k) and E′ (bottom, |E′| < k) so that the other leaves of each colour form blocks of k; let β be the number of blocks. Number H, E, E′ independently and uniformly, identified nodes alike. A free node sees one number x beside it; its **pattern** is z = x (differences) or −x (sums), and numbered y it gives *both* its edges the value y − z. Let A = N\* − ν − β and B = M\* − μ − β, where ν, μ count numbers and values on H, E, E′: what is wanted from I. So ΣA = q, ΣB = 2q. With Δ = √(7wL) we want:
1. the patterns of the free leaves of each colour add to 0, and **(Φ)** Σl·B_l = 2(Σy·A_y − Σ_I z);
2. every element is the pattern of at least w/50 singles and at least 12 gadgets;
3. all |A_y − q/k| and |B_l − 2q/k| are at most Δ + 1.

(1) has probability at least 1/k³: the leaf conditions are linear in the numbers on the bearers, and (Φ) reads 2Σz + 2σ(ν) − σ(μ) = S + βσ_A, in which the number on w₀ has total coefficient 2 − 1 = 1. (2) fails with probability at most 2k·e^{−w/2000} (Chernoff). (3): a node of H stands for at most 3 nodes of T and H ∪ E ∪ E′ is a tree, so the counts have variance at most 3w + 6 (numbers) and w + 2 (values); by Bernstein the failure is at most 4k·e^{−L} = 1/(8k³). Hence some numbering has all three.

**A gadget** of pattern z is used with *shift* h and values l, l′: renumber m so that its pattern is z + h, and number u₁, u₂ with z + l, z + l′. The four edges get **l, l − h, l′, l′ − h** and no other edge changes.

![a gadget](../../figures/constant_B_gadget.png)

*Figure (modulo 8). Changing the middle number changes two edge values and nothing else.*

Update A and B, let I′ be the free nodes still unnumbered, and put Θ = Σl·B_l − 2(Σy·A_y − Σ_{I′}z). It starts at 0, and a use changes it by 4h (differences) or 0 (sums); so it stays 0 if the shifts add to 0.

**Making every B_l even.** The set O of l with B_l odd has even size, and ΣO ∈ 2A as Θ = 0. Cut O into halves D, D′; let f₁, …, f_k list the elements outside O once, those of D twice, those of D′ never, and let a₁, …, a_k be A. Then s₀ = Σf_i − Σa_i = ΣD − ΣD′ is in 2A; let 2e = s₀. The d_i = f_i − a_i, with s₀ taken off d₁, add to 0, so by Hall some ordering p_i of A has the p_i − d_i again all of A. Use k gadgets, the i-th with shift −d_i and values p_i − d_i, a_i. They take p_i − d_i, p_i, a_i, a_i + d_i: three copies of A and the list f with f₁ replaced by f₁ − s₀. So only f₁ and f₁ − s₀ are still odd (nothing if s₀ = 0). One gadget with shift e and values f₁, f₁ − e takes f₁, f₁ − e, f₁ − e, f₁ − s₀; one with shift −e and two equal values takes pairs. The shifts add to 0 and every B_l is now even.

Put B̂ = B/2 and τ = Σy·A_y − Σ_{I′}z − Σl·B̂_l; then 2τ = −Θ = 0. A last gadget with shift τ and values 0, −τ takes 0, −τ, −τ, 0 and makes τ = 0.

For the first k uses pick patterns one at a time so that none of z + l, z + l′, z, z + h has occurred 9 times in the same role (at most 4k/9 < k are excluded). So 12 gadgets per pattern suffice, each A_y moves by at most 60 and each B_l by at most 20.

**Finish.** Now ΣA = ΣB̂ = |I′|, τ = 0, and each node of I′ needs a number y and a value v with y − v its pattern. Let s be the least of all A_y, B̂_v; s ≥ q/k − Δ − 61 > 0. Write each y A_y − s times and each v B̂_v − s times. No y occurs more than 2Δ + 122 times, no v more than 1.5Δ + 72, so by the swap lemma they pair up with no difference y − v occurring more than 3.5Δ + 196 ≤ w/50 times: each pair gets **its own single of pattern y − v**. The ks nodes left have patterns adding to −τ = 0. Cut them into s blocks of k with sum 0 (EGZ) and number each by Hall, every y once and every y − z once. That uses each number s more times and each value 2s more times, as wanted. Number the free leaves in blocks by Hall. ∎

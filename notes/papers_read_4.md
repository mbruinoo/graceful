<!-- Helper hand-back, saved verbatim by the coordinator. -->

None of the three papers has an operation that adds a single leaf at an interior label and keeps 0 on a vertex chosen in advance. Every tool they have does one of three things: it hangs the new material at label 0 or m, it blows the tree up into blocks of size n, or it moves leaves while keeping their labels. Two closure facts are proved and new to our notes:
- **Δ-closure.** If S and T are both 0-rotatable, then so is S Δ T (Chung–Hwang Thm 3).
- **Contree closure.** If a tree has a perfect matching and its contree is 0-rotatable, the tree is 0-rotatable (Broersma–Hoede Lemma 15, as Luiz–Campos–Richter use it). A special case: adding one pendant leaf at every vertex keeps 0-rotatability.

I read all three PDFs in full and wrote no files.

## A. The papers

**Luiz, Campos, Richter, "On 0-Rotatable Graceful Caterpillars", Graphs Combin. 36 (2020) 1655–1673. Confirmed:** [doi:10.1007/s00373-020-02226-0](https://doi.org/10.1007/s00373-020-02226-0). Received 11 Mar 2019; online 3 Sep 2020.
- **Thm 9:** every caterpillar of diameter 5 is 0-rotatable.
- **Thm 12:** every caterpillar of diameter 6 is 0-rotatable.
- **Thm 14:** let T be a caterpillar with diameter ≥7, and t = 2 if diam is odd, t = 4 otherwise. "If every non-leaf vertex of T has an even number, at least t, of leaf neighbours, then T is 0-rotatable."
- **Thm 16:** every caterpillar with a perfect matching is 0-rotatable.
- **Thm 21:** a leaf of K_{1,s−1} joined to a leaf of P_n, with n ≥ 3 and s ≥ ⌈n/2⌉, is 0-rotatable.

**F.R.K. Chung, F.K. Hwang, "Rotatable graceful graphs", Ars Combin. 11 (1981) 239–250. Confirmed** from the page footer.
- They call a graph *rotatable* if every vertex can take 0.
- **Thm 3:** S, T rotatable ⇒ "the tree R obtained by attaching a copy of T, at a fixed vertex of T, to every vertex of S" is rotatable.
- **Main result** (no theorem number): a *t-toe caterpillar* (every foot has t toes, head and tail kept) is rotatable.
  - The construction is in §4: n = fk+2 and k = t+1, with four cases on i mod 4 for 0 at the foot U_i.
  - In each case one number is "taken out of order and inserted somewhere else", as listed in their table.

**K.M. Koh, T. Tan, D.G. Rogers, "Two theorems on graceful trees", Discrete Math. 25 (1979) 141–148. Confirmed.** DOI [10.1016/0012-365X(79)90016-5](https://doi.org/10.1016/0012-365X(79)90016-5), inferred from the file name.
- Labels run 1..n; below I translate to 0..m with f = θ−1.
- **Thm 2:** let θ(w) = n. "If {θ(v)−1 | v∈Adj(w)} ⊆ {0} ∪ {n−θ(v) | v∈Adj(w)}", then p copies of T glued at w form a graceful tree T^p_w(n)*. Remark 2 says the condition is inherited by the new tree, so the step can be repeated.
- **Thm 3:** T(m), T(n) graceful ⇒ T(m)ΔT(n) is graceful.
- Neither theorem says anything about rotatability.

## B. Tools for putting 0 on a chosen vertex

1. **Sprouting** (Stanton–Zarnke, quoted by Chung–Hwang as Thm 1).
   - Valid when f(p) = 0: attach k leaves at p and give them labels m+1..m+k. Vertex count +k.
   - The complement then puts 0 on a new leaf.
   - Line picture: new points at the top end, each joined to label 0.
2. **Leaf ⇔ neighbour (exact; stated in Luiz §3, Lemma 8 proof).** An edge of length m can only join labels 0 and m. So T has 0 at leaf u ⇔ T−u has 0 at u's neighbour v.
3. **Stanton–Zarnke attachment** (Chung–Hwang Thm 2).
   - Take T with f(p) = 0. Attach a copy of T at p to every vertex of S except the one with the largest label.
   - Copy i gets L_i(a) = in−1−L^T(a) when d(a,z) is even, and (r+1−i)n−1−L^T(a) when it is odd.
   - The result is graceful; no claim is made about 0. Vertex count r + (r−1)n.
4. **Δ product** (Koh–Tan–Rogers Thm 3 = Chung–Hwang Thm 3's tree). Hang a copy of T(n), at v*, on every vertex w_i of T(m).
   - θ(v) = (θ′(w_i)−1)n + θ*(v) if d(v*,v) is even, and (m−θ′(w_i))n + θ*(v) if it is odd. Vertex count mn.
   - Line picture (inference): every label x of S becomes a block of n points. Copy i splits by bipartition: the even side sits in block θ′(w_i)−1, and the odd side sits in the mirror block m−θ′(w_i).
   - To put 0 at q in the copy hung at p (Chung–Hwang): take L^T(q) = 0. Take L^S(p) = 0 if d(P,Q) is even, or r−1 if odd. So both factors must be 0-rotatable, and v* can be any vertex.
5. **Gluing at w** (Koh–Tan–Rogers Thm 2). θ*(w) = p(n−1)+1. Vertices at odd distance from w get (i−1)(n−1)+θ(v); vertices at even distance get (p−i)(n−1)+θ(v).
6. **Transfers** (Hrnčiar–Haviar, as Luiz Lemma 4; Mishra–Panigrahi Lemmas 5–6; Luiz Lemma 7). Labels and vertex count are unchanged and 0 stays where it is.
   - The diameter 5 and 6 proofs start from a small "model tree" T_d(c₁,…) that already has 0 at w, then move the leaves.
   - Lemma 7 condition: (r,s,n₋₁,n₀,n₁) is *special* if (i) r ≤ s, (ii) Σnᵢ ≤ s−r, and (iii) all of n₋₁, n₀, n₁ are even, or n₋₁ and n₁ have the parity of r+s and n₀ does not.
   - Then nᵢ leaves with labels in [r,s] can move from v to wᵢ whenever f(v)+f(wᵢ) = r+s+i.
7. **Contree lift** (Broersma–Hoede, Luiz Lemma 15). If the contree T′ has f′(x) = 0 at the contracted edge uv, then T has strongly graceful labellings with f₁(u) = 0 and with f₂(v) = 0. Vertex count doubles.
8. **α-anchoring** (Rosa).
   - Lemma 3: a caterpillar has an α-labelling with 0 at an end of the spine or at its neighbour on the spine.
   - Lemma 13: Pₙ has an α-labelling with f(v) = 0 iff v is not the centre of P₅.
   - Huang–Kotzig–Rosa's 1982 "extension procedure" (cited, not in these PDFs) joins a graceful tree and an α-labelled tree at their 0-vertices.

## C. Obstructions, conjectures, verification

- **Chung–Hwang §5, "General Caterpillars are not rotatable".** Example from Duke 1969, Fig. 5: P₅ = abcde with an extra leaf at d, and 0 cannot sit at the centre c. This is the 6-vertex tree from Van Bussel; m = 5 is prime, so it has no 0-centred labelling.
- **Luiz Conjecture 1 (Bussel):** "The class 𝒟′ contains all non-0-rotatable trees."
- **Luiz Conjecture 2:** "All caterpillars with diameter at least five are 0-rotatable."
- **Verification they report:**
  - Bussel showed that every non-0-rotatable tree with at most 14 vertices is in 𝒟′.
  - "In 2016, by computer search, Anick verified Conjecture 1 for trees up to 16 edges."
  - None of the three papers ran a computation of its own.
- **Why some vertices fail in Thm 14 (Luiz):** the leaves of v₀ must already be in T′, so neither can carry |E(T)|, "it is impossible to obtain label 0 in a leaf adjacent to v₀".
- Inference: every caterpillar in 𝒟′ has diameter 4, so Conjecture 2 is consistent with Conjecture 1.

## D. The induction question

Proved statements that survive an operation:
- 0 at v in T′ ⇒ 0 at v and at k new leaves on v.
- 0 at leaf u in T ⇔ 0 at v in T−u.
- 0-rotatable is closed under Δ (Chung–Hwang Thm 3).
- A perfect-matching tree with a 0-rotatable contree is 0-rotatable. The proof of Thm 16 uses only this. Spiking is the case Δ with K₂.

Exactly what is missing (inference): suppose T−u is 0-rotatable and x ≠ v. Adding u needs the new length m, which means {f(v), f(u)} = {0, m}. So no labelling of T−u with 0 at x extends without relabelling. T−u passes on only "0 at v" and "0 at u". The papers recover 0 at the other vertices from scratch: Chung–Hwang with one label moved out of order, Luiz with model trees and transfers. A standard reduction is that it suffices to place 0 on each non-leaf v of T minus v's leaves. Nothing in these papers inserts a label in the interior, which is what our L move does.

## E. Suggestions (inference)

1. **Pinned-L tournament.** Candidate: "for every x outside the 𝒟′ bad vertex and every leaf u ≠ x, some labelling of T−u with 0 at x becomes, after one L (or D) move adding u, a labelling of T with 0 at x." Run it coarse on all trees with n ≤ 12, then on random trees with n = 50 and 100. If it survives, 0-rotatability propagates by L, which is exactly the gap in D.
2. **Edge-rotatability.** Candidate: "for every oriented edge xy, f(x) = 0 and f(y) = m"; on the line, every edge can be the bracket that spans the whole line. A leaf addition uses exactly this property. Find its exceptional class for n ≤ 14 and check whether it is 𝒟′ plus something explicit. Δ and the contree lift visibly preserve the pair (0, m), so a closure proof may be within reach.

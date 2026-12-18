<!-- Helper hand-back: reading of three author-supplied PDFs plus one theorem of Cahit 1987. -->

# Papers read, batch 5

**What was found.** One construction in these papers is our block insertion B under a restriction:

- **Koh–Tan–Rogers, "Interlaced trees", Theorem 8.** Take an *interlaced* labelling, meaning the base's colour class holds exactly the labels 1..s. Insert n₂ labels in the gap between s and s+1. Drop in a second tree as one contiguous block. Join the two trees by an edge of length n₂.
- **Theorem 7 of the same paper.** This is the "glue at a vertex" version: the new tree's base is identified with the vertex labelled s.
- **Small cases.** When the dropped-in tree is K₁, K₂, P₃ or a small star, these two theorems give special cases of our L, D, P and T. All of them sit at the interlacing gap, and the vertex labelled 1 (our 0) stays put.
- **Not ours.** Nothing in these papers adds a leaf at an arbitrary place in a general graceful labelling.

The other two papers (Koh–Rogers–Tan 1980 and Burzio–Ferrarese 1998) are *blow-up* constructions. Every label of a host tree becomes a block of n labels. They are not insertions and match none of our moves. One by-product of Burzio–Ferrarese is about a prescribed vertex: by my reading, if w carries 0 in T, then w can carry 0 in the subdivision S(T) (§2c). None of the papers mentions rotatability.

**Convention.** All papers label 1..n. Our label = their label − 1, so their "base" (the vertex labelled 1) is our vertex at 0. "Size s" means the number of vertices at even distance from the base.

---

## 1. Koh, Rogers, Tan, "Products of graceful trees", Discrete Math. 31 (1980) 279–292

The title and pages are confirmed from the scan. The scan carries no DOI. All 14 pages are legible.

### (a) Main statements

- **Setup (p. 279–280).**
  - H is a graceful tree on m vertices with χ(h_i) = i.
  - 𝒢 = {G_i} are trees with G_i rooted at x_i.
  - The *rooted product* H(𝒢) identifies x_i = h_i.
  - The *amalgamated product* ⟨𝒢⟩ identifies all the roots x_i.
- **Theorem 1 (p. 280; credited to Stanton–Zarnke).** H is graceful and either
  - (1a) the G_i are copies of one graceful G, all rooted at the same vertex of G, or
  - (1b) the G_i with i < m are copies of G rooted at the base and G_m is one vertex.

  Then H(𝒢) is graceful.
- **Definitions (p. 280–281).**
  - *Parity set* P(v): the vertices at even distance from v.
  - *Interlaced*: θ maps P(b) onto {1..p}. Equivalently, every edge is an out-edge. This is Kotzig–Rosa's α-valuation.
  - *Beau-pair* (Gyárfás–Lehel), for trees T₁, T₂ on n vertices:
    - (i) θ₁(P₁) = θ₂(P₂) as sets;
    - (ii) edges of equal weight in T₁ and T₂ are both in-edges or both out-edges.
- **Lemma A (p. 281–282).** (T₁, T₂) is a beau-pair and d ≥ c+n.
  - On T₁: θ₁ + c on P₁ and θ₁ + d off P₁.
  - On T₂: θ₂ + d on P₂ and θ₂ + c off P₂. The scan prints "v ∉ P₂" on both lines, a typo; the proof fixes which is which.
  - Then the edges carry every weight w with d−c−n < w < d−c+n except d−c.
  - *On the line:* two windows of n labels, [c+1, c+n] and [d+1, d+n]. Each tree puts one colour class in each window. The 2n−2 edges fill the 2n−1 lengths around d−c, minus d−c itself.
- **Theorem 2 (p. 282).** All n_i = n, 1 ≤ r ≤ n, and every root has φ_i(x_i) = r. If (G_i, G_{m+1−i}) is a beau-pair for i ≤ ⌊m/2⌋, then H(𝒢) is graceful.
  - Construction: φ(h_i) = r + (i−1)n.
  - On G_i: φ_i + (i−1)n on P(x_i) and φ_i + (m−i)n off it.
  - *On the line:* cut 1..mn into m windows of n labels. Host vertex h_i sits at offset r in window i. G_i splits between windows i and m+1−i. Host edges get lengths that are multiples of n.
  - It unifies Theorem 1(1a), interlaced trees of equal size [KTR LNM 748, Thm 6], and the case r = 1 [Gyárfás–Lehel, Thm 1].
- **Theorem 3 (p. 284).** As Theorem 2, but G_m is interlaced of size p. The roots are at label r for i < m and r+p for G_m, with beau-pairs (G_i, G_{m−i}). The scan's range for r reads "1 ≤ r ≤ n, n_m − p" and is partly garbled. If G_m is one vertex, this recovers Gyárfás–Lehel Thm 2.
- **Theorem 4 (p. 284–285), amalgamated product.** All n_i = n. The set S of labels next to the base is the same for every G_i, and {n−s : s ∈ S} ⊆ {0} ∪ {t−1 : t ∈ S}. With beau-pairs (G_i, G_{m+1−i}), ⟨𝒢⟩ is graceful.
  - The shared vertex g gets φ(g) = 1, so in our terms the glue vertex keeps 0.
- **§4, Theorem 5 (p. 285–286).**
  - The labelling (7) of the disjoint union 𝒢 uses every label 1..N(m). It misses only the m−1 weights Ω_i (eq. 6).
  - Let T be any tree on m vertices t_i with a vertex labelling ψ whose edges carry exactly the Ω_i. Suppose each G_j has a vertex u_j with φ(u_j) = ψ(t_j).
  - Then T(𝒢), obtained by identifying u_j = t_j, is graceful.
- **Corollaries 5a and 5b (p. 286).**
  - 5a uses the chain C_m with the zigzag labelling c₁ c_m c₂ c_{m−1} … (Fig. 3) as the host.
  - 5b lets the first and last trees have a different size n₁ = n_m = an+t when h_m is an endpoint.
- **§5 (p. 288–292).**
  - A *compatible collection* is a forest labelled with every label 1..N whose weights are 1..N−1 with exactly m−1 exceptions.
  - *Matched-pairs* generalise beau-pairs to unequal sizes (p. 289).
  - **Lemma B** (p. 290) is the matched-pair version of Lemma A.
  - **Theorem 6** (p. 290): adding a matched-pair to a compatible collection keeps it compatible.
  - **Corollary 6a** (p. 290–291).
  - **Theorem 7** (p. 291): adding an interlaced tree G₀ keeps a collection compatible.
  - **Corollary 7a** (p. 291): any collection of interlaced trees is compatible.

### (b) Comparison with our moves

**Different.** Each construction re-blocks the whole line: label λ becomes a block of n. Nothing is inserted at one point, and none of the constructions is L, D, P, T or B.

Theorem 5 and the compatible collections share one principle with the second half of our stretched-lengths rule: fix the labels, then let the connecting edges take exactly the missing lengths. There the missing lengths are supplied by the edges of a host tree that joins the components, not by new vertices. *Analogous, not the same.*

One overlap I derived (it is not stated in the paper): take Theorem 2 with m = 2 and G₁ interlaced with root in its base class. Then the line reads [G₁'s class P][G₂][G₁'s other class], with G₂ contiguous. That is our B at the interlacing gap, the same as KTR Theorem 8 below.

### (c) Prescribed 0, adding leaves, rotatability

- **Base under complement (p. 279).** The bases under θ and θ⁺ = n+1−θ are adjacent.
- **Roots at a fixed label.** Theorems 2–3 root the pieces at a prescribed *label* r. That is any vertex the labelling φ_i happens to give label r, not an arbitrary vertex.
- **Theorem 4 keeps 0 on the glue vertex.**
- Nothing on adding single leaves. No rotatability.

### (d) Open questions stated

- p. 287: the relaxation for odd m "is not always possible".
- p. 289: "It would be useful to find other cases in which a vertex labelling of the kind considered in Lemma A can be defined."
- p. 292: Theorems 6–7 "may be used in combination recursively" for further results.

No formal open problem is posed.

---

## 2. Burzio, Ferrarese, "The subdivision graph of a graceful tree is a graceful tree", Discrete Math. 181 (1998) 275–281

The title is confirmed as expected. It is a Note, [doi:10.1016/S0012-365X(97)00069-1](https://doi.org/10.1016/S0012-365X(97)00069-1) (taken from the PII printed on p. 275). All pages are legible.

### (a) Main statements

- **Δ-construction (p. 275).** Graceful T(m), T(n), and a fixed vertex v* of T(n). Glue a copy T_i(n) at each w_i by identifying v* = w_i. The result has mn vertices.
- **Theorem 1 (p. 276; = Koh–Rogers–Tan 1979, Thm 3).** For v in T_i(n):
  - θ(v) = (θ_m(w_i) − 1)n + θ_n(v) if d(v*, v) is even;
  - θ(v) = (m − θ_m(w_i))n + θ_n(v) if it is odd.

  This labelling is graceful.
- **Generalized Δ (p. 276).** Every copy of v has |θ(v⁽ⁱ⁾) − θ(v⁽ʲ⁾)| = n·θ_m(w_iw_j). So copies i and j can be joined through any corresponding pair v⁽ⁱ⁾v⁽ʲ⁾ instead of through w_iw_j.
  - Remark: this gives n^{m−1} trees for each v*.
- **Δ₊₁-construction (p. 277).**
  - Let w be the vertex with θ_m(w) = m (the maximum). Build G = (T(m) − w) Δ T(n), a forest.
  - Use θ_n, or its complement, so that the label-1 vertex v_< is at even distance from v*.
  - The missing weights are exactly n·p_k, where p_k = θ_m(ww_k).
  - Add a new vertex u, labelled (m−1)n+1, joined to v_<⁽ᵏ⁾ for each neighbour w_k of w.
- **Theorem 2 (p. 278).** θ₊₁ on T(m) Δ₊₁ T(n), with (m−1)n+1 vertices, is graceful.
- **Remarks (p. 278–279).**
  - A complement version puts a new vertex z at label 1.
  - KTR 1979 Thm 1 is the case where T(m) is a star centred at w.
  - Fig. 3(a) gets a graceful tree of order 5 from one of order 4 "non-trivially".
- **Theorem 3 (p. 279).** The subdivision S(T) of a graceful tree is graceful.
  - Proof (p. 280): take T(n) = K₂ with v* the label-1 end, apply Δ₊₁, then rewire the copies by generalized Δ.
- **Proposition 4 (p. 280).** S_n(T), with n new vertices on every edge, is graceful. The proof is "similar", with T(n) a path and v_< an end.
- **Remark (p. 280).** This fails for graphs: C₃ is graceful but C₆ is not.

### (b) Comparison with our moves

**Different.** Δ and Δ₊₁ are blow-ups and rewirings. Subdivision changes every edge at once. A single subdivision step is not our P, which hangs a new path of two vertices and subdivides nothing.

### (c) Prescribed 0, adding leaves, rotatability

- **v\* is arbitrary.** In the Δ-construction any vertex of T(n) can be the glue point.
- **The maximum-label vertex keeps the maximum.** In Δ₊₁, u replaces w (label m) and gets the top label (m−1)n+1. For subdivision (n = 2), the original vertex w that carried m carries 2m−1 in S(T). The complement remark gives the version with label 1.
- **Consequence (my inference).** If w carries 0 in some graceful labelling of T, then w carries 0 in some graceful labelling of S(T). The paper does not state this.
- Nothing on single leaves. No rotatability.

### (d) Open questions

None stated.

---

## 3. Springer LNM 748, *Combinatorial Mathematics VI* (Armidale 1978), eds. A.F. Horadam and W.D. Wallis, Springer 1979

**What the file is.** It is the *whole* proceedings volume, 219 PDF pages, not one chapter. The only graceful-tree paper in it is:

**K.M. Koh, T. Tan, D.G. Rogers, "Interlaced trees: a class of graceful trees", pp. 65–78** (PDF pp. 75–88).

The file name suggests DOI 10.1007/BFb0102678. I cannot confirm offline which chapter that DOI names. All pages of the chapter are legible.

### (a) Main statements

- **Definitions (p. 65–66).**
  - *Parity valuation*: θ maps P(b) onto {1..s}.
  - *Interlaced* = graceful + parity, which is an α-valuation with critical number s.
- **Uniform stretch (p. 66).** Let u be the vertex with θ(u) = s. Then u is adjacent to a vertex at label distance 1, so the vertices labelled s and s+1 are adjacent.
  - Put λ = θ on labels ≤ s and θ + k above s. Then "the edges carry all the weights in the range k to k+n−1", as printed.
  - On the line: every edge crosses the gap between s and s+1, so inserting labels there stretches every edge equally.
- **Symmetries (p. 66).** θ⁺ and θ′ are also interlaced, where θ′(v) = s+1−θ(v) for θ(v) ≤ s and n+s+1−θ(v) above.
- **Not every tree is interlaced (p. 67).** The tree of Fig. 2 is the example. It appears to be the spider with three legs of length 2; that identification is inferred from the drawing. Classifying interlaced trees "may be difficult" and is left open.
- **Theorem 1 (p. 67; Koh–Tan [8]).** Glue p copies of T at the base b. If {n−θ(v) : v ∈ A(b)} ⊆ {0} ∪ {θ(v)−1 : v ∈ A(b)}, the result is graceful *with base b̄*.
- **Theorem 2 (p. 68).** As Theorem 1, but for distinct interlaced trees of equal n and size, when the base-neighbour label set is the same for every tree. Base b̄*.
- **Theorems 3–4 (p. 68–70; [9]).** J is graceful on p+1 vertices with base w₀. Hang T_i at w_i by its vertex c_i with θ(c_i) = n (the maximum). The result is graceful *with base w₀*.
- **Theorems 5–6 (p. 70; [8]).** K Δ T and K Δ T*, the Δ-construction at an arbitrary vertex u. In Theorem 6 the trees are interlaced copies with θ_i*(u_i) independent of i.
- **Theorem 7 (p. 70–71).** θ₁ is interlaced and x ∈ T₁ has θ₁(x) = s₁. Identify x with the base b₂ of a graceful T₂. Then T is graceful, and it is interlaced if θ₂ is.
  - Labelling: θ₁ on P(b₁), θ₁ + n₂ − 1 off P(b₁), θ₂ + s₁ − 1 on T₂.
  - *On the line:* open n₂−1 labels just above s₁. T₂ fills s₁..s₁+n₂−1 with its base on x. The base b₁ keeps label 1.
- **Theorem 8 (p. 71).** θ₁ and θ₂ are interlaced, and u₁, u₂ satisfy one of:
  - (i) θ₁(u₁) − θ₂(u₂) = s₁ < θ₁(u₁), or
  - (ii) n₂ + θ₁(u₁) − θ₂(u₂) = s₁ ≥ θ₁(u₁).

  Join u₁ and u₂ by a new edge. Then T is graceful. It is interlaced if, in addition, θ₂(u₂) ≤ s₂ in case (i), or θ₂(u₂) > s₂ in case (ii).
  - Labelling: θ₁ on P(b₁), θ₁ + n₂ off P(b₁), θ₂ + s₁ on T₂.
  - Weights: T₂ edges take 1..n₂−1, the new edge takes n₂, and T₁ edges take n₂+1..n₁+n₂−1.
  - *On the line:* exactly our B with b = n₂, with the block opened at the interlacing gap of T₁. The base b₁ keeps label 1.
  - My reading of the proof: gracefulness uses only that T₁ is interlaced and T₂ is graceful. The interlacing of θ₂ is needed only for the "moreover" clause. The theorem itself assumes both.
- **Figs. 9–15 (p. 72–73).** Combs and paths built recursively by Theorem 8. The method of Fig. 14 gives interlaced valuations of C_n for n ≢ 1 (mod 4).
- **§4, interlacing algorithm (p. 73–77).**
  - Symmetric valuations; L * T glues T and its mirror T′ through a symmetric L.
  - An exchange algorithm swaps the subtrees under v_k and v′_k to remove a duplicated weight.
  - For L = C₃ it terminates in an interlaced valuation, because the odd δ_i strictly decrease (p. 75–77).
  - For general L it can deadlock (Fig. 19).

### (b) Comparison with our moves

These are explicit special cases. Each holds only at the interlacing gap of an interlaced old labelling, with the base kept at label 1. All are derived by me from Theorems 7–8; the paper states none of them in these terms.

| Ours | KTR LNM 748 | Relation |
|---|---|---|
| L | Thm 8 with T₂ = K₁: a leaf on the vertex labelled s₁+1 (case i) or s₁ (case ii). Also Thm 7 with T₂ = K₂: a leaf on x, labelled s₁ | special case |
| D | Thm 7 with T₂ = K₁,₂ centred at its base: two leaves on x | special case (ours allows two different old vertices) |
| P | Thm 7 with T₂ = P₃ based at an end. Also Thm 8 with T₂ = K₂ | special case |
| T | Thm 7 with T₂ = K₁,₃ centred at its base | special case (same vertex only) |
| B | **Thm 8** | special case: B restricted to an interlaced old tree, the block opened at the gap s₁ \| s₁+1, and join conditions (i)/(ii) |
| stretched-lengths rule | p. 66 λ-shift, and the proofs of Thms 7–8 | special case: the uniform stretch when every old edge crosses the gap |

### (c) Prescribed 0, adding leaves, rotatability

- **Theorems 1–4, 7 and 8 all fix the vertex at label 1.** It is b̄, w₀ or b₁ respectively.
- **Restricted answer to our sub-question.** If the labelling with 0 on v is an α-labelling, then Theorems 7–8 add a leaf, a pendant pair or a whole block while keeping 0 on v. The new material can only go on the few vertices beside the interlacing gap (labels s₁−1 to s₁+2, 1-based).
- **Where label 1 can sit.** For an interlaced tree, θ⁺ and θ′ put label 1 on the vertices labelled n and s. Composing them, θ′⁺ puts it on the vertex labelled s+1; that last step is my inference.
- No rotatability terminology.

### (d) Open questions stated

- p. 67: classify interlaced trees ("may be difficult").
- p. 73: "What is the number of interlaced or, for that matter, graceful valuations of C_n?"
- p. 77: find the number of steps r of the exchange algorithm for a given T.
- p. 77: for general L, what extra steps or restrictions guarantee the algorithm ends in an interlaced valuation, "or whether indeed this is always possible".
- p. 77: chaining copies of T and T′ "needs further detailed investigation".

---

## 4. Cahit, "Cordial graphs: a weaker version of graceful and harmonious graphs", Ars Combin. 23 (1987) 201–208, method only

In this copy the result "Every tree is cordial" is **Theorem 1** (p. 202), not Theorem 3. The proof is an induction on n that removes two vertices at the end of a longest path:

1. Take a leaf w at the end of a longest path, and its neighbour z.
2. If z has another leaf y, delete the two leaves w and y. Relabelling them 0 and 1 keeps the cordial balance. This is a removal of our D type, with both leaves on the same vertex.
3. Otherwise z has degree 2, with other neighbour u. Delete the pendant path z–w and give z and w the labels f(u) and 1−f(u). This is a removal of our P type.

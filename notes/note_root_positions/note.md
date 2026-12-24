# Which positions can the root of a tree take in an α-labelling?

*[Author line and a statement of how this note was made: left open, for the author to write.]*

*Draft, 23 December 2026.*

**Results.** Let v be a vertex of a tree T. Kotzig's depth set D(v) records which places in its colour class v can take, counted from one end, over all α-labellings of T. If every place occurs we call (T, v) *full*. We prove two kinds of statement about D(v), report one computation, and make one conjecture.

* **Composition (§2, proved).** Let (X, v) be full, with f vertices in the class of v, and let C be a tree with root c. *Theorem J:* if D(c) contains 0, …, f−1, and at most f vertices of C are at odd distance from c, then joining v to c by an edge gives a tree that is again full at v. *Corollary V:* let v have branches C₁, …, C_m with roots c₁, …, c_m, and let t_i count the vertices at odd distance from their root in C₁, …, C_{i−1}. If t_i ∈ D(c_i) for every i, then T has an α-labelling with v on 0. Both follow from Kotzig's joining rule.
* **Obstruction (§3, proved).** In every α-labelling the vertices, each weighted by its degree minus 1, balance about the middles of the two colour classes. A vertex adjacent to nearly all of the opposite class has few non-leaf neighbours.
* **Maximum degree 3 (§4, computation and conjecture).** Let v have degree 1 or 2. Then D(v) seems to be exactly what balance allows, apart from one understood failure at leaves. On 16 to 19 vertices there are 34, 10, 3 and 1 further exceptions, and on 20 and 21 there are none. We explain the one on 19 vertices by hand. We conjecture that there are none from some size on. That would answer, from that size on, a question of Brinkmann, Crevals, Mélot, Rylands and Steffen [BCMRS].

**Status words.** *Who the readers are:* the readers and referees named in this note are separate sessions of an AI model, not people. Each worked from the written text, and none of them wrote this note.

* **Proved**: a complete argument that has passed one of two routes. Either two readers checked it, or Lean accepted it, a reader compared the Lean statement with this note, and two separate programs tested it. The second route is used for Theorem J and Corollary V in the form given here.
* **Argued**: a complete argument that has not yet passed either route.
* **Classical**: due to others.
* **Observation**: found by computer, within the stated bound.
* **Conjecture**: believed, not proved.

**[Lean]** marks statements that are machine-checked in Lean 4 ([library](../../lean/README.md)). This covers the proof of the statement as written in Lean. One reader has compared those statements with this note and found them to say the same ([report](../../tools/meet/referee/lean_statements.md)). It does not cover the counts, the conjecture, the attributions, or the plain remark that every tree is built from a vertex by hanging branches.

## 1. Definitions

T is a tree on n vertices with colour classes A and B, of sizes a and b. A *graceful labelling* is a bijection φ from the vertices to {0, …, n−1} whose edge labels |φ(u) − φ(w)| are 1, …, n−1. It is an *α-labelling* (Rosa [R]) if some λ separates the ends of every edge: one end has label at most λ, the other more. The labels up to λ then fill one colour class, the *low* class.

**Positions.** The *position* p(v) is φ(v) if v is in the low class and n−1−φ(v) if not. So p maps A onto {0, …, a−1} and B onto {0, …, b−1}, and an edge uw has label n−1−p(u)−p(w). Hence an α-labelling, up to exchanging the roles of the classes, is the same thing as

> (1) a pair of bijections p: A → {0, …, a−1}, p: B → {0, …, b−1} such that the sums p(u)+p(w) over the edges uw are 0, 1, …, n−2, once each.

We use (1) as the definition throughout. A single vertex has p = 0 and no sums; it needs no convention of its own. For v in a class of size f, the *depth* of v is f−1−p(v).

**Depth sets** (Kotzig 1973 [K], p. 269; Definition 2.6 in [S]). D(v) = D_T(v) is the set of positions of v over all α-labellings of T. It lies in {0, …, f−1}. If it is the whole set, (T, v) is *full*. By the next paragraph the depths that occur are the same numbers, so either word fits the name.

**Reversal (Classical) [Lean].** Replacing p(v) by its depth, in both classes, turns a sum s into n−2−s. So (1) is preserved: D(v) is symmetric under t ↦ f−1−t, and the depths that v takes are exactly the elements of D(v).

**Rooted trees.** For a tree C with root c, far(C) is the number of vertices at even distance from c, c included; near(C) = |C| − far(C). Thus D(c) ⊆ {0, …, far(C)−1}.

## 2. Joining at the root

**Joining rule (Classical) [Lean].** Part (a) is Kotzig 1973 [K], Lemma 5 (p. 273): two graphs may be joined by an edge between vertices whose depth sets meet. It is also Koh, Tan and Rogers 1979 [KTR], Theorem 8. Part (b), where the second tree need only be graceful, is Chen, Lu and Yeh 1997 [CLY], Theorem 1. *Let X and C be disjoint trees, v a vertex of X, c a vertex of C, and T = X ∪ C + vc. Fix an α-labelling of X in which v has position t and depth d.*

*(a) If C has an α-labelling in which c has position d, then T has an α-labelling in which v has position t.*

*(b) If C has a graceful labelling in which c has label d, then T has a graceful labelling in which v has label t.*

*Proof.* Let v's class in X have f vertices and the other class f′, so t + d = f − 1.

(a) Keep all positions in X. The class of C containing c joins the class of size f′; raise its positions by f′. The other class of C joins v's class; raise its positions by f. Positions are again bijections. The sums inside X are 0, …, |X|−2. The sums inside C rise by f + f′ = |X| and become |X|, …, |X|+|C|−2. The edge vc has sum t + f′ + d = |X| − 1, the one missing value.

(b) Let v's class be low in X. Raise the labels of the high class by |C|: the edge labels of X become |C|+1, …, |C|+|X|−1. Let γ be a graceful labelling of C with γ(c) = d; its complement γ′ = |C|−1−γ is graceful too. Give each w in C the label f + γ′(w). These labels fill the gap f, …, f+|C|−1, and the edge labels of C stay 1, …, |C|−1. The edge vc has label f + |C| − 1 − d − t = |C|. ∎

**Corollary 1 (Proved) [Lean].** *Let T be X with C hung by its root c on the root v of X. If d lies in D_X(v) and in D_C(c), then D_T(v) contains far(X)−1−d and near(C)+d.*

*Proof.* By reversal X has an α-labelling in which v has depth d, so position far(X)−1−d; apply (a). The class of v in T has far(X)+near(C) vertices, so by reversal in T the position near(C)+d occurs as well. ∎

**Theorem J (Proved) [Lean].** *Let (X, v) be full, f = far(X), and let D_C(c) contain 0, 1, …, f−1. If near(C) ≤ f, then X with C hung on its root is full.*

*Proof.* Every d with 0 ≤ d ≤ f−1 lies in both depth sets. By Corollary 1, D_T(v) contains {0, …, f−1} and {near(C), …, near(C)+f−1}. As near(C) ≤ f, these cover {0, …, f+near(C)−1}, which is all of the class of v. ∎

In particular the theorem applies when both trees are full and near(C) ≤ far(X) ≤ far(C).

**Both conditions matter.** The path v₁…v₅ shows it twice. In every α-labelling v₃ has position 1 (Proposition 2 below: v₂ and v₄ balance each other, so v₃ is in the middle of its class). The labelling 0, 4, 1, 3, 2 of v₁, …, v₅ exists. Hence D(v₃) = {1} and D(v₁) = {0, 2}, out of {0, 1, 2}.
* X = one vertex, C = path on 4 vertices from an end (full): D_C ⊇ {0}, but near(C) = 2 > 1. The result is v₁…v₅ from v₁, not full.
* X = path on 3 vertices from an end (full, f = 2), C = path on 2 vertices: near(C) = 1 ≤ 2, but D_C = {0} does not contain 1. The result is v₁…v₅ from v₃, not full.

**Corollary V (Proved) [Lean].** *Let v have branches C₁, …, C_m with roots c₁, …, c_m, and put t_i = near(C₁) + … + near(C_{i−1}). Suppose*

*(i) t_i ∈ D(c_i) for every i < m, and*
*(ii) C_m has a graceful labelling in which c_m has label t_m.*

*Then T has a graceful labelling with v on 0. If moreover t_m ∈ D(c_m), it has an α-labelling with v on 0.*

*Proof.* Let T_i be v with C₁, …, C_i. We show by induction that, for i < m, T_i has an α-labelling in which v has position 0. For i = 0 this is a single vertex. The class of v in T_{i−1} has 1 + t_i vertices, so v has depth t_i there. By (i) and part (a) of the joining rule the claim passes to T_i. For i = m use part (b), or part (a) if t_m ∈ D(c_m). ∎

*Conditions on the last branch.* Corollary V has three forms, from wide to narrow, which are counted below.
* *Label form*: (i) and (ii) as stated.
* *Depth-set form*: (i), and t_m or |C_m|−1−t_m lies in D(c_m). This implies (ii), because an α-labelling in which c_m has position q gives c_m the label q or |C_m|−1−q, according to which class is taken as low.
* *Full form*: all branches are full, t_i < far(C_i) for i < m, and t_m < far(C_m) or near(C_m) ≤ t_m < |C_m|. For full branches this is the depth-set form.

**Paths, and two corrections.** For the end vertex of a path the depth set is due to Kotzig ([K], Theorem 4, pp. 275–276): it is full, except that position s is missing on 4s+1 vertices, s ≥ 1. Cattell 2007 [Cat], Theorem 2, treats every vertex of every path by joining shorter paths. In our words, the printed theorem says: for a vertex v of a path, in a class of size f, D(v) is all of {0, …, f−1}, with three exceptions:
* an end of the path on 4s+1 vertices, s ≥ 1, misses s;
* the centre of the path on 5 vertices misses 0;
* a vertex next to an end of the path on 6 vertices misses 1.

This fails at two vertices:
* the centre of the path on 5 vertices has D = {1}, so it misses 2 as well as 0;
* the centre of the path on 9 vertices has D = {0, 2, 4}, so it misses 1 and 3, and it is not among the exceptions.

A caution on the convention: [Cat], Definition 5, prints the depth counted from the far end as m − i, while the example beside it and the rest of the paper use m − 1 − i, which is the reading taken here. The two cases do not depend on it when stated in labels, as in [Cat], Corollary 1: in an α-labelling the centre of the path on 5 vertices takes only the labels 1 and 3 (the corollary allows 2), and the centre of the path on 9 vertices only 0, 2, 4, 6, 8 (the corollary allows all nine). Both lie in the range n ≤ 9 that the proof of Theorem 2 leaves to the reader, and its induction does not use them. For graceful labellings of paths the same question was settled by Flandrin, Fournier and Germa (Ars Combin. 16 (1983) 149–181), as Cattell records in a note added in proof ([Cat], p. 3176).

*By hand for the second.* Call the path v₁…v₉. The other class has only degree 2 and contributes 0 to the balance identity, so p(v₃)+p(v₅)+p(v₇) = 6. Let p(v₅) = 1. Then v₃, v₇ have positions 2 and 3, and v₁, v₉ have 0 and 4; say p(v₁) = 0. The edge with sum 0 is then v₁v₂, so p(v₂) = 0. The edge with sum 1 would be a second edge at v₁ or the edge v₅v₂, and neither exists. Position 3 follows by reversal. With these two corrections the list of exceptions is complete for all paths on at most 17 vertices (**Observation**).[^7] The related theorems of Flandrin, Fournier and Germa 1983 [FFG] on labellings of paths agree with our enumeration as they state them, with the length of a path counted in edges.

**Reach (Observation).** Of the 32,973 rooted trees on 14 vertices 25,049 are full. We say that Theorem J *gives the last step* for (T, v) if some branch C at v and the rest X = T − C satisfy its hypotheses. This holds for 836 of the 25,049 (for 810 if C must also be full with far(X) ≤ far(C)). So the theorem is a way to build infinite families, not an explanation of fullness.

Of the 4,766 rooted trees (T, v) on 12 vertices, 4,757 have a graceful labelling with v on 0. Corollary V, with the branches taken in any order and the exact sets D(c_i) and label sets given, finds 4,407 of them in the label form, 3,567 in the depth-set form and 2,389 in the full form.[^1]

## 3. Two necessary conditions

For v in a class of size f let x(v) = p(v) − (f−1)/2 be its signed distance from the middle of its class.

**Proposition 2 (balance identity; Proved) [Lean].** *In every α-labelling, Σ_v (deg v − 1) · x(v) = 0.*

*Proof.* Let p′ be the reversed positions, so p(v) − p′(v) = 2x(v). The sums over the edges are 0, …, n−2 for p and for p′ alike. Adding them over all edges counts v once per edge at v, so Σ_v deg(v) p(v) = Σ_v deg(v) p′(v). In each class p and p′ take the same values, so Σ_v p(v) = Σ_v p′(v). Subtract both, and divide by 2. ∎

Leaves drop out. Written out, the identity says that Σ_v deg(v) p(v) = 0 + 1 + … + (n−2) = (n−1)(n−2)/2, that is, that the edge labels have the right total. That is not sufficient. On the path v₁…v₅ give v₁, v₃, v₅ the positions 2, 1, 0 and v₂, v₄ the positions 0, 1. The balance is 0, but the edges have sums 2, 1, 2, 1 instead of 0, 1, 2, 3.

**Relation to earlier work.**
* *The seed is in Kotzig 1973.* The degree-weighted count of positions is used inside two proofs of [K], for paths (p. 276) and circuits (pp. 281–282), where all degrees are 1 or 2. There is no statement for trees.
* *Modulo 2* it is Theorem 1.1 of [BCMRS] ("edge parity equals vertex parity"), which generalises Theorem 3.3 of Huang, Kotzig and Rosa [HKR]. Their **parity property** is: all degrees in one class are odd, all in the other are even, and q(q−1)/2 and n(n−1)/2 have different parity, where q is the size of the odd class. A tree with this property has no α-labelling **[Lean]**. *From the identity:* modulo 2, Σ deg(v) p(v) is then the sum of the positions in the odd class, q(q−1)/2. It should be (n−1)(n−2)/2, which has the parity of n(n−1)/2, because n−1, the degree sum of the even class, is even.
* *The identity is stronger.* Take the spider with five legs of two vertices each, on 11 vertices. The middle vertices of the legs have degree 2 and fill their class, so they contribute 0. The centre contributes 4·x with x a half-integer, because its class has 6 vertices. So there is no α-labelling, while q = 6 and n = 11 give 15 and 55, both odd: the parity property does not hold.
* *Shiue and Lu* [SL] count the s shortest edges in the same way (equation (3) in the proof of their Lemma 2.3). In our terms: if deg_s counts only the edges labelled 1, …, s, then Σ_v deg_s(v)·(depth of v) = s(s−1)/2 **[Lean]**, because an edge has label 1 + the two depths. For s = n−1 this is Proposition 2. They do not state that case.
* *Huang, Kotzig and Rosa* use the exact count for one family, the double star with every edge subdivided ([HKR], Lemma 3.1, equation (1)).
* *Rosa's* parity condition [R] concerns graphs with all degrees even, so it does not apply to trees. We did not find Proposition 2 stated for general trees, in a search of moderate depth. No claim of novelty.[^2]

**Proposition 3 (a vertex adjacent to nearly all of the other class; Proved) [Lean].** *Let c be a vertex in a class of size a, let k be the number of vertices of the other class not adjacent to c, and h the number of neighbours of c that are not leaves. If T has an α-labelling, then h ≤ 2 + k + √(2k(a−1)).*

*Proof.* Let c ∈ A have position r, and let b be the size of the other class. The b−k edges at c have sums in the window r, …, r+b−1 and leave k of its values free. So the edges not at c are exactly
* r *small* edges, with sums 0, …, r−1;
* a−1−r *large* edges, with sums r+b, …, n−2;
* k *middle* edges, with sums in the window.

A small edge has its A-end below position r. A large edge has its A-end above r, since its B-end has position at most b−1. Let k₁ middle edges have their A-end below r and k₂ above, so k₁ + k₂ = k.

*Small edges.* Each of the r vertices of A below r has an edge, and that edge is small or middle. So at least r−k₁ of them carry a small edge. If r ≥ k₁, the A-ends of the small edges have positions with total at least 0 + 1 + … + (r−k₁−1). The r small sums have total r(r−1)/2. So the positions of the B-ends have total at most k₁r − k₁(k₁+1)/2 ≤ k₁r. If r < k₁, the total is at most r(r−1)/2 ≤ k₁r. Let h₁ be the number of different positions other than 0 among these B-ends. Then h₁²/2 ≤ h₁(h₁+1)/2 ≤ k₁r, so h₁ ≤ √(2k₁r).

*Large edges.* By reversal, their B-ends use at most h₂ ≤ √(2k₂(a−1−r)) different positions other than b−1.

By the Cauchy–Schwarz inequality h₁ + h₂ ≤ √(2(k₁+k₂)(r + a−1−r)) = √(2k(a−1)). A neighbour of c that is not a leaf is the B-end of a small, large or middle edge. It is therefore at position 0, at position b−1, at one of the h₁ + h₂ further positions, or an end of one of the k middle edges. ∎

For k = 0 this gives h ≤ 2. In a tree of diameter 4 the centre is adjacent to its whole opposite class, so *a tree of diameter 4 has an α-labelling exactly when it is a caterpillar* (**Classical**). Rosa stated this ([R], Theorems 2 and 3, the second without proof), and the first printed proof is [HKR], Theorem 4.1. That a tree of diameter 4 with an α-labelling is a caterpillar is also machine-checked, from Proposition 3 **[Lean]**.

For k > 0 we did not find the bound in the literature we could read (light search). It is not comparable with Theorem 2.3 of [SL]. That theorem excludes a centre with j legs of two vertices and one leg of three vertices for all j ≥ 3, where Proposition 3 needs j ≥ 6.

## 4. Maximum degree 3

From here on all degrees are at most 3 and v has degree 1 or 2. Let **Bal(v)** be the set of positions that *balance allows*: those t for which the two classes can be given positions with p(v) = t and Σ(deg−1)x = 0. Always D(v) ⊆ Bal(v). How far is this from equality?

**Lemma 4 (Proved) [Lean].** *Let v be a leaf with neighbour c, n ≥ 2. Then 0 ∈ D_T(v) if and only if 0 ∈ D_{T−v}(c).* *Credit:* for graceful labellings the statement is printed in Van Bussel 2004 (p. 194), his thesis (2000, pp. 100, 134–135) and Arnold and Vitor 2026 (Theorem 4.2); the form with places in an α-labelling is not in the 22 works read.

*Proof.* If p(v) = 0, the edge with sum 0 joins the two vertices of position 0, so it is vc and p(c) = 0. Delete v and lower all positions in its class by 1. All other sums drop by 1 and become 0, …, n−3. The converse is the joining rule with X = {v}. ∎

So a leaf v whose neighbour cannot take position 0 in T−v misses both end positions, whatever balance allows, and lengthening the path at v does not help. For example, hang a path of any length on v₃ of the path v₁…v₅, and let v be its other end: since D(v₃) = {1} in v₁…v₅, v never takes an end position. The table counts these failures and all others.

| vertices | 16 | 17 | 18 | 19 | 20 | 21 |
|---|---|---|---|---|---|---|
| pairs (T, v), up to isomorphism | 24,631 | 56,011 | 127,912 | 293,547 | 676,157 | 1,563,372 |
| D(v) ≠ Bal(v), v a leaf, exactly the two end positions missing | 41 | 41 | 41 | 41 | 41 | 41 |
| D(v) ≠ Bal(v) otherwise | 34 | 10 | 3 | **1** | 0 | 0 |

**Observation**, by two independent programs. One searches tree by tree and is exhaustive at all six sizes. The other runs through all labellings at 16 to 20 vertices; at 21 it ran through a sample of 4 % of them, and a constraint solver settled every position the sample had left open.[^3]

**The exception on 19 vertices.** Let v have two neighbours u and u′. Each of these has one further leaf and one further neighbour, w and w′. Each of w and w′ has two further neighbours, and each of those four has two leaves.

**Proposition 5 (Proved).** *Here Bal(v) = {0, 2, 4, 6, 8, 10, 12} and D(v) = {0, 4, 6, 8, 12}.*

**Lemma 6 (Proved).** *In an α-labelling of a tree on n ≥ 2 vertices let the positions 0, …, k−1 of one class be held by leaves, where k is less than the size of that class. Then the vertex at position 0 of the other class is adjacent to the vertices at positions 0, …, k.* *Credit:* the case k = 2 is inside the proof of Lemma 3.1 of Huang, Kotzig and Rosa 1982 (p. 36).

*Proof.* We show for s = 0, …, k that the edge with sum s joins position s of the first class to position 0 of the other. For s = 0 this is clear. Let it hold below s. The edge with sum s has its end in the first class at some position i ≤ s. If i < s, that vertex is a leaf whose only edge has sum i ≠ s. So i = s. ∎

*Proof of Proposition 5.* The class of v has 13 vertices: v, w, w′ and ten leaves. The other class has six vertices, all of degree 3, so it contributes 0 to the balance identity. With t = p(v) and weights 1, 2, 2 the identity reads (t−6) + 2(p(w)−6) + 2(p(w′)−6) = 0, that is, t + 2(p(w)+p(w′)) = 30. So t is even. Each even t from 0 to 12 can be completed (p(w)+p(w′) is then between 9 and 15). This is Bal(v).

*Position 2.* Now p(w) + p(w′) = 14. Both are at most 12, so both are at least 2, and position 2 is taken by v. So both are at least 3, and positions 0 and 1 hold leaves. By Lemma 6 with k = 2, one vertex is adjacent to two leaves and to v. But the neighbours of v are u and u′, and each has only one leaf. So 2 ∉ D(v), and by reversal 10 ∉ D(v).

*Positions 0, 4, 6* (and 12, 8 by reversal) occur. In the following labellings v has label 0, 4, 6; the edges are listed by label 1, …, 18.

* v = 0: 12‑13 12‑14 10‑13 11‑15 12‑17 8‑14 9‑16 5‑13 7‑16 4‑14 6‑17 3‑15 3‑16 1‑15 3‑18 2‑18 0‑17 0‑18
* v = 4: 12‑13 11‑13 12‑15 12‑16 10‑15 9‑15 7‑14 6‑14 8‑17 3‑13 5‑16 4‑16 1‑14 4‑18 2‑17 1‑17 1‑18 0‑18
* v = 6: 12‑13 12‑14 10‑13 11‑15 12‑17 8‑14 9‑16 5‑13 7‑16 4‑14 6‑17 6‑18 2‑15 3‑17 0‑15 0‑16 1‑18 0‑18 ∎[^4]

**Conjecture.** *There is an N such that the following holds for every tree T with n ≥ N vertices and maximum degree at most 3, and every vertex v of degree at most 2. If v is a leaf whose neighbour cannot take position 0 in T−v, then D(v) is Bal(v) without the two end positions of the class of v. Otherwise D(v) = Bal(v).*

We name no N. By Proposition 5 it must be at least 20. The degree bound is needed in some form. Let v have a leaf and a neighbour w, and let w have j further leaves and a further neighbour y that has one leaf. Then D(v) consists of the two end positions for every j ≥ 1, although balance allows more for j ≥ 2. This is **Proved**: the short argument is Lemma 3 of [our working notes](../../src/slots/WRITEUP.md), and two readers found no gap ([first](../../tools/meet/referee/slots_A.md), [second](../../tools/meet/referee/slots_B.md)).

**Relation to Question 6.2.1 of [BCMRS].** They ask whether, for maximum degree 3 and at least 15 vertices, a tree has no α-labelling exactly when it has the parity property. Their complete search to 36 vertices says yes in that range.

**Proposition 7 (Proved).** *Let T have maximum degree at most 3. Then the classes can be given positions with Σ(deg−1)x = 0 if and only if T does not have the parity property.*

**Corollary 8 (Argued;** one referee, no gap**).** *If the Conjecture holds from N on, then for every tree with n ≥ max(N, 8) vertices and maximum degree at most 3: T has no α-labelling exactly when it has the parity property.*

The proofs are in [question_621.md](question_621.md). In short: an exchange of two neighbours changes Σ(deg−1)x by at most 2 and reversal changes its sign, so 0 is reached unless parity forbids it. The Conjecture then gives an α-labelling as soon as some vertex of degree 2, or some leaf that is not at an end position, stands where balance allows. If all degrees are 1 or 3, n ≥ 8 makes more than four leaves. At most four vertices are at end positions, so one leaf is not.[^5]

Together with their data, a proof of the Conjecture for any N ≤ 37 would answer their question completely. The converse does not follow: their question asks whether *some* α-labelling exists, ours which positions a given vertex takes. The tree of Proposition 5 has α-labellings and is no exception to their question.

## 5. What we do not know

* **Whether Theorem J is known.** Theorem J, and Corollary V for arbitrary branches, are not found in these six papers, each read through: Kotzig 1973 [K], Rosa 1977 [R2], Huang, Kotzig and Rosa 1982 [HKR], Flandrin, Fournier and Germa 1983 [FFG], Kotzig 1984 [K2], Cattell 2007 [Cat]. We did not find them in [KTR], [CLY], [BCMRS], [SL], [R] or [RS] either.[^6] Closest are [K], which joins two graphs at one common depth and says nothing on the depth set of the result, and [Cat], which works out the depth sets for paths. [HKR] joins two trees by identifying two vertices of label 0 (Lemma 2.1, p. 32), never by an edge. The theorem takes three lines once the depth set is at hand, so it may still be written down somewhere else.
* For Corollary V we found instances of the method (one is the proof for banana trees in [CLY]; bare paths with fast-growing lengths are in Shan and Zhong, [arXiv:2605.14295](https://arxiv.org/abs/2605.14295)).
* Whether the Conjecture holds; whether anything like it holds for maximum degree 4; what happens for v of degree 3, which we did not tabulate.

## References

* [BCMRS] G. Brinkmann, S. Crevals, H. Mélot, L. Rylands, E. Steffen, α-labelings and the structure of trees with nonzero α-deficit, *DMTCS* 14:1 (2012) 159–174, [link](https://dmtcs.episciences.org/569).
* [Cat] Cattell, Graceful labellings of paths, *Discrete Math.* 307 (2007) 3161–3176.
* [CLY] Chen, Lu, Yeh, Operations of interlaced trees and graceful trees, *Southeast Asian Bull. Math.* (1997) 337–348.
* [FFG] Flandrin, Fournier, Germa, Numérotations gracieuses des chemins, *Ars Combin.* 16 (1983) 149–181.
* [HKR] C. Huang, A. Kotzig, A. Rosa, Further results on tree labellings, *Utilitas Math.* 21C (1982) 31–48.
* [K] A. Kotzig, On certain vertex-valuations of finite graphs, *Utilitas Math.* 4 (1973) 261–290.
* [K2] A. Kotzig, Recent results and open problems in graceful graphs, *Congr. Numer.* 44 (1984) 197–219.
* [KTR] K. M. Koh, T. Tan, D. G. Rogers, Interlaced trees: a class of graceful trees, in *Combinatorial Mathematics VI*, Springer LNM 748 (1979) 65–78.
* [R] A. Rosa, On certain valuations of the vertices of a graph, in *Theory of Graphs* (Rome 1966), 1967, 349–355.
* [R2] A. Rosa, Labeling snakes, *Ars Combin.* 3 (1977) 67–74.
* [RS] Rosa, Širáň, Bipartite labelings of trees and the gracesize, *J. Graph Theory* 19 (1995) 201–215.
* [S] M. Superdock, The Graceful Tree Conjecture: a class of graceful diameter-6 trees, senior thesis, Princeton 2013, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564).
* [SL] Shiue, Lu, Trees which admit no α-labelings, *Ars Combin.* 103 (2012) 453–463.

[^1]: `check/depth.cpp`: `g++ -O2 -o depth depth.cpp && ./depth 14 12` (2 seconds). Exhaustive over all α-labellings to 14 vertices and all graceful labellings to 12.
[^2]: As a check on the text, the statements of §3 and Lemma 6 were tested on all 602,057 α-labellings of trees on 2 to 14 vertices (same command, first line of output). Labellings are counted as in (1), with an ordered pair of classes and vertices of the tree not named.
[^3]: `tools/meet/referee/work_slots_B/slotsets.cpp` (`slotsets n 3`, all labellings) and `tools/meet/referee/work_slots_A/all.cpp` (`all n n 3 need`, tree by tree; then `leftovers.sh`). The sample at 21 vertices is `SAMPLE=4 slotsets 21 3`, and the solver is `finish.py`. For this note the first was run again at 16 to 20 vertices and the second at 16 to 21 (9 minutes at 21), with the same numbers.
[^4]: `python3 check/nineteen.py` lists all α-labellings of this tree by the position of v. Up to the symmetries of the tree there are 298, 0, 672, 1645, 672, 0, 298 for positions 0, 2, …, 12, and none for odd positions.
[^5]: As a check on the statement: `python3 check/parity.py 16` compares both sides for all 2,748 pairs of degree data with classes of at most 16 vertices, no disagreement. The second reader's proof and check are in `notes/proofs/backlog_23dec.md`, §7.
[^6]: Read by several readers, some from imperfect scans: `tools/meet/FINDINGS.md`, rows 181, 184, 187, 189, 190, 197, 204, 206, 212, 215, 221, and `notes/papers_read_5.md`.
[^7]: `python3 check/paths.py 13` lists every vertex of a path whose depth set is not full, to 13 vertices; to 17 vertices `tools/meet/referee/work_lean_statements/paths.cpp`. That no other positions occur at the two centres is also a Lean theorem (`path5_depth`, `path9_depth` in `lean/Graceful/Failures.lean`). The printed theorem was compared with the text of the paper (`tools/meet/FINDINGS.md`, rows 208 and 218).

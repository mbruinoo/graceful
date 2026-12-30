# Transcription, 30 Dec 2026: Grannell, Griggs, Holroyd 2001

*Modular gracious labellings of trees*, Discrete Math. 231 (2001) 199–219, [doi](https://doi.org/10.1016/S0012-365X(00)00318-6). Brief: [`briefs/2026-12-30_transcribe_gracious.md`](briefs/2026-12-30_transcribe_gracious.md). The verified copy is in the author's readable folder; nothing of the paper is here.

**Pages.** All 21 read as images (p. 199–219). A fresh helper typed statements, lists and figure labels blind from the same images: the 82 bracketed lists with a semicolon agree exactly; statements compared by eye, no difference of substance found (its doubts are in the misprints below).

**Lists tested.** Every printed labelling list and every labelled figure (Figs. 1, 3, 4, 6, 9, 10; Lemmas 8, 9, 12–14, 16–18; Theorems 2–4), 145 program checks in all: **none fails.** Where a lemma claims every choice of root labels, the printed lists do cover every choice under z → az + b. The migrating lists (Theorem 3 Case 2 for every a; Theorem 4 Case 1 for every a ≠ 0 and every b) give the claimed counts. The path example on p. 200 is as stated.

**Suspected misprints (none affects a result).**

1. p. 200: the range of g is closed with a round bracket; the graph B is then written G.
2. p. 204, proof of Lemma 5: "By Lemma 3" should be Lemma 4.
3. p. 206, proof of Lemma 6(iv): "Suppose v is a twig vertex" should be a crux vertex.
4. p. 213, Lemma 12 and its proof: doubled opening square brackets.
5. p. 214, proof of Lemma 17: "Lemmas 2" should be Lemma 2.
6. p. 214, proof of Lemma 18: "rooted 4-labellings" should be 5-labellings; "[Q[1³, Q[2]]" should be "[Q[1³], Q[2]]".

**Against [`papers_read_9_gracious.md`](papers_read_9_gracious.md).** The theorems, bounds and method are right. Two corrections:

- "They also relabel the rest's node next to each cut (Theorem 3, Case 2)": in Theorem 3 both cut nodes are renumbered (by detaching one edge further out); the same move is used again in Theorem 4, Case 1 (k = 5), where only **one** of the two cut nodes is renumbered.
- Missing: Theorem 5, if every tree is gracious then the doubled complete graph on q nodes splits cyclically into q copies of any tree with q − 1 edges; §9 also notes a gracious labelling gives a bigraceful one.

Its line "figures not viewed; labellings not re-checked" is now superseded by the above.

## El-Zanati, Kenig, Vanden Eynden 2000

*Near α-labelings of bipartite graphs*, Australas. J. Combin. 21 (2000) 275–285, [free PDF](https://ajc.maths.uq.edu.au/pdf/21/ocr-ajc-v21-p275.pdf). The verified copy is in the author's readable folder.

**Pages.** All 11 read as images. A fresh helper typed statements, formulas and figures blind from the same images; figure labels and edge lists agree, and no difference of substance was found in the text compared.

**Tested by program.** Figs. 1–4 (all ten spiders, G, H and the 24-edge product, B(5,3)): **all pass**; Fig. 3 agrees with the formulas of Lemma 1 and Theorem 8. Theorem 8's labelling is right for every m ≤ 2000, Theorem 9's for every m, n ≤ 60.

**Suspected misprints (none affects a result).**

1. p. 282: "The congruences above rule out i ∈ A" should be j ∈ A.
2. p. 282: "seen the γ(x) = 2m" should be "seen that".
3. p. 284: B(m,n) "contains S(m,2) as a subtree" should be S(3,2).
4. p. 278: "bipartions".

**Against [`papers_read_10_near_alpha.md`](papers_read_10_near_alpha.md).** Nothing wrong found. One point of wording: Theorem 8's "explicit formula" covers m ≡ 0 or 1 mod 3 (Lemma 1); m ≡ 2 is one step from m − 1, the step that note describes further down. Its "figures not viewed" is superseded. Its own measurements against the star-slicing rule were not re-run.

## Sethuraman and Murugan 2016

*Generating graceful trees from caterpillars by recursive attachment*, Electron. Notes Discrete Math. 53 (2016) 133–147, [doi](https://doi.org/10.1016/j.endm.2016.05.012). The verified copy is in the author's readable folder.

**Pages.** All 15 read as images. A fresh helper typed it blind from the same images; the edge lists of Figs. 5, 6, 9 and 10, read off the drawings twice, are identical.

**Tested by program.** Figs. 5, 6 and 10 (55 edges) are α-labellings. **Fig. 9 (195 edges) as printed is not graceful**: 63 appears twice and 66 never. With 66 at the centre of the third column, second cluster from the top, it is an α-labelling.

**A gap in the written proof of Theorem 2.2.** It numbers the tree as if it were one long caterpillar in the snake order and says the lengths, read vertex by vertex, rise monotonically. They do not: in their own Fig. 5 they step down three times, at the edges joining one copy to another. The lengths are still all different because each such edge is as long as the missing snake edge (the mirror equality (1)), which they state only later, in §3.1, to build further trees. The theorem itself stands on every case tested.

**Other slips.** p. 138, Theorem 2.2: T^{A_i} for T^{A_{i−1}}; p. 145: edge labels over 1..N, not 0..N; the exception "mod s_{i−2}" has no meaning at i = 1; p. 134: "K_{2cm+1}" with c undefined.

**Against [`papers_read_11_recursive_attachment.md`](papers_read_11_recursive_attachment.md).**

1. "Method, in our picture" presents the slide as their proof. It is our argument (their §3.1 has the equality it rests on); their proof of Theorem 2.2 does not use it.
2. "Neighbouring copies are mirror images" covers the first round. In later rounds an edge can join copies far apart in the snake (in T₁ terms, copies 4 and 7); the two ends are still mirror images about a snake joint.
3. The list of slips should add the Fig. 9 label.

The result statement, the open questions and the two slips listed there are right. Its own programs were not re-run.

## Bell and Cummins 2019

J. R. Bell, D. F. Cummins, *Graceful pairings*, Australas. J. Combin. 75(3) (2019) 343–356. The verified copy is in the author's readable folder.

**Pages.** All 14 read as images; a second AI reader typed definitions, statements, proofs and figures blind. Every edge of figures 1 to 8 (266 edges) is the same in the two readings. The first two paragraphs of the introduction and the reference list rest on one reading.

**Tested by program.**
* Figures 1, 7, 8 (the trees): graceful and gracious; figure 7 is also an α-labelling. All 60 graceful labellings of the figure 1 spider were listed: none is an α-labelling, as stated.
* Figure 2: all five graceful, gracious and compatible with the stated A = {3,4,6,7}, B = {0,1,2,5}. Figure 3: all five graceful, compatible, Z = {5,7} in each.
* Figure 4 is figure 3 put through formula (1); figure 5 is figure 4 plus P₂; both graceful where claimed.
* Figure 6 is figure 2 and P₁ put through the proof of Theorem 3.3: graceful and gracious.
* Figure 8 is Example 4.5 recomputed: 72 nodes, 13 legs of 5 edges, 3 of 2.

**Suspected misprints** (none affects a result; no gap found in the proofs as we read them).
* p.345: "every graph with k edges with a gracious labeling … 2kn+1" mixes up its letters.
* p.349: "vwᵢ ∈ E(G)" for E(Gᵢ). p.350: "(Gᵢ, θ)" for θᵢ; "f(x₂) − f(x₁)" for fᵢ; H′ is called a tree though the Gᵢ need not be.
* p.352, proof of Corollary 3.4: "apply Theorem 3.3 to C and G₁" for C′.
* p.353: "whose center vertex labeled 0" lacks "is".

**Against [the earlier note](papers_read_12_graceful_pairings.md).** Nothing in it is wrong. One thing to make plainer: "the same with all pieces joined to one new node" (Theorem 3.3) does **not** ask the pieces to agree at 0. They only need to be compatible (same two-colouring of the numbers and the same lengths with the larger number on the first colour), because each piece hangs from the new node by one edge. So for bundles that hang by one edge each, the condition is weaker than for Theorem 3.1. The note's "small slip" about the 2001 check (size 20, not 20 vertices) is confirmed.

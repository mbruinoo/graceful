# Luiz's doctoral thesis against the four caterpillar position statements (25 December 2026)

**Result.** The thesis contains none of statements (1) to (4) and nothing stronger. Its Chapter 3 is the 2020 paper of Luiz,
Campos and Richter (same theorems, other numbers): one label, the label 0, and graceful only, not α. What it adds for us is in
Chapter 4, which is not in the 2020 paper: **Theorem 4.13** (p. 106) prints the step that
[`literature_inner_25dec.md`](literature_inner_25dec.md) §2 worked out and marked "I did not find the combination printed
anywhere": the Broersma and Hoede doubling of an α-labelling of a balanced contree is again an α-labelling. The verdicts of
that file are unchanged; its §5 item 1 is closed, and its §2 gets a credit line.

Source: Atílio Gomes Luiz, *Graceful labellings and neighbour-distinguishing labellings of graphs* (Rotulações graciosas e
rotulações semifortes em grafos), doctoral thesis, Instituto de Computação, Unicamp, Campinas, 2018 (defended 21 May 2018;
supervisor C. N. Campos). **In English** (title pages and one abstract in Portuguese). **174 pages**; printed page numbers
equal the PDF page numbers. Supplied by the author of this notebook. Statuses below: everything quoted from the thesis is
**Classical** (proved there or cited there); nothing here was re-proved by us.

How it was read: whole file downloaded, text layer extracted for all 174 pages, keyword sweep over all pages
(rotatable, caterpillar, prescribed, chosen, any label, ubiquitous, game, Abrham, Anick). Read in full in the text layer:
pp. 37–39, 66–73, 87, 89–102, 105–109, 160–162. **Page images viewed** (statement numbers and hypotheses checked on the
page): pp. 37, 38, 39, 70, 71, 72, 73, 76, 80, 82, 84, 87, 92, 93, 95, 96, 97, 99, 106, 161. Not read: see §6.

The class throughout ("class C"): caterpillars with at most 3 edges at every node and no three bare spine nodes in a row.

## 1. Verdicts

| Statement | Verdict for this thesis | What the thesis has |
|---|---|---|
| (1) n ≥ 14,000: every node, every place, α | **Not found.** Partly known only as before: label 0, graceful, for the trees of the class with a perfect matching (Thm 3.7, p. 73) | one label (0), not every place; graceful (strongly graceful), α not claimed |
| (2) first spine node on place 0 or 1, last on every place q ≥ 0.26n − 3 | **Not found.** | two spine nodes placed at once only at fixed extreme places: Kotzig as quoted on p. 97; Lemma 4.10, pp. 97–99, for 14 near-path families |
| (3) last spine node on every place of its side, n ≥ 18 | **Not found.** | place 0 for a spine end or its neighbour, α, every caterpillar (Rosa: Thm 2.19, Cor. 2.20, pp. 38–39) |
| (4) every node, every place, n ≥ 16, balance condition | **Not found.** Partly known as (1) | as (1) |

Two distinctions that hold for every result in the thesis:

* **One label against all places.** Every "prescribed label" theorem of the thesis about caterpillars prescribes the single
  label 0 (0-rotatable: "for every vertex v ∈ V(T), there exists a graceful labelling f of T such that f(v) = 0", p. 37). The
  only "any vertex, any label" results are the two cited theorems for paths (Thm 3.1 Flandrin et al., Thm 3.2 Cattell, p. 71).
* **Graceful against α.** 0-rotatable is defined with graceful labellings. Theorems 3.6, 3.7, 3.10, 3.12, 3.15, 3.18, 3.19 give
  graceful labellings; none claims α. α appears with a prescribed node only in the cited results of Rosa (Thm 2.15 paths,
  Thm 2.19 and Cor. 2.20 spine ends of caterpillars). So the question left open in `literature_inner_25dec.md` §2 ("our notes
  on the paper do not record that the labellings are α") is answered for the thesis: they are not claimed to be α.

## 2. Results on prescribed labels, with pages

Chapter 2 (survey part; all cited):

* **Thm 2.15 (Rosa), p. 37.** Paths, any vertex v: an α-labelling with f(v) = 0 exists "if and only if v is not the central
  vertex of P5"; for that vertex a graceful one exists. Label 0 only; α.
* **Thm 2.16 (Chung and Hwang), p. 37.** S, T 0-rotatable ⇒ SΔT 0-rotatable. **Cor. 2.17, p. 37:** caterpillars in which every
  non-leaf vertex has the same number k of leaves. **Thm 2.18, p. 38:** caterpillars "whose non-leaf vertices all have the
  same degree". Label 0; graceful.
* **Thm 2.19 (Rosa), p. 38.** Every caterpillar, v a leaf of the spine: an α-labelling with f(v) = 0. **Cor. 2.20, p. 39:** the
  same for v "a leaf of P or … adjacent to a leaf of P". Label 0; α; two nodes at each end only.
* **Lemma 2.50 (Broersma and Hoede), pp. 67–68.** T with a perfect matching, uv a matching edge, x its contree vertex: a
  graceful f′ of the contree with f′(x) = 0 gives strongly graceful labellings of T with 0 at u and with 0 at v. Label 0; graceful.

Chapter 3, "0-rotatable graceful caterpillars" (pp. 70–89):

* **Observation (iii), p. 70.** For a tree, an α-labelling with f(v) = 0 and s the size of v's part gives α-labellings with
  f′(v) = s − 1 and f″(v) = m − s − 1 (reverse labelling). (Elementary; the same remark as in Barrientos 2025. In our words:
  place 0 gives the last place of the side, nothing in between.)
* **Thm 3.1 (Flandrin et al.), p. 71.** Paths, n ≥ 9: every vertex, every label k ∈ [0, n − 1], graceful.
  **Thm 3.2 (Cattell), p. 71.** Paths: every vertex, every label i, graceful, under one of four conditions (n even; n ≡ 5, 9
  mod 12; v in the larger part; i ≠ (n − 1)/2). As printed it speaks of graceful labellings.
* **Thm 3.3 (Van Bussel), pp. 71–72.** Diameter-4 trees with a centre of degree 2: exactly when the centre can get 0.
* **Thm 3.6, p. 73.** "Let T be a tree with a perfect matching. If the contree of T is 0-rotatable, then T is 0-rotatable."
* **Thm 3.7, p. 73.** "Every caterpillar with a perfect matching is 0-rotatable." (= Thm 16 of the 2020 paper.) Proof: Thm 3.6
  and paths. Label 0; strongly graceful; α not claimed.
* **Lemma 3.9, p. 73.** A leaf of a path or star can take any label of a shifted window S = {t, …, t + n − 1} with edge labels
  1, …, n − 1 (from Cattell). A tool; the end of a path, any label, graceful.
* **Thm 3.10, p. 73.** "Every caterpillar obtained by identifying a vertex of K2 with a central vertex of Pn is 0-rotatable."
  (A path with one leaf at the middle. Not in our notes on the 2020 paper; outside class C except at small sizes: long bare runs.)
* **Lemma 3.11, p. 75; Thm 3.12, p. 76.** A leaf of the star K1,s−1 joined to a leaf of Pn, n ≥ 3, s ≥ ⌈n/2⌉: 0-rotatable
  (= paper Thm 21).
* **Lemma 3.14, p. 80; Thm 3.15, p. 82.** "If T is a caterpillar with diameter five, then T is 0-rotatable." (= paper Thm 9.)
* **Lemmas 3.16, 3.17, pp. 82, 84; Thm 3.18, p. 87.** The same for diameter six (= paper Thm 12).
* **Thm 3.19, p. 87.** Diameter ≥ 7, t = 2 if the diameter is odd and 4 otherwise: "If every non-leaf vertex of T has an even
  number, at least t, of leaf neighbours, then T is 0-rotatable." (= paper Thm 14.) No tree of class C (it needs two or more
  leaves at every inner node, and then a node has 4 edges).

Chapter 4, "α-labellings of lobsters with Δ(G) = 3" (pp. 90–109). Existence of α-labellings; **no node is prescribed in any
theorem**, but the lemmas carry positions:

* **Thm 4.4, pp. 92, 105.** "Let G be a lobster with Δ(G) = 3 and without Y-legs. If G has at most one forbidden ending, then G
  has an α-labelling." For caterpillars this is Rosa's theorem; nothing new for class C.
* **Lemma 4.8 (Kotzig), p. 95.** The joining rule in Kotzig's π-representation (two rows of points; d→(v), d←(v) = number of
  nodes of v's own part to the left, to the right, p. 94): if d←(u) = d→(v), the two drawings joined by the edge uv are again a
  π-representation. This is our joining rule (README §39), there credited to Kotzig 1973 as well. **Lemma 4.9, p. 96:** the
  same along a chain of blocks cut from the spine.
* **Kotzig, as quoted on p. 97.** Every caterpillar with spine (v1, …, vn) has a π-representation with
  d→(v1) = d→(v2) = d←(v(n−1)) = d←(vn) = 0. In our words: both spine ends (and their neighbours) at the outermost places of
  their sides at once. One fixed place for each end, α.
* **Lemma 4.10, pp. 97–99.** Fourteen families of caterpillars with at most 3 edges per node (a path with leaves at up to three
  listed spine positions, e.g. "({4, 5, 9}, 2) with |V(T)| ≥ 15"), every size from a stated bound: a π-representation with
  d→(v3) = d←(v(n−b)) = 0; in the induction "the stronger property" that also d←(vn) = 1. Proof: small cases drawn, then a path
  of 3 nodes is joined on by Lemma 4.8. Two (three) spine nodes at fixed places 0, 0 (and 1); α. These trees have long bare
  runs, so apart from small sizes they are outside class C. **Lemma 4.11, p. 101; Lemma 4.12, pp. 101–105:** the same kind, for
  finitely many trees and for the block partition.
* **Thm 4.13, p. 106.** "Let T be a tree with a perfect matching. Then, T has a strongly-α labelling if and only if its contree
  has a balanced bipartition and an α-labelling." (strongly-α = strongly graceful and α, p. 106; balanced = the two sides
  differ by at most one, p. 92.) **Thm 4.5, Thm 4.6, Cor. 4.7, pp. 93, 108:** the consequences for trees and lobsters whose
  contree is balanced (a balanced caterpillar). Existence only.

## 3. What the thesis has beyond the 2020 paper, for caterpillars

Compared with our notes on Luiz, Campos, Richter, *On 0-rotatable graceful caterpillars*, Graphs Combin. 36 (2020)
([`papers_read_4.md`](papers_read_4.md)); the paper itself was not reopened.

1. **Chapter 3 adds no theorem.** Thesis 3.15, 3.18, 3.19, 3.7, 3.12 are the paper's Theorems 9, 12, 14, 16, 21; Conjectures
   3.4 and 3.5 are the paper's Conjectures 1 and 2. Thm 3.10 and Question 7.1 are not in our notes on the paper; whether the
   paper has them was not checked. Neither meets class C beyond small sizes or the comb.
2. **Theorem 4.13 (strongly-α).** New against the 2020 paper. It is the "α when k is even" half of the lift in
   `literature_inner_25dec.md` §2, and more: it covers odd k too (contree with sides differing by one) and proves the
   converse. So that paragraph should read: *the doubling is Broersma and Hoede 1999; that it keeps α on a balanced contree is
   Luiz 2018, Theorem 4.13*. What is still not printed, here or elsewhere searched: feeding Cattell's "every vertex, every
   place" for paths into it to get every place of every node of a perfect-matching caterpillar. The thesis does not even state
   the label-0 case in α form (Thm 3.7 is graceful only). The thesis says (p. 162) that Chapter 4 was submitted as a separate
   article; that article was not looked up.
3. **Method.** Chapter 4 proves an all-sizes statement about caterpillar-like blocks by exactly our kind of induction: carry the
   places of chosen spine nodes (d→, d← equal to 0 or 1), cut the spine into blocks, join by Kotzig's rule, small cases by
   picture. Our proofs should cite Kotzig for the rule (they do) and may cite Lemmas 4.9 and 4.10 as an earlier use of
   "blocks along the spine with prescribed end places". Difference: there the places are one fixed value per block end, chosen
   to make the chain close; ours are whole sets of places.

## 4. Conjectures and open questions in the thesis that touch ours

* **Conjecture 3.5, p. 72** (also p. 160): "Every caterpillar with diameter at least five is 0-rotatable." Stated as following
  from Van Bussel's Conjecture 3.4 (p. 72: "The class D′ contains all non-0-rotatable trees."). **Partly answered by ours:**
  statements (1) and (4) give label 0 at every node, in an α-labelling, for class C with n ≥ 14,000, and for n ≥ 16 under the
  balance condition. (Place 0 of a side is label 0 or, after the complementary labelling, again label 0; the helm should check
  that the one parity exception of (1) and (4) keeps place 0, as README §42 words it.) This is a new part of the conjecture
  except on the perfect-matching trees (Thm 3.7) and the one Chung and Hwang tree per size.
* **Question 7.1, p. 161:** "Are all caterpillars with diameter at least seven, whose all non-leaf vertices are adjacent to an
  odd number of leaves, 0-rotatable?" (The case the transfer method leaves open, pp. 89, 160.) In class C "odd" means exactly
  one leaf at every non-leaf node, which is the comb, already covered by Thm 3.7. So ours answer it only there: **no new part.**
* **Conjecture 4.2 (Brankovic et al.), p. 91; Question 4.3 (Brinkmann et al.), p. 92; Questions 7.2, 7.3, p. 161.** Existence
  of α-labellings for trees and lobsters with at most 3 edges per node. Not answered by ours (every caterpillar has an
  α-labelling). Loosely related: by README §42 two trees of our classes joined by any edge have an α-labelling; such a tree
  is in general not a lobster. Not pursued.

## 5. For the helm

* `literature_inner_25dec.md` §2: add the credit of §3 item 2 above; the sentence "I did not find the combination printed
  anywhere" stays true only for the combination with Cattell.
* `literature_inner_25dec.md` §5 item 1: closed for the thesis. Still not seen: the 2016 conference abstracts (thesis refs
  [79], [80]) and the separate article with the Chapter 4 results.
* README §42 credit paragraph: Conjecture 2 of the paper is Conjecture 3.5 of the thesis (2018), if a date matters.

## 6. Not read

* Chapters 1, 5, 6 (definitions; neighbour-distinguishing labellings, 1,2,3-Conjecture), pp. 14–26, 110–159: keyword sweep
  only; no hit for prescribed labels.
* Chapter 2 outside pp. 37–39 and 66–69 (pp. 27–36, 40–65): statement headings listed, not read.
* Proofs of Chapter 3, pp. 74–86 and 88: statements read, proofs skimmed.
* pp. 100–104: the figures of Lemma 4.10 and the case analysis of Lemma 4.12 were not checked.
* Bibliography pp. 165–172: grepped, not read. No figure was checked against its caption beyond the pages listed above.

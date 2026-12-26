# Literature search for the caterpillar position theorems (24 and 25 December 2026)

**Result.** None of the four statements, and nothing stronger, was **found in the sources searched**. Statements (1), (3) and (4) are
**partly known**, and the known part is larger than README §42 says: for every caterpillar of our class that has a perfect matching,
"every node can get 0" is already Theorem 16 of Luiz, Campos and Richter 2020, and when 4 divides n, "every node takes every place"
follows in half a page from known results (Cattell's theorem on paths and Broersma and Hoede's doubling). The number of these trees grows with n (21 words at 16 nodes, 987 at 32);
§42 names one tree per size.

Brief: [`briefs/2026-12-25_literature_inner.md`](briefs/2026-12-25_literature_inner.md). The class throughout: caterpillars with at most 3
edges per node and no three bare spine nodes in a row. "Not found" is a statement about the list in §4, no more.

How a source was read: **seen** = I opened it on 25 Dec 2026 and read the cited place. **notebook** = read earlier for this notebook
([LITERATURE.md](../LITERATURE.md)), not reopened by me. **cited by X, not seen** = as it says.

## 1. Verdicts

| Statement | Verdict | What is known |
|---|---|---|
| (1) n ≥ 14,000: every node, every place ([`inner_25dec.md`](proofs/inner_25dec.md)) | **Partly known** (a subclass follows from known results); the statement itself not found | trees with a perfect matching, §2; place 0 only, for the same trees with every even n |
| (2) first spine node on 0 or 1, last on any q ≥ 0.26n − 3 ([`aprime26_25dec.md`](proofs/aprime26_25dec.md)) | **Not found** | only for paths, which are outside the class: both ends of an α-labelled path, §3 |
| (3) last spine node on every place ([`aprime_24dec.md`](proofs/aprime_24dec.md) §8) | **Partly known** (same subclass); the statement itself not found | place 0 for every caterpillar (Rosa; Hrnčiar and Haviar); every place for the ends of paths |
| (4) two-ahead class, n ≥ 16: every node, every place ([`surplus2_25dec.md`](proofs/surplus2_25dec.md), [`wide_24dec.md`](proofs/wide_24dec.md)) | **Partly known** (same subclass, all of it inside the two-ahead class); the statement itself not found | as (1) |

No source searched states a stronger theorem that contains any of the four.

## 2. The overlap: caterpillars with a perfect matching

**Which trees.** In a caterpillar with a perfect matching each leaf is matched to its spine node, so no spine node has two leaves and
bare spine nodes come in adjacent pairs. In our class the word is a row of blocks 1 and 0 0, first and last block 1, no two blocks 0 0
together. **All of them are in the two-ahead class of statement (4)**: a whole pair 0 0 has one bare node on each side, so a stretch
can only be out of balance through the two half pairs at its ends, by at most 2 (also checked on all words of 16 to 32 nodes). Numbers of words, read
from one end: 21 at n = 16, 55 at 20, 987 at 32 (Fibonacci numbers).

**Place 0: known.** Luiz, Campos, Richter 2020, Theorem 16: every caterpillar with a perfect matching is 0-rotatable (notebook,
[`papers_read_4.md`](papers_read_4.md); the abstract, seen only in search results, says the same). Corollary 1 of statements (1) and (4) is
theirs for these trees. Our notes on the paper do not record that the labellings are α.

**Every place, when 4 divides n: follows from known results.** Contract the matching edges. For these trees the result (the *contree*) is the path on
k = n/2 nodes. Broersma and Hoede 1999 double a graceful labelling of the contree (Superdock, arXiv:1403.1564, Theorem 2.31, printed p. 14: seen).
Written for one side A of T, with f an α-labelling of the path in which the even class has the labels 0, …, a − 1, a = ⌈k/2⌉, and c = 0 or 1:

> the A-node of the pair x gets 2f(x) + c if x is even in the path, 2k − 1 − c − 2f(x) if x is odd; its partner gets 2k − 1 minus that.

* *Graceful:* an edge between the pairs x and y gets the length 2|f(x) − f(y)|, so these give all even lengths; a matching edge gets
  |2k − 1 − 2c − 4f(x)|, and these are the odd lengths 1, …, 2k − 1 once each.
* *α when k is even:* then a = k/2 and all A-nodes have labels at most k − 1.
* *Places:* for x even the A-node takes the places 2f(x) + c. By Cattell 2007 f(x) takes every value 0, …, a − 1 when k is even, except one label
  at the second node of the path of 6. With c = 0 and 1 this gives every place 0, …, k − 1. For x odd the same, from the other end. ∎

So for k even, k ≠ 6 (n divisible by 4, n ≠ 12), every node of T takes every place, with no exception, for *any* caterpillar
with at most 3 edges per node and a perfect matching, also with longer even bare runs. For n = 2k with k odd the same lift gives at most every second place.
**Status:** one writer, not refereed. **Observation:** [`src/libcheck/pm_lift.py`](../src/libcheck/pm_lift.py) builds the
lifts for all words of the class with 6 to 20 nodes: 0 lifts not graceful; at n = 8, 16, 20 no place missing; at n = 12 places 2, 3 missing at 32 nodes,
as the path of 6 predicts. I did not find the combination printed anywhere.

This does not touch the proofs. It is a credit, and a quick independent check of (1), (3), (4) on those trees.

**Other overlaps in place 0 only.** Chung and Hwang 1981 (Superdock Def. 2.14, Thm 2.15, printed p. 8: seen; paper: notebook): all inner nodes with the same
number of neighbours; in our class one tree per even size (one leaf at every inner spine node, two at each end). It has no perfect matching, so it comes on top of those above. The other theorems of Luiz, Campos, Richter do not meet our class from 16 nodes on:
Theorems 9 and 12 are diameter 5 and 6 (at most 12 nodes with 3 edges per node), Theorem 14 needs at least two leaves at every inner node, Theorem 21 is a star with a tail.

## 3. Nearest results, statement by statement

**(1) and (4), every node and every place**
* *Paths, the model result.* Cattell, Discrete Math. 307 (2007) 3161–3176, Theorem 2 (notebook, with corrections at 5 and 9 nodes); restated in Superdock Thm 2.8, printed p. 6
  (seen; one exception is converted wrongly there), and Shan and Zhong, arXiv:2605.14295, p. 3 and Lemma 2 (c), p. 4 (seen; p. 3 leaves out exceptions). Paths of 16 or more nodes have three
  bare nodes in a row, so they are outside our class.
* *Paths, graceful only.* Flandrin, Fournier, Germa 1983: any label at any node (Superdock Thm 2.4, printed p. 5: seen; paper: notebook).
* *Caterpillars, place 0.* Conjecture 2 of Luiz, Campos, Richter: all caterpillars of diameter at least 5 are 0-rotatable (notebook). Searches found no proof of it. Rofa,
  arXiv:2312.16235, p. 2 (seen) still reports it as open at the end of 2023. arXiv:2611.29448, p. 1 (seen), says in passing that caterpillars "are known to be 0-rotatable", with no
  source; that is false in general (smallest: 6 nodes, OEIS A373721, seen).
* *The survey.* Gallian, 29th edition, 6 Nov 2026 (seen, by keyword): p. 10 Cattell; p. 11 *k-ubiquitously graceful* or *k-rotatable* (every node can get the label k), Anick; p. 66 *universal α-graceful* (Makadia
  and others). No caterpillar class is given there with any of these properties. "Every node, every label" has no name of its own there.
* *Almost all trees, place 0.* Dumas, *Almost all trees are graceful*, aiXiv 2612.03218: 0 at any prescribed node, outside an exponentially small share of all trees
  (cited by Younso, hexagon 2612.01789v4, p. 2: seen; Dumas: notebook). Caterpillars are themselves such a small share, so it says nothing certain about our class.
* *Every large tree.* Younso, hexagon 2612.01789v4 (seen, pp. 1–2, 61–62; AI-developed, not checked by us): graceful for n ≥ some unstated n₀, and p. 2 says that the node on 0 is allowed to vary. No prescribed node, no α.
  Theorem 11, p. 61, prescribes one root, but the labels are spread over a range of 2³¹²·s.
* *Many bare nodes, α.* Zhang, hexagon 2612.06107v1, p. 1 (seen; not checked): a tree with few leaves for its size has an α-labelling. Younso, hexagon 2612.01478v1, Theorems 4 and 5, p. 5 (seen): α for long
  subdivisions. Existence only, and our trees have at least about n/4 leaves.

**(2), both ends of the spine**
* *Paths.* In an α-labelled path with an even number 2s of nodes the first place decides the last: end places c and s − 1 − c, each c possible (Kotzig 1973, as Lemma 5.5 of
  arXiv:1904.07646, p. 17: seen). For 2s + 1 nodes: c and s − c in the larger class, 2c ≠ s. With its own construction in Zhang, hexagon 2612.06107v1, §1.1, p. 2 (seen); as Lemma 2.4 of
  arXiv:2010.07231, p. 10 (seen), credited there to Abrham 1993.
* So on a path the two ends are tied together and there is no free range. Statement (2) says that leaves on the spine free them. Nothing on two prescribed nodes of a caterpillar with leaves was found.

**(3), the last spine node**
* Place 0 for a node of largest eccentricity, or a neighbour of one, in every caterpillar: Hrnčiar and Haviar 2001 (Superdock Thm 2.13, printed p. 7: seen; the zigzag is Rosa's 1967).
* Every place for the end of a path: Kotzig 1973, Theorem 4 (notebook). Every other place of the end of a caterpillar with leaves: not found.

**Method.** The joining rule is Kotzig 1973, Lemma 5 (notebook). Induction by cutting is in Cattell's proof, for paths. Stacking blocks and giving the depth of one end as the place of the next is also in Zhang,
p. 1 (seen). A stack of more than two pieces in which *where the extra sums go* is chosen by levels, as in our Stacking Lemma, was not found in this form, but Zhang's §1.2 is close and the proofs should not present the
idea as unusual.

## 4. What was searched

* **Our own files:** README §42, LITERATURE.md, `notes/library_check_23dec.md`, `notes/papers_read_*.md`, `src/catpos/`.
* **Opened 25 Dec, searched by keyword, cited places read:** the survey DS6 (29th edition, 859 pages); arXiv 1403.1564, 1412.6984, 2312.16235, 2611.29448, 2605.14295, 1402.0196, 2010.07231, 1904.07646, 2310.02810, 2406.09075, 2603.05662,
  1608.01577, 1210.4370, 1306.2932 (downloaded, not used), 2607.12597, math/0608513, 2301.11713; hexagon 2612.01789v4, 2612.06107v1, 2612.06295v1, 2612.01478v1, 2611.01156v1.
* **Site searches:** hexagonmath.org (caterpillar, 0-rotatable, graceful, alpha-labeling, prescribed label), OEIS (A373721, A392797, A395104 are the nearest), MathOverflow by question title
  (graceful caterpillar, 0-rotatable, alpha-labeling, graceful labeling): nothing on this question.
* **Web searches:** 15, under: prescribed vertex or label, 0-rotatable, depth set, bipartite graceful permutations, constraints on the first label, both end labels, universal α-graceful, subcubic caterpillar.
* **Not possible here:** arXiv's search interface, MathSciNet, zbMATH, Google Scholar, publishers' sites.

## 5. Not reached, most likely to change a verdict first

1. **Luiz, doctoral thesis** (Unicamp; in Portuguese, on graceful and semi-strong labellings) and the technical reports and the 2016 conference paper behind Luiz, Campos, Richter 2020. Could hold more caterpillar classes, or α-versions. Touches (1), (4).
2. **Abrham, *Existence theorems for certain types of graceful valuations of snakes***, Congr. Numer. 93 (1993) 17–22; **Abrham, Kotzig** 1990 (Congr. Numer. 72, 163–174) and 1991 (α-valuations of snakes); **Frucht, Salinas**, Ars Combin. 20-B (1985) 143–157. Prescribed ends; paths by their titles. Touches (2), (3).
3. **Barrientos, *Alpha-trees over paths and caterpillars***, Utilitas Math. 123 (2025). A search summary quotes "at least four vertices that can be labeled 0". Touches (1), (3), (4).
4. **Barrientos, Minion**, *Folding trees gracefully* (2020), *Constructing graceful graphs with caterpillars* (2016), and the 2019 paper named in README §42.
5. **McGill, Ollis**, *On the asymptotic growth of bipartite graceful permutations*, Discrete Math. 342 (2019) 793–799. Paths; ends. Touches (2).
6. **Mavronicolas, Michael**, *A substitution theorem for graceful trees and its applications*, Discrete Math. 309 (2009) 3757–3766. Method only.
7. **Suparta, Ariawan** 2020 (caterpillars built by expansion); **Anick** 2016 (notebook; its families that are not k-ubiquitously graceful should be compared once with our class).

## 6. For the helm

* README §42, credit paragraph: "overlapping in one tree per size" is right for Chung and Hwang, but Theorem 16 of Luiz, Campos, Richter covers all perfect-matching trees of the class (§2). I did not edit the README.
  [`src/catpos/THEOREM.md`](../src/catpos/THEOREM.md) ("Known before") has a slip: it gives the tree with *two* leaves at each end as the one Theorem 16 covers in the same-side class. That tree is Chung and Hwang's and has no perfect matching. Theorem 16 covers the comb, one leaf at *every* spine node, ends included. So two trees per even size are credited there, not one.
* `inner_25dec.md` says "no new literature search was made": this file is that search.
* The lift of §2 needs a second reader before it is used as more than a credit.

## 7. Added by the helm, 25 Dec 2026: Barrientos 2025, now read

Barrientos, *Alpha-trees over paths and caterpillars*, Utilitas Math. 123 (2025) 195–204
([doi:10.61091/um123-15](https://doi.org/10.61091/um123-15), open access), supplied by the author of this notebook
and read in full (text layer, 10 pages; figures not checked against page images). **Seen. No overlap with
statements (1) to (4).** It is a construction paper: Lemma 2.1 (chain of three α-trees), Lemma 2.3 (two
equivalent α-trees joined at their 0-vertices), Theorem 2.4 and Theorem 2.5 (amalgamating the 0-vertices of two
equivalent α-trees with two adjacent vertices of a path or path-like tree). Nothing prescribes the label of a
given vertex of a caterpillar. The "at least four vertices that can be labeled 0" of the search summary is the
remark in its §3 that in any α-labelling the vertices labelled 0, λ, λ + 1 and n − 1 can each be given 0 (by the
complement and the reverse labelling): general and elementary. Its caterpillars have all inner spine vertices of
the same degree r ≥ 2, so only the comb (r = 3) and the path (r = 2) meet our class. It restates Rosa 1977: every
vertex of a path can get 0 in an α-labelling except the centre of P₅. Item 3 of §5 is closed; the verdicts of §1
are unchanged.

## 8. Barrientos and Minion 2016 and 2020, read 25 Dec 2026

**Result. No overlap with statements (1), (2), (4); for (3) only place 0, which is Rosa's and was already credited in §3. The verdicts of §1 are
unchanged.** One thing gained: an open problem in the 2016 paper that statements (1) and (4) would settle in part (end of this section).
Both papers were supplied by the author of this notebook and read in full from page images (9 and 6 pages), with every labelled figure
rebuilt and checked by program; the transcriptions are in the author's "readable" folder under the names
*Barrientos Minion 2016 - Constructing graceful graphs with caterpillars.md* and *Barrientos Minion 2020 - Folding trees gracefully.md*.
**Seen.** Item 4 of §5 is closed except for the 2019 paper named in README §42.

**A. Barrientos, Minion, *Constructing graceful graphs with caterpillars*, J. Algorithms Comput. 48 (2016) 117–125** (no DOI printed).
A construction paper: a cycle together with a caterpillar, and a tree built from 2t caterpillars. Every result that says something about
the label of a particular node:

| Where | What it says | Class | Labels | Kind |
|---|---|---|---|---|
| Theorem 2.2, p. 119 (Rosa 1967) | "there exists an α-labeling of T" | every path and caterpillar | none prescribed | α |
| remark and Figure 1, p. 119 | "the label 0 can be assigned to any of the four vertices highlighted": an end leaf and its neighbour, at each end of a longest path | every caterpillar | 0 only | α |
| definition of the families 𝒢_i, pp. 120–121 | the node "labeled a − m − 1 is adjacent to a leaf" (for cycles C_{4m−1}, C_{4m}); the nodes labelled a − m and a − 2 (for C_{4m+1}, C_{4m+2}) | caterpillars, **with Rosa's labelling fixed** | a condition on the tree, not a result that a node can be moved to a label | α |
| proof of Theorem 4.1, p. 122 | with 0 on one end u_i of a longest path, the glued node x_i "has label \|A\| − 1" and its pendant neighbour n + \|A\| | caterpillars glued from two with \|A\| = \|B\| + 1 and both ends in A | forced by Rosa's zigzag: the far end of the first half sits on the last place of its side | α |

Nothing else. No node is moved off the zigzag anywhere in the paper.

**B. Barrientos, Minion, *Folding trees gracefully*, AKCE Int. J. Graphs Comb. 17:3 (2020) 796–800,
[doi:10.1016/j.akcej.2019.10.001](https://doi.org/10.1016/j.akcej.2019.10.001)** (open access). Gluing copies of an α-tree along whole runs
of equal labels (Theorems 1 to 3, Proposition 1), then one family of trees (Proposition 2: four caterpillars of the same size joined to a
centre).

| Where | What it says | Class | Labels | Kind |
|---|---|---|---|---|
| p. 796 | if 0 is in A "then its boundary value is λ = a − 1" | every α-tree | bookkeeping | α |
| proof of Theorem 3, p. 798 | analogous trees have α-labellings with 0 in A and in A′ | α-trees with classes of the same sizes | the **side** of 0, no node | α |
| proof of Proposition 2, p. 799 | for a node v_i of eccentricity 2k in the larger class (an end leaf, or the neighbour of an end leaf) there is an α-labelling with "f_i(v_i) = 2m", the largest label; credited to Rosa | caterpillars of size 2m with \|A\| = m = \|B\| − 1 and diameter 2k or 2k + 1 | the largest label (place 0 after the complement) | α |
| same proof | the star K_{1,t} with 0 at its centre | stars | 0 | α |
| remark, p. 800 | the caterpillars "can be replaced by α-trees for which there exist α-labelings that place the label 0 on vertices u_i satisfying the same conditions" | any α-tree | 0 at an end-like node, as a hypothesis | α |

**Verdict per statement, both papers together.**

| Statement | Verdict | Why |
|---|---|---|
| (1) n ≥ 14,000, every node, every place | **Not found in these papers** | only the label 0 (or the largest label), and only for the four end nodes of Rosa's zigzag |
| (2) first spine node on 0 or 1, last on every q ≥ 0.26n − 3 | **Not found in these papers** | the proof of Theorem 4.1 (2016) uses one pair only: one end on 0, the other end on the last place of its side, as the zigzag forces |
| (3) last spine node on every place of its side | **Partly known: place 0 only** (2016 p. 119; 2020 p. 799), which is Rosa 1967, as recorded in §3 | no other place of an end node appears |
| (4) every node, every place, n ≥ 16 with the balance condition | **Not found in these papers** | as (1) |

Neither paper has a result on an inner node of a caterpillar, a result on a place other than the first or last of a side, or a class of
caterpillars defined by leaves per spine node. Neither states a conjecture about which nodes can get which labels.

**Open questions in these papers that our statements touch.**

1. *2016, p. 122:* "it is an open problem to determine the gracefulness of C_r ∪ G_n for all the caterpillars that are not in these
   families." The proof of their Theorem 3.1 uses Rosa's labelling only through one fact: the smaller tree G − v (v a leaf at u) has an
   α-labelling in which u is on place a − m − 1 of the small side, a the size of that side. With any such α-labelling the same
   construction goes through. So statements (1) and (4), applied to G − v, would give: **for a caterpillar G of our class with a leaf v at
   a spine node u such that G − v is still in the class and large enough, and every m from 1 to a − 1, the union C_{4m−1} ∪ G is graceful and
   C_{4m} ∪ G has an α-labelling** (the parity exception aside), with no condition on where the leaf is. **Status: Conjecture** in the sense of this
   notebook: a half-page derivation by one writer, not refereed, no program run. What was checked by program is only their own theorem:
   27,320 random Rosa-labelled caterpillars meeting their hypothesis, 0 failures, with the boundary value corrected to 2m + a − 1
   (the paper prints 2m + a − 2). For cycles C_{4m+1} and C_{4m+2} their construction needs two nodes on two prescribed places at once
   (a − m and a − 2), which our statements do not give.
2. *2020, p. 800:* "Is it possible to extend this result to trees T such that T – r result in any number of caterpillars of equal size and
   similar diameters?" Not answered by our statements. Their proof for four caterpillars needs each caterpillar's attaching node on the
   first or last place of its side, which Rosa already gives; the obstacle for more caterpillars is fitting the label blocks together, not
   placing a node. Statements (2) and (3) widen the choice of attaching node and place and could be tried on it; nothing was tried.

**Misprints found while reading** (details in the transcriptions): 2016, the missing labels of the cycle for m ≡ 2 (mod 4) should be
(3m + 2)/4 and m; λ = 2m + a − 2 should be 2m + a − 1; Figure 2 prints the label 12 twice and its caterpillar is not in the family it
illustrates. 2020, the boundary value in Theorem 1 should be m⌊t/2⌋ + λ; Figure 2 prints 43 for 48; the parameters given for Figure 4
are those of Figure 5.

## 9. McGill and Ollis 2019, read 25 Dec 2026

**Result. No overlap with statements (1) to (4). On which end labels a path can have, the paper proves nothing of its own and points to
Abrham and Kotzig 1990; the verdicts of §1 are unchanged.** One thing gained for the method: a finite-state description of the
α-labellings of a path with a given end label (their "type digraph"), which is the nearest thing in the literature to a transfer matrix
for end labels and is stated for paths only.
McGill, Ollis, *On the asymptotic growth of bipartite graceful permutations*, Discrete Math. 342 (2019) 793–799,
[doi:10.1016/j.disc.2018.10.046](https://doi.org/10.1016/j.disc.2018.10.046). Supplied by the author of this notebook and read in full from
page images (7 pages); the transcription is in the author's "readable" folder under the name
*McGill Ollis 2019 - On the asymptotic growth of bipartite graceful permutations.md*. **Seen.** Item 5 of §5 is closed.

**What the paper is.** A counting paper. A *bipartite graceful permutation* is an α-labelling of the path on n nodes read along the
path; B(n; a) is the number of them whose first node has the label a ("α-labelings of paths with n vertices that have a as a pendant
label", abstract), B(n; a, b) the number with first label a and last label b. Main result, Theorem 3.3, p. 796 with Table 1, p. 797: for
each a ≤ 14, B(n; a) = Θ(λⁿ) with λ from 1.395 (a = 1) to 3.461 (a = 14); computer-assisted ("obtained by computation, as are all future
graphs/matrices", p. 796). The rest is applications (Theorems 3.4, 4.1 to 4.3).

**Everything it says about which end labels occur.**

| Where | What it says | Kind |
|---|---|---|
| Theorem 2.2, p. 795, credited to Abrham and Kotzig 1990 | "B(n; 0) = 1": with 0 at an end the α-labelling is the zigzag 0, n − 1, 1, n − 2, … (and also G(n; 0) = 1) | proved in four lines |
| Theorem 3.3, p. 796 | B(n; a) = Θ(λⁿ) for each fixed a from 1 to 14, so for these a and all large n the label a occurs at an end. Existence for all large n is implicit only; no threshold, no statement for a growing with n, and the Θ cannot be literal for every n (next row) | computer-assisted |
| p. 796, one sentence | the two-way count of the sum of the edge lengths "was used [1] to give constraints on the possible endpoints of a bipartite graceful permutation" | a pointer to Abrham and Kotzig 1990; the constraints are not stated |
| Lemma 1.2, p. 794 (from Adamaszek 2006 and Aldred, Širáň, Širáň 2003) | uses B(2m; a, a + m) only: for 2m nodes the two end labels a and a + m | the forced pair is used, not stated as a fact |

Nothing else: no theorem on the set of possible end labels, nothing on both ends beyond the pair (a, a + m), nothing on an inner node,
nothing on any tree other than a path. The exceptions are not mentioned: by our own count (below) B(n; a) = 0 when n = 4a + 1, so
B(5; 1) = 0, B(9; 2) = 0, and so on.

**Our own enumeration, made while checking the transcription** (`bf.cpp` in the scratch directory of this unit; plain backtracking; not
committed). **Observation**, all 178 pairs with 2 ≤ n ≤ 19, 0 ≤ a ≤ 14 (n = 19 to a = 13): the first label decides the last. For n = 2s
the other end has a + s (or a − s); for n = 2s + 1 it has s − a when a ≤ s is in the class of s + 1 nodes (or 3s − a from the other
side), and there is no α-labelling at all when 2a = s. In places within the class this is exactly the statement of §3: end places c and
s − 1 − c for 2s nodes, c and s − c with 2c ≠ s for 2s + 1 nodes. So the Kotzig 1973 / Abrham 1993 credit in §3 stands, and
**Abrham and Kotzig, Congr. Numer. 72 (1990) 163–174, should be added to it as the source this paper names for the end constraints**
(cited by McGill and Ollis, not seen; it is in item 2 of §5).

**The structural lemma, and whether it would carry to caterpillars.** Theorem 3.2, p. 795: "The type of N uniquely determines the types
of the children of N." The set-up (pp. 794–796): build the labelling by placing the edge lengths n − 1, n − 2, … in turn, with n left as
a variable, so that every label is "small" (i) or "large" (n − i); a state is a set of pieces of path. Its *type* records the fixed end
label, the two end labels of every other piece measured from the free end y of the piece that holds a, and the positions of the unused
labels below the largest small label used and above the smallest large label used. The proof that this is enough computes the sum of the
lengths placed so far in two ways; because inner nodes of a piece count twice and end nodes once, y comes out linear in the step number.
The types then form a digraph whose adjacency matrix counts the labellings (10 types for a = 1, 1,109,978 for a = 14); finiteness is
found by computation for a ≤ 14 and "possibly always".
* *For caterpillars:* not in the paper. The idea of placing lengths longest first with n as a variable and keeping only the pattern of
  unused labels near the two fronts is the same as our growth placements and runs (README §9–11), there used for counting. The two-way
  sum would need each node counted with its number of edges, which for a caterpillar with a fixed periodic pattern of leaves is still
  linear in the step; for a general caterpillar the state would also have to carry which spine node is where. **Conjecture** at most:
  nothing was tried.
* *For statement (2):* the method fixes one end label and counts; the other end is whatever the count leaves, and on a path it is
  forced. It gives no handle on a free range for the second end.

**Verdict per statement.**

| Statement | Verdict | Why |
|---|---|---|
| (1) n ≥ 14,000, every node, every place | **Not found in this paper** | paths only, ends only |
| (2) first spine node on 0 or 1, last on every q ≥ 0.26n − 3 | **Not found in this paper** | for paths it only uses the forced pair (a, a + m), which is the known result of §3 |
| (3) last spine node on every place of its side | **Not found in this paper**; for the end of a *path* **partly known** here in a weaker form: each fixed label a ≤ 14 occurs at an end for all large n, with counts | paths are outside our class from 16 nodes on; Kotzig 1973, Theorem 4 already gives every place |
| (4) every node, every place, n ≥ 16 with the balance condition | **Not found in this paper** | as (1) |
| path end labels (the credits in §3) | **Known, and not from this paper**: it cites Abrham and Kotzig 1990 for the constraints and for B(n; 0) = 1 | add that paper to the credit; Cattell 2007 is not cited by it |

**Checks made on the paper** (details in the transcription): the printed 10 × 10 matrix for a = 1 has the printed characteristic
equation and largest eigenvalue 1.39534; the sum of the last two entries of its p-th power applied to the first unit vector equals our
B(p + 2; 1) for p = 1 to 17 (the paper says "length n" for the n-th power: off by 2, harmless). Table 1 for a ≥ 2 was not recomputed.
Misprints: the type of the starting node on p. 797 should have −a for "1 − a"; on p. 796 the signs of |P| and |Q| in m₁ and m₂ are
exchanged; on p. 798 G(n − a − 2; a) should be G(n − a − 1; a).

**Correction to §9 by the second reader (26 Dec 2026).** "The first end label decides the last" is not true when
n = 2a + 1: both 0 and n − 1 then occur at the other end (for example (2,1,3,0,4) and (2,3,1,4,0)); 9 of the 178
pairs checked. The formula for the possible last labels holds in all 178. The agreement of the matrix recurrence
with brute force is for p = 2..17 (not p = 1): the paper's digraph covers all permutations starting with a only
for n ≥ 2a + 2. Table 1 was rebuilt independently for a = 1..6 and agrees.

## 10. Luiz, Campos and Richter 2020, the paper itself, read 26 Dec 2026

**Result. No overlap beyond what §2 already credits; the verdicts of §1 are unchanged.** The paper prescribes one label only, the
label 0, and its labellings are graceful, not α: 0-rotatable is defined by "there exists a graceful labelling f of T such that
f(v) = 0" (abstract and p. 1656). The question left open in §2 ("our notes on the paper do not record that the labellings are α")
is now answered for the paper as it was for the thesis: α is not claimed anywhere for a caterpillar with a prescribed node, except
in the two cited results of Rosa. Compared with the thesis, the paper adds no theorem and drops one.
Luiz, Campos, Richter, *On 0-Rotatable Graceful Caterpillars*, Graphs Combin. 36 (2020) 1655–1673,
[doi:10.1007/s00373-020-02226-0](https://doi.org/10.1007/s00373-020-02226-0). Supplied by the author of this notebook and read in
full from page images (19 pages and one distributor's page); the transcription is in the author's "readable" folder under the name
*Luiz Campos Richter 2020 - On 0-rotatable graceful caterpillars.md* (first reading; the reader is an AI model). **Seen.** Everything
quoted is **Classical** (proved or cited there); nothing was re-proved by us, but all 22 drawings were rebuilt and checked by program
(5 numbered ones; 17 schemes with m open, 575 instances; all graceful) and the twelve set formulas of Lemma 7 on 5,460 cases.

**(1), (2) Every statement about which label a node can receive.**

| Where | Printed wording (short) | Class | Labels prescribed | Kind |
|---|---|---|---|---|
| Conjecture 1, p. 1656 (Bussel) | "The class 𝒟′ contains all non-0-rotatable trees." | all trees | 0 | graceful |
| Conjecture 2, p. 1657 | "All caterpillars with diameter at least five are 0-rotatable." | caterpillars, diameter ≥ 5 | 0 | graceful |
| Lemma 3, p. 1657 (Rosa 1967) | v "a leaf of P or … adjacent to a leaf of P. Then, T has an α-labelling f such that f(v) = 0" | every caterpillar, spine P; four nodes | 0 | **α** |
| p. 1659, plan of §3 | f "assigns label 0 to v and label \|E(T)\| to any leaf u ∈ V(T) adjacent to v", then the complement | a non-leaf node and one leaf at it | 0 and the largest, at two adjacent nodes | graceful |
| Lemma 8, p. 1661 | w "a central vertex or a leaf neighbour of a central vertex … f(w) = 0" | caterpillars of diameter 5 | 0 | graceful |
| **Theorem 9**, p. 1663 | "Every caterpillar with diameter five is 0-rotatable." | diameter 5 | 0 | graceful |
| Lemmas 10, 11, pp. 1663–1664 | the same for the central node, for u_2, u_4, and for leaves at them | diameter 6 | 0 | graceful |
| **Theorem 12**, p. 1667 | "Every caterpillar with diameter six is 0-rotatable." | diameter 6 | 0 | graceful |
| Lemma 13, p. 1667 (Rosa 1977) | an α-labelling of P_n with f(v) = 0 "if and only if v is not the central vertex of P_5"; for that node a graceful one | paths | 0 | **α** |
| **Theorem 14**, p. 1667 | diameter at least 7, t = 2 for odd diameter and 4 otherwise: "If every non-leaf vertex of T has an even number, at least t, of leaf neighbours, then T is 0-rotatable." | as stated | 0 | graceful (an α-labelling of an auxiliary tree is used inside the proof, then destroyed by transfers) |
| Lemma 15, p. 1669 (Broersma and Hoede) | contree labelled with f′(x) = 0 gives strongly graceful f_1, f_2 with "f_1(u) = 0 and f_1(v) = \|E(T)\|" and the reverse | trees with a perfect matching | 0 and the largest, on a matching edge | graceful (strongly graceful) |
| **Theorem 16**, p. 1670 | "Every caterpillar with a perfect matching is 0-rotatable." | as stated | 0 | graceful (strongly graceful); α not claimed |
| Lemma 17, p. 1670 (Cattell) | P_n, any v: "a graceful labelling of P_n in which v has label i, 0 ≤ i ≤ n − 1", under one of four conditions (n even; n ≡ 5 or 9 mod 12; v in the larger part; i ≠ (n − 1)/2) | paths | **every label** | graceful as printed |
| Lemma 18, p. 1670 | v a leaf of a path or a star, S = {t, …, t + n − 1}: "for each i ∈ S" a labelling into S with f(v) = i and edge labels 1, …, n − 1 | a leaf of a path or star | **every label** of the window | graceful (shifted) |
| Lemma 20, p. 1670 | an α-labelling gives the labels 0, …, \|A\| − 1 to one part | trees with an α-labelling | none | α, bookkeeping |
| **Theorem 21**, p. 1670 | a leaf of K_{1,s−1} linked to a leaf of P_n: "If n ≥ 3 and s ≥ ⌈n/2⌉, then T is 0-rotatable." | as stated | 0 | graceful |
| end of the proof of Theorem 14, p. 1669 | why even diameter needs 4 leaves: "it is impossible to obtain label 0 in a leaf adjacent to v_0 by applying the complementary labelling" | a limit of the method, not of the trees | 0 | graceful |

Nothing else. No statement gives a node of a caterpillar with leaves any label other than 0 (or the largest label, at a neighbour of
the node on 0). "Every label" occurs only for paths (Lemma 17, cited) and for a leaf of a path or star (Lemma 18, a tool). No
statement is about two prescribed nodes, and none is about the place of a node within its side.

**(3) Differences from the thesis as recorded in [`literature_luiz_thesis_25dec.md`](literature_luiz_thesis_25dec.md).**

* *Same theorems, renumbered:* thesis 3.15, 3.18, 3.19, 3.7, 3.12 are the paper's Theorems 9, 12, 14, 16, 21, with the wording our
  thesis notes quote; Conjectures 3.4, 3.5 are Conjectures 1, 2. Cited results: thesis Theorem 2.19 with Corollary 2.20 is Lemma 3;
  Theorem 2.15 is Lemma 13; Lemma 2.50 is Lemma 15; Theorem 3.2 is Lemma 17 (same four conditions); Lemma 3.9 is Lemma 18.
* *Dropped:* thesis **Theorem 3.10** (K_2 identified with a central node of P_n) is not in the paper. Thesis Theorem 3.6 ("If the
  contree of T is 0-rotatable, then T is 0-rotatable") is not stated; the paper goes from Lemma 15 straight to Theorem 16. Flandrin,
  Fournier and Germa (thesis Theorem 3.1) are not cited. The remark that the reverse of an α-labelling moves place 0 to the last
  place of the side (thesis observation (iii)) is not there. Chung and Hwang's Δ theorem is reduced to one sentence. Nothing of
  thesis Chapter 4 (Kotzig's joining rule, Lemma 4.10, the strongly-α Theorem 4.13) is in the paper; Kotzig 1973 is not cited.
* *Weakened to prose:* Van Bussel's characterisation (thesis Theorem 3.3) is described in words on p. 1656, not stated. Thesis
  Question 7.1 (odd number of leaves, diameter at least seven) appears only as a sentence of §6: "A natural extension of this work
  would be to consider caterpillars in which non-leaf vertices are adjacent to an odd number of leaves."
* *Strengthened or added:* nothing among the statements. No α version of any theorem. Section 6 adds two remarks: the results show
  that "for each integer d ≥ 5, there exist 0-rotatable caterpillars with diameter d and arbitrary number of vertices", and the hope
  that a modification of the model-tree of Theorem 14 "would help to settle this new case or even Conjecture 2". No numbered open
  problem.
* So item 1 of §3 of the thesis notes ("whether the paper has them was not checked") is closed: the paper has neither Theorem 3.10
  nor Question 7.1 as a statement.

**(4) What the paper says is known about Conjecture 2, and whom it credits.** P. 1657: Anick "verified Conjecture 1 for trees up to
16 edges" (2016, by computer), and "Since then, no progress has yet been achieved on Conjectures 1 and 2." Conjecture 2 is called
"a restriction of Conjecture 1 and the main motivation of this work" (p. 1656); it carries no attribution, so it is the authors' own
statement, derived from Van Bussel's. Credits, all on pp. 1656–1657 unless said:

| Whom | What the paper credits to them |
|---|---|
| Rosa 1967, 1977 | first to study 0-rotatability; "proved that all paths are 0-rotatable"; Lemma 3 (α, the two nodes at each end of a spine); Lemma 13 (α on paths, all nodes but the centre of P_5) |
| Chung and Hwang 1981 | "every caterpillar whose non-leaf vertices have the same degree is 0-rotatable" |
| Huang, Kotzig, Rosa 1982 | "all trees with diameter at most three are 0-rotatable" |
| Van Bussel 2004 (printed "Bussel") | the non-0-rotatable trees of diameter four (class 𝒟′); every non-0-rotatable tree "with at most 14 vertices" is in 𝒟′; Conjecture 1 |
| Anick 2016 | Conjecture 1 for trees up to 16 edges |
| Cattell 2007 | Lemma 17, p. 1670; used only to prove Lemma 18 (a leaf of a path), never combined with the contree |
| Broersma and Hoede 1999 | strongly graceful labellings; Lemma 15, p. 1669; the only tool in the proof of Theorem 16 |
| Hrnčiar and Haviar 2001; Mishra and Panigrahi 2007 | the transfer lemmas 4, 5, 6 |

**(5) Verdict per statement.**

| Statement | Verdict | Changed? |
|---|---|---|
| (1) n ≥ 14,000, every node, every place, α | **Partly known**: label 0, graceful, for the trees of the class with a perfect matching (Theorem 16). The statement itself **not found** | unchanged |
| (2) first spine node on 0 or 1, last on every q ≥ 0.26n − 3 | **Not found** | unchanged |
| (3) last spine node on every place of its side | **Partly known**: place 0 only (Lemma 3, which is Rosa's) | unchanged |
| (4) every node, every place, n ≥ 16 with the balance condition | as (1) | unchanged |

The other theorems do not meet the class from 16 nodes on, as §2 says: Theorems 9 and 12 are diameter 5 and 6; Theorem 14 needs at
least two leaves at every inner node; Theorem 21 is a star with a tail. Conjecture 2 is still the right name for what Corollary 1
of statements (1) and (4) proves a part of, and what they prove is stronger there in two ways the paper does not attempt: α, and
every place. The lift of §2 (Cattell fed into the Broersma and Hoede doubling) is not in the paper: Cattell and Broersma–Hoede are
both cited, in the same section, for different theorems.

**Misprints found while reading** (details in the transcription): the caption of Figure 6(c) repeats that of 6(b), the tree drawn
is T_6(2, 0, 1, 0, a + 1); p. 1669 "z = b − r_1 = 1" should be z = a − r_1 = 1; p. 1665 a list numbered (i), (ii), (iv).

## 11. Anick 2016, the paper itself, read 26 Dec 2026

**Result. The parity exception is in this paper, and in a stronger form than ours: Theorem 3, p. 70, proved for every graceful
labelling of any tree with exactly one node of even degree. The credit "Anick 2016, Thm 3" in ledger row 281 is right. Nothing
else in the paper meets statements (1) to (4): it has no α-labelling anywhere, no "every label" theorem, and no conjecture that
from some size on every node can get every label. The verdicts of §1 are unchanged.**
David Anick, *Counting graceful labelings of trees: A theoretical and empirical study*, Discrete Appl. Math. 198 (2016) 65–81,
[doi:10.1016/j.dam.2015.05.031](https://doi.org/10.1016/j.dam.2015.05.031). Supplied by the author of this notebook and read in
full from page images (17 pages); the transcription is in the author's "readable" folder under the name *Anick 2016 - Counting
graceful labelings of trees, a theoretical and empirical study.md* (first reading; the reader is an AI model). **Seen.** What is
quoted is **Classical** (proved there). In the paper n is the number of **edges**, labels run 0..n, and *k-ubiquitous* (also
"k-rotatable") means: for every node some graceful labelling gives it the label k.

**(1) Every statement about which label a node can or cannot receive.** All are about graceful labellings; none mentions α.

| Where | Printed wording (short) | Trees | Labels | Kind |
|---|---|---|---|---|
| p. 66, cited (Van Bussel) | in the family 𝒟 "the center vertex v\* cannot be labeled 0 in any graceful labeling"; with a path attached at v\*, 𝒟′; "van Bussel conjectured that these are the only non-0-ubiquitous trees" | two stars sharing a leaf, C(m − 1, 0, n − m − 1), and the same with a path at v\* | 0 (and n) | graceful |
| Lemma 1, p. 67 | seven facts (a) to (g) about a labelling with v\* on n; (e) "k\|n", (g) "n/2 ≥ n/k + k − 2 ≥ m ≥ n/k − 1" | C(m − 1, 0, n − m − 1) | n at v\* | graceful |
| **Theorem 1**, p. 68 ("cf. [25], Theorem 3") | for 2 ≤ m ≤ n/2 equivalent: (A) the tree "is 0-ubiquitous", (B) it "has a GL in which v\* has the label 0", (C) a divisor test: n ≡ 0 mod 4; or n odd composite, m even, m between n/s − 1 and n/s + s − 2 for the largest proper divisor s; or n ≡ 2 mod 4 with m odd, or 2m + 2 = n, or the same test on n/2 | the same | 0 | graceful |
| Proposition 1, p. 69 | a node of degree d > n/2 with label k, d ≥ k ≥ n/2, forces d = k and the tree "C(d − 1, n − d) with labeling as shown in Fig. 2" | any tree | middle labels | graceful |
| **Theorem 2**, p. 69 | v\* of degree d > n/2: "(a) If n − d + 1 ≤ k ≤ d − 1, then λ(v\*) ≠ k and T is not k-ubiquitous. (b) If k = n − d or k = d, and T is not the caterpillar C(d − 1, n − d)", the same | any tree with a node of more than n/2 edges | n − d, …, d | graceful |
| Lemma 2, p. 69 | with d_i the degree of the node labelled i: "Σ (d_i − 1)i = 2 Σ min(i, j)" over the edges; "Consequently the number of vertices of even degree that have odd labels is even." | any tree | parity | graceful |
| **Theorem 3**, p. 70 | "Suppose a tree T has a unique vertex v\* of even degree. In any graceful labeling of T, the label on v\* must be even, and T is non-k-ubiquitous for any odd k." | any tree with exactly one node of even degree (then n is even, p. 67) | all odd labels | graceful |
| Remarks, p. 70 | "C(2, 1, 7) … is only 2- and 10-ubiquitous"; "we found many trees that are non-k-ubiquitous for various k but are not covered by these theorems. In these cases there is a vertex of high degree d, and k is just outside the range that is excluded by Theorem 2." | examples only | | graceful |
| p. 76 (data, n = 15) | for k < n/2 the labels k and n − k "occur just one time at degree n − k and never at degree above n − k" | all trees | | graceful |

"0-ubiquitous" and "k-ubiquitous" are the only terms; "ubiquitously graceful" without a k, "forbidden label" and "α" do not occur.

**(2) Our parity exception.** Yes. In our classes every node has 1, 2 or 3 neighbours, so "the single node with exactly two
neighbours" is exactly Anick's "unique vertex of even degree". The number of edges is then even, so in an α-labelling the number
of the node (its place, or the number of edges minus its place) has the parity of its place; Theorem 3 says the number is even, so
the place is even. What Anick proves is wider in two ways (any graceful labelling, not only α; any tree, the other nodes may have
5, 7, … neighbours) and says nothing in the other direction: that such a node does take every even place is ours. His proof is the
same count as referee A's in `tools/meet/referee/allcat_A.md` (add up over the edges, mod 2). Lemma 2 is also the graceful form
of the parity rule of `notes/proofs/aprime26_25dec.md` §2 (the number of two-neighbour nodes on odd places is fixed mod 2), which
we credit to Brinkmann et al. 2012 "in another form": add Anick 2016, Lemma 2, to that credit line.

**(3) Computation in the paper.** All graceful labellings of all trees with n ≤ 17 edges were generated; "analyzed in detail only
for n ≤ 16". For each n ≤ 16 a table of g_k(R), the number of labellings with the label k on the root of each rooted tree R, "was
constructed and was scanned for zero entries" (p. 67). Reported: "Most trees turn out to be k-ubiquitous for all or nearly all k";
three families "that deserve mention" (𝒟′, Theorem 2, Theorem 3); "we did not find any new non-0-ubiquitous examples" (p. 66),
which is what Luiz, Campos and Richter cite as verifying Van Bussel's conjecture up to 16 edges; and the "many trees" of the
Remarks above. **No list** of the remaining exceptional trees, **no count** of them, and **no conjecture** about label ubiquity
(no "from some size on"). Trees named: C(2, 1, 7); the families C(m − 1, 0, n − m − 1), C(d − 1, n − d); in Section 4, as the
trees with the fewest labellings, the star, C(n−k−1, k), C(n−k−2, 0, k), C(k, 0, …, 0, k), C(n−4, 0, 0, 1), C(1, n−4, 1),
C(n−4, 1, 1), C(2, 0, …, 0, 1) and one tree of diameter four.
*Our own re-run of his method, 4 to 14 edges (**Observation**, one program, written for the transcription check; not in the
paper):* Theorem 1 agrees with the complete lists; the only nodes that cannot get 0 are the centre v\* of a tree of 𝒟 and the far
end of a path attached there; Theorems 2 and 3 never fail; and the pairs (node, label) that are impossible without being covered
by Theorems 1 to 3 number 11, 22, 74, 122, 296, 552, 1164, 1980, 4020 at 6 to 14 edges (label k and n − k both counted). For
caterpillars with at most 3 edges at a node, at 10 to 14 edges, the only impossible pairs in **graceful** labellings are the
single two-neighbour node on odd labels.

**(4) Caterpillars and lobsters.** Lobsters: nothing. Caterpillars: the notation C(n_1, …, n_p) (leaf counts along the central
path; the ends of that path are not leaves); Rosa's "standard" labelling, of which there are four, or two for a palindromic
caterpillar (p. 66), used once, to put 0 "anywhere other than v\*" in C(m − 1, 0, n − m − 1) (proof of Theorem 1); the two
families of (1); and the remark that the trees with the fewest graceful labellings "are all caterpillars", one tree of diameter
four aside (p. 77). No theorem gives a node of a general caterpillar a prescribed label.

**(5) Verdict per statement.**

| Statement | Verdict | Changed? |
|---|---|---|
| The exception "a single two-neighbour node takes only even places" | **Known** (Classical): Anick 2016, Theorem 3, from Lemma 2; graceful, any tree | credit confirmed |
| The parity rule for several two-neighbour nodes (§2 of the A′ proof) | **Known** in graceful form: Lemma 2 | add to the credit |
| (1), (4) every node, every place, α | **Not found** in this paper | unchanged |
| (2), (3) the ends of the spine | **Not found** in this paper | unchanged |
| "Only two exceptions" (ledger rows 279, 281) | **Not found**: the paper names families of impossible pairs and says there are many more, without a list | unchanged |

**Slips found while reading** (details in the transcription): Theorem 4 is printed with a strict inequality for n ≥ 4, and at
n = 4 both sides are 12; p. 70 gives the vertex set as {1, …, n} for {0, …, n}; p. 66 writes a_j for the leaf counts n_j.

## 12. Barrientos and Minion 2019 (JCMCC 108), read 26 Dec 2026

**Result. No overlap with statements (1) to (4): not found in this paper. One open question of the paper is answered for our class, for every
node and every path length, by the paper's own Lemma 1 together with place 0 alone; "every place" is not needed for it.** The verdicts of §1 are
unchanged. C. Barrientos, S. Minion, *New α-Trees and Graceful Unions of α-Graphs and Linear Forests*, J. Combin. Math. Combin. Comput. 108 (2019)
205–220 (no DOI printed), supplied by the author of this notebook as a scan. The scan is too large for the Drive connector, so it was read from 16
phone screenshots of its 16 pages, every page as an image, figures and proofs enlarged; all eight figures rebuilt and checked by program. The
transcription is in the author's "readable" folder as *Barrientos Minion 2019 - New alpha-trees and graceful unions of alpha-graphs and linear
forests.md* (first reading, AI reader, not compared by a person). **Seen.** This closes the last open part of item 4 of §5.

**(1) Every statement about the label of a particular node.** Size n = number of edges; λ = boundary value (largest label of the small side A).

| Where | What it says | Class | Labels | Kind |
|---|---|---|---|---|
| remark, p. 208 | "every α-graph G has, at least, four vertices that can be labeled zero by an α-labeling f; indeed, there exists an α-labeling g such that g(v) = 0 if f(v) ∈ {0, λ, λ + 1, n}" | every α-graph | 0, for the nodes on the first and last place of each side of one given labelling; by complement and reverse | α |
| Lemma 1, p. 207 (credited to Barrientos, Util. Math. 78, 2009) | "If u_i, v_i ∈ V(G_i) satisfy f_i(u_i) = 0 and f_i(v_i) = λ_i, then the graph G obtained amalgamating v_1 and u_2 is an α-graph" | two α-graphs | hypothesis: one node on 0, one on λ | α |
| Theorem 3.1, p. 208 | the same, in a chain of s trees: "f_i(u_i) = 0 and f_i(v_i) = λ_i" | α-trees | hypothesis, as Lemma 1 | α |
| Theorem 3.2, p. 209 | if "the labels λ + 1, λ + 2, ..., λ + κ are assigned to leaves adjacent to the vertex labeled λ", then T_v^{+2} is an α-tree "when v is any of the vertices labeled λ, λ − 1, ..., λ − κ" | a tree with one given α-labelling | hypothesis on a labelling; v is whichever node sits on the last κ + 1 places of side A | α |
| Proposition 1, p. 211 | "If there exists an α-labeling f of T such that f(v) = λ − 1, then T_v^{+4} is an α-tree" | α-tree of size n ≥ 3 | hypothesis: v on the last place but one of its side | α |
| Theorem 3.3, pp. 212–213 | the new node w is joined to "the vertices labeled n in T_1 and T_3 and the vertices labeled n/2 in T_2 and T_4" (λ = n/2 − 1) | α-trees of even size with sides n/2 and n/2 + 1 | the last and the first place of the larger side, of whichever node is there | α |
| proof of Lemma 2, p. 216 | "the α-labeling of P_{n+1} that places the label n on a leaf" | paths | Rosa's zigzag | α |
| Wu, cited p. 212 | copies of a gracefully labelled G joined to a new node at "the vertex labeled 0" | graceful graphs | 0 | graceful |

T_v^{+r} is two copies of T with the two copies of v joined by a path of r edges. Nowhere does the paper prove that a *given* node can be moved
to a place; every result takes the node that a labelling happens to put there. The p. 208 remark is the same general fact as in the 2025 paper (§7).

**(2) The open questions of Section 5, p. 219, in full.**

1. "In Theorem 3 we observed that if κ = |A| − 1, then T_v^{+2} is an α-tree for every v ∈ A. Is it possible to extend this result to v ∈ B
   and/or r ≠ 2?" ("Theorem 3" is the printed Theorem 3.2.)
2. "In Theorem 5 we analyzed the one-point union (or vertex amalgamation) of four α-trees of size n. Can we go beyond the four copies?"
   ("Theorem 5" is Theorem 3.3.)
3. Not a question: a wider version of Theorem 4.1 (H "or any forest obtained by decomposing H into subtrees"), stated without proof.

*What a theorem "every node of T can be given every number its side allows in an α-labelling" does for question 1.*

* **As asked, it does not answer it.** Their hypothesis κ = |A| − 1 means: T has an α-labelling in which the node on λ has |A| − 1 leaves, labelled
  λ + 1, …, 2λ. That node has at least |A| − 1 neighbours, so in our class (at most 3 edges per node) |A| ≤ 4 and the tree is tiny. The two classes
  share no tree of the sizes our statements are about. The question for *their* trees stays open.
* **For any tree T in which a node v can be given 0 in an α-labelling, T_v^{+r} is an α-tree for every r ≥ 0.** Take f with f(v) = 0; its
  reverse puts v on λ. Lemma 1 glues the copy with v on λ to the end of the path P_{r+1} labelled 0, λ', 1, … (Rosa's zigzag, r edges). The far end
  of the path is then on the boundary value of the union if r is even, and one above it if r is odd; in the odd case take the complement, which puts
  it on the boundary value. Lemma 1 again glues it to the second copy at v on 0. For r = 0 use Lemma 1 once. **Status: Conjecture** in the sense
  of this notebook (a five-line derivation by one writer from the paper's Lemma 1, not refereed). **Observation:** built by program for every
  α-labelled tree with at most 6 edges, v the node on 0, r = 0, …, 7: 632 cases, all α-labellings of T_v^{+r} (scratch script `bm2019/work/chain.py`).
  For r = 2 the same follows from the proof of Theorem 3.2 with x = 0, which uses no leaf (211 of 211 α-labelled trees with at most 7 edges).
* **So for our class** statements (1) and (4) give: for every caterpillar T of the class (n ≥ 14,000, or the two-ahead class from 16 nodes) and
  **every node v on either side** and every r ≥ 0, T_v^{+r} is an α-tree. This is the conclusion asked for ("v ∈ B and/or r ≠ 2") with no leaf
  hypothesis, for a different class. It needs **only Corollary 1 (place 0, in α form)**, not the full statement; where place 0 was already known in
  α form (the four end nodes of any caterpillar, Rosa) it is not new. For v ∈ B the argument is the same after taking the complement of T's labelling.
* *Where "every place" would be used:* Proposition 1 (v on λ − 1) and Theorem 3.2 with x ≥ 1 (v on λ − x, plus x leaves at the node on λ labelled
  λ + 1, …, λ + x) ask for places inside the side. Our statements supply v on λ − 1 for every v, so Proposition 1 applies to every node; but it gives
  T_v^{+4}, which the chain already gives. For Theorem 3.2 with x ≥ 1 our statements are **not enough**: it needs two things at once, v on λ − x
  *and* the leaves of the node on λ on the next labels, and we place one node at a time. So no new tree comes from "every place" through this
  paper; only more labellings of the same trees.
* *Still missing for question 1 as asked:* any node of B, and any r other than 2, for trees with a node of |A| − 1 leaves in which v cannot be
  given 0. A proof that every node of such a tree can be given 0 in an α-labelling would settle it by the chain above; our statements say
  nothing about those trees.

*Question 2 (more than four copies):* not answered. Theorem 3.3 attaches each tree at the node on the first or last place of its larger side; with
our statements that node can be **any node of the larger side** when T is in our class and has even size with sides n/2 and n/2 + 1. That widens
Theorem 3.3 for four copies. For five or more the obstacle is fitting the blocks of labels together, as in the 2020 paper (§8, question 2).

**(3) Caterpillars.** One sentence, p. 206, about the 2016 paper: "we considered the gracefulness of graphs of the form C_s ∪ G_n, where G_n is any
caterpillar of size n", and reference [5], given as "preprint". No statement, proof or figure is about caterpillars as a class (the trees of
Figures 1 to 4 are small examples; the paths of Lemma 2 use the zigzag). Nothing on which node of a caterpillar can get which label.

**(4) Verdict per statement.**

| Statement | Verdict | Why |
|---|---|---|
| (1) n ≥ 14,000, every node, every place | **Not found in this paper** | the paper never places a chosen node; it has the general "four vertices that can be labeled zero" only |
| (2) first spine node on 0 or 1, last on every q ≥ 0.26n − 3 | **Not found in this paper** | no result on two nodes of one tree beyond the pair (0, λ) of one labelling in Lemma 1 |
| (3) last spine node on every place of its side | **Not found in this paper** | places 0, λ, λ − 1, λ + 1, n appear only as hypotheses |
| (4) every node, every place, n ≥ 16 with the balance condition | **Not found in this paper** | as (1) |

**Misprints and defects found while reading** (details in the transcription; counts from the scratch scripts `bm2019/work/maths19.py`, `t41.py`).
The body cites its statements by a second numbering ("Theorem 3", "Theorem 5", "Theorem 8", "Lemma 9" for Theorems 3.2, 3.3, 4.1 and Lemma 2).
Proof of Theorem 3.2: the middle label "n + 2 + κ" should be n + 2 + λ (as printed 70 of 287 small cases pass, exactly those with κ = λ; corrected,
287 of 287). Figure 2, fourth drawing: four labels are printed one node away from their place. Lemma 2: the construction gives the label −1 when
the first component is one edge and there is a second (1,020 of 2,044 small cases); harmless where it is used. Theorem 4.1: the construction in
the proof is graceful in 234 of 666 small cases, and for two graphs with 6 edges and 6 nodes under no α-labelling of G; whether the statement
holds for them was not tested. Lemma 1, Theorem 3.1, Proposition 1, Theorem 3.3, Theorem 4.2: 0 failures on 1,089, 3,375, 203, 20,082 and 434
small cases.

## 13. Five lobster papers supplied by the author, overlap read 26 Dec 2026

**Result. None of the five states that a chosen node of a lobster can be put on a chosen place, and none works with α-labellings: not found
in these papers, for README §43 and for Statement T of [`src/lobster/ANYLETTERS.md`](../src/lobster/ANYLETTERS.md). What is known from them is
existence of a graceful labelling for two parts of our lobster class: the trees with a perfect matching (Morgan; the same statement as Broersma
and Hoede 1999, Corollary 11, by Krop's account) and the trees with a matching that misses one node (Krop, whose proof rests on a proposition
that is false as printed).** The other three papers reach no tree of our class with 19 or more nodes. The verdicts of §1 are unchanged.

Our class here: lobsters with at most 3 edges per node, each spine node bare, or with one leaf, or with one leg of 2 nodes, or with one node
carrying two leaves. This was an overlap read, not a transcription: statement pages as page images, proofs only as far as needed to see what
kind of labelling comes out. Every worked figure that could be typed was typed as an edge list and tested by program (scratch script
`lob5/scripts/figs.py`): 7 figures, all graceful as printed, 2 of them α. All five: **seen**.

| Paper | Class of trees | Kind of labelling | Label of a named node | Trees of our class reached | Verdict for our statements |
|---|---|---|---|---|---|
| Morgan 2005 | lobsters with a perfect matching (and some trees one step wider) | graceful, strongly graceful by construction; α not mentioned, and not α in general | one end of the spine gets 0, its neighbour the largest | those with a perfect matching | **Partly known**: existence, graceful, for that part. Places: not found |
| Krop 2014 | lobsters with a matching missing one node | graceful | the missed node gets the largest | those with such a matching (odd number of nodes) | **Partly known**: existence, graceful, for that part, with a gap in the proof. Places: not found |
| Mishra and Panigrahi 2006 | lobsters where every spine node but the first has an even number (2 or more) of branches | graceful; not α in the worked example | "x_m gets the largest label and x_{m−1} gets the label 0" | none with more than 11 nodes | **Not found** |
| Wang, Jin, Lu, Zhang 1994 | the same with one kind of branch throughout and 3 or more at the first spine node | graceful; not α in the figures | from the construction only | none | **Not found** |
| Hrnčiar and Haviar 2001 | trees of diameter 5 | graceful; not α in the figures | 0 on a caterpillar node of largest eccentricity or next to one (Lemma 2) | none with more than 14 nodes | **Not found** |

### 13.1 Morgan, *All lobsters with perfect matchings are graceful*, Univ. Alberta TR05-01, January 2005

12 PDF pages (title page, then printed 1 to 11). The text layer is unusable, so read from page images: 9 of 12 (title, printed 1 to 5, 9 to
11). Not read: printed pp. 6 to 8, the case analysis showing the labels are distinct.

1. **Theorem 3, printed p. 2:** "Any 3-distant tree satisfying both of the following properties is graceful. 1. The tree has a perfect
   matching. 2. The tree can be constructed by attaching paths of length two to the vertices of a 1-distant tree (caterpillar); these
   attachments are made by identifying an end vertex of each path of length two with a vertex of the 1-distant tree." **Corollary 4, printed
   p. 10:** "All 2-distant trees (lobsters) with perfect matchings are graceful." (m-distant, Definition 2: every node within m steps of a
   longest path.) *Kind:* graceful only is claimed. The rule (printed pp. 3 to 4) gives each matching edge a number s and labels its two ends
   "s_{i,j} and n − 1 − s_{i,j}", so every matched pair sums to n − 1: this is Broersma and Hoede's *strongly graceful*, though the report
   does not use the word. It is α exactly when every s is below n/2. Figure 1 (10 nodes) and Figure 4 (22 nodes), typed and tested: graceful,
   and both α. The rule itself, programmed from equations (1) and (3) for all 364 sequences f with f(0) = 1, entries 1 to 3 and at most 6
   entries: graceful 364 of 364, α 152 of 364; smallest case not α is f = (1, 3, 1), 10 nodes (the s-side gets 0, 1, 2, 4, 6). This agrees
   with Luiz 2018, Thm 4.13 (strongly-α if and only if the contree is balanced and α).
2. *Named node:* "s_{0,1} = 0" where e_{0,1} is the matching edge "containing a pendant vertex of P_{C_T}" (printed p. 3): one end node of
   the caterpillar's longest path gets 0 and its neighbour n − 1. Nothing about any other node, and no choice.
3. *Method:* a closed formula read along the spine from one end: matching edges get the odd edge labels, the edges joining them the even
   ones, in decreasing order n − 2, n − 4, … as one walks away from the first end. It is **not our induction** (no block removed at both
   ends, no cut, no smaller lobster labelled the same way); it is the doubling idea, written as a formula. *Same result as Broersma and
   Hoede?* Krop (below, p. 1 to 2) says so: Morgan proved it "although this claim was already stated in slightly different language as
   Corollary 11 in [2]" (Broersma and Hoede, Ars Combin. 51, 1999). Morgan's report does not cite Broersma and Hoede; its 12 references are
   Bermond, Bhat-Nayak and Deshmukh, Bloom, Chen–Lu–Yeh, Gallian, Ling, three of Morgan's own on Skolem sequences, Ng, Ringel, Rosa. Its
   Theorem 3 is worded for a slightly wider class than lobsters (legs of 2 nodes on a caterpillar with a perfect matching); in both the
   matching edges contract to a caterpillar, which is Broersma and Hoede's hypothesis. Luiz Thm 4.13 is the α form and is strictly more
   than Morgan gives. I did not reopen Broersma and Hoede for this read.
4. *Our class:* a lobster of our class has a perfect matching exactly when it has no node with two leaves and every maximal run of spine
   nodes without a leaf (bare, or with a leg of 2 nodes) has even length. For these: a graceful labelling with one spine end on 0. α only
   when the contracted tree is balanced. No second end, no other place.
5. *Open problems:* none stated; Bermond's conjecture is cited (printed p. 2).
6. **Verdict: partly known** (existence of a graceful labelling for the perfect-matching part of the class, one spine end on 0; already
   Broersma and Hoede 1999). Both ends on chosen places, α: **not found in this paper**.

### 13.2 Krop, *Lobsters with an almost perfect matching are graceful*, arXiv:1402.3994v1 (17 Feb 2014)

4 pages; all read in the text layer, pp. 2 and 3 also as page images. No figures.

1. **Theorem 1.6, p. 2:** "Every lobster with a matching that covers all but one vertex, that is, an almost perfect matching, is graceful."
   Quoted tools: Theorem 1.3 (Broersma–Hoede) "Every tree is graceful if and only if every tree containing a perfect matching is strongly
   graceful"; Theorem 1.5 (Superdock) "If the tree T has an almost perfect matching, and the contree of T is 0-rotatable, then T is
   graceful"; Theorems 2.2 and 2.4 (Stanton and Zarnke's Δ and Δ₊₁). **Proposition 2.5, p. 3:** "Let T be a tree with an almost perfect
   matching M. For every path of maximum length with end vertex v, T accepts an almost perfect matching which covers all vertices but v."
   *Kind:* graceful; α is not mentioned and the Δ₊₁ labelling is not α in general.
2. *Named node:* the node u missed by the matching "receives the maximum label" (pp. 3 to 4), as the exceptional node of Δ₊₁; u is taken to
   be an end of a longest path. Also quoted: Rosa's labelling of a caterpillar "in which any end vertex on a path of maximum length may be
   labeled 0", and Definition 1.4 (0-rotatable).
3. *Method:* contract the matching to get a caterpillar, label it by Rosa's zigzag complemented so that u is largest, and blow each other
   node up to an edge by Δ₊₁ with P₂ (the generalised form of Burzio and Ferrarese, which lets two copies be joined at either end). This is
   **doubling, not our induction**. *Credit:* the perfect-matching case is credited to Broersma and Hoede (Corollary 11) with Morgan
   as a later rediscovery (Bull. ICA 53, 2008, 82–86 is the version cited); the approach to Superdock's thesis; the theorem is said to answer
   "Conjecture 2.14 of [3]" (Barrientos and Krop, arXiv:1402.0196, not seen).
4. *Our class:* the trees with an odd number of nodes and a matching missing one node (for example one node with two leaves and everything
   else matched). Graceful only; the label of the missed node only.
5. *Open problems:* none stated in the paper itself.
6. **Verdict: partly known** (existence, graceful, for that part of the class, subject to the gap below). Places and α: **not found in this
   paper**.

*Defect noticed.* Proposition 2.5 is false as printed. Take the caterpillar with spine 1–2–3–4–5–6, one leaf z at 3 and two leaves x, y at 4
(9 nodes). It has a matching missing only y (12, 3z, 4x, 56). Its only longest path is 1…6, and no matching misses only 1 or only 6
(program: the nodes that can be the missed one are x and y alone). The slip in the proof is the sentence "every leaf edge of T must be in
M", which fails when the missed node is a leaf. The proof of Theorem 1.6 uses the proposition to make u an end of a longest path of T. In
the example y is still an end of a longest path of the *contracted* caterpillar, which is what Rosa's labelling needs, so the theorem may
well stand with a repaired proposition; I did not try to repair it. **Status of this remark: one reader, one program, not refereed.**

### 13.3 Mishra and Panigrahi, *Graceful lobsters obtained by component moving of diameter four trees*, Ars Combin. 81 (2006) 129–146 (manuscript dated 9 July 2004)

A scan without text layer, 18 pages; 17 read as page images (not read: p. 142, the proofs for Tables 2.1(b) and 2.2).

1. **Theorem 2.3, p. 136:** "The tree T_1 in Construction 2.2 is graceful." **Theorem 2.4, p. 137:** "The lobsters in the Tables 2.1, 2.2
   and 2.3 below are graceful." **Theorem 2.6, p. 144:** "The following lobsters are graceful", three more lists. The class (abstract):
   lobsters of diameter at least five "in which the degree of the vertex x_m is odd and the degree of each of the remaining vertices on the
   central path is even"; in every row of the tables x_0 carries an odd number of branches and each x_i, i ≥ 1, an even non-zero number, of
   one kind or of two kinds in listed combinations (branch = a star K_{1,s} whose centre is joined to the spine; odd, even or pendant by s).
   *Kind:* graceful only. The worked example (Figures 7 to 11, 92 nodes) is too dense in the scan to type; two readings from Figure 11
   decide it: x_5 = 0 has a branch centre labelled 9, and x_6 = 91 has branch centres 81 and 80, so the side of 0 holds 81 and the other
   side holds 9. **Not α.** Figures tested by program: none.
2. *Named node:* **Concluding Remark, p. 145:** "In all the lobsters to which we have given a graceful labeling in this paper, the vertex
   x_m gets the largest label and x_{m−1} gets the label 0." Lemma 1.7, pp. 133–134 (credited to Hrnčiar and Haviar): a diameter-four tree
   with centre a_0 of degree 2k + 1 has a graceful labelling with "f(a_0) = 0 and the labelings of the neighbours of a_0 are 1, 2, …, k, q,
   q − 1, …, q − k". So the last spine node and the one before it are on the two extreme labels; the first spine node is not placed.
3. *Method:* fold the whole lobster onto x_0 to get a diameter-four tree, label it (Lemma 1.7), then for i = 1, …, m: add the next spine
   node as a leaf at the node labelled 0 with the new largest label, move to it the branches that belong further along (Lemma 1.6: two
   components at a with f(u) + f(v) = f(a) + f(b) may be moved to b), and complement ("inverse transformation"); Lemma 2.1, p. 134, keeps the
   pair sums alternating so the step can be repeated. This shares one feature with our induction, **one spine node per step, carrying the
   new largest edge**, but it is one-sided, it is Rosa's "add a leaf at 0 and complement" plus transfers, it needs two or more branches at
   every spine node to have pairs to move, and it keeps neither α nor any place other than 0 and the largest. Not the same idea as removing
   a block at both ends, and no cut.
4. *Our class:* each x_i with 1 ≤ i ≤ m − 1 has 2 or more branches, so 4 or more edges. With at most 3 edges per node only m = 1 is left:
   at most 11 nodes. Nothing at 19 nodes or more.
5. *Open problems:* none stated. The Concluding Remark adds that a caterpillar may be attached at x_m, or suitable branches at x_{m−1}.
   Remark 2.5, p. 144: Table 2.3(i) "is the main result of Wang et al." except that there the number of branches at x_0 is at least three.
6. **Verdict: not found in this paper.**

*Misprints:* reference [4] has "Havier" for Haviar; Gallian's survey is given as "DS5".

### 13.4 Wang, Jin, Lu, Zhang, *The gracefulness of a class of lobster trees*, Math. Comput. Modelling 20 no. 9 (1994) 105–110

6 pages; p. 105 in the text layer, pp. 106 to 110 as page images (the text layer garbles the formulas).

1. **Theorem 1, pp. 107–108:** for a graceful tree T whose node 0 has neighbours labelled as in condition (4), (1) "Sticking to the
   vertices 0 of T … a path H = x_0 x_1 … x_m, m ≥ 1, one gets a graceful tree T · H", with the labels given by formula, and (2) of the
   2n + 1 components at 0, "2λ_0 + 1 components of these can be retained at x_0 … and 2λ_i components of the others can be moved,
   respectively, to vertices x_i (1 ≤ i ≤ m). Thus, one can obtain a graceful new tree G." **Theorem 2, p. 109:** "Let {T_i} (i = 1, 2, …,
   2n + 1) be star trees, whose degrees of the center vertices are all positive evens (or positive odds). For given positive integers λ_0,
   λ_1, …, λ_m with Σ λ_i = n, from {T_i}, select out 2λ_0 + 1, 2λ_1, …, 2λ_m components and stick these respectively to the m + 1 vertices
   of the path H = x_0 x_1 … x_m. Then the derived lobster tree R is graceful." *Kind:* graceful only. Figure 3(b) (48 nodes, the
   intermediate caterpillar), Figure 4 (48 nodes) and Figure 5 (53 nodes), typed and tested: all three graceful as printed, none α.
2. *Named node:* Lemma 3, p. 107 (credited to Jin and Wang 1993): a diameter-4 tree with centre a_0 of degree 2n + 1 and no leaf at the
   centre has a graceful labelling with "f(a_0) = 0", neighbours k and q − k, and one neighbour on q. In the figures the last two spine nodes
   are on the two extreme labels (0 and 47; 0 and 52), as Mishra and Panigrahi's remark says of their own. Nothing chosen.
3. *Method:* the one Mishra and Panigrahi took over (§13.3 item 3): a double star, a leaf added at 0 with the new largest label, complement,
   move pairs of components whose labels sum to the right constant (Lemma 1, credited to Long 1991; Lemma 2: the condition survives the
   complement). One-sided, graceful only. **Not our induction**, for the same reasons.
4. *Our class:* every x_i has 2 or more stars (x_0 three or more), so interior spine nodes have 4 or more edges. **None.**
5. *Open problems:* none; Bermond's conjecture is cited.
6. **Verdict: not found in this paper.**

*Misprints:* Theorem 1 has "m = 2 (mod 2)" and "m = 3 (mod 3)" for m even and m odd; Theorem 2 prints the sum of the λ_i from i = 1, where
Theorem 1 and the count 2n + 1 need i = 0; the introduction has "Huang Koezig and Rosa".

### 13.5 Hrnčiar and Haviar, *All trees of diameter five are graceful*, Discrete Math. 233 (2001) 133–150

18 pages. pp. 133–141 and the reference page read in the text layer, pp. 134, 137, 140 also as page images; pp. 142–149 (the cases of
Theorem 3) only searched for statements and for the words conjecture, problem, open.

1. **Theorem 1, p. 137:** "Every tree of diameter 4 is graceful." (a new proof). **Theorem 2, p. 138:** "Every tree T of diameter 5 is
   graceful or nearly graceful". **Theorem 3, p. 143:** "Every tree of diameter 5 is graceful." *Kind:* graceful only; Figure 8 (20 nodes)
   and Figure 12 (22 nodes), typed and tested: graceful as printed, not α.
2. *Named node:* **Lemma 2, p. 134:** if f(u) = 0 or f(u) = n in a graceful tree T, and v is a node of a caterpillar H that "either has a
   maximal eccentricity or is adjacent to a vertex of maximal eccentricity", then gluing u to v gives a graceful tree. This is the source of
   "place 0 for a caterpillar end or its neighbour" already recorded in §3 from Superdock; now seen in the paper. Proof of Theorem 1: "a
   graceful labelling such that the label of the central vertex is maximal".
3. *Method:* **Lemma 3, pp. 134–135**, the transfer: if u_1, u_2 are neighbours of u and "f(u_1) + f(u_2) = f(u) + f(v)", the two branches
   may be moved from u to v (or one branch if 2f(u_1) = f(u) + f(v)); start from a labelled star or double star and run chains of transfers
   0 → n − 1 → 1 → n − 2 → …, of a "first type" (labels k, …, k + m) and a "second type" (two such sections). This is the component
   moving of §13.3 and §13.4 (which credit it to Long 1991 and to this paper). **Not our induction.**
4. *Our class:* a tree of diameter 5 with at most 3 edges per node has at most 14 nodes. Nothing at 19 nodes or more.
5. *Open problems:* none stated. The introduction notes "It is not known whether every lobster … is graceful."
6. **Verdict: not found in this paper** beyond Lemma 2, already counted in §3.

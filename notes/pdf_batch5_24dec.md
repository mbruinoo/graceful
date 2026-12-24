# Five new papers read twice from the page images (24 Dec 2026)

**Found.**
1. **Cahit 2002, Theorem 2 Fails.** The helm read it correctly and both programs are right; the paper is wrong. Smallest counterexamples: 10 nodes, t(4,3) and t(6,1).
2. **Chung and Hwang 1981 give more than the ledger says.** Every labelling their rule gave us (5,568) has a gap with every arc above it (an [α-labelling](../GLOSSARY.md#alpha-labelling)), which they do not remark. So for the caterpillar with exactly 3 edges at every spine node, "every node gets 0" is theirs, and their own rule gives it by α-labellings in every case tried (up to 60 spine nodes). "Every place" is not theirs.
3. **Barrientos and Minion's question of 2017 has an answer in our Corollary V** (README §39, Proved): infinitely many further trees with their property, the smallest here with 10 nodes.
4. No further overlap with the two theorems of README §42.
5. *Own lead.* Chung and Hwang's trick, extended to two held numbers, puts 0 on 92 to 96% of the spine nodes of random caterpillars with at most 3 edges per node and a spine of 24 to 40 nodes, and the share did not fall as the spine grew.

![held number, and a tree from Corollary V](../figures/pdf_batch5.png)

**Proposed for the ledger.** Row 237: resolved, the paper is wrong. Row 238: Theorem 1 but for the paths of 2 and 3 nodes; Theorem 5 only with "in an α-labelling". Row 239: "equal sides" becomes "equal or differing by one"; the §3 question is answered by Corollary V. Row 240: add the parity of the diameters. Row 241: pp. 246–249 read; two missing cases, one misprint.

Brief: [`notes/briefs/2026-12-24_pdf_batch5.md`](briefs/2026-12-24_pdf_batch5.md). The readable copies are in the author's private folder; no paper text is here beyond short quotations.

## Reading

| Paper | Pages by image | Statements typed blind | Disagreed | Corrections | Drawn graphs checked |
|---|---|---|---|---|---|
| Cahit 2002 | 9 of 9 | 13 | 0 | 0 | 7 |
| Chung, Hwang 1981 (no text layer) | 12 of 12 | 36 | 0 | 0 | 5 |
| Makadia and others 2019 | 10 of 10 | 15, and 48 table rows | 0 | 0 | 1 |
| Barrientos, Minion 2017 | 13 of 13 | 48 | 0 | 0 | 10 (one is ours) |
| Barrientos, Minion 2018 | 11 of 11 | 35 | 0 | 0 (4 reader's notes corrected) | 30 (20 drawn without labels) |

"Read twice" means the copy says what the page says. The papers' proofs were not refereed.

## Row 237: Cahit

* *Scope.* Confirmed: "small" means diameter < 5. **t(p,r)** is a path of 3 nodes with p leaves on one end and r on the other, n = p + r + 3; the question is whether the middle node can get the smallest number. Lemma 1 and Theorems 1 to 6 are only about these trees.
* *Theorem 2*, word for word: "The tree t(p,r) for p =odd and r =even is not rotatable." **Fails.** t(4,3): middle node on 0, its neighbours on 9 and 6. The printed proof only says that his own switching method finds nothing.
* *Who is right.* Second program [`cahit_tpr2.cpp`](../src/libcheck/cahit_tpr2.cpp), written separately, and [`cahit_tpr_compare.py`](../src/libcheck/cahit_tpr_compare.py): all 462 trees t(p,r) with n ≤ 46 agree with Van Bussel 2004, Theorem 3. Of the 231 with one odd and one even number, 42 can have 0 in the middle (n = 10, 16, 22, 26, 28, 34, 36, 40, 46). A third program, by the first reader, agrees to n = 40.
* *The other statements.* Lemma 1 **Fails** as printed (it excludes t(3,1), which the paper's own Fig. 3b labels, and allows t(7,1), which cannot). Theorems 1, 3 and 4 agree with the search to n = 46. Theorem 5's tree sizes do not add up to n, so it cannot be tested as printed; its example for n = 51 is right. Theorem 6 has no printed proof; it is right about the five trees left open in that example.
* *Conjecture A*: "Except the unrotatable trees determined in this paper all other trees are rotatable graceful." *Conjecture B*: "There exists no trees with more than two unrotatable vertices." The closing remark that only a finite class is not rotatable contradicts his own Theorem 4.
* The correct statement for these trees is Van Bussel's Theorem 3. **Use that one, not Cahit.**

## Row 238: Makadia, Karavadiya, Kaneria

* **Confirmed: no overlap with §42.** The only theorem on caterpillars is Theorem 6, word for word: "Let T be a caterpillar S(2, 0, 1). Then T be an α-graceful graph, but it is not a universal graceful graph, as the vertex v can not be a graceful center for T with respect to any graceful labeling for T." (6 nodes, v the middle spine node; the tree of Cahit's Fig. 1.) No class of caterpillars is claimed universal. Stars are said to be universal, on p. 306, without a proof.
* **Two corrections to the row.** (a) "At least four graceful centers" (Theorem 1) **Fails** for the paths of 2 and 3 nodes, and for no other connected graph with at most 8 edges (**Observation**). (b) Theorem 5 **as worded Fails**: it asks only that the glued node gets 0 or q in *some graceful* labelling. Glue an end of the path of 3 nodes to the middle of the path of 5 nodes (1, 4, 0, 2, 3 puts 0 there). The result is the spider with three legs of 2 nodes, which has no α-labelling. With 0 or q in an *α-labelling* of each graph the statement is right, and that is all the proof uses.
* The same change is needed in the hypothesis of Theorem 4; no counterexample there with at most 9 edges in total.
* The name *universal α-graceful* can be used for §42 as the helm says; cite the definition, not Theorems 1 and 5.

## Row 239: Barrientos, Minion 2017

* **Confirmed: existence only.** No numbered statement says which node gets 0. The one remark on this is a quotation of Rosa about paths (p. 7).
* *Small corrections to the row.* Theorem 2.1 asks for sides that are equal **or differ by one**. The path is named beside S as having the property. The condition "size n > 12" in Theorem 3.1 is not needed: the 13-node tree itself has an α-labelling. In it the centre sits on 2 (or 10), never on 0 (full search, two programs, with the 5 nodes on the low side).
* *Errors found in the paper,* none touching us: the count of 25 trees on p. 7 is 21; Corollary 2.3 is false for the product of two paths of 2 nodes; Theorem 4.3 needs a shift of (n+1)(i−1)/2, not (n+1)(i−2)/2.


*Their property:* a tree S with sides A and B; hang any numbers of leaves on the nodes of A, and the tree still has an α-labelling. They know the paths and one more tree, four legs of 3 edges with A = the 5 nodes at even distance from the centre (Theorem 3.1), and ask for others.

**Corollary V gives infinitely many others.** Take v with m ≥ 3 branches v – c_i – a_i, where a_i has i − 1 leaves (i = 1, …, m), and A = {v, a_1, …, a_m}. *Why:* seen from c_i, the branch has one node (a_i) at odd distance, and c_i is a leaf of a star around a_i, so with ℓ leaves on a_i it can take every place 0, …, ℓ. Branch i is asked for place i − 1, and ℓ ≥ i − 1 however many leaves are added. Leaves on v itself come first and ask for place 0. So v gets 0 in an α-labelling every time. m = 3 has 10 nodes (picture, below) and is not a caterpillar.

* Their own tree is **not** covered by Corollary V as stated (its third and fourth branch have too few leaves when v is on 0). It does follow from the joining rule behind it (Kotzig 1973, Lemma 5) with v on a middle place.
* The same rule gives two more kinds, *argued here, not refereed*: three legs of 3 edges (10 nodes), and chains of any number of copies of their tree. Program: [`leaves_one_side.py`](../src/libcheck/leaves_one_side.py), 1,000 random leaf choices of each kind, all built and checked on the bare tree.
* §40 (leafy lobsters) does **not** give such trees: it needs enough leaves on the spine nodes.
* Not a claim of novelty: 2017 to 2026 was not searched for answers to their question.

## Row 240: Barrientos, Minion 2018

* **Confirmed: no overlap with §42.** No theorem says which node gets 0 or which place a node takes; nothing about at most 3 edges per node or a leaf at every spine node. The only sentence about positions (p. 40) recalls Rosa: a caterpillar has an α-labelling with 0 at one end of a longest path.
* *Theorem 1*, word for word: "Let G be a gracefully labeled graph of size n. If a caterpillar Ω is an induced subgraph of G which induced labeling is a bipartite k-labeling shifted c units, then the graph G′, obtained by replacing Ω by any other caterpillar Γ analogous to Ω, is a graceful graph."
* *Correction to the row.* "Analogous" (p. 39) asks for the same number of nodes, the same smaller side **and diameters of the same parity**; the abstract leaves the last condition out. The authors add near the end that any tree with an α-labelling may take the place of the caterpillar under the same conditions, which brings the theorem closer still to our joining rule: only the numbers used by the piece matter.
* *Errors found.* With an even diameter "analogous" does not fix which side holds the two ends of the longest path, so the proofs of Theorems 2 and 5 have a gap there; no counterexample found. Theorem 2 forgets to say that T is graceful. P. 44: Sekar's label r(2m + 2) should be r(2m + 1) + m + 1. Fig. 5(c) prints 19 twice.

## Row 241: Chung, Hwang

* *Main result* (abstract): "caterpillars … are rotatable graceful graphs provided that the caterpillar has the same number of toes at each foot". With 0 on the end node this is Rosa's labelling.
* *Theorem 3*, word for word: "Let S be a rotatable graceful tree with r vertices and T a rotatable graceful tree with n vertices. Then the tree R obtained by attaching a copy of T, at a fixed vertex of T, to every vertex of S is also a rotatable graceful graph." ("Attaching" identifies the two nodes.) The printed proof puts q on 0 in T; it needs the largest number there instead. The theorem is not affected.
* *Pp. 246–249* are the formulas for 0 on spine node i, one case for each remainder of i by 4, and a table of the number held back. One misprint makes a whole case fail (p. 247, i = 4W + 2, j even, last line: "+ 2" must go); the paper's own Figure 3 has the right number.
* *Is any of them an α-labelling?* **All of them.** [`ttoe.py`](../src/libcheck/ttoe.py) rebuilds them from the verbal rule and the table: 5,568 labellings (up to 60 spine nodes, 1 to 6 leaves each), every one an α-labelling (**Observation**; the paper never says it).
* *Two cases are missing.* 3 or 4 spine nodes, 0 on the second one: the held number is to go to a spine node that does not exist. For 4 there is an α-labelling by a formula (in `ttoe.py`). For 3 there is none for up to 7 leaves each, but there are graceful ones, and in general by Van Bussel 2004, Theorem 5.
* *Exact overlap with §42.* t = 1, f spine nodes, 2f + 2 nodes: one tree for each even size from 16 on, in the second class (no bare spine nodes). For it, "every node gets 0" is theirs, and by α-labellings as far as tried. That a node takes **every** place is not in the paper. The first class allows at most 3 leafed spine nodes in a row, so no overlap there.

## Own lead: hold back one number, or two

Put 0 on a spine node v, number in zigzag from v to one end of the spine, then on from v's other neighbour. Where the second part starts, one edge length comes twice and one is missing. Chung and Hwang repair this by holding back one number for a later leaf. Tried on **all** kinds of caterpillars with at most 3 edges per node ([`heldback.cpp`](../src/libcheck/heldback.cpp)), α-labellings with v on 0 only:

| spine | pairs (tree, spine node) | one held number | up to two |
|---|---|---|---|
| 8, all | 3,586 | 56% | 70% |
| 12, all | 90,114 | 50% | not run |
| 20, random | 12,020 | 56% | not run |
| 24, random | 2,184 | not run | 92% |
| 32, random | 800 | not run | 94% |
| 40, random | 6,040 / 400 | 52% | 96% |

* One number: about half, at every size. Two numbers: the share is higher at 24 to 40 than at 8. The random samples mix three kinds of words, so rows of different size are only roughly comparable. **Observation**, one program.
* The failures sit mostly near the ends of the spine and in stretches of bare spine nodes.
* *Why it matters.* It is a rule without halving and without a computer-checked base, for "every node can get 0" (Conjecture 2 of Luiz, Campos and Richter) at 3 edges per node, which reaches words outside both classes of §42. *Missing step:* say from the word which two numbers to hold and where they go. *Ends it if* no pattern in the held numbers survives spines of 60.
* *Tail rule* ([`TAIL.md`](../src/catpos/TAIL.md)): nothing in the five papers bears on the middle place at the end of a long bare tail.

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| foot, toe | spine node, leaf on it (the two end nodes of the spine line are not counted as toes) | the picture above: 6 feet, 1 toe each |
| held number | a number skipped in the zigzag and given to a later leaf | 1 in the picture |
| t(p,r) | path of 3 nodes with p and r leaves on its ends | t(2,1): 6 nodes, the middle one cannot get 0 |

## Commands

```sh
cd src/libcheck
g++ -O2 -o cahit_tpr2 cahit_tpr2.cpp && ./cahit_tpr2 46 | python3 cahit_tpr_compare.py
python3 ttoe.py 60 6 ; python3 ttoe.py gap
python3 leaves_one_side.py 1000
g++ -O2 -o heldback heldback.cpp && ./heldback 12 all && HELD=2 ./heldback 40 rand 9
```

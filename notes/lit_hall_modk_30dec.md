# Literature for the short mod k argument (30 Dec 2026)

About [`BOUND.md`](../src/gracious/BOUND.md) section 8: Theorem A (add k leaves at nodes of one colour whose numbers add to 0 mod k; M. Hall 1952) and Theorem B (random numbering of the rest, groups of k by Erdős–Ginzburg–Ziv).
Builds on [`lit_large_trees_30dec.md`](lit_large_trees_30dec.md) from earlier the same day.

**Result.** Not found, in what was searched: Hall's theorem used to add leaves to a gracious, cordial, harmonious or felicitous labelling; a theorem that trees are k-cordial or k-gracious once they are large compared with k, up to about n / log n.
Web search only (no citing-paper index reachable); several hits are search summaries.

Read marks: **passages** = the named parts read in the text; **abstract**; **snippet** = search summary only; **not read**.

## Hall 1952: quoted rightly, original not read
ams.org is blocked from here. [Z.-W. Sun's survey](https://arxiv.org/abs/math/0411289), Theorem 2.1 (passage): G a finite abelian group {a₁, …, aₙ}, b₁, …, bₙ **any** elements (repeats allowed) with sum 0; then some permutation σ makes a_σ(1) + b₁, …, a_σ(n) + bₙ distinct.
With G = Z_k, y_i = a_σ(i) + b_i, l_i = a_σ(i) this is the form in BOUND.md. A second restatement with the same content: [arXiv 2603.22256](https://arxiv.org/abs/2603.22256), Theorem 2.1 (passage). Bibliographic data (Proc. AMS 3, 584–587) from a search result.

## (1) Hall used to add leaves
Nothing found (three searches). The leaf steps in print are greedy, one leaf at a time, and stop at about half of k:
* Hovey's lemma, as given in [Driscoll–Krop–Nguyen](https://arxiv.org/abs/1604.02105), Lemma 2.10, and [Driscoll](https://arxiv.org/abs/1909.12351), Lemma 2.12 (passages): all trees on mk nodes k-cordial ⇒ all trees on mk to mk + ⌊k/2⌋ + 1 nodes.
* The same for any abelian group: [Erickson and others, *Klein cordial trees…*](https://arxiv.org/abs/2211.10044), Lemma 4.1 (passage).
* The same paper, §5 (passages): for Z₂×Z₂ it adds **four leaves at once** (as many as the group has elements) at any nodes of the old tree, by a case table (Procedures 5.2, 5.3). This is the nearest thing to Theorem A seen: one group of order 4, cordial, no sum condition needed there.
* Grannell–Griggs–Holroyd add k leaves (or pieces with pk edges) at prescribed places ([our notes](papers_read_9_gracious.md)), with no Hall.

## (2) k-cordial for all large trees, k up to n / log n
Nothing found. Known: k ≤ 7 all trees ([six](https://arxiv.org/abs/1604.02105), [seven](https://arxiv.org/abs/1909.12351)); caterpillars all k; k at least (1+ε)n for large trees, by inference from [Montgomery–Pokrovskiy–Sudakov](https://arxiv.org/abs/1803.03316) (see the earlier note).

## (3) Hall–Paige, complete mappings, zero-sum partitions
* [Müyesser–Pokrovskiy, harmonious](https://arxiv.org/abs/2509.05280) (passages: §1, §2 start, §6). Theorem 1.5: which large bounded-degree trees have a rainbow copy in the sum colouring of a group of order n. Calls harmonious a special case of Hovey's conjecture.
  §6: their methods "can confirm Hovey's conjecture for k ≫ Δ and all trees with Δ(T) ≤ Δ", not proved there. §6 also proposes Conjecture 6.2 (differences, two copies of Z_n).
* [Müyesser–Pokrovskiy, random Hall–Paige](https://arxiv.org/abs/2204.09666) (passages: introduction, parts on zero-sum partitions). Partitions of large groups into zero-sum sets of given sizes; no word cordial or graceful in the text, no tree labelling seen. Their tool is a candidate for the mixed-difference step of BOUND.md §9 (my guess, not checked).

## (4) Who cites Hovey, Grannell et al., Driscoll–Krop–Nguyen, Pechenik–Wise since 2016
No citation index reachable, so this is incomplete. Seen in reference lists or search results: Driscoll (seven-cordial, 2019); Erickson and others (2022); [Patrias–Pechenik, path-cordial](https://arxiv.org/abs/2006.13764) (abstract); [Cichacz](https://arxiv.org/abs/2106.05685) (snippet); Müyesser–Pokrovskiy (cites Hovey);
[Cichacz-type E_A-cordial paper, arXiv 2409.09136](https://arxiv.org/abs/2409.09136) (snippet). Nothing newer on k-gracious was found. None of these uses Hall on leaves as far as read.

## A remark for the helm (own, unrefereed)
Theorem A holds word for word for **k-cordial** labellings (sums in place of differences), over any finite abelian group A of order k, with no colour condition: if Σ x(p_i) = 0, Hall gives new numbers y_i with y_i all of A and y_i + x(p_i) all of A, so |A| leaves can be added.
So Theorem B's frame may give a statement about Hovey's conjecture too (not checked; the size of the degrees allowed would be the same, fewer than k leaves at a node).

## Nearest three results, and how ours differs
1. Hovey's leaf lemma: up to ⌊k/2⌋ + 1 leaves, greedy, cordial; Theorem A adds exactly k under a sum condition, gracious.
2. Müyesser–Pokrovskiy §6: announced for k ≫ Δ, sums, bounded degree, not written out; Theorem B is for fixed k and large trees, differences with two colours, many leaves but fewer than k at a node, elementary.
3. Grannell–Griggs–Holroyd: all trees but only k ≤ 5, by detaching pieces; Theorem B is any k but only trees large compared with k and with many leaves.

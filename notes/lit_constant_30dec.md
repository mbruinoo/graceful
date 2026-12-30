# Literature for the bounded-degree theorem n >= C(Delta)*k (30 Dec 2026)

About [`constant_B_30dec.md`](proofs/constant_B_30dec.md), section 0. Builds on [`lit_hall_modk_30dec.md`](lit_hall_modk_30dec.md) and
[`lit_large_trees_30dec.md`](lit_large_trees_30dec.md); what is there is not repeated at length.

**Result.** Not found, in what was searched: a proof that bounded-degree trees with n >= C*k nodes are A-cordial, k-cordial, k-gracious, or have prescribed evenly
spread node and edge counts in a group of order k. It is a printed open conjecture without the degree bound (Erickson and others, Conjecture 6.3, below), and
a neighbouring case is announced without proof (Müyesser and Pokrovskiy, section 6).
Web search and public pages only; no citing-paper index; about 45 minutes.

Read marks: **passages** = named parts read in the text; **abstract** = the page's abstract, usually relayed in paraphrase by the fetch tool; **snippet** = search summary only; **not read**.

## Trees of bounded degree, A-cordial or k-cordial
* [Müyesser, Pokrovskiy, harmonious](https://arxiv.org/abs/2509.05280), v2 of 6 Oct 2025. **Abstract** today; **passages** earlier. Section 6: their methods "can confirm Hovey's conjecture for k ≫ Δ and all trees with Δ(T) ≤ Δ", details not provided. Sums, cyclic (Hovey).
* [Erickson and others, Klein cordial trees](https://arxiv.org/abs/2211.10044). **Passages** (abstract, introduction, Definition 6.2, Conjecture 6.3, closing remarks). Conjecture 6.3: "For any abelian group A, the set of trees is weakly A-cordial" (all but finitely many trees).
  Closing remarks: a proof "seems far off at this time". The theorem here would give it for trees of degree at most Δ, for every finite abelian A (only finitely many such trees have n < C(Δ)|A|). Not checked whether anyone has noted the bounded-degree case since 2022.

## Hovey's conjecture: other items
* Finite check and leaf lemma, k = 6 and 7: [six](https://arxiv.org/abs/1604.02105), [seven](https://arxiv.org/abs/1909.12351). **Passages** (earlier). All degrees, small k.
* A GitHub issue claiming a Lean check of k = 8: **snippet**, no paper, not relied on.
* [Cichacz, graph-cordial groups](https://arxiv.org/abs/2106.05685). **Abstract**: paths and cycles only.
* [Cichacz, E_A-cordial](https://arxiv.org/abs/2409.09136). **Abstract**: the edge-labelled variant; paths, and a false antimagic conjecture on trees. No large-tree theorem in the abstract.

## k-equitable
Note: Cahit's k-equitable uses |a − b| as integers, not differences in a group, so the theorem does not give it.
* [Gallian, DS6 v26 (2023)](https://www.combinatorics.org/files/Surveys/ds6/ds6v26-2023.pdf). **Passages** (A-cordial and k-equitable pages). All trees 3-equitable (Speyer–Szaniszló); 4-equitable for some families only; no large-tree or bounded-degree theorem for all k in those passages.
* Barrientos, Dejter, Hevia, *Equitable labelings of forests*, 1995: **not read** (survey only). Forests of size kw, k = 3 or 4: k-equitable iff Δ ≤ 2w. This is **Bloom's** sense (each edge difference exactly w times, node labels free to differ), another notion.
* Youssef's conjecture that all trees are k-balanced (all k), quoted in the same survey: **not read**; the definition as quoted there states only the edge condition, so check the original before citing.

## Balanced sums or differences in abelian groups, large trees
Nothing with n >= C*k found. What is known has labels growing with n: [Montgomery–Pokrovskiy–Sudakov](https://arxiv.org/abs/1803.03316) (|group| = n + o(n), passages earlier),
[Adamaszek–Allen–Grosu–Hladký](https://arxiv.org/abs/1608.01577), [Letzter–Pokrovskiy–Williams](https://arxiv.org/abs/2511.11331) (abstract). [Li, rainbow maps](https://arxiv.org/abs/2610.34877) (abstract): counts graceful labellings, unrelated.

## Müyesser–Pokrovskiy follow-ups in 2026
None seen (two searches). No citation index, so incomplete.

## Hall 1952 used for blocks of nodes
Nothing found (two searches today, three earlier). Hall itself: **not read**.

## Nearest three, and how ours differs
1. **Erickson and others, Conjecture 6.3** (trees are weakly A-cordial for every abelian A). Open there; ours covers bounded-degree trees, with a threshold linear in |A|, and also prescribes the counts and treats differences. It leaves unbounded degree open.
2. **Müyesser–Pokrovskiy, section 6** (Hovey for k ≫ Δ, bounded degree). Announced, not written out; sums, large k. Ours is for every k >= 2 (including fixed k) once n >= C(Δ)k, any abelian group, sums or differences; it does not reach k close to n, where their methods work.
3. **Hovey's finite check and the k <= 7 theorems.** All trees of every degree, but one small k at a time; ours is all k at once, only for bounded degree and large trees.

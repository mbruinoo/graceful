# Dumas, "Almost all trees are graceful", read as a referee (31 Dec 2026)

**Result: the argument is not complete as written.** The completion lemma for the pendant paths (Lemma 7.2, pp. 15–17), on which Theorem 1.1 rests, is an outline; the paper says of Section 7 that some estimates are given "in outline" and that the Lean project holds the proofs (p. 2). I found no false step elsewhere. This is one AI reader's first pass.

**Copy read.** All 29 pages of `TreeClasses.pdf` from the [public repository](https://github.com/udoj/almost-all-trees-are-graceful) (PDF dated 9 Dec, 29 pp., as in [batch 7](papers_read_7.md)). The Drive copy did not turn up in my searches, so the two files were not compared.

**Statement (Thm 1.1, p. 1).** Trees counted up to isomorphism: all but a share at most e^(−cn) can take 0 on any chosen node (so are graceful), n ≥ n₀; c, n₀ not given. No condition on the tree. Thm 8.1 (p. 24) is for single trees: ≥ n/a attachment nodes of pendant paths of 3 nodes, ≥ n/a nodes of degree ≥ 8, total degree of nodes of degree > k at most n/D.

**Doubtful steps** (l = printed non-blank line of the page, approximate).

1. **Fractional matching**, p. 15 l21–26: "every balanced triple … has a perfect fractional matching … weight ≤ C/n²". No weights w, v are defined; the explicit ρ is not derived. **The most serious.**
2. **Corrections**, p. 16 l12–: the vectors u_i and the count needed in (7.2) are described in one paragraph, not carried out.
3. **Reserve**, p. 16 l27–: sets X, Q′ with properties (i)–(iii) are asserted to exist.
4. **Absorber**, p. 17 l11–16: a bipartite graph with ≤ 96r edges robust to deletions, and sets H_ij that "the construction provides". Neither is constructed; the graph is Montgomery's kind and is not cited (two references in all).
5. p. 23 l39–41: "the simultaneous estimate supplies" an attachment label. No such estimate is stated. My judgement: a routine concentration bound.
6. p. 21: the expected loads and the matching with (7.5)–(7.8) are asserted. I re-derived the loads and orders of magnitude; they hold if β is taken small. Minor.

**Checked by hand, no gap seen:** §§2–5 (counting), Lemma 6.1, the deduction of Prop. 3.2 from 6.2, the greedy step, Lemma 7.4, §7.5, Appendix A. The 28-column table (p. 19) passed a script of mine (distinct labels, lengths, degrees ≤ 8). §8 read more lightly.

**Lean.** Read only the closing statement in `TreeClasses.lean`: it matches Thm 1.1; that file has no `sorry`. Nothing built or run; other files not read.

**Against [ours](proofs/almost_all_B_31dec.md).**
* Neither Theorem 1 contains the other: ours needs a third of the nodes to be leaves; theirs (8.1) needs a very thin degree tail.
* Theorem 1.1 counts unlabelled trees, so it does not by itself give our labelled Theorem 2 (that would need c > about 0.084). Theorem 8.1 does not apply to random labelled trees: D is at least about k^(12k), the degree tail only about 1/k!.
* **But Theorem 2 does follow from their Prop. 3.2** (p. 5), if it holds (my argument, not second-read): root a uniform labelled tree at a random node; copies of their 22-node tree are linear in number, and the share of nodes their search visits tends to 0 as L grows. So their method covers our statement. The paper does not say this.

**Search** (web, one pass; no Scholar listing opened). Found no other "almost all trees are graceful" claim. [Adamaszek and others](https://arxiv.org/abs/1608.01577) allow (1+γ)n numbers. [Montgomery–Pokrovskiy–Sudakov](https://arxiv.org/abs/2001.02665) and [Keevash–Staden](https://arxiv.org/abs/2004.09947) (abstract) prove Ringel's conjecture, cyclic decompositions, not graceful labellings. [Gnang](https://arxiv.org/abs/2202.03178) and [Younso](https://hexagonmath.org/2612.01789v4) claim all large trees; proofs not checked.

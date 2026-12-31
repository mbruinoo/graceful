# Lookup: large trees of bounded degree with a fixed share of leaves (31 Dec 2026)

**For graceful labellings the class is covered only by the two claims that every large tree is graceful ([Gnang](https://arxiv.org/abs/2202.03178), [Younso](https://hexagonmath.org/2612.01789v4); proofs not checked here); no separate theorem for it was found.**
The sister statements are in print: every large tree of any degree has a ρ-labelling, so cyclically decomposes K_{2n−1} ([Montgomery, Pokrovskiy, Sudakov](https://arxiv.org/abs/2001.02665)), and every large bounded-degree tree is harmonious ([Müyesser, Pokrovskiy](https://arxiv.org/abs/2509.05280), a preprint).
[Dumas's preprint](dumas_second_read_31dec.md) does not cover the class: its Theorem 8.1 misses, for example, every tree with all degrees at most 7, and its counting Theorem 1.1 says nothing about any particular tree.

[Brief](briefs/2026-12-31_bounded_degree_lookup.md). Here n is the number of nodes.

| who | what exactly | link | date | read |
|---|---|---|---|---|
| Gnang | every sufficiently large tree is graceful (claim; follows Younso) | [2202.03178v4](https://arxiv.org/abs/2202.03178) | 27 Dec 2026 | abstract (fetch tool) |
| Younso | every sufficiently large tree is graceful, no cutoff; has a "positive leaf density" case, no separate theorem seen for it; the page says AI-generated, not human-checked | [2612.01789v4](https://hexagonmath.org/2612.01789v4) | 13 Dec 2026; v5 of 30 Dec not opened | page (fetch tool) |
| Montgomery, Pokrovskiy, Sudakov | Theorem 2.1: for large n a rainbow copy of every n-edge tree in the ND-coloured K_{2n+1}, i.e. a ρ-labelling; hence Kotzig's cyclic decomposition. Not graceful | [2001.02665](https://arxiv.org/abs/2001.02665) | 2020 | abstract, introduction, statement, concluding remarks |
| Müyesser, Pokrovskiy | Theorem 1.5, Corollary 1.6: every large tree with degree at most a constant Δ is harmonious. Theorem 1.7 and the text do not reach degrees growing with n | [2509.05280v2](https://arxiv.org/abs/2509.05280) | 6 Oct 2025 | pp. 1–4 |
| Adamaszek, Allen, Grosu, Hladký | degree O(n/log n): distinct lengths with numbers up to (1+γ)n; not exact | [1608.01577](https://arxiv.org/abs/1608.01577) | 2016 | earlier notes |
| Letzter, Pokrovskiy, Williams | every large tree: at least (1−ε)n distinct lengths with n numbers; not exact | [2511.11331](https://arxiv.org/abs/2511.11331) | 2025–26 | earlier notes |
| Dumas | Thm 1.1: all but an e^(−cn) share of unlabelled trees graceful. Thm 8.1: needs linearly many pendant paths of 3 nodes and of nodes of degree ≥ 8 | [repository](https://github.com/udoj/almost-all-trees-are-graceful) | 9 Dec 2026 | [second read](dumas_second_read_31dec.md); Lemma 7.2 only outlined |
| Allen, Böttcher, Clemens, Taraz | perfect packing, linearly many leaves, degree o(n/log n), quasirandom hosts; not a labelling of one tree | [1906.11558](https://arxiv.org/abs/1906.11558) | 2019 | abstract, earlier |

**Which trees of the class Dumas's Theorem 8.1 does not reach** (from our reading of its hypotheses): those without linearly many nodes of degree ≥ 8 (all trees of degree ≤ 7, so for instance complete binary trees), and those without linearly many pendant paths of 3 nodes. With degrees up to n/log n or a power of n, also those where too much of the total degree sits on high-degree nodes. Theorem 1.1 may or may not include a given tree of the class: it names none.

**Our own [almost-all theorem](proofs/almost_all_B_31dec.md)** does not cover the class either: it needs linearly many nodes with 12 leaves and a leaf share above 1/3.

**Limits.** Six web searches and a few pages; no citation index; Keevash–Staden not reopened; Younso v5 not opened; Gnang's and Younso's proofs not checked. "Not found" is not a proof of priority.

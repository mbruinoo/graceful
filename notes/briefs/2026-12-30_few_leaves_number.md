# Brief: trees with few leaves, a size without a tower (30 Dec 2026)

**Model:** Sonnet (a first draft along known joining rules; coarse experiments first). **Time:** three hours. **File:** `src/largetrees/FEWLEAVES.md`, programs beside it.

**Statement wanted.** For every k there is an explicit f(k), a power of k or C^k, such that every tree with at most k leaves and at least f(k) nodes is graceful. Why: [`large_trees_numbers_30dec.md`](../large_trees_numbers_30dec.md), question 1. This is a new family with a declared use: it is the case that
carries the tower in the public claim for large trees. Known: k = 4, all sizes (Huang, Kotzig, Rosa 1982, Classical).

1. Twenty minutes in our notes: README 43.8 to 43.10 and their proof files (stretches with chosen ends, junctions), `LITERATURE.md` for paths with prescribed end labels (Cattell; Gvozdjak; Traetta) and for public claims about trees with few leaves (a search shows one for at most seven leaves; see what it is, do not rely on it).
2. **Lengths comparable** (longest path at most C times the shortest): try 43.10 with bare paths in place of mixed stretches. Which of its conditions fail for bare paths, and does another ending repair them?
3. **Lengths very different.** The hard part. A short path between two long ones is a fixed small piece: can it be put inside the block of a long path near its end, as in "lopsided junctions" (43.10)? State the rule; test by program on trees with 5 to 8 leaves and 50 to 400 nodes, every labelling recounted.
4. Write what is proved with its f(k), and the first configuration that resists.

**Expected by the helm:** 2 goes through; 3 works when the short pieces hang near one end of a long path and resists when many scales meet at one node. **Ends** with a statement for a referee or the resisting configuration as a picture of a real small tree.

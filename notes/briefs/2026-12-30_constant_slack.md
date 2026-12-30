# Brief: every number used a constant number of times (k = n/C) (30 Dec 2026)

**Model:** the first writer of BOUND.md if alive (it holds the lead); otherwise a Sonnet worker for step 1 only.
**Serves the target:** README 46 needs each number used about ln n times; the conjecture is once. This is the next step between.

**Goal.** For every Δ there are C and n₀ such that every tree with n ≥ n₀ nodes, at most Δ edges per node and at least n/20 (or any fixed share) nodes that are leaves is k-gracious for every k ≤ n/C.

1. **First hour, reading only.** Do Müyesser and Pokrovskiy (arXiv 2509.05280, section 6 and the main theorem) or Montgomery, Pokrovskiy, Sudakov (Ringel's conjecture for large n) already give this, for sums or for differences, with a written proof? Search also: "rainbow embedding of bounded degree trees", "almost spanning". If yes: write two paragraphs and stop. That is a full result.
2. **The missing step** (BOUND.md section 10): number the core so that no number and no length is used more often than its quota allows. Try: number node by node, each time a random choice among the numbers and lengths still under quota; show by a martingale or differential-equation argument that a choice always exists while the core is at most 1 − ε of the tree. Then finish with the leaves (Hall 1952 and Erdős, Ginzburg, Ziv), which must also be shown to work when each pattern has only a few free nodes: this is the second place that breaks on paper.
3. **Ends the attempt:** a family of such trees where the quotas get stuck for every order of numbering, or three hours.

A fifth of the time is for your own lead. Explicit constants are welcome, not required. Output: `src/gracious/CONSTANT.md`.
Predictions of the helm: step 1 finds the sums case claimed, not written; step 2 closes for the core and gets stuck at the leaves for constant C.

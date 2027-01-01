# Brief: referee A for Theorem R (few nodes with leaves, α-labelling)

1 Jan 2027 UTC, acting helm. Model: Sonnet, a new session. **Claim:** [`few_leaves_B.md`](../proofs/few_leaves_B.md): for every m, every tree with at most m nodes next to a leaf, and large without its leaves, has an α-labelling. Given, **Proved:** `weave_B` and `leafy_ends_B` §§1–6 (with its fresh reader's additions).

**Prior work.** Part 1 (few leaves) is contained in Folz, 21 Dec 2026, Corollary 1.2 (at most c√N leaves, every size; Lean reported, not run by us), and in Zhang's claim. Part 2 (any number of leaves at few nodes) is not: Folz gives graceful there, not α. So **Part 2 is what makes this worth checking.** Spend 15 minutes on a literature search for Part 2 under its names (α-valuation, leaves or pendant edges added at few vertices, large trees).

**Attack, in this order** (the writer's own list): Lemma 6, condition 3 (two edges with constant marks; any other such pairs?); Lemma 2 and the forms (2), with Σt_r = τ; Lemma 4 and 5.3 (G ≤ 0); Lemma 1 (B), rows at least 1; §6.3 (halves that are only paths); §1 (the scale step when a big node is itself an end or inside a cluster). Two or three big nodes in one row, by your own small program for §3, and if affordable one window.

**Report** `tools/meet/referee/few_leaves_A.md`: *stands / stands with these words / breaks at*, smallest case. Do not run the page's programs before the verdict. Runs of about a minute.

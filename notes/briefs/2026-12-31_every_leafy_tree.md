# Brief: every large tree without busy nodes in which a fixed share of the nodes are leaves (31 Dec 2026)
**Model:** the stronger one, the same writer (the one strong thread). **Target theorem:** for every δ > 0 there are c > 0, n₀: every tree on n ≥ n₀ nodes with at least δn leaves and no node with more than n^c neighbours is graceful. A step on the way counts too: the same with stars of 12 leaves (properties 1 to 3 kept, 1/3 replaced by δ).
**In hand:** [almost every tree](../proofs/almost_all_B_31dec.md) (Proved); [`BEYOND.md`](../../src/blurred/BEYOND.md): the cone law, the obstacle for few leaves, the sweep. Prior work: as in the [last brief](2026-12-31_beyond_random.md).
**Order:**
1. *The step:* the cone law on whole numbers, through the middle, and joined to the star front, for any λ > 0. By hand if it can be: the cone law has no table; try to get rid of the old table too.
2. *A front from pieces every such tree has.* First the list: which pieces hanging at one edge, or around a path, must occur in linear number when there are δn leaves and small degrees (long bare paths between leaves included)? Then the density version for the worst of them. A power-saving front (n^(1−γ) lengths, errors growing only like n^(Cγ)) may be easier than a linear one: decide early.
3. A tree of this kind with **no** front would be a finding: say so with proof.
**Ends:** a theorem (unrefereed), or the exact missing lemma with its smallest case. File: `src/blurred/LEAFY.md`.
**After this:** few leaves, inside a narrow strip.

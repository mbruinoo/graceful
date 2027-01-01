# Folz's Lean proof, built and checked here (1 Jan 2027 UTC)

**Status (1 Jan 2027, 02:02 UTC): Classical** in our words (proved by someone else), computer-checked by its author and by us.

**Result.** F. Folz's Lean 4 proof that **every large enough tree is graceful** ([repository](https://github.com/Altifina-Dev/graceful-tree-lean), commit 7b849d54, [paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), 21 Dec 2026) builds here without an error, and gives the statement **in our own words** ([file](../lean/external/LargeTreesFromFolz.lean); the definition of graceful is that of [`GTCStatement.lean`](../lean/GTCStatement.lean)). It is Folz's result, not ours. No cutoff is given.

| step | outcome |
|---|---|
| read before running | build file is plain settings; in 1,142 Lean files no added axiom, no `sorry`, no `native_decide`, no macros, no own tactics, no code that runs on the machine; only local notations |
| sealed | no network, unprivileged user, our repository and keys out of sight; author's explicit go in chat |
| build | Lean 4.24.0, mathlib f897ebcf, **1,142 of 1,142 modules, 0 errors,** 14 minutes on 4 cores |
| axioms | every one of the 1,945 reports: only `propext`, `Classical.choice`, `Quot.sound` (Lean's standard ones) |
| our own statement | follows from `Cut.rainbow_spanning`; same three axioms |
| second look, `lean4checker` v4.24.0 (official; gives every step to the kernel again) | **all 1,141 modules pass,** one by one; and our own statement with everything under it, mathlib included, from an empty start (`--fresh`): **passes.** (The 1,142nd file, `Cut.lean`, only imports and prints.) |

**Also built, with the same axioms:** Corollary 1.2 (`alpha_small_leaves`: a tree with at most c√N leaves has an α-labelling, every size); Proposition 1.4 (`balanced_chains`: N ≥ C·m, m stretches: the edges missing one cut are exactly those of lengths 1 to r, no two at one node, r ≤ C·m²/N). *Their statements were read here, but not restated in our own words.*

**What this does not say.** Nobody here has read the 52-page argument; Lean's kernel and mathlib are trusted, as usual. The size from which the theorem holds is not computed. The other Lean proof of the same theorem ([walidelkersh](https://github.com/walidelkersh/large-trees-graceful)) was not run.

**Against our results.** Gracefulness of large trees in README §49 is contained in Theorem 1.1; Theorem 13 (A) in Corollary 1.2; Theorem 15 in Proposition 1.4, without the constants. Not contained: α-labellings with many leaves (Theorem R and the theorems with leaves at nodes), α-labellings for trees with long stretches and more than c√N leaves (Theorems 11, 12), and stated constants.

**Where the size stops being a number:** not looked at yet.

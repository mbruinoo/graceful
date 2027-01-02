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

## The five questions of 2 January

*Asked by the Fable helm; answered from the files of the 1 January run, nothing run again. A second reader (Sonnet) read only the statement and its definitions, without this page.*

1. **Build.** Commit 7b849d54e09d9f9ba7a8246e8aaa11318574c67a; Lean 4.24.0; mathlib f897ebcf72cd16f89ab4577d0c826cd14afaafc7. Built by the acting helm, `lake build Cut`, 01:28 to 01:41 UTC on 1 Jan: "Build completed successfully (3205 jobs)", exit 0. lean4checker: 1,141 modules OK, 0 bad; ours with everything under it from an empty start: exit 0.
2. **The theorem, copied.**
   ```lean
   theorem rainbow_spanning :
       ∃ N₀ : ℕ, ∀ {V : Type u} [Fintype V] (G : SimpleGraph V),
         G.IsTree → N₀ ≤ Fintype.card V-1 → Rainbow G
   ```
   `Rainbow`: an injective map to `Fin (card V)`, so to 0..n−1, and two edges with the same absolute difference (taken in ℤ) are the same edge. `SimpleGraph` and `IsTree` (connected, acyclic) are mathlib's. That is the usual statement. **The threshold is existential only.** Our [own statement](../lean/external/LargeTreesFromFolz.lean) follows, for V : Type.
3. **Axioms.** For this theorem: `propext`, `Classical.choice`, `Quot.sound`. In the whole source no `sorry`, `axiom`, `native_decide`, `unsafe`, `implemented_by` or `extern`; `admit` occurs only as a word and as the name of a structure field; `set_option` only for time and depth limits. mathlib's checkout is at the commit above with no edited file, and so are the other packages. Its compiled files came from the official cache; the run from an empty start gave those under our statement to the kernel again.
4. **Nothing assumed.** The theorem has no argument except the tree and its size; no extra class, structure or `variable`. Paths satisfy it at every size, so it is not empty. The second reader followed the proof down four levels: each named piece is built, not assumed. Below that the kernel vouches, not a reader.
5. **What ours adds.** README §58 gives a number: a tower of 19 tens. **Made redundant by Folz, as far as "graceful for large n" goes:** the large-tree statements of §49, and §§55 to 57 without their numbers. **Not redundant:** the numbers; α-labellings with many leaves, or with long stretches and more than c√N leaves (§49). §§43 to 48 contain statements for all sizes, or about remainders and nearly graceful labellings; they were not compared line by line.

**The consequence.** The Graceful Tree Conjecture is now a finite problem: trees from 36 nodes up to a size that no computer can reach.

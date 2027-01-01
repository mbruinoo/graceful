# Brief: reader B on the midpoint rule

1 Jan 2027 UTC, acting helm. Serves README §59. Model: Sonnet ([referee A](../../tools/meet/referee/midpoint_A.md): A, B, C hold, wording repairs only). About an hour.

1. Write the clean proof of A, B, C, the convex version and the bound for trees with L leaves in one file, `notes/proofs/midpoint_B.md`, redoing each step. Words table, a worked example of at most 7 nodes, own check under a minute. Everything there should be by hand except C's three thresholds.
2. **Correll's bound** (README of github.com/bcorrell/Graceful-Permutations, read only, nothing run or copied; the paper is not there): the path count is claimed to be at most 2·∏ over j < n−1 of (1 + ⌊√j⌋), because the j longest arcs form at most ⌊√j⌋ paths. Try half an hour for your own written proof, for instance by adding up distances from the centre: the lengths n−1, …, n−j need Σ over arcs of (|x′|+|y′|) ≥ Σ ℓ, at most two nodes share a distance from the centre, and p paths have 2p ends. If it works, put it in the file, credit the statement to Correll, and use it for B and C in place of U(n) where it is stronger. If it does not, keep U and name the claim.
3. Repair [`path_outside_in.md`](../path_outside_in.md) as referee A lists (literature, wording of D to F, title "may have"), with a line at its head pointing to your file.

End with: does your own check pass, what did you change or add.

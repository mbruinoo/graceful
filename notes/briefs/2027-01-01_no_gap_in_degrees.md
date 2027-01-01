# Brief: can the tower in "large enough" be taken out?

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 1. Model: the stronger one (a proof idea with no known route; the cheaper pass, the [cutoff map](../cutoff_map.md), named this as the best single target).

**Why now.** Six attempts today at a step for every size have ended ([exceptions](../exceptions.md), [fixed rules](../proofs/fixed_rules_B.md), [large rules](../large_rules.md), [two holes](../two_holes.md), [coarse tree](../coarse_tree.md)). The other end of the gap has had one reading and no attempt. A stated size, even a huge one, would be a theorem that nobody has, and each exponential taken off makes the open range smaller. It does not by itself close the gap; say so.

**Where the tower comes from** (cutoff map, "What dominates"): Folz's middle case, §13.1 with §15, splits nodes into hubs (very many neighbours) and the rest, and wants a wide gap between the two kinds. To find a gap it tries about 1/ω scales, each an exponential of the last.

**The question.** Can nodes of *every* number of neighbours be placed by one rule, with weights that depend smoothly on the number of neighbours, so that no gap is needed? Or can the gap be made only polynomially wide?

**Read:** Folz's [paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf) §§2, 4, 13 to 16 (read only; run nothing, copy nothing into the repository: no licence); our map; our own treatments of busy nodes: README §49 (Theorem V, n^(1−c) leaves; growing largest degree), [`unequal_B`](../proofs/unequal_B.md), `notes/large_trees_numbers_30dec.md`; and how Adamaszek, Allen, Grosu and Hladký (degree to n/log n) and Montgomery, Pokrovskiy and Sudakov (all trees, for Ringel) treat high degrees: MPS need a split into kinds too, find out whether theirs costs a tower.

**Do**
1. State exactly what the gap is used for: which inequality fails for a node of middling degree. One page.
2. Try to repair that one place: smooth weights; or placing nodes in order of degree, each scale seeing only the larger ones; or pigeonhole over scales that are powers and not exponentials.
3. If it works on paper: what size comes out then (levels of exponent only), and what is the next worst step?

**Success:** a lemma that replaces §13.1's gap, with proof; or a precise reason why a gap is needed (an example of a tree with degrees at every scale on which the method fails). **Ends the attempt if** item 1 shows more than two separate uses of the gap that need different repairs. **Report** `notes/no_gap_in_degrees.md`, result first.

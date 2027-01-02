# Brief: the few-leaves case with 0 on a node named in advance

2 Jan 2027 UTC, acting helm. Target: Van Bussel's conjecture for all large trees. Model: the stronger one (an opening in a long proof has to be rebuilt; the same kind of step as [Theorem M](../zero_middle_case.md)). Up to three hours.

**Aim.** *There are A and n₀ so that in every tree with N ≥ A·m edges (m stretches) and N ≥ n₀, every node that is no leaf can carry 0.* No number needed. For a leaf: the leaf rule of README §15, as in Theorem M; the exceptions D(a,b) with a long path hung at the middle live here too, with v at the far end, so a leaf can only be promised when the tree without its bare path is still large with few leaves.

**Start from** the map in [`zero_anywhere.md` §6](../zero_anywhere.md), first row: [Theorem L](../proofs/long_stretches_number_B.md). A new start of the outer opening with v on place 0 of X and a neighbour on place 0 of Y; (I1), (I4) and the width (W1) again for it. "Lemma O stands in the way, nothing after it." Borrow from Theorem M what fits: start sites, the parity shift by one.

**Prior work.** Theorem L is after Folz; α-labellings of these trees are classical for paths with any node on 0 (Rosa, and Cattell for the end numbers), and [Lemma: few nodes with leaves](../proofs/few_leaves_B.md) is ours. Dumas' Theorem 8.1 does not cover them (it wants many nodes of degree 8). Word search of Folz and Long: nothing on a named node.

1. The hard places for v: next to a leaf; a node of degree 2 in the middle of a stretch, or next to its end; a branch node with very many short stretches; a node all of whose stretches are single edges; the whole tree a path, or a spider with v near the centre. One line each.
2. What the later steps ask of the opening, item by item, as in Theorem M §1.
3. The theorem as a change to the existing proof.
4. Check on real trees what can be checked, by your own program.
5. A fifth for your own lead. If this is done early: the plan for the last case, few non-leaves ([Theorem Z](../proofs/theoremZ_B.md) with a size linear in the rest, v further from the pile, several piles).

**Ends the attempt:** a large tree with few leaves and an inner node that cannot carry 0 (report at once), or an item the later steps need that the new start cannot give.

**Report** `notes/zero_few_leaves.md`: result first, picture, Words table.

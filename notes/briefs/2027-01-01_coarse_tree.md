# Brief: many easy pieces on a coarse tree

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 3. For the fresh-eyes writer if that session is alive. Model: the stronger one (no known route; the cheaper pass [two holes](../two_holes.md) has just closed the nearest one).

**Why.** Two unknown trees that are each a fixed share of a large tree cannot both have holes ([two holes](../two_holes.md) §1: k₁{1 … t₁} and k₂{1 … t₂} must not meet). The escape named there: **a piece with an α-labelling can be placed with any shift added to its lengths,** so any number of such pieces can sit beside each other, each using one interval of lengths and two intervals of numbers.

**The question.** Cut a tree T into pieces of nearly one size t, each with an α-labelling with its joining nodes where they are needed, and at most one unknown piece. Then what is left to solve is a labelling problem on the *coarse* tree with about n/t nodes: which interval of lengths and which two intervals of numbers go to which piece. **Is the coarse problem again of the kind we started with, so that the step repeats?** If so, size drops by a factor t at each step, with no repeated branches asked for.

**Prior work, read before you start, and stop at once if it is the same:** [`src/layout`](../../src/layout/WRITEUP.md) ("the rule does not scale by itself": find out exactly why, this is the point), README §§12 to 15, 40 to 44 (joining at a chosen node), Theorem 11 and the spread page (plans for long stretches), `CLIMB` (every tree cut into 12 small branches), [`papers_read_5.md`](../papers_read_5.md) (Koh, Rogers, Tan 1980, Theorem 5: copies on a host tree), Mavronicolas and Michael (survey summary: trees of equal size may replace each other). The ledger for "block", "window", "coarse".

**Do**
1. State the coarse problem exactly for pieces of *equal* size and equal sides first. What does a joint cost (two pieces share a node, or are joined by an edge)? What must the coarse labelling satisfy beyond graceful?
2. Unequal sizes and sides: how much slack is there, and what pays for it (leaves, single edges, one unknown piece with a hole)?
3. Which trees cannot be cut this way at all (a node with many branches; pieces without an α-labelling)? Do they fall to a tool we have: leaves on v, legs at v, the stretch, a hole?
4. **Measure** only to kill: all trees to 12 or 13 nodes with t = 2 or 3; random trees at 50 and 100.

**Success:** a coarse step stated and proved for a class named by what it cuts off; or a proof that the coarse problem must leave the class (and what it becomes). **Ends the attempt if** the joints force a condition on the coarse labelling that grows with every repetition; say what it is. **Report** `notes/coarse_tree.md`, result first, with a real small tree, its pieces coloured, beside the coarse tree and the linear diagram.

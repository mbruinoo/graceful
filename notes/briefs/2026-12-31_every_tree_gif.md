# Brief: one GIF for "every tree, error below every power of n" (31 Dec 2026)
**Model:** Sonnet (a picture from a finished proof). **Serves:** EXPLAINER section 10. **Source:** [`small_power_B_31dec.md`](../proofs/small_power_B_31dec.md), [the still](../../figures/small_power.png), [the way of the last GIF](../../src/figs/every_tree_gif.py).
**Show, for a reader with no background,** one tree of 25 to 35 nodes with a long path and a busy node, in one GIF of 12 to 20 seconds, at most 3 MB, 760 px wide:
1. the tree; the first few nodes are cut out (red), the parts between them light up one after another, each touching at most two red nodes; the second cut inside every part (blue), the third (green): "after three cuts nothing is left";
2. below it the line: whole sets go in one after another, each set at once, its nodes at both ends of the free numbers; arcs appear;
3. the list of lengths fills up next to 1, 2, 3, …; the largest distance is shown at the end.
Words on the picture: nodes, edge, length, "cut". No other terms. The numbering drawn is checked by the script (each number once, distance counted from the edges); if the times are found by tries and not by the plan, the caption says so. Look at first, middle and last frame before handing in.
**Files:** `figures/explain/10_small_power.gif`, a PNG of the last frame, `src/figs/small_power_gif.py`. Put it into EXPLAINER section 10 where the comment `GIF HERE` stands. **Ends:** the GIF, seen and right.

# When can a piece come off? (7 Dec)

**Leaf rule.** In a graceful placement with brackets of lengths 1..m, let v be a leaf whose bracket has
length r. Closing the cell v leaves a graceful placement **if and only if the brackets passing over v
are exactly the brackets longer than r** (every longer bracket passes over v, no shorter one does).

*Argument.* Closing cell v shortens by one exactly the brackets passing over v and leaves the others alone.
Write S for the set of lengths passing over v and K for the rest (without r). The new lengths are K ∪ (S − 1)
and must be 1..m−1. If S = {r+1..m} then K = {1..r−1}, S − 1 = {r..m−1}: graceful. Conversely, a bracket over v has length L ≥ 2 (a bracket of length 1 passes over no cell), and for L in S the
value L − 1 must not be in K, so L − 1 is in S or equals r; hence S = {r+1..r+k} (no L < r can be in S: descending from it would put 1 in S). If r + k < m then r + k + 1 is
in K and S − 1 = {r..r+k−1}, so length r + k is missing. So S = {r+1..m}.
Status: argument above, checked on every tree placement with 4..10 vertices (`removable.py`, 0 mismatches);
refereed by BC and BD (no gap; `explore/referee_bp_BC`, `explore/referee_bp_BD`); now Lemma LR in README §15. It is the add-a-leaf move read backwards: opening a cell lengthens exactly the brackets over it, and the
new leaf takes the one length left free.

**Picture.** A leaf can come off exactly when its vertex sits under all the longer brackets and beside all the
shorter ones. The end vertices 0 and m qualify only with the longest bracket (the classical "delete the 0–m leaf").

**How often (Observation, every tree placement, n ≤ 10 vertices; `removable.out`).**
Share with a removable leaf: 100, 83, 90, 82, 78, 72, 68 % at n = 4..10; with a removable 2-leg: 50, 83, 55, 40,
30, 23, 18 %; with neither: 0, 0, 10, 15, 19, 24, 29 %. So most placements can step down, but the share that
is stuck grows by about five points per vertex.

**Up-and-down, general trees (`treeud.cpp`, `treeud_dumbbell.out`).** The 19-vertex dumbbell (not buildable by
leaf + 2-leg additions) is still not built with removals inside the tree, nor with an extra leaf on each end,
but IS built with a temporary 2-leg hung at the middle of the spine and then removed. `treeud` and `spiderud`
agree on 13 spider holes (two implementations).

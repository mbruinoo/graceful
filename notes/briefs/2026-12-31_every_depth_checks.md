# Brief: checks of "every fixed depth" (31 Dec 2026)
**Page:** [`EVERY_DEPTH.md`](../../src/blurred/EVERY_DEPTH.md). Claim: for fixed D and ε, error at most K(D, ε)(|U| + n^ε). **Serves:** the target; the largest claim of this line so far. **Prior work:** as in UNEVEN section 8; no error bound of this kind was found there.
**Referee A** (Sonnet: a first attack, partly by program), in this order:
1. *Lemma 1, the repair process.* Play it by hand and by program on small three- and four-layer trees with K-sized thresholds. Who is in which P_i after a parent is thrown out and takes its children along? Can V of a family change when a LATER family is cored? When "everything after it is run afresh", are nodes that a later core had thrown out back in play, and is every bound on |P_(i+1)| still counted over all cores? Does the length of the list stay fixed while it is rerun? Does the dictionary count allow for families that vanish into Z or are new?
2. *Families put into Z* and the restart with fewer layers below: does taking nodes out change V of families already declared regular?
3. *(6):* the chain of families, "without adding up".
4. *(3):* the loss KΛ per layer, and one order of choosing β, κ, K₀, K for all layers with no circle.
5. *(2):* the choice lemma needs drafts of children independent of each other given the parents' moments, and bounded row sums: check both.
6. *The last stretch,* nested over all layers; the extra nodes.
7. Cases nobody names: families of one node; a layer missing in part of the tree; leaves and non-leaves in one family (V = (1, 0, …)); many families of siblings under one family; U with many contacts.
**Reader B** (the stronger model, because it is the deciding read), after A: one clean page `notes/proofs/every_depth_B_31dec.md`, all constants' dependence in one table, own check, by hand wherever possible. May use whatever is simpler in [`uneven_B`](../proofs/uneven_B_31dec.md) once the fresh reader has passed that page. If B changes the argument, a fresh reader follows.
**Ends:** a verdict. A fatal gap is told to the writer at once.

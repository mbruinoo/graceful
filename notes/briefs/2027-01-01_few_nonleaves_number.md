# Brief: nearly all leaves, with a number

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 1. Model: the stronger one. **For the slot after the finish on a tree.**

**Wanted.** An explicit D such that every tree with n nodes of which q are not leaves, n ≥ D·q, is graceful (F. Folz's Proposition on few non-leaves, with a number).

**Hits.** [Our map](../cutoff_map.md), Table 2: about 10^(10^28) as written, from one rounding error for each type of component (§10.4); its §5 has an untested idea with balancing vectors that would bring it to about 10^300. [Liu](../papers_read_6_liu.md) claims n ≥ 10^1500·q (unchecked, read by us once): look first whether that proof is short enough to be written out and checked instead. README §49, "any number of leaves at the nodes between them". Folz's [paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf) §§9 to 12: read only, nothing run or copied.

**Any finite D will do.** The shortest way, not the best number. 10^(10^28) costs the joint size two more exponentials and no harm.

**Write** `notes/proofs/few_nonleaves_number.md`, as in the [sister brief](2027-01-01_long_stretches_number.md): proof in our words with constants, or the step that gives none.

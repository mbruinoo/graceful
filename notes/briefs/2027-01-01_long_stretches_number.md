# Brief: long stretches, with a number

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 1. Model: the stronger one (a long proof to be redone with constants; no cheaper pass can judge it).

**Wanted.** An explicit A such that every tree with N edges and m stretches, N ≥ A·m, is graceful. (A stretch is a bare path between two nodes that are leaves or have three or more neighbours.) That is F. Folz's Proposition 1.4 with a number. With the [middle case](../proofs/middle_case_B.md) and [few non-leaves](2027-01-01_few_nonleaves_number.md) it gives one written size for **all** trees.

**Hits.** [Our map](../cutoff_map.md), Table 1: no exponential seen, every choice a number. [Theorem 11](../proofs/spread_B.md) (every stretch ≥ 30000·√N, Proved), [Theorem 12](../proofs/below_root_B.md), [Theorem 15](../proofs/unequal_B.md) §6 (bounded degree, logarithms; not yet Proved): see first whether one of them, or [Lemma Q](../proofs/contacts_B.md) and the [reserve](../proofs/reserve_B.md) with fixed errors, shortens a step. Folz's [paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf) §§2 to 8: read only; nothing run or copied; method credited.

**We need less than the proposition:** graceful is enough (no matching on one side of the cut), N may be as large as you like in terms of A, and A may be wasteful. Any finite A that can be written down will do. Take the shortest way, not the best number.

**Write** `notes/proofs/long_stretches_number.md`: a proof in our own words with every constant, or **end early** with the step that gives no number. §1: theorem, credit, plan. Last: A, and a list of whatever is still taken from that paper.

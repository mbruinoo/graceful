# Brief: the middle case with 0 on a node named in advance

2 Jan 2027 UTC, acting helm. Target: [0 on every node of every large tree](2027-01-01_zero_anywhere_large.md). Model: the stronger one (an opening in a long proof has to be rebuilt; the map was made by the same model and says this is the first step). Up to three hours.

**Aim.** *For each η > 0 there is a size from which every tree with at least ηn leaves and at least ηn other nodes has a graceful labelling with 0 on any one node v named in advance.* No number needed.

**Start from** the map in [`zero_anywhere.md` §6](../zero_anywhere.md): a new start for [Lemma O2](../proofs/opening_B.md) with v on left 0 and a neighbour of v on right 0; everything after the opening in [`middle_case_B.md`](../proofs/middle_case_B.md) uses items 1 to 8 only. Folz's own version of the case (with no size) may be simpler to change: compare first, and choose.

**Prior work.** Dumas, Theorem 8.1 (our [reading](../papers_read_7.md)): a named node, for trees with many nodes of degree at least 8 and few edges to cut; the four longest edges are put at the root after leaves at v are removed. Folz, Long, Liu, Choi: no statement on a named node found by word search.

1. List exactly what the later steps ask of the opening, and check each item for the new start: the largest lengths, the balance of the two ends, which nodes are already used.
2. The hard nodes v: a leaf (leaf rule, README §15), a node with one neighbour besides a leaf, a node with very many leaves, a node with very many neighbours that are not leaves, v itself one of the busy nodes. Each needs one line.
3. Write the theorem with its proof as a change to the existing one: what stays word for word, what is replaced.
4. If it is done early: the same for the few-leaves case, [Theorem L](../proofs/long_stretches_number_B.md) (Lemma O, (I1), (I4), (W1)).

**Ends the attempt:** an item the later steps need that the new start cannot give, shown on one kind of tree.

**Report** `notes/zero_middle_case.md`: result first, a picture, Words table.

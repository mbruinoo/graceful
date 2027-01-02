# Brief: 0 at any distance from one big pile: finish the list

2 Jan 2027 UTC, acting helm. Target: Van Bussel's conjecture for every large tree, the case of nearly all leaves. Model: the stronger one (kernels with tied numbers). Up to three hours. Fresh worker; the writer's session is full.

**Aim.** *A fixed tree, one node p with b more leaves, b large: every node can carry 0, apart from the exceptions of Van Bussel.* Distance 0 and 1 are **Proved** ([Theorem Z](../proofs/theoremZ_B.md)). Distance 2 and more: [the opening](../zero_few_nonleaves.md) does all trees but those where a head keeps a leaf or legs its number does not allow.

**Start from** `zero_few_nonleaves.md` §3 and §4 (the three ways that should settle the rest, and the parity statement) and its `linear.py`.

1. v at distance 2. List the kernels (branches at q₁ and at v), by remainder of N. Find the class where parity forbids the opening, and a second opening for it, as in Theorem Z §4.
2. All distances from 3 on: one argument, by reducing to distance 2 or 3 if possible (two more path nodes, two more numbers at the ends).
3. The true exceptions: the far end of a path at the middle of D(a,b), and the trees beside them (with a leaf or more added at that end): these must come out of the argument, not be left aside.
4. Look first whether a cleverer choice removes the list: for example which of several neighbours of v stands on the path's side, or p not at an end.
5. If this closes early: linear size, by Folz's paths from marked nodes ([Theorem F](../proofs/few_nonleaves_number_B.md) §2).

**Prior work:** as in the [first brief](2027-01-02_zero_few_nonleaves.md). **Ends the attempt:** a tree off the list that fails for all large b in one remainder class (report at once).

**Report** `notes/zero_distance_finish.md`: result first, picture, Words table.

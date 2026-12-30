# (S) in Lean with any constants: the chosen argument

Base: `notes/proofs/short_B_30dec.md`, with every number made as large as convenient.

1. **Only c = 2k−1 is needed** (k = size of A).  A node with 2k leaves: take 2k off.  At most one node stops being a
   leaf's parent and becomes a leaf, and 2k edges pay for it (`2k·inner ≤ const + edges`).  So (S) is needed only for
   trees with fewer than 2k leaves at every node.
2. **No tail bounds.**  A second moment over all numberings x of the other nodes: indicators of events that are
   independent in pairs.  So (bad numberings)/(all) is O(1/n), and the sum condition holds for at least 1/k of them.
3. **Free nodes.**  Many leaves: I = all leaves.  Few leaves: I = a greedy set of degree-2 nodes, all within 2 steps
   of degree 2, pairwise at distance ≥ 4.  The two neighbours of u ∈ I get x(v') = x(v) + e_class(u).
4. **Hall's theorem** (not in Mathlib).  Change z at two places at a time, keeping one index as a spare.  The active
   index takes a free number and throws out the holder of its difference.  No index is ever thrown out twice:
   the two free numbers always add to z(active) + z(spare) + (the two free differences).
5. **Filling.**  Erdős–Ginzburg–Ziv blocks plus Hall, after the excess is placed by the swap lemma (and, with two
   neighbours, pairs {t, t+e_i}: paths from 0 for parity, whole cycles, moves, half cycles for the sum).
6. A = Π ZMod d_i by the structure theorem.
7. **Differences** (`Gracious.lean`): h = ±f by the colour turns differences into sums. Few inner nodes: inner nodes 0,
   and the bottom leaves get as many −a as a.

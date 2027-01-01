# Brief: the set of waiting pairs as an induction hypothesis

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 3: a rule for every size. Model: Sonnet (programs, a tournament). About two hours.

**The object.** Rooted tree (T, v) with m edges, v on 0. A labelling *with one spare* gives the other nodes different numbers from 1..m+1 and the edges different lengths from 1..m+1. One number a and one length b are left over: the **waiting pair (a, b)**. P(T, v) = the set of all pairs that occur. If (b, b) is in P, one leaf at v finishes; (m+1, m+1) in P means graceful with v on 0. Seen for all rooted trees to 13 nodes: some (b, b) is in P ([one pile](../one_pile.md) §1, [notes](../reusable_lemmas.md)).

**Why look.** P moves simply when the tree grows at the root:
* new root above v: turn the numbers round (x to m+2−x) and put 0 below. (a, b) becomes (m+2−a, b) one size up. Check this first; it is one line.
* a leaf at v: fills (b, b), or takes the new top and leaves (a, b) as it is.
* two trees joined at the root: unknown, **the missing step**. Try: one tree keeps its numbers and the other is spread round it (Kotzig, Rosa: α-labellings; our [slot sets](../../README.md#39-slot-sets-carry-the-set-of-places-not-one-labelling) carry the places of the root in the same spirit, but need a gap with every arc above it; P does not).

**Do.**
1. *Coarse:* P for all rooted trees to 10 or 11 nodes; pictures of P as a square grid for a path, a star, a spider, the worst tree. Guess first.
2. *Tournament:* one-sentence properties of P that every rooted tree has (for example: every row a has a pair; every column b; all pairs of the right parity; all pairs with a + b in some range; a share of the grid growing to 1). Killed by the first counterexample; exceptions allowed if they are one family that can be named.
3. *For each survivor:* does it pass through the three moves? For the join, measure which properties of P(T₁, v) and P(T₂, v) decide P of the union: is P of the union determined by the two sets and the sizes? If two pairs of trees with equal sets and sizes give different unions, say so and give the smallest case; then ask the same for what must be carried besides P.
4. Throw survivors at larger trees (20, 30 nodes) with a SAT solver.

**Ends** if no property survives to 12 nodes, or if none that survives says anything about a join. **Report** `notes/waiting_pairs.md`, answer first; program in `src/pairs/` (a new folder if the name is taken); picture `figures/waiting_pairs.png` (one small tree with a waiting pair, its linear diagram, and its grid P).

*Earlier, different:* growth placements with one spare label (README §19, S1); k holes in spiral labellings (`src/attack2/stems`). Read those two places for ten minutes.

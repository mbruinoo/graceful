# Brief: from a few long lengths to all of them

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 3; README §59. Model: the stronger one (no route known). One thread, about three hours, no sub-agents. Start from [the j longest lengths](../longest_lengths.md), "What is missing for a share of n".

The expansion stops at j about log n. Two other ways in:

1. **One branch node, how much does it gain, and where?** Take the path and the path with one leaf moved inward (and three long legs). In a random graceful labelling of the path, read off locally what the branch node could do. Does N(tree)/N(path) tend to a number above 1 as n grows (counts to 18 or 20 nodes; sampling beyond)? Is it a product over the branch nodes when they are far apart? If so, §59 for trees near the path becomes a statement about *one* local quantity: name it, and say what would prove it is above 1.
2. **Outside in.** Build the numbers 0, n−1, 1, n−2, …; the state is a set of partly built pieces. Compare T with the path state by state: is there a weight on states for which T leads at every step up to n/2? Test on all trees to 10 nodes.
3. **Splitting a spider's leg** keeps or raises L_j for every j (Observation, 12 nodes). Two legs joined end to end against the same two hung at the centre: both trees share everything but one edge. So compare, over all numberings of the two pieces, the two ways to put in the last edge. Write the exact inequality; is it a statement about the two-dimensional table (number on the centre, number on the leg's near end or far end, missing length)? A proof here gives **every spider**.

Spend most of the time on whichever shows life in the first half hour; my guess is 3.

**Known hits:** §59 and its notes; [spiders in print](https://arxiv.org/abs/2605.14295); [partners](../partners.md) (no local matching for one leaf); [shift order](../shift_order.md) (c): no local matching across a shift. So do not look for a small local change.

**Ends** at a proof for one family at all sizes, at an exact inequality that is tested and would suffice, or after three hours. **Report** `notes/path_outside_in.md`, answer first, picture with a real small tree.

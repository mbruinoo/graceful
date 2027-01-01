# Brief: all of the j longest lengths

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 3; the missing step to README §59. Model: the stronger one (no route known); the writer of [path_mean](../path_mean.md) if alive. One thread, about three hours, no sub-agents.

**D (Observation, all trees of 7 to 11 nodes).** L_j(T) = number of numberings 0..n−1 in which all of n−1, …, n−j occur. *L_j(T) ≥ L_j(path) for n ≥ 7 and every j.* j = n−1 is §59 and implies the Graceful Tree Conjecture. j = 2 is argued on the page; j = 1 is equality.

1. **j fixed, n large.** The j longest edges sit on about j low and j high numbers. So L_j is a sum over small forests F on those numbers of (copies of F in T) × (rest)!. To leading order only forests with the fewest parts... find which, and whether the path is lowest for every fixed j once n is large in terms of j. Then j = 3 exactly.
2. **The pattern.** Write L_j as a sum over the ways to place the j longest edges one after another (growth placements, [README §2, §4](../../README.md)); which statistic of T grows at each step, and is it least on the path each time? The ratio L_(j+1)/L_j is *not* always at least the path's when j is near n−1: say from where, as a share of n, and what the lead built up by then is.
3. **How far can j go?** j up to a fixed share of n for all trees would already be new: compare with the largest number of different lengths known for every tree (README §48).
4. Spiders, splitting a leg: does L_j rise for every j there?

**Known hits:** sets of lengths in general **Fail** ([path_mean](../path_mean.md), 10 nodes); L_(n−1) falls along some shifts, so use the path itself; counting small subtrees: the path has the fewest copies of small trees other than paths, and the star and path are the ends for many counts (Csikvári; Bollobás and Tyomkyn on walks and paths in trees). Search "number of subtrees, path minimal".

**Ends** at a proof for every fixed j, or for a share of n, at a counterexample to D, or after three hours. **Report** `notes/longest_lengths.md`, answer first, with a picture on a real small tree.

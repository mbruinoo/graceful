# Brief: one spare number, any node on 0, any length left out

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 3. Model: Sonnet. About an hour and a half.

**The statement (Observation to 14 nodes, [waiting pairs](../waiting_pairs.md)).** *Tree with m edges, any node v, any length b in 1..m+1: put 0 on v and different numbers from 1..m+1 on the other nodes so that the edge lengths are all of 1..m+1 but b.* With b = m+1: lengths exactly 1..m, one number spare, **v chosen in advance and no exceptional trees.** Graceful with v on 0 has exceptions; this has none seen, so it is a cleaner thing to prove by induction.

1. *Literature, half an hour:* near graceful and nearly graceful (Frucht; Rosa; Cahit), 1-hypergraceful and range-relaxed graceful labellings (Van Bussel), "graceful labelling with a prescribed vertex 0", Liu's and Younso's positive consistent labelings, perfect systems of differences. Is the statement, or the case b = m+1, in print as a conjecture or for some class?
2. *Kill it if it can be killed:* the families where v on 0 is known to fail ([README §43, §50](../../README.md), class D), with one leaf more or less; paths with v near the middle and small b at 50 and more nodes; stars of stars. A second program for 13 and 14 nodes.
3. *Classes for all sizes:* paths (any v, any b), then caterpillars. The spare number should make short arguments possible where the exact statement needs cases.

**Ends** at a counterexample, or after step 3 for paths, whichever way it goes. **Report** `notes/every_length_spare.md`, answer first; a picture of one small tree (6 or 7 nodes, v an exceptional node) with two of its labellings, b = m+1 and b = 1, in `figures/every_length_spare.png`.

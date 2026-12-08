<!-- Helper hand-back, saved verbatim by the coordinator. -->

Findings. Every search finished, well inside the 25-minute cap, and none hit a timeout.

1. S(6,13,20), 40 vertices: **buildable**. The search found a build after visiting 27,143 states in about 0.3 s. The build starts from the centre–first leg vertex edge, with the centre labelled 0. It uses 33 moves: 28 L and 5 D. The separate checker replays it from the definitions and confirms that every step is graceful and that the final placement covers all of T.
2. S(5,20,26), 52 vertices: **not buildable (exhaustive)**. 560,660 states were visited from all seeds, taking about 7–9 s. Observation: no LD build exists for this tree.
3. S(5,16,33), 55 vertices: **not buildable (exhaustive)**. 547,812 states were visited, taking about 7–9 s. Observation: no LD build exists for this tree.
4. S(2,2,10), 15 vertices: **buildable**. The first search path succeeded after 15 states; the build has 12 moves and passes the checker. An exhaustive run reaches 148 distinct final placements across 5,528 states.

The full exhaustive count for S(6,13,20) is 1,724 distinct final placements across 737,888 states. For the two not-buildable spiders, the count is 0 finals, with the same state totals as above.

**Check against small.txt / bc.out:** all 36 trees agree exactly (uni/thin/leafy/spider trees on 8, 9 and 10 vertices), with no disagreements. Both of my move generators match: the fast one and the naive one described below.

**How the "not buildable" verdicts were checked:**
- **Exact state keys.** There is no hash-collision risk: each state is stored as an exact 384-bit key (6 bits per vertex, label+1, 0 meaning unplaced). The hash function only picks a table slot, and keys are compared in full.
- **Reversed move order.** A second run with the move order reversed gave identical state counts: 560,660 and 547,812.
- **Naive generator.** A second, naive move generator (BRUTE=1) builds every gap choice and every new-vertex assignment straight from the definitions and tests gracefulness directly. It gave identical state counts on both big spiders (about 185 s each). It also gave identical state and final counts to the fast generator on six mid-size spiders up to S(5,8,10), and on all of small.txt.
- **Small-tree comparison.** The small.txt counts above match bc.out.

**What the search covers:**
- **Seeds:** every edge {u,v} of T in both orientations (u=0, v=1), so 2(n−1) seeds, all sharing one visited set.
- **Moves:** all L moves (gap g in 0..m+1, any new vertex w of T next to the placed subtree, joined to its unique placed T-neighbour). All D moves (g1≤g2 in 0..m+1, an ordered pair of distinct new vertices getting labels g1 and g2+1, each joined to its own old placed neighbour, which may be the same vertex). A vertex whose only placed neighbour is the other new vertex is never allowed, so the two new vertices are never joined to each other.
- **Legality:** the full graceful condition on the enlarged tree.
- **Memoisation:** depth-first search with every visited state remembered, and no quotienting by automorphisms. Because vertices are distinguishable, the "not buildable" verdicts are exhaustive over these moves and seeds.
- **Not covered:** any other move type (for example one that adds three leaves, or relabels without inserting gaps); seeds other than a single edge labelled 0/1; and any tree other than the ones listed.

**Fast legality test:** for each g1 it sweeps g2 in steps, updating the stretched lengths of the old edges and tracking collisions plus the sum and sum of squares of the lengths present. From those it solves directly for the two missing lengths, then looks up which old vertices can supply them. Per state this costs O(m²).

**Files**, all in /home/user/graceful/src/attack2/explore/referee_ld_spiders/ (nothing committed; this folder is not under git control from my side, and I made no commits):
- /home/user/graceful/src/attack2/explore/referee_ld_spiders/ldsearch.cpp — the search. Run it as `ldsearch build|count [cap_seconds] [order 0|1]`, with trees as "tag u v u v ..." lines on stdin; setting BRUTE=1 switches to the naive generator.
- /home/user/graceful/src/attack2/explore/referee_ld_spiders/checkmoves.py — the replay checker. A corrupted move file was confirmed to be rejected.
- /home/user/graceful/src/attack2/explore/referee_ld_spiders/spiders.py and spiders.txt, plus sp1.txt–sp4.txt — the spider edge lists. Numbering: centre 0, then the legs in order a, b, c, each numbered outward.
- /home/user/graceful/src/attack2/explore/referee_ld_spiders/mid.txt — the mid-size spiders used for the fast-vs-naive comparison.
- /home/user/graceful/src/attack2/explore/referee_ld_spiders/S6_13_20.moves and S2_2_10.moves — the verified builds. The format is a TREE line, a SEED u v line, then lines "L g w" or "D g1 g2 w1 w2", where w1 gets label g1 and w2 gets g2+1.
- Outputs:
  - build_fast.out — fast build runs for the four spiders
  - brute2.out, brute3.out, brute4.out — naive-generator build runs
  - count_spiders.out — exhaustive counts for the spiders
  - small_counts.out — the small.txt counts
  - mid_fast.out and mid_brute.out — the fast-vs-naive comparison
- The compiled binary `ldsearch` is also in the folder.

I did not read any code in the excluded folders, and nothing used the network.

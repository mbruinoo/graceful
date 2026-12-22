# Expected results, written before the runs (E = expected, G = got)

1. (which v?) E: every rooted tree without a P line has a neighbour of v, or a node two away, of larger degree than v. So "v has the largest degree among the nodes within distance r" holds for r = 2 at least, maybe r = 1.
2. (stems: v with s spares, a stem of k edges to a bad root) E: bad for short stems only. 
3. (degree of v alone; seen after the lists to 15: no failure with v of degree 4 or more) E: holds at 16 and 17; breaks on v with three 1-leaf stars and one huge star, somewhere below 30 nodes.
4. (reachability, any v allowed on the way, from the single edge by leaf and true-pair inserts, every line a P line) E: a few more pairs reached than with v of largest degree only, still misses at every size from 9 on; the misses with v of degree 4 or more are fewer than 5 per size.
5. (the same with gluing at a throat added) E: all paths are reached; misses drop by a half, not to 0.
4 got: right in spirit (0 to 4 misses a size at degree >= 4). 5 got: wrong, gluing adds nothing to leaf + pair for this question.
6. (by exact degree of v) E: at degree 5 or more nothing is missed to 15.
7. (levels: level 1 = P line; level k+1 = every class comes off, alone or in a true pair, leaving a level k line; level inf = at every step down) E: level 2 fails early for degree 2 and 3; for degree >= 5 it holds to 12 or so and then dies.
8. (choice: for EVERY leaf class c some P line L with L - c again a P line) E: at degree >= 4 a handful of exceptions, at degree >= 5 none.
6, 7, 8 got: 3 pairs of degree 5 missed at 15; level 2 dies at 11 (degree 4), 12 (degree 5); choice: first exception at degree 5 at 15 nodes, none at degree 6 or more. Threshold degree creeps up with size.
9. (one step, no history: v of degree >= 4, some P line and some leaf or true pair NOT on v with the rest a P line) E: exceptions only v with all but one or two leaves, none at 16.
9 got: exceptions at degree >= 4 are exactly X(s, j): v with s >= 3 spares and a neighbour with two stars of 1 and j leaves, j even (10 to 15 nodes).
10. (step claim at 16, 17 nodes, all pairs with v of degree >= 4) E: every pair but X(s, j), j even, gets a line with a step; most lines of the finder already have one.
11. (rule for the leaf, read off the exceptions to 15 nodes: v of degree >= 4; y = ANY leaf not on v that has a sibling leaf; if there is none, ANY leaf of greatest depth from v; then some P line of T loses y, alone or with a partner, and leaves a P line) E: holds at 16 and 17 except X(s, j); the second half (deepest leaf) dies first, on twin-free trees with several long legs, near 20 nodes.
12. (own-pair lines, H*(b): ONE line with v on 0 in which every leaf class comes off in a clean set of at most 2 leaves, and every node w other than v with at least b leaves has a clean set of 1 or 2 of ITS OWN leaves.  By the clone lemma such a line for T gives one for T with 2 more leaves on w.) E: fails for b = 2 (many small trees), holds for b = 3 or 4 with v of degree >= 4; for v of degree 3 a few exceptions.
12 got: at 14 nodes, degree 4: 138, 21, 9, 1, 0 of 2,282 pairs missed for b = 2..6; degree 5: 29, 2, 0, 0, 0 of 879; largest degree 3: 0 for b >= 3 at 12 and 14, 3 at 13.
13. (H**(b): the same, but classes are taken under symmetries that fix v and EVERY node with at least b leaves, so that it survives adding leaves to one star) E: about twice the exceptions for b = 2, 3, nearly none more for b >= 4.
13 got: like 12; at 15 nodes 4 pairs of degree 4 have no such line for any b <= 6, e.g. (()((()))(()())(()()()()()())), a hub with 6 leaves. So P and "own pairs" together are not free.
14. (graceful only, v anywhere: G(b, K): some graceful line of T in which every node with at least b leaves has a clean set of at most K of its own leaves. G for trees with < b + K leaves on every node gives G for ALL trees by the clone lemma.) E: b = 3, K = 2 fails for a few small trees, b = 4, K = 2 or b = 3, K = 4 hold for all trees to 14.
14 got: better than expected. K = 2: b = 3 works for all trees to 14; b = 2 fails for one tree only, v with four 2-leaf stars (13 nodes). (f2's SS3 is the ancestor: there v has two spares and every leaf-bearing node >= 3 leaves.)
15. (HUB3 lines: graceful, every node with >= 3 leaves has a clean single or pair of its own; v free.  Which trees are reached from the edge by single and pair inserts through HUB3 lines? and for EVERY leaf class c of T, is there a HUB3 line of T losing c, alone or with a partner, to a reached HUB3 line?) E: all trees reached to 14; the choice form fails for a few trees from 9 or 10 nodes on.
16. (HUB3 with v pinned on 0) E: holds for v of degree >= 4 and v of largest degree.
15 got: all reached; the choice form has no exception to 12 nodes and one tree at 13. 16 got: holds for v of degree >= 3 to 13, but FAILS at 17: v with four stars of 3 leaves (exhaustive). v free or 5 leaves each: fine.
17. (HUB3, v free, on every tree whose leaf-bearing nodes all have 3 or 4 leaves, to 21 nodes) E: no failure.

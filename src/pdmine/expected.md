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
17 got: 340 of 340 to 19 nodes.
18. (FAT CLONE.  D = a set of nodes of a graceful line that is a union of whole branches.  Outer bracket of D: one end in D; inner: both ends in D.  c(B) = nodes of D strictly under bracket B, r(B) = number of D's brackets shorter than B.
 Condition F: the inner brackets fall into pairs of lengths l, l+1, and c = r for every bracket, except that the longer one of a pair has c = r - 1.  Then replacing every node of D by t neighbouring copies, inner brackets hooked in reverse order, gives a graceful line, for every t.)
 E: no exception for t = 2, 3, 4; and conversely if t = 2 and t = 3 both work, F holds.
19. (for every (T, v) and every node w with b equal branches B: some graceful line, v on 0, where 1 or 2 of these branches form an F set) E: b = 2 fails often, b = 4 rarely for v of degree >= 3.
18 got: 0 exceptions, all 157,220 F-sets of 1 or 2 equal branches to 11 nodes (blow-ups tested there; not tested above 11). The converse fails (177 sets work for t = 2, 3, 4 without F).
19 got: at 14 nodes, degree of v >= 3: multiplicity 4 or more: no miss at all; multiplicity 3: 18 of 217 (legs of 2), 2 of 24 (3 nodes). One 9-node tree misses at multiplicity 4: v with four legs of 2.
20. (nesting: D an F-set, E a disjoint F-set, or E a clean set of leaves of a node INSIDE D. After blowing up D: E disjoint is still an F-set; every copy of the inner node still has a clean set of 1 or 2 own leaves) E: disjoint always; nested fails, by pencil.
20 got: disjoint 0 broken of 198,172 to 10 nodes; nested lost in every one of 404 cases. So a blow-up is an induction step on the number of equal branches AT ONE NODE, not on several levels at once.
21. (FATv: v of degree >= 3 on slot 0, one line in which every branch type at v with 4 or more copies has 1 or 2 copies forming an F-set) E: v with 4 or 5 copies of any branch of 4, 5, 6 nodes (17 to 31 nodes) has one, except perhaps four copies of a path.
22. (shape features of P lines, v of largest degree; one sentence each, killed by the first pair with no such P line) E: a throat, "v's brackets are the longest ones", all cycles <= 3 die by 9 nodes; "the leaf-free gap: at most 3 brackets miss the best gap", "slot 1 hangs on the far end", "all neighbours of v in the far half" survive longest but die by 13.
22 got: v of largest degree: "at most 2 brackets miss some gap" and "even and odd depth split by a gap up to 2 nodes": no miss to 15. v of degree >= 4: "slots m-1 and m-2 both hang on v" and "the shortest bracket ends in a leaf": no miss at any size to 15, both at once.
23. (one step inside the class P + slot m-2 on v, or + short leaf; v of degree >= 4) E: a few more exceptions than for P alone.
24. (v with branches: leaf, leg of 2, (()(())), star of j; good lines 19 12 4 3 4 4 4 4 2 3 5 3 at j = 3..14) E: no good line at some j <= 25, so PD4 fails there, as a tree where v is NOT of largest degree.
24 got: wrong. Between 2 and 5 good lines at every j from 11 to 24 (20 to 33 nodes).
25. (every core: three small branches at v with at most 8 nodes together, and a star of j = 9, 10 or 12, 13 leaves hung on v, or on the only / a second node of a fourth branch) E: one or two cores with no good line.
25 got: wrong again, no core without a line: 718 of 718 (the last 5 by the exact search).
17 got, to 21 nodes: 967 of 967.
21 got: 4 copies fail for three of seven branch types, 5 copies always worked, 7 larger mixtures undecided at 40 s.
23 got: with "slot m-2 on v" no more exceptions than P alone; with "short leaf" several, from 9 nodes.
11 got at 16: two exceptions, both X. At 17: 1,001 of 72,791 trees left open by the finder.
26. (the five families of item 25 that needed the exact search or 3 s: exact number of good lines as the star grows) E: all stay between 1 and 20, none reaches 0 to 22 nodes; the scarcest is still item 24's.
26 got: right (2 to 76), two flat families: item 24's and (()(()())(()(()))(()^j)) with 3 to 17.
27. (CLEAN P line: every leaf class is served by a clean single or by a clean pair with no clean single in it, the big star by leaves of its own.  By the clone lemma one such line for a star of j leaves gives one for j + 2, j + 4, ...  For every core of item 25: is there one for j = 8 or 10 and for j = 9 or 11?) E: yes for nine cores in ten; no for item 24's family.
27 got: better. 292 of 296 cores have a clean P line at both j = 6 and 7, item 24's family among them, which explains why it never reaches zero. Four cores have none for one or both parities up to 22 nodes.
28. (CLONEABLE P line: a P line with a clean set D of leaves of the big star such that the line with D doubled is again a P line.  Then all further doublings are P lines too: an "02" pair stays a true pair iff no bracket of D is in one of its blocks, and that shows at the first doubling.) E: the four cores get one, with D of 1 or 2 leaves.
28 got: right, all 296 cores, j = 6 and 7 (one family, (()(()())(()(()))(()^j)) with j even, needs D of 4 leaves, seen at j = 6, 8, 10, 12).  So each of these 296 families has a P line for every j >= 6.
29. (CP(b): v of degree >= 4: ONE P line that can be cloned at every node with b or more leaves, v included, by a clean D of 1 or 2 of its leaves each, all at once, and stays a P line; classes under symmetries fixing v and all those nodes.  CP(b) for trees with at most b + 1 leaves per node gives PD4 for all trees.) E: b = 3 a few dozen misses at 14, b = 4 a handful, b = 5 or 6 none.
29 got: better. All pairs to 14 nodes: b = 5, 6, 7 no miss; b = 4 misses 1 at 12, 1 at 13, 6 at 14, first (((()()()())(()))()()()) = X(3, 4); b = 3 from 11 nodes.
30. (CP(5) at 15; and on trees with several stars of 5 or 6 leaves at v, 25 to 31 nodes, where v pinned with four stars of 3 had failed) E: no miss at 15; the four-star trees are hard to decide with a finder but none is refuted.
30 got: no miss at 15 for b = 5, 6, 7 (b = 3: 12, b = 4: 3). Star list: 129 of 138 have a line (all lines or SAT), 9 undecided, none refuted.
31. (CP(5) with pairs that use no leaf of a doubled set D, so that the argument for the step is complete) E: still no miss to 15.
31 got: true for b = 5 to 14, but CP(5) FAILS at 16 nodes: (((())())(()()()()())(()()())()) (SAT NO and all 9 P lines), and two trees with a star of 6, which kill b = 6 too.
32. (CP4(b): the same with clean sets of 1, 2 or 4 leaves.  Step: take four leaves off; clone 4, 2 or 1 times.) E: repairs all three; no miss for b = 5 to 16.
32 got: only half. Sizes up to 4 repair the two trees with a star of 6; (((())())(()()()()())(()()())()) has no such line, nor has the same core with a star of 7 (18 nodes). So b = 5, 6, 7 all fail with sets of up to 4. The threshold depends on the core.  Each of the three cores still has a P line for every star size from 5 on.
33. (HUB3 on all trees with 16 nodes) E: holds.
34. (PD4 on every core of 8 to 11 nodes, v of degree 4 or more, with 10 and with 11 leaves hung on any one node other than v that has none or some leaves) E: all have a line.
34 got: right, 3164 of 3164 trees (18 to 22 nodes); 18 entries needed the exhaustive list. The scarcest is (((())())(()()())(()^j)()) and relatives with 3 or 4 lines.
33 got: right, 19,320 trees.
35. (HUB3 at 18 to 26 nodes: the cores of item 34 with 3 or 4 leaves in place of the big star; stars of 3 beside unequal small branches; random trees with every leaf-bearing node carrying 1, 3 or 4 leaves) E: no NO.
35 got: right, 240 of 240 random trees (18 to 26 nodes). The cores of item 34 were not run.

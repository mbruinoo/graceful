# Line-reading policies for build chains (worker run, 20 Dec 2026)

Result: a two-step lookahead that reads the line (avoid stranding a waiting vertex, then maximise the number of legal inserts left over all waiting vertices) builds a chain for every tree on 3..13 dots **when the start edge is chosen freely** (some start works: 985 of 985 on 3..12, 1301 of 1301 at 13, 316 of 316 in a one-in-ten sample at 14), and for all 110 hard-family trees; from the fixed max-degree start it builds 977 of 985, 1284 of 1301 at 13 and 3094 of 3159 at 14. At 30..50 dots it builds only about a third of random trees from one start. No policy builds everything from a fixed start. Status of every number: **Observation** (ranges as stated); nothing proved, no argument written.

Setting as in FINDINGS rows 30, 40, 41: single-leaf (L) and two-leaf (D) gap inserts, graceful after every step, free line (label 0 not pinned), no backtracking. Move generator is written fresh in C++ (`line.cpp`; legal L and D inserts found by direct test of the new line, D is move D). Ties: lexicographic on the listed features, then smallest gap, then vertex id. "Start" = an edge (a,b) with line [a,b]; default start = max-degree vertex with its max-degree neighbour; "some start" = any of the 2(n-1) oriented edges, "every start" = all of them.
Features (all read off the line after the candidate step): WAITL = number of waiting vertices (parent placed) with at least one legal L; WAITLD = with a legal L or a legal D partner; SG = sorted gaps; SUML / SUMLD = sum over waiting vertices of legal L inserts / legal L plus D inserts; NSTR = minus the number of waiting vertices with no legal L and no D partner ("stranded"); CENT = prefer central gaps. Two-step: take the 8 best one-step candidates, score each by the best feature tuple reachable one step later (dead end = worst, finished = best).

## Table, all trees on 3..12 dots (985), default start, no backtracking
| policy | features (lexicographic) | built | smallest failing (networkx order) | mean dots short (failures) |
|---|---|---|---|---|
| base_nextL (row 40 rule, my tie-breaks) | SUML, L first, CENT | 843 | t8_6 | 1.53 |
| p1 waiting with L | WAITL | 895 | t10_48 | 1.26 |
| p2 waiting with L or D | WAITLD | 791 | t9_13 | 1.49 |
| p3 sorted gaps | SG, WAITLD | 754 | t7_7 | 1.86 |
| p4 sum of L inserts | SUML, WAITLD | 904 | t9_5 | 1.14 |
| p5 sum of L+D inserts | SUMLD, WAITLD | 935 | t9_37 | 1.22 |
| p6 never strand | NSTR, WAITLD, SG | 913 | t10_48 | 1.29 |
| p7 never strand, sum | NSTR, SUMLD | 954 | t11_90 | 1.13 |
| p8 never strand, WAITL, sum | NSTR, WAITL, SUMLD | 935 | t10_48 | 1.18 |
| ff_waitLD fail-first (fewest inserts), then WAITLD | | 907 | t7_7 | 1.33 |
| ff_sumLD fail-first, NSTR, SUMLD | | 891 | t8_16 | 1.28 |
| ff_sorted fail-first, NSTR, SG | | 899 | t7_7 | 1.17 |
| all-sorted first | ALLS, NSTR, WAITLD | 832 | t9_21 | 1.96 |
| unimodal crossing profile first | UNI, NSTR, WAITLD, SG | 874 | t10_48 | 1.64 |
| prefer inserts at the ends (next to longest bracket) | NSTR, WAITLD, END | 828 | t8_13 | 1.31 |
| big subtree first | NSTR, WAITLD, BIG | 841 | t9_19 | 1.10 |
| L first after never-strand | NSTR, L, WAITLD, SG | 891 | t9_21 | 1.48 |
| two-step p6 | NSTR, WAITLD, SG | **972** | t10_89 | 1.00 |
| two-step p7 | NSTR, SUMLD | **977** | t9_37 | 1.12 |
| two-step fail-first | | 949 | t9_37 | 1.14 |

Never-strand and "sum of legal inserts" are the two features that help (843 to 954); sorted gaps, all-sorted, unimodal profile and end-preference make it worse; fail-first is no better than the plain scores. Two-step lookahead on the best one gives 977.

## Larger ranges (default start unless stated)
| policy | 13 dots (1301) | 14 dots (3159) | hard family (110) | random 30..50 dots (100) |
|---|---|---|---|---|
| p7 | 1209 | | 55 | 7 |
| two-step WAITLD (two_waitLD) | 1277 | 3051 | 105 | 21 |
| two-step SUMLD (two_sumLD) | 1284 | 3094 | 80 | 32 |
Hard family: two stars with a, b leaves (1 <= a <= b <= 4), centres joined through a middle vertex w, path of L = 0..10 edges on w. Smallest failing: two_waitLD h2_2_2 (9 dots), two_sumLD h2_2_2 (9 dots). Random: 100 labelled random trees, 30..50 dots, seed 1 (`gentrees.py rand 100 30 50 1`); the failing ones end 5 to 10 dots short.

## Choice of start ("some start works")
| policy | 3..12 (985) some / every | 13 (1301) some / every | hard (110) some / every |
|---|---|---|---|
| p7 | 984 / 749 | | |
| two_waitLD | 985 / 830 | 1299 / 960 (some-failures t13_798 and one more) | 110 / 42 |
| two_sumLD | 985 / 929 | 1301 / 1131 | 110 / 42 |
So the start edge is a real parameter: with the best policy, a start exists for every tree tried through 13 dots, but only 86% (13 dots) work from every start. Orientation of the start edge changes only tie-breaks (mirror symmetry), both orientations are included. 14 dots, two_sumLD, every 10th tree (316 of 3159, lines 3, 13, 23, ... of the networkx list), all starts: some start works for 316 of 316, every start for 254, default-edge-0 start 310. Random trees, first 30 of the 100 (30..50 dots), two_sumLD with 6 starts (default plus 5 random oriented edges): default start 7 of 30, some of the 6 starts 21 of 30, every one of the 6 starts 0 of 30.

## Bounded backtracking (two_waitLD, DFS over ranked candidates, node cap 3000, default start)
13 dots: 24 trees fail greedily; backtracking finishes 22 of them, dead ends returned from: 8, 32, 32, 45, 46, 48, 50, 50, 64, 66, 68, 70, 105, 128, 130, 138, 156, 210, 234, 315, 672, 898 (median about 66); 2 not finished in 3000 nodes. Hard family: 5 fail greedily, 4 finished with 15, 15, 15, 1261 dead ends, 1 not finished. So the failures are not one wrong step: tens to hundreds of backtracks, i.e. the policy's ranking is far from a rule.

## Replay
96 chains produced by two_waitLD (60 smallest trees, 21 trees on 12 dots, 15 hard-family trees, 3 random 33..40-dot trees; 3 of 99 failed to build, so 96 produced) all pass `src/peelreplay/replay.py`.

## Not done
Three-step lookahead; learned weights on the features; the 14-dot all-starts run beyond a one-in-ten sample; random trees with every start; exact smallest failing tree for each policy at 13 and 14 beyond the first in networkx order; checking whether the some-start success persists past 14.

Files: `gentrees.py` (small / hard / rand tree lists), `line.cpp` (all policies; `./line POLICY first|all|kN [BTCAP] < trees`, `DUMP=1` prints replay-format chains), build `g++ -O2 -o line line.cpp`.

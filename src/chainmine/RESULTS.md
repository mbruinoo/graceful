# Chain mining and greedy policies (worker run, 20 Dec 2026)

Result: no greedy policy tried builds every tree. Best on all trees with 3..12 dots (985 trees): lookahead "most next single-leaf moves" 770/985 (78.2%), then big-subtree-first with single leaves preferred 649/985 (65.9%). Every policy fails by 7 dots at the latest and fails almost always at 30 to 50 dots (best 2/100). Status of every number: Observation, sampled or exhaustive as stated; nothing proved. Policies here are free-line (label 0 not pinned), start edge = max-degree vertex with its max-degree neighbour, no backtracking, tie-break = smallest gap sum then smallest vertex ids.

## Chains
Builder: zb_live.cpp from origin/claude/gallant-cray-edbmih (not modified, not committed), `./zb LD cap seed chainfile`, label 0 pinned on the root.
* all trees 3..12 dots: 3875 (tree, root) jobs (all roots to 9 dots, 4 roots from 10 to 12: max degree, min degree, centre, random). 3852 built, 22 exhausted for that root (pinned 0, as row 39 warns), 1 hit the 3 s cap. 
* 857 jobs on 300 random trees at 20..40 dots, 3 roots each, cap 4 s: all 857 built.
* All 4709 chains replayed with src/peelreplay/replay.py: 4709 of 4709 pass.
Chains are search outputs with random child order, so the statistics describe what search finds, not what is forced.

## Statistics (mine.py; full tables in stats_small.txt, stats_rand.txt)
Small (3852 chains, 3..12 dots) / random (857 chains, 20..40 dots):
* D (two-leaf) steps: 43% of steps / 52%. Trees with no D step: 1% (small); a typical tree needs 2 to 4 D steps at 12 dots, 7 to 13 at 20..40 dots.
* Gap used: inner gap 92% / 97% of new leaves; at an end slot 8% / 3%. Relative position g/m peaks at the middle (0.5: 26% / 34%), skewed slightly to the right.
* New bracket length: the longest possible in only 7% / 3%; length 1 in 40% / 16%; otherwise spread roughly evenly over ranks from the longest (no single rank rule).
* Crossing count k of the gap, k/m: concentrated at 0.8 to 0.9 (35% / 57%), i.e. most leaves go in a gap crossed by most brackets; k = 0 (end gap) 8% / 3%.
* Parent distance to the gap in slots: 0 or 1 for 58% / 29%; parent side left or right 50/50. Parent at an end slot: 37% / 13%.
* D steps: same parent 51% / 21%; same gap (gap difference 0) 48% / 45%, adjacent gaps 28% / 17%; both leaves at end gaps 4% / 1%; parents in adjacent slots 22% / 10%.
* Order of vertex addition among the vertices that could be added: smallest depth from the start edge 72% / 45%; largest subtree 63% / 44%; parent of largest degree 84% / 62%; leaf 57% / 40%. None is a rule (a rule would be 100%).

## Greedy tournament
Exhaustive on all 985 trees with 3 to 12 dots (greedy.py small 12, 7 s), then 100 random trees with 30..50 dots (greedy.py rand 100 30 50 4). Smallest failing tree: 6 dots (t6_1) for most policies, 7 dots (t7_5, t7_7, t7_0) for the rest (shapes not inspected; names t6_1, t7_5, t7_7 are nonisomorphic_trees indices in networkx order).

```
L-first,central                    built 293/985 (29.7%)  smallest fail: t6_1 n=6  mean short 2.10  max short 6
L-first,end-most                   built 518/985 (52.6%)  smallest fail: t7_5 n=7  mean short 1.76  max short 5
D-first,central                    built 320/985 (32.5%)  smallest fail: t6_1 n=6  mean short 2.46  max short 7
L-first,BFS-depth,central          built 310/985 (31.5%)  smallest fail: t6_1 n=6  mean short 2.28  max short 6
L-first,big-subtree,central        built 649/985 (65.9%)  smallest fail: t7_5 n=7  mean short 1.38  max short 5
L-first,small-subtree,central      built 158/985 (16.0%)  smallest fail: t6_1 n=6  mean short 2.81  max short 7
L-first,parent-deg-max,central     built 250/985 (25.4%)  smallest fail: t6_1 n=6  mean short 2.68  max short 7
L-first,big-subtree,end-most       built 637/985 (64.7%)  smallest fail: t7_5 n=7  mean short 1.45  max short 4
L-first,big-subtree,small-gapsum   built 599/985 (60.8%)  smallest fail: t7_5 n=7  mean short 1.51  max short 5
L-first,big-subtree,BFS,central    built 538/985 (54.6%)  smallest fail: t6_3 n=6  mean short 1.36  max short 5
any,big-subtree,central            built 610/985 (61.9%)  smallest fail: t7_0 n=7  mean short 1.60  max short 5
any,max-next-L (lookahead)         built 770/985 (78.2%)  smallest fail: t7_7 n=7  mean short 1.37  max short 5
any,min-orphans (zb score)         built 628/985 (63.8%)  smallest fail: t7_7 n=7  mean short 1.52  max short 4
random                             built 384/985 (39.0%)  smallest fail: t7_7 n=7  mean short 2.37  max short 6

user	0m21.055s
sys	0m0.100s

100 random trees, 30..50 dots:
L-first,central                    built 0/100 (0.0%)  smallest fail: r30_13 n=30  mean short 26.73  max short 43
L-first,end-most                   built 0/100 (0.0%)  smallest fail: r30_13 n=30  mean short 21.99  max short 40
D-first,central                    built 0/100 (0.0%)  smallest fail: r30_13 n=30  mean short 25.49  max short 43
L-first,BFS-depth,central          built 0/100 (0.0%)  smallest fail: r30_13 n=30  mean short 26.82  max short 43
L-first,big-subtree,central        built 0/100 (0.0%)  smallest fail: r30_13 n=30  mean short 11.64  max short 32
L-first,small-subtree,central      built 0/100 (0.0%)  smallest fail: r30_13 n=30  mean short 26.22  max short 43
L-first,parent-deg-max,central     built 0/100 (0.0%)  smallest fail: r30_13 n=30  mean short 25.74  max short 39
L-first,big-subtree,end-most       built 1/100 (1.0%)  smallest fail: r30_13 n=30  mean short 7.64  max short 20
L-first,big-subtree,small-gapsum   built 0/100 (0.0%)  smallest fail: r30_13 n=30  mean short 13.45  max short 37
L-first,big-subtree,BFS,central    built 0/100 (0.0%)  smallest fail: r30_13 n=30  mean short 12.04  max short 32
any,big-subtree,central            built 1/100 (1.0%)  smallest fail: r30_13 n=30  mean short 13.60  max short 34
any,max-next-L (lookahead)         built 2/100 (2.0%)  smallest fail: r30_13 n=30  mean short 11.93  max short 33
any,min-orphans (zb score)         built 0/100 (0.0%)  smallest fail: r30_13 n=30  mean short 18.85  max short 37
random                             built 0/100 (0.0%)  smallest fail: r30_13 n=30  mean short 23.05  max short 43
```

Pattern in the failures: policies that keep the big subtree growing first (largest subtree, single leaf) beat BFS order, small-subtree-first and parent-degree rules by a wide margin (66% against 16 to 32% at 12 dots), and one step of lookahead on the number of available single-leaf moves is the best at 12 dots. Small-subtree-first (leaves first) is the worst, so adding leaves of the finished core early blocks the structure. End-most gap beats central gap with plain L-first (52.6% against 29.7% at 12 dots); with big-subtree-first they tie at 12 dots (64.7% and 65.9%), and end-most is far better at 20..30 dots (21.7% against 6.7%).
Not got to: pinned-root policies (to compare with zb), policies that look at the crossing-count profile, D-move preference rules by same-parent, a larger random run, per-size failure curves.

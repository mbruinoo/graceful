# Expected outcomes, written before each run

1. classify n=10, class N, r<=3: sanity (live implies extendable; r=1 dead iff not extendable). Expect both to hold.
   Result: both hold. Dead at r=2 split about half static, half dynamic (13,807 / 11,829); r=3 36% static.
2. classify n=12, class N and A, r<=5: expect static share of dead to fall with r (r=4 about 25%, r=5 about 20%) in N;
   in A expect dynamic deadness at r=2 to vanish (a two-leaf move is any graceful 2-insert) and to be small at r=3.
3. corpus 50 dots, class N, cap 30, seeds 1 and 2: expect about 53-55 of 60 found per seed, the 50-dot dead lines to split mostly dynamic at r>=4 (as in the one-tree test: 43 of 200 static at r=5).
4. Order heuristics, class N, 50-dot benchmark (60 trees, cap 20 s): baseline (bigbuild default) about 53/60.
   Expect end-port bonus (--score 5 --ew 5), hub-leaves-last (--hw 1), sorted-gap bonus (--gw 1) each within +-3 of
   the baseline (bigbuild found hand weightings did not move the 100-dot dives); extendability pruning at r<=4
   (--prune 4) within +-2 (dead lines that small are cheap to refute by search anyway).
5. Death depth (walk back along the deepest failed unpinned dive, decide each ancestor exhaustively, 3M-node cap):
   one 50-dot random tree gave first live ancestor at r=24 (dive dead from 26 dots on). Expect the same order on the
   other failing 50-dot trees: death at r between 15 and 30, i.e. in the middle of the build, not the endgame.
   Fatal moves (children of the first live ancestor that are dead): expect them to lose ports (S) or the end port
   more often than the live children.
   Result: worse than expected. Decided dives die at r=17..41 missing; several are certified dead with 6 to 13 dots
   placed (one 6-dot line of a 50-dot random tree: DEAD in N and T2-only, LIVE in B and A, checked in a fresh process
   with both generators). Local features of killing moves look like those of live moves (38 dead / 32 live children).
6. jump method (re-dive from a random cut of the best dive), class N, 50 dots, cap 20: expect 53 +- 4 (unknown
   direction: the death depth says backtracking should go to the middle, but the restarts already do fresh dives).
   Result: 58/60 (base 53/60).
7. jump at 100 dots, cap 30: expect N 17 -> about 20-25 of 60, A 43 -> about 45-50 of 60.
8. death depth, class A, 100-dot random trees (search cap 3 s, 3M nodes per ancestor): expect death later than N at 50 in relative terms (A is richer), first live ancestor at r about 10-30; many walks stopped by the cap.
9. chain rule endport (every line before the last keeps an end dot with a missing child), class N, exhaustive: holds n<=12. Expect it to hold at 13 and 14 (no reason seen to fail), and at 30/50 dots the search to find chains for most trees at some cost.
10. endport rule in the big search, class N cap 10 at 30 dots and B cap 20 at 50 dots: expect most trees still built (30: about 55/60 vs 60/60 plain; 50 B: about 50/60 vs 60/60 plain). jump with 1000-node re-dives, A at 100 random: expect within +-3 of the 200-node 8/20.
   Results (items 6-10): 6. jump 58/60 at 50 (better than expected). 7. 100 dots: N 19/60, A 39/60 (expectation too
   high; A worse than bigbuild's 43). 8. class A at 100: first live ancestor at r 22..52, as expected or later.
   9. endport chain rule, class N: holds to 13, FAILS at 14 (one tree) - expectation wrong; class B holds to 15.
   10. endport in the big search: N 58/60 at 30, B 59/60 at 50, N 54/60 at 50 (cheaper than expected).
   Ordering heuristics (item 4): 53, 49, 51 against base 53 (as expected); pruning 37 (much worse than expected).

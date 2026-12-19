# Smallest core of D(a,b) plus a path of L edges at w (exact growth search, mincore.py)
Method: grow from every stuck graceful line of every connected subtree (c=2 always a seed), adding one leaf
at a time into a gap where the result is graceful; exhaustive, so "no" at size c is exact.
Validated: all trees n<=11 core 2; n=12 exactly 4 of 551 not 2 (alltrees.py); D(2,2)+7 core 7.
Checked: 1<=a<=b<=4, L=0..14 (table_D_ab_L.txt); extensions D(1,1) to L=24, D(2,2) to L=20, D(1,3) to L=18, D(1,2) to L=15.
Status: Observation. Core size is sporadic in L, not monotone and not growing in the range checked for fixed (a,b),
but the largest seen is 12 at D(1,2)+14 (n=20), a stuck line of the 12-path.

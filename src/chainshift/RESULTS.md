# Repair moves on a stranded greedy build (worker run, 20 Dec 2026)

Result: repair moves that keep the tree and the dot count (shift, block exchange, swap, flip) do almost nothing for the two_sumLD greedy build. A stranded partial line nearly always has some graceful shift, but almost never one after which an insert is legal. No such variant finishes 100 random trees (best 33 of 100, plain greedy 32), so no 100-dot test was run. The only variant that moves the numbers is my own, "peel" (remove a placed leaf), which retreats and changes the dot count; it reaches 46 of 100. Status: Observation (counts below, sampled or exhaustive as stated).

Setting as FINDINGS rows 35 and 42. Greedy = `two_sumLD` from `../chainline/line.cpp`, copied unchanged into `shift.cpp`, fixed start (max-degree vertex and its max-degree neighbour), no backtracking over build steps. Plain greedy reproduces 1284 / 1301, 80 / 110, 32 / 100.
Test sets: all 1301 trees on 13 dots (`gentrees.py small 13 13`), the 110 hard-family trees (`gentrees.py hard`), 100 random trees at 30 to 50 dots (`gentrees.py rand 100 30 50 1`, the same list as chainline).

## How a repair works
When no legal L or D step exists, enumerate all graceful lines one repair move away (same tree on the same dots), keep those after which some insert is legal, take the one with the best (never-strand count, sum of legal inserts) of the new state, then continue greedily. Depth d = best over chains of up to d moves in a row (breadth capped at 150 states per level). A line is never revisited within one tree. Anytime variant (c): before every greedy step, also look at one shift; take it if it lowers the stranded count or raises the sum of legal inserts by the stated factor.

## First measurement: how often does a stranded line have a graceful move
Plain greedy strands 17 of 1301 (13 dots), 30 of 110 (hard), 68 of 100 (random). At the first stranding:

| move | 13 dots: any / one that unlocks an insert (of 17) | hard: any / unlocks (of 30) | random: any / unlocks (of 68) |
|---|---|---|---|
| one-dot shift | 13 / 1 | 29 / 0 | 50 / 0 |
| exchange of two adjacent blocks | 16 / 1 | 30 / 0 | 51 / 0 |
| swap of two dots | 16 / 0 | 30 / 0 | 64 / 1 |
| flip of a stretch | 14 / 0 | 29 / 0 | 50 / 1 |
| peel (remove a placed leaf, own idea) | 17 / 17 | 30 / 30 | 68 / 68 |

So a graceful shift usually exists (about three in four stranded lines at 13 dots and random, 29 of 30 in the hard family), but one that frees a legal insert is almost never there. This is why every row below is close to plain greedy.

## Variants (built / total, mean dots short over the failures, mean repair moves used per tree)
| variant | 13 dots (1301) | hard (110) | random 30..50 (100) |
|---|---|---|---|
| plain greedy | 1284, 1.06, 0 | 80, 2.90, 0 | 32, 5.54, 0 |
| (a) shift, 1 | 1285, 1.06, 0.001 | 80, 2.90, 0 | 32, 5.54, 0.00 |
| (b) shift up to 2 | 1285, 1.06, 0.001 | 80, 2.90, 0 | 32, 5.50, 0.02 |
| (b) shift up to 3 | 1285, 1.06, 0.001 | 80, 2.90, 0 | 32, 5.50, 0.02 |
| (c) shift any time, SUMLD x1.25 or fewer stranded | 1284, 1.00, 0.08 | 79, 3.13, 0.14 | 33, 5.75, 0.32 |
| (c) shift any time, SUMLD x2 or fewer stranded | 1288, 1.00, 0.01 | 81, 3.28, 0.08 | 32, 5.65, 0.15 |
| (d) block exchange, 1 | 1285, 1.06, 0.001 | 80, 2.90, 0 | 32, 5.54, 0.00 |
| (d) block exchange, up to 2 | 1285, 1.06, 0.001 | 80, 2.90, 0 | 33, 5.57, 0.04 |
| (e) swap, 1 | 1284, 1.06, 0 | 80, 2.90, 0 | 32, 5.51, 0.01 |
| (e) swap, up to 2 | 1284, 1.06, 0 | 80, 2.90, 0 | 32, 5.51, 0.01 |
| (e) flip, 1 | 1284, 1.06, 0 | 80, 2.90, 0 | 33, 5.60, 0.01 |
| (e) flip, up to 2 | 1284, 1.06, 0 | 80, 2.90, 0 | 33, 5.60, 0.01 |
| (f) peel, 1 (removes a dot; retreat) | 1290, 1.09, 0.43 | 82, 3.04, 3.65 | 38, 5.71, 2.35 |
| (f) peel, up to 2 | 1293, 1.00, 0.88 | 84, 3.12, 1.96 | 42, 5.86, 6.35 |
| (f) peel, up to 3 | 1294, 1.00, 1.05 | 84, 3.12, 4.50 | 46, 6.20, 13.70 |

The (c) margins are two points I tried, not a sweep. Peel is not a repair in the sense of the brief: it undoes a placed leaf and so changes the dot count; it is a one-leaf retreat chosen by the score, and is a weak form of backtracking. It is listed for comparison only. In (c) the x2 margin gains 4 trees at 13 dots (1284 to 1288) and 1 in the hard family (81), none on random (32); the x1.25 margin gains none at 13 dots and hard, 1 on random.

## Verification
`verify.py` is an independent replay (a check of each step like `../peelreplay/replay.py`, extended with repair steps; it also checks that each repair is of its stated type). Verified clean, every intermediate line graceful and an induced tree: 30 random-tree chains each for shift 3, block 2 (also 30 hard), peel 1, flip 1, and anytime shift x1.25, and 100 chains each at 13 dots for block 2 and anytime shift x1.25. Each run includes both built and failed chains (the claimed end length was compared with the replayed one).

## Not done
Repair scored by the two-step lookahead rather than the one-step state score; depth 3 for block exchange; a sweep of the anytime margin and of the depth-breadth cap (150); other starts (all runs are from the fixed start); more than 100 random trees; 14 dots. Not tried: moving a bracket (changes the tree).

Files: `shift.cpp` (`./shift TYPE DEPTH [ANYMARGIN] [RCAP] < trees`, TYPE none, shift, block, swap, flip, peel or measure; `DUMP=1 DUMPK=k` prints chains), `verify.py`. Build `g++ -O2 -o shift shift.cpp`.

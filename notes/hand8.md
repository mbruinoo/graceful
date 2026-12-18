# The 8-vertex cases by hand, and the two 9-vertex trees that need more than leaves

**Found.** In every small case the last leaf sits under almost all the arches: its own bracket is one of the two
shortest and every longer bracket crosses it. Saying "the last leaf has length k" is the same as saying
"exactly k-1 brackets do not cross the gap it goes into"; k = 1 is the classical all-crossing gap of an interlaced
(alpha) labelling (Koh-Tan-Rogers 1979), k = 2 is one bracket short of that.
Status: **Observation** on the four trees below (complete lists in `src/attack2/explore/zero/hand8.out`); as a rule for
all trees "k <= 2" **Fails** at n = 9 (`zero/mine.out`), 66 of 68 at n = 11.

| tree, 0 on the marked vertex | labellings with 0 there | a leaf can come last | and the whole build is leaves only |
|---|---|---|---|
| spider, legs 3,2,2 (centre), n = 8 | 14 | 9 | 1 |
| centre with a cherry branch and two 2-legs, n = 8 | 3 | 2 | 1 |
| centre with a 3-leg, a cherry branch, a 2-leg, n = 9 | 39 | 13 | 0 |
| spider, legs 2,2,2,2 (centre), n = 9 | 7 | 6 | 0 |

* The two leaves-only labellings at n = 8, and the one at n = 7, all contain the brackets (0,1) and (0,m), and the
  last leaf has length 2: the only bracket not crossing the new point is the tiny one (0,1).
  Example (legs 3,2,2): brackets (0,1),(2,4),(3,6),(1,5),(2,7),(0,6),(0,7); last leaf is 4, on 2.
* n = 9: a leaf can come last, but what is left (the same tree minus a leaf, 0 on the centre, which now has a leaf
  neighbour or a short leg) then needs a two-leaf, pendant-pair or three-leaf step somewhere below. The same
  labellings usually also allow "two leaves last" or "three leaves last" with a leaves-only remainder.
* The 7-vertex hunch "the long brackets all start at 0, so they overlap" did not become a step: at n = 8 the crossing
  brackets mostly do not start at 0. What carries over is "almost every bracket crosses one gap".

Reformulation worth testing: *T - u has a labelling with 0 on v in which some gap is crossed by all brackets but
at most one, and the parent of u sits within distance 2 of that gap.*

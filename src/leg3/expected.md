# Expected, written before each run (src/leg3)

Notation: T' on N + 1 nodes, v on slot 0, q on slot x, p the ready node, g the gap that serves p.

Part 1 (larger T', longer legs, every v), written 22 Dec 2026 before the run.
1. deg v of 3 or more: still no drop for legs of 3 to 7 with T' to 12 or 13 nodes. Reason expected to be mostly growth: each node added
   without a symmetry multiplies the number of lines by about 2.5 to 3, so a drop needs a small count and bad luck.
2. deg v of 1 or 2: a few drops for legs of 3, most of them at the smallest T'; positive may turn into zero at deg v = 2 a few times.
3. No clean parity rule for legs of 3 or more. Legs of 5 or more: no drops at all from 7 nodes on.

Part 2 (the map), written before any computation, by hand.
4. SWAP: if a, x-a, x-2a are three different slots holding leaves of v, move these three leaves to the new top slots N+1, N+2, N+3 and lay
   the leg q=x, a, x-a, x-2a. New lengths x-a, x-2a, a: the three just freed. So it is graceful, nothing else moves, and it exists for
   every x (one free parameter a). For a leg of 1 the same idea needs x = 2a, for a leg of 2 it needs x = 3a or 4a: rigid. This would explain why
   3 is the first good leg length. Readiness at p is kept if x < g or x - 2a > g - 1.
5. SWAP cannot be the whole story: with no leaf on v there is nothing to swap. Expect it to apply to under a third of ready lines.
6. INSERT (old order kept, the k new nodes on any k new slots, nothing re-ordered): from the path law I expect it to work for few single lines at
   k = 1, 2 and a middling share at k = 3, 4; over all ready lines of a case I expect some line to work for nearly every case with deg v of 3 or more.
7. Leaf-rich v: equations |x - a|, |a - b|, ... = the same set as a, b, ... have a free parameter for k = 3 and more, none for k = 1, 2;
   two sibling leaves have one as well (a + b = x).
8. (before the check) Exact readiness rule for a swap at q on slot x, gap g between g-1 and g:
   x < g: every swap keeps the gap. x >= g: leg of 3 keeps it iff a < g and x-2a >= g; two sibling leaves a, x-a keep it iff a < g <= x-a;
   one leaf x/2 and a leg of 2 never keep it.
9. ENOUGH LEAVES: for every tree and every v, if v has enough leaves there is a graceful line with v on 0, built from pairs, legs of 3 and halvings
   (at most two halvings in a row). Expect 0 failures; expect the greatest slot needed to be a small multiple of the number of other nodes.
10. INSERT plus one old leaf moved: expect no case left with deg v of 3 or more from 8 nodes on.
11. INSERT on random lines of 12 to 24 nodes: share of nodes q that work keeps falling, roughly like 1/n (a line has few gaps that can be used).
12. READY WITH ENOUGH LEAVES: p a child of v, at least half (rounded down) of its other children leaves, everything else arbitrary, v with enough
   leaves: ready at p. Construction: p on 2g-1 or 2g-2, all else below g. Expect 0 failures.
13. Number of swaps for a bare leg of k at slot x: bounded for k = 1, 2, about x/2 for k = 3, growing for every k >= 3. Keeping a gap below x: none for
   k = 1, 2; some for every k >= 3.
14. STEP RULE: c = nodes that are neither v nor leaves of v. A line ready at p by gap g, q on slot x. If 4c < x < g, or if g > 2c and x >= g + 4c, a swap for a leg of 3
   at q exists and the same gap serves p again. Iterated: 0 failures, tens of legs on one line of a few hundred nodes.
15. Bare path families (v with j leaves and one bare path, p on the path): j = 1 swings with the length; I fear a swing at j = 2 as well that would give a
   drop for a leg of 4 at deg v = 3 beyond 15 nodes.
16. Counts for v with 2 leaves and a bare path, p next to v: 4, 8, 17 at 8, 11, 14 nodes against 9, 34 at 10, 13 and 19, 90 at 12, 15. So I expect a drop for a leg
   of 4 (16 to 20 nodes) and of 5 (15 to 20 nodes) at deg v = 3: the observation FAILS for legs of 4 and 5. Legs of 3 keep the residue mod 3 and may survive.
17. BRANCH SWAP (v without leaves). Frozen line except: one child u of v moves with its whole branch, slots of the branch chosen anew, the leg of 3 anywhere free.
   Expect: with the smallest branch of v (2 or 3 nodes) free to move, most cases at deg v = 3, 4 without leaves on v have a line that works; share of lines small.
18. TWO LEAVES ON TWO NODES: q1 on x1 > x2 = slot of q2, same parity: leaf of q1 on (x1-x2)/2, leaf of q2 on (x1+x2)/2. Keeps gap g iff g > x1 or (x1-x2)/2 < g <= x2. 0 wrong.
19. PAIRS OF RIGID PIECES under two high nodes: leaf + leaf works at same parity; I expect leaf + leg of 2 and two legs of 2 to keep a gap below both nodes for most pairs of slots.
20. Path family at degree 3 beyond 23 nodes: leg of 4 from n = 22 to 26 gains about 2.5, 25 to 29 about 1.9, a drop near 34 to 40 nodes if the trend holds.
21. INSERT + one moved leaf on random lines without a leaf on v: much better than INSERT but also dying out, below half of the nodes q at 16 nodes.
22. (after the slack count) every residue class of the path family gains the same room, so the leg-of-4 gain may level off instead of falling below 1. 26 nodes: about 250,000.
23. INSERT + one moved leaf by leg length: legs of 1 and 2 clearly worse than 3 (less freedom); 4 better than 3. For 3 at 22 and 25 nodes: about .7 and .6.
24. 26 nodes gave 272,230 (gain 3.05 for a leg of 4). 29 nodes: about 5,000,000 (gain 2.9), i.e. levelling off, no drop.

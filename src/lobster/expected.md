# Expected, written before each run

Words: letter (K, L) = a spine node x with K leaves and one arm y that carries L leaves. Ring s>t = first spine node on slot s, last at depth t.

**0. By hand, before any program.** Ring of two letters with K1 = K2 = 0, s = t = 1, works for ALL L1, L2:
from the gap outwards, one side: L1 leaves of y1, x1, y2; other side: y1, x2, L2 leaves of y2.
Lengths: y1's leaves 1..L1, x1y1 L1+1, x1x2 L1+2, x2y2 L1+3, y2's leaves up to L1+L2+3. So spines whose nodes carry exactly one star each close at once.

**1. Which skeletons have a line with that gap and free doubling in every direction?**
A staircase argument (blocks of slots filled in order of length) says: if all of K, L are large and unrelated, the centres must form a path, so 3 letters with K, L all free should have NO full cone unless sets of 2 or more leaves help.
Guess: singles never give a full cone for 2 letters with s, t bounded; pairs do for even numbers. So target 1 closes only with parity classes, or not at all.
Found (1): wrong for free s, t. Three letters DO have full cones (rank 6 of 6) with that gap, e.g. K,L = 1 1 | 2 1 | 1 2. Two letters with s, t fixed (0..3): best rank 3 of 4, and most words have no line.

**2. Three letters, s and t fixed.** Guess: rank 5 at most (one relation always tied to s, t), full rank only from 4 letters on.
Found (2): right. Three letters, s and t from 0..3 (33 to 57 words each, to 16 nodes): rank at most 5 of 6; at 0>0 and 0>1 every word tried has a line. Typical cones keep L1 - L2 + L3 fixed, or leave all free but one L.

**3. Four letters, s and t fixed.** Guess: rank 8 of 8 appears at 18-20 nodes if it appears at all; I give it 40 %. If the best stays at 7, the missing direction is an alternating sum of the L.
Found (3): no full rank. 4 letters, all words with up to 2 extra leaves: best 6 of 8 for s, t in {00, 01, 11}; with s and t FREE best 7 of 8 (some of these stopped at the limit). Per length 2, 3, 4: 4/4, 6/6, 7/8 free; 3/4, 5/6, 6/8 fixed.
So one table for K and L both unlimited at every spine node looks out of reach for cones of lines with that gap.

**4. Tables by letter class.** A class is a number or "that many or more" (written 2+). "+" is served by one leaf that comes off alone and lies where doubling keeps s and t (or by s = 0 / t = 0 for the end nodes).
Guess: closes for K any, L <= 1; closes for L any, K = 0; does not close for K any, L any.
Found (4, first pass, exact search, rings to 5 letters and 18 nodes): letters "any number of leaves + exactly one leg of 2" CLOSE (767 states, nothing unserved). "Exactly one arm with 1 or more leaves, K = 0" closes for even length; odd lengths need another last piece. Bare spine nodes mixed in, or nodes with leaves and no arm mixed in: open so far, a few dead words (010000 with 0 = leaves only, 1 = leaves and a 2-leg).
The guess "K any, L <= 1 closes" needs longer rings for the words with armless nodes.

**5. More letters.** Guess: K any with exactly one arm of 1 or 2 leaves closes with rings to 5; K any and L any does not at any ring length.
Found (5): "L = 1 or 2, K any" not closed with rings to 4 (random dead words, not a no); K any and L any: far from closed. A single leg of 2 among leafy nodes: 3 letters impossible outright (diameter 4, no such line, exact for K <= 4), 4 letters always possible (K <= 3), but with clean sets of 2-3 leaves shared between nodes, which the "one clean leaf" classes cannot use.

**6. Real cones.** Closure test: a finite set H of depths; from every s in H and every pattern of R arms, every tuple of leaf numbers lies in a cone of some prefix ring s>t with t in H.
Guess: H = {0} suffices for "K any, arm none or 1 leaf" with R = 4 or 5.
Found (6): far better than guessed. H = {0} is enough. "Arm of 1 or 2 leaves at every spine node, any K": closed on the grid K <= 5 with rings to 6 letters (exact to 17 nodes, then random search aimed at the holes). "Arm none or 1" with bare nodes allowed cannot close with H = {0}: a leg of 2 and then bare nodes for ever is a path and the depth law keeps it off depth 0. So nodes with nothing at all are left out for now; "no arm" is "arm with 0 leaves" and K counts the other leaves.

**7.** Guess: arms of 0, 1, 2 leaves close with 6 letters; 0..3 too, with more time; arms of any size do not.
Found (7): "arms 0 or 1" closes on the grid with 7 letters; "1 or 2" with 6. z3 for ALL numbers: 60 of 64 and 112 of 128 patterns proved, the rest have holes on rays such as arms 1,2,2,2,2 with K = (0, big, 0, 0, 0). Exact: with 5 letters no clean set grows K2 alone there.

**8. Chains.** Short rings s>t for all s, t <= 6 (3 letters), chained through middle depths, holes named by z3. Guess: this fills the rays.
Found (8): chains fill much but not the rays: all left-over holes start with a node that carries only a leg of 2 (K = 0, arm of 1 leaf), then a node with many leaves. With K = 1 the same start is served by one ring of 2 letters for all K.

**9. Bad starts.** Forbid a ring to stop right before a bad start (K1 = 0, arm 1, then K2 >= 4 and arm 2). The hypothesis carried along is then "depth 0, and what follows is not a bad start". Guess: closes with prefixes up to 6 letters.
Found (9): the bad-start rule as first worded does not close (79 of 128): it only moves the holes. A library of 4-letter pieces fills single points, not the ray.

**10. The cap rule (by hand).** Inner line with x2 on slot 0 and a node z of the same side on slot 1, depths p and p-1, other side q slots. Add outside: y1 at depth p+1; on the other side l1 at q+1, a new leaf w of z at q+2, any number of new leaves of x2 from q+3 on, then x1. New lengths p+q (w), p+q+1 (l1), p+q+2 ... (x2's leaves), then x1x2, x1y1: no gap, none twice. So x1 = (0; arm 1) can be put in front of x2 with K2 completely free.
Guess: inner lines exist for all needed patterns with 5 letters.
Found (10): the cap rule is right (asserted on every line it made). Arms 1 or 2: 62 of 64 patterns proved for all leaf numbers; left: 1,2,2,2,2,* with K1 = 0.
Builder, first try: 60 random lobsters with arms of 1 or 2 leaves, to 1,208 nodes, 0 without a plan, 0 wrong (the table still has one open pattern).

## Closing the last pattern 1,2,2,2,2,* with a constraint solver (capsat.py)
Expected: the cap rule leaves K2 free and depth 0 at the end leaves K6 free, so only (K3,K4,K5) matters. I expect every remaining hole
to get an inner line with K2', K6' at most 2, and the pattern to close within 3 to 5 rounds, with the wall (if any) at K3 or K5 growing alone.

## Found (capsat.py, probe.py, gapmap.py)
Wrong guess. For 1,2,2,2,2,* the solver filled about half of the holes, but with K1=K3=K4=K5=0 and K2 up to 4, K6 up to 2 the inner line for the cap rule
mostly provably does not exist (21 of 30 infeasible, 9 undecided in 8 s). Next guess: a 7th letter gets past it; arms {0,1} has walls of the same kind (K1=0, arm of 1 leaf, then a big K2).

## New family: every spine node has at least one leaf (MINK=1)
Expected: arms {1,2} closes at once (all holes so far have K1 = 0). Arms {0,1}: holes at K1 = 1..3 exist, but I expect them to be gaps in the search, not walls;
close in a few rounds. Arms {0,1,2} at 5 letters: about 200 of 243 patterns at first.

## Two-letter rings with both ends free, all arm sizes (two.py)
M12.cert: with a leaf on every spine node, arms {1,2} close with FOUR two-letter rings, each with K1 and K2 both free. By hand x1 l1.. y2 / x2 l2.. y1 works
for every L1 = L2 with K1 = K2 = 0. Guess: for L1 different from L2 the least leaf numbers grow with the difference (about |L1-L2|), so arms of any size need a bounded difference. Hope: 1 or 2 leaves always suffice.

## Found (two.py 6 4 3): WRONG GUESS, better than hoped
Least leaf numbers for arms L1, L2 up to 6: exactly K1 = L2/g - 1, K2 = L1/g - 1 with g = gcd(L1, L2). Hand construction found (pair.py), and it carries
over to m arms on each of the two nodes: K1 >= (sum of arms of x2)/g - m, K2 >= (sum of arms of x1)/g - m.
Next guesses: (a) the bound is least for m = 2 as well only sometimes (Ghosh's balanced pairs beat it when sizes are unequal? they force all equal at m = 2, so perhaps never);
(b) unequal numbers of arms on the two nodes: no line at all; (c) arm, leaves only, arm: lines exist for every middle leaf number once the ends have enough leaves.

## Found (least.py): guess (b) WRONG: 1 arm against 2 arms has lines too, with 1 to 4 leaves. Guess (a) wrong: for 2+2 arms far fewer leaves often do.
Hand argument (walks): give a near leaf of x2 to an arm centre of x1: its length goes up by a fixed f. Give a far leaf of x1 to an arm centre of x2: down by a fixed h.
A closed walk of ups and downs with no position twice = a relabelled line. Guess for walk.py: with enough leaves a ring exists for ANY arms, for two spine nodes that both have arms,
and for three in a row whose first and last have arms (middle one: anything). Then every lobster with an arm and at least C leaves on every spine node is graceful, C depending on the arms only.
C expected: under 10 for arms of at most 3 leaves and at most 2 arms per node.

## Found (walk.py): the closed walks exist in all 12 trial cases, three in a row included; at most 8 leaves needed. Next: least-leaf table (enough.py) and whole lobsters (leafy.py).
Expected: arms of at most 3 leaves, at most 2 per node: 6 to 12 leaves on every spine node are enough; no failure on random lobsters of 50, 200, 1000 nodes.

## Found (enough.py, checkleafy.py, below.py)
Leaves enough: 1 to 9 for the small arm sizes (21 for up to 2 arms of up to 2 leaves in groups of three: more than the 6 to 12 guessed). 4,500 random leafy lobsters, 0 wrong. Theorem 2 is least in all 71 cases tried (arms to 5 leaves).

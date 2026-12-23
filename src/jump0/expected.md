# Written before each run

**Step 1, census (23 Dec 2026).** The edge of length n-1 can only join slots 0 and n-1, so slot 0 always has an edge and v on 0 is
no restriction: G0(n) is Kotzig's graph with mirror images kept apart. So I expect the counts of README section 4, one component up
to 12 nodes, diameter about n. With at most 3 edges per node: several components at small sizes, the largest above 95%.
With v kept at 3 or more edges: connected or nearly.

**Step 3a, follow number.** For a target (T, v) take T- one re-hang closer to the star (one more edge at v). c(T) = least over T- of
the largest distance, in jumps, from a labelling of T- to the nearest labelling of T. If c were bounded, "T- has a labelling, so T
has" would be an induction at fixed size. I expect 1 to 3 for most T, and growth for trees with very few labellings (v with a
leaves, a bare node, a node with b > a leaves: one labelling), so growth of the maximum, perhaps not of the typical value.

**Step 3b, repair number.** Same question, but count edges that end up somewhere else (no tree demanded in between): h(L, T) = least
number of lengths whose edge differs between the labelling L and some labelling of T. Rough count: re-placing k leaves among their own
slots gives about k! (share of leaves)^k chances per n, independent of n, so for trees with many leaves I expect h to stay bounded
(5 to 8) as n grows, and for scarce star-like trees to grow. With at most 3 edges per node I expect the maximum to level off.

**Step 3c, bottleneck.** S -> T is c-safe if every labelling of S has h <= c to T. B(n) = least c such that every rooted tree is reached
from the star (cap 99) or from the caterpillars (cap 3) by c-safe steps, each one re-hang. Expect 5 at 10 and 11 nodes. If B stays 5
at 12 and 13 with cap 3 it is a candidate; I give that one chance in three.
**Results 3b, 3c (exhaustive).** Mean repair 2.17, 2.41, 2.58, 2.74, 2.88, 3.01, 3.14 at 7 to 13 nodes (cap 3). B = 3 4 5 5 5 6 7 (cap 3, 7
to 13), 3 4 4 5 6 8 (no cap, 7 to 12): "B is constant" has no support. My one-in-three guess was too high.

**Step 4, the walk.** Start: star at v, all n slots in use. One step: a leaf of v is taken off and hung on its true node p (node order:
nearest to v first); then repair by a chain: a loose node takes a slot that gives a missing length, the node sitting there becomes
loose, and so on. n never changes and v stays on 0. Expect: random trees at 50 nodes nearly always; 100 mostly; 200 about half within a minute; typical repair 3 to 6
edges, growing like log n; paths and long-legged spiders worst (few leaves). Bare-path-like trees at 50 probably fail.
**Results 4, first engine (iterative deepening).** 50 nodes slow, 100 nodes 0 of 6 in 38 s, a third of the steps beyond the search budget. The
search is the bottleneck. **Second engine: a random chain** (cheap moves, no depth limit). Control: the same chain run directly on T from
an empty line. If direct is as good as the walk, the walk through simpler trees adds nothing. I expect the walk to win from 100 nodes on.
**Results, random chain.** 22 nodes: walk and direct both 10/10 (paths: walk 4/10, direct 0/10). 40 and 50 nodes: neither builds; a step changes 30 to 43 edges.
So an unbounded chain scrambles the labelling and loses. Short repairs found from the SAME labelling (first engine) were better. Third engine: the
same, fast, free choice of which leaf goes next. Expect 50 nodes in seconds, 100 mostly.
**Results, third engine.** 30 nodes 4 of 6; 50 nodes 0 to 2 of 6 in 18 s whatever the settings; found repairs grow along the walk to 9-10 edges. Worse than
`src/bigbuild`. "100 mostly" was wrong.

**Step 4b, exact repair on sampled trees, 10 to 18 nodes.** All labellings of S and T listed; h(L, T) exact for random L. Expect the mean to go on growing by about
0.1 per node, i.e. no levelling off; the share within 3 edges to fall.
**Results 4b.** Mean for a leaf step 2.26 2.36 2.58 2.75 2.89 at 10 to 14 nodes: still growing by 0.15 per node, as expected.

**Step 4c, large sizes.** Random labellings drawn longest edge first (any size). One random leaf goes to a random other node; first repair found by
random short searches. My rough count (k leaves: 0.4^k k! chances, whatever n is) says a repair of about 5 to 7 edges should exist at every size, while the work to
find it grows like a power of n. Expect the found size flat from 100 to 1000 nodes.
**Results 4c.** Repairs found at every size; edges changed 9.0, 9.7, 9.5, 9.9, 9.8 at 50, 100, 200, 500, 1000 nodes, never above 14 (search allows about 8 evictions).
Work about n^3. So near a RANDOM labelling local freedom does not shrink. The walk to a chosen tree needs 1000 times more work at 50 nodes. Test: same experiment from labellings
of chosen trees. Guess: random labellings have busy nodes near slots 0 and n-1; uniform trees do not, so the chosen tree is what is rare, not the walk.
**Results 4d.** Same experiment from labellings of chosen trees: median 657, 2580, 3615 search nodes at 20, 30, 40 nodes, 95% within a second. So neither the tree nor its
labellings are special; my guess was wrong. What is special is the ROUTE through trees with most leaves on v: leaves on one node are alike, exchanging them gives nothing.

**Step 4e, the spread-out route.** Start from a random graceful labelling (longest edge first), keep the part of T already present around slot 0, take leaves off the rest one
at a time and hang them where T needs them. At most n - 1 steps, n never changes. Expect 50 nodes in well under a second, 100 in about a second, 200 in about 20 s, 500 not in a minute.
**Results 4e.** 50 nodes: 10 of 12 (random and cubic) at about 1 s; before (from the star) 0-2 of 6 in 18 s. 100 nodes: 0 of 8 in 25 s, stopping 2 to 20 short. Work per step is flat until the
last tenth, then 100 times more. Idea: move the hole. If the spare leaf will not go to p, let another leaf of T go to p; now its old place is the hole. Expect 100 nodes in seconds.
**Results 4f.** With restarts from fresh random labellings: random 60-node trees 8 of 8, median 0.7 s, no detours needed. Detours alone do not free the walk (busy nodes hardly move). Expect at 100: most within 30 s.
**Step 2, distances; step 3, orders; step 5, shortest k.** Expect: at most 5 to 6 jumps to a caterpillar at 11 nodes; every single order fails by 8 nodes; labelling orders (staircase prefix) do
better than tree orders; moving only the k shortest edges from the star needs k = n - 2 for the last trees, about 2n/3 for most.

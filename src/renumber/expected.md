# What I expected before looking (22 Dec 2026)

Written before each run; right or wrong is noted in WRITEUP.md.

1. Share of p-ready lines, v of largest degree, p allowed (deg p + 1 at most deg v): about 15 % typical, falling
   slowly with size; the only (T', v, p) with none are the two known exceptions of E, at 8 and 10 nodes.
2. Graph on the lines of a fixed (T', v), edges = at most j brackets change place: j = 2 disconnected for most
   trees; j = 4 connected for most; the j needed for all trees grows with n (a thin tree has isolated lines).
3. "Every line can reach a p-ready line" needs a smaller j than "connected", but still a growing one.
4. (after the scan) "Some component of the j-graph serves every allowed p": j = 1 fails for many trees, j = 2 for few,
   j = 3 for none from some size on. A single line serving every p at once (j = 0): fails for most trees.
5. Hub family G_b (v: b leaves and w; w: one leaf and c; c: b leaves), b odd, after seeing j = b + 1 for b = 3..11: expected a hand proof
   that small moves freeze the slot of c. (Found.)
6. Reach_j = lines reached from the star by single-leaf inserts and re-numberings of at most j brackets a step, any order of leaves.
   Expected: j = 0, 1 miss trees early; j = 2 misses a few; j = 3 misses none to 12 nodes with v of degree >= 3.
7. Thin trees upward with j = 2: expected to die again somewhere at 30 to 60 nodes (a 7 1), later than leaf-and-pair towers.
8. Distance from a reached line of a thin spider to a line ready at a given tip, j = 2 and 3: expected about 2 to 4 steps, growing slowly;
   a share of the lines has no way.
9. Why j = 2 dies on paths and lives on three legs: expected that the average number of neighbours of a line under j-bracket moves tends to a
   constant for a fixed shape (N^j ways to choose, j equations between lengths), about 1 for paths with j = 2, clearly more for j = 3.
10. Closed statement C(j): "for every (T, v) with v of largest degree some leaf y exists such that EVERY line of T - y (v on 0) reaches, by
   j-bracket re-numberings, a line ready for y". Expected: true for j = 4 to 13 nodes, false for j = 3; for fixed j false in the end, because
   a constant share of lines has no neighbour. Weaker C'(j): only lines from which some leaf comes off alone.
11. Bushy trees at 30 and 40 nodes: expected j = 2 to be enough. (Wrong: the search closes up small sets and stops; j = 3 needed.)
12. "Lift one node with its leaves and the leaves of v and lay them again" added to 3-steps: expected to repair all trees where the 3-step graph has
   no component serving every p.
13. Home = largest component of the H(3) graph. Expected: for every p some insert from home(T') lands in home(T), and most inserts do.

# Brief: a node near an end of the line, measurement and tournament (28 Dec 2026)

**Target.** The small-piece step of the route to all trees (`notes/target.md`, last section). **Decided** by the captain
on the acting helm's recommendation; budget for the whole plan about 8 points of the week, so this unit is short:
stop at about 3 hours or when the end condition is met. **Model: Sonnet**: enumeration and counterexample hunting.
An Opus proof unit follows only if a candidate survives with a concrete step to prove.

**The fact behind it.** Joining rule (Kotzig 1973, Lemma 5; Chen, Lu, Yeh 1997; README §44): A with an α-labelling, x at
depth d in it, B graceful with y′ on number d or |B| − 1 − d; then A and B joined by xy′ is graceful, A outside, B
inside. For a small A, y′ must be near an end of B's line. Write end(T, v) = least distance of v's number from an end,
over all graceful labellings of T. Known: end is 0 or 1 to 14 nodes, 2 first at 15 (v between stars of 9 and 3 leaves;
§44); for v between two stars at most 3 to 117 nodes (`src/enddist/`); Van Bussel 2004, Conjecture 6: only class D′ has
end above 0.

**What is different this time.** Earlier inductions: leaves by swaps, slides or repairs (rows 7 to 25, 207 to 213); peels
of one or two nodes from a fixed labelling (36 to 38, 61); universal lines (73 to 96); PD and towers, v on 0 (118, 125;
README §32, the wall); renumber then insert (135, 136); legs of 3 (157); a leaf deleted with its number's gap closed
(329, 336). All add a bounded piece to a labelling already in hand, and most hold v on 0 exactly. Here (i) the step is a
join at an edge, the outer piece of any size; (ii) nothing of the smaller tree's labelling is kept: only the fact
end(B, y′) at most c is used, so its labelling is chosen anew, which §32 leaves open; (iii) v is allowed distance c, not
0. **Nearest:** target B (rows 171 to 216), the same joining rule with sets of numbers for a root; it stalled because
pieces had to take every number and the share of trees served by one cut fell with n (row 216). Here a piece must meet
one of at most 2c + 2 numbers. **If you find that an earlier unit already measured what is below, stop and report that.**

**Measure** (coarse first; write the expected result before reading each one).
0. Look first: `tools/scratch`, `src/exhaust/`, `src/slots/`, `src/two/`, `src/layout/` for tables of numbers a node takes.
1. For every tree to about 14 nodes (12 complete by listing, then search) and every node v: the set of numbers v takes in
   graceful labellings, and in α-labellings. Keep the table in the scratch store. Then end(T, v) at 15 to 18 nodes for the
   D′ trees, their versions with a path hung on v and v at its far end or inside, and v joined to 3, 4 or 5 star centres:
   does end grow with the number of stars? A growing end kills the bare candidate: that is the first thing to settle.
2. **The decisive count.** Call (T, v) *reducible* for c if some edge xy′ of T, with A the side that holds v and x (v = x
   allowed, A one node allowed) and B the other, has an α-labelling of A with v within c of an end of the finished line
   and x at a depth d such that d or |B| − 1 − d is a number y′ takes **within c of an end of B's line**. (Then "all nodes
   within c, for smaller trees" gives (T, v), if A serves every number y′ might have: count both versions, *some* number
   y′ has, and *every* number at distance 0 to c.) Share of (T, v) not reducible, by n and by c = 0 to 3; what do the
   irreducible pairs look like? Expected by the helm: v with three or more large branches stays irreducible, because A must then hold
   everything but one branch and be α.
3. **Tournament**, one sentence each, killed by the first counterexample; survivors then thrown at random trees of 50 to
   100 nodes. (a) v within 3 of an end. (b) (a), and the longest edge is at v or at a neighbour of v. (c) (a), and a second
   chosen node (a leaf at the end of a longest path from v) near the other end. (d) (a), and some gap has all arcs above
   it but at most k. (e) for T with an α-labelling: v near an end, or in the middle next to the gap. (f) two at a
   time: v within 3 by a labelling in which v's largest branch takes a block of consecutive numbers on each side. Add your own,
   suggested by what is ALWAYS present in the labellings of item 1 with v near an end. For each survivor name the step
   (what is cut off, what is asked of the smaller tree) and test the step itself, not only the statement.

**Ends the attempt if:** end(T, v) grows with n or with the number of branches, or the irreducible share does not fall and
no candidate's step covers the irreducible pairs. **Success:** one sentence, one step, 0 failures on the exhaustive range
and on the random large trees. Say which, first.

**Deliver.** `notes/near_end_28dec.md`, result first, with a Words table and one or two pictures in `figures/` (script in
`src/figs/`); code in `src/enddist/` with one command; failed candidates with their smallest counterexample. A fifth is
yours. One Sonnet session, no helpers; keep single runs short and use the 4 cores. Report ONCE to the deputy (session id in the
launch message), under 200 words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; never
print the scratch token.

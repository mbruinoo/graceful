# Expected, written before each run

Words. T' has v on slot 0, degree 3 or more; p is not v and not a leaf of T'. READY(T', p) = the lines of T' that are ready at p.
Take a line M in READY(T', p) and a leaf z. Lift z out and close its slot: M - z, a numbering of the smaller tree S, perhaps not graceful.
**Gap between two ready lines** = number of arcs of M - z that are not arcs of L, for L in READY(S, p). 0 means: z comes off alone.
Only leaves z that keep the case inside R count (v keeps degree 3, p does not become a leaf).

## Run 1 (22 Dec 2026): gap from the nearest ready line, all T' to 13 nodes

* Best case (I may choose L): 0 for all rows but about 1, 0, 2 at 11, 12, 13 nodes (referee B's count, a little more because I forbid some z). For those: 2 or 3.
* Worst case (someone else hands me L, I choose z and M): grows with the size, about half the arcs by 12 nodes. My guess is that no fixed number does.
* Tower with "leaf + at most k arcs", from the smallest trees up, p fixed: k = 0 fails at 7 nodes; k = 2 fails somewhere near 9 to 11; k = 3 fails rarely or never to 13.

Found: best gap 0 for all but 1, 2, 5, 11, 14, 22 rows at 6 to 11 nodes (more than B, since I forbid z that make p a leaf). The largest best gap is 1, 1, 1, 2, 3, 4: it grows on the thin rows with one or two ready lines.
Worst gap: typical 3 to 4 at 11 nodes, largest 8. So "any ready line of S will do" needs unbounded steps.

## Run 2: towers, p fixed

reached = lines of T' got from the base rows by "leaf + at most k arcs", then any number of moves of at most k arcs inside READY(T', p).
* k = 0: many rows lost from 7 nodes. k = 1: some from 9. k = 2: a few, first near 10. k = 3: none to 12, some at 13 because of the row with best gap 4 at 11 (so: first loss 11 for k = 3).
* With pairs added: k = 2 loses nothing to 13.

Found: a sharp change at k = 2. With k = 1 the tower dies, with k = 2 it reaches nearly every ready line there is (16,867 of 16,872 at 10 nodes). k = 3 without pairs: 0 rows lost to 10 nodes, 1 at 11 and 4 at 12 (guess: first loss at 11, right). Pairs and k = 4: every ready line to 12 nodes.

## Run 3: which step type is needed, to 15 nodes (exact)

For every row: does some ready line have a legal leaf that comes off alone (leaf step)? If not: a pair; if not: leaf with k arcs, pair with k arcs, least k.
* Leaf step enough for all but about 20 to 40 rows at each size. Pair enough for all but 0 to 3 rows at each size, and never none for ever: some row at 14 or 15 needs a re-numbering.
* The rows left over are thin (at most 20 ready lines) and have even numbers of leaves on hubs.

Found: from 12 to 14 nodes a leaf or a pair is always enough (all rows but the base row of each size). A re-numbering is needed only for 9 rows on 6 to 11 nodes (smallest row at 11: ([(()()()())(())]()())). My guess "never none for ever" was wrong so far.
Referee B's test "another leaf comes off alone" is weaker than "the smaller line is still ready at p": with the second, a leaf fails for 28 rows at 11 nodes, not 1.

## Run 4: is READY(T', p) in one piece?

Join two lines of READY(T', p) when they differ in at most k arcs. Pieces for k = 1, 2, 3, 4.
* k = 1: many pieces. k = 2: one piece for more than 95 % of the rows from 9 nodes on. k = 3: one piece except for a few thin rows; k = 4: at most a handful of exceptions, all with fewer than 10 lines.

Correction. The first program for runs 2 and 4 counted empty lengths as equal, so it allowed too many arcs in moves inside one tree. The numbers noted under run 2 ("sharp change at k = 2") are wrong; right ones: k = 2 with pairs loses 1, 2, 3 rows at 10, 11, 12 nodes; k = 3 with pairs loses none to 12; k = 3 or 4 without pairs loses 2, 7 or 0, 4 rows at 11, 12.
Run 4 found: READY(T', p) is in many pieces for k = 2, 3; with k = 4 most rows of 9 nodes, but only 561 of 1,937 at 11 nodes, are in one piece. My guess was far too hopeful.

## Run 5: the k = 3 tower with pairs, 13 and 14 nodes
Guess: 0 rows lost at 13 and 14 for k = 3; 2 to 5 for k = 2.

Found: k = 3 with pairs: none lost at 13. k = 2: 2 lost at 13.

## Run 6: tournament of steps that move nothing else (exact, to 14 nodes)
A step takes off a set D of nodes, slots closed up, and the smaller line must be graceful, have v on 0 with degree 3 or more, p not a leaf, and be ready at p.
Types: leaf; twin (leaf with a sibling leaf); two leaves of one node; two leaves of two nodes; leg of 2; leg of 3; any whole branch (at least 2 nodes); three leaves.
* Guess: leaf fails for 28 rows at 11 (known); the leaf-or-pair rule needs both kinds of pairs; whole branches alone (no leaf step) fail for about 10 % of the rows; legs of 2 are never the only step that works after 10 nodes.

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

Found (run 6): leaf or any pair is enough for every row at 12, 13, 14, 15 nodes except the base row. Leaf or pair of ONE node: 3 rows missing at 12. Legs of 2 are the only step for 3 rows at 9 and 1 at 10, never after. "Ready at p and still ready after the leaf is gone" = y and z each come off alone from the same line of T.

## Run 7: leaf or pair, large trees (finder of src/w3, then check)
For random and thin trees of 20 to 100 nodes: take lines with y alone, look whether another leaf (else a pair) comes off with y still alone.
* Guess: nearly every line found has another leaf coming off; for thin two-hub families a leaf fails but a pair works; no row without either.

Found (run 7): 250 awkward cases 18 to 32 nodes, 120 at 33 to 50, 60 at 60 to 100, 150 random at 30 to 100: a leaf or a pair for all but 1, 4, 6, 1. Three of these have a line but no step seen after 15 lines; for the others the finder shows no line at all (big equal hubs). Nothing against leaf-or-pair.

## Run 8: the rows without a leaf step, with their hubs made bigger
52 rows at 14 nodes have no leaf step. Give their hubs 1 to 6 more leaves and look exactly (joint lines, else list all ready lines and test pairs).
* Guess: ((A)[()]()) and a few like it never get a leaf step (two-stars lemma); most others get one at some size. A pair always works.

Found (run 8): 301 bigger rows, 17 to 22 nodes: a leaf or a pair always works, nearly always a pair on one node. Even ((A)[()]()) has one line and a pair on the big node for A = 3 to 9.

## Run 9: one line for all hub sizes
Clone lemma (README 29, Proved): a clean set of leaves can be doubled in place and every other clean set stays clean. So: if in one line of T the leaf y is alone and EVERY leafy node w other than v and p has a clean set of 1 or 2 of its own leaves, then R holds for that tree with any number of steps of 1 or 2 more leaves on every w, all at once. Call it a *growing line*.
* Then R for all trees with a given skeleton (tree without its leaves) is a finite check: cover all leaf numbers by such cones.
* Guess: 80 % of the rows at 12 nodes have a growing line. Skeletons with up to 4 nodes can be settled completely with lines of at most 14 nodes; with 5 nodes most, not all.

Found (run 9): growing line for 43 % of the rows at 12 nodes, 39 % at 13 (guess 80 %: wrong). But the cones cover far more than that: lines of T' to 14 nodes settle all skeletons to 3 nodes, 7 of 9 at 4 nodes, 8 of 26 at 5 nodes, for ALL leaf numbers. What is missing is mostly one parity class per skeleton.

## Run 10: aimed search for the missing cones
* Guess: all skeletons at 4 and 5 nodes get settled; at 6 nodes most within the time given.

Found (run 10): 4 nodes: all 9 skeletons settled in 8 seconds. 5 nodes: 24 of 26. The last two need a clean pair made of one leaf from EACH of two hubs: three lines, at (3,3), (3,5) and (3,7), settle v with two leaves, p, m with hubs B, C of equal parity.

## Run 11: cones with mixed pairs; every coverage checked by an integer solver (z3), every line rebuilt from its slots
* Guess: 5 nodes all settled. 6 nodes (75 or so skeletons) nearly all in ten minutes. 7 nodes: more than half.

Found (run 11, 5 nodes): with clean sets of 1 or 2 leaves 25 of 26 settled. The last one, `(()()[()])` with leaf numbers odd, odd, even, needed sets of 3 to 6 leaves (guess before that search: a few lines more will do; in fact it stuck on the ray (a, a+2, 2a-12), a from 29). About 600 lines asked for on the ray itself gave no line with the direction (1,1,2). What closed it: directions such as (1,1,0), (0,1,1), (0,0,3), which catch every third place of the ray. All 26 settled. The three lines at (3,3), (3,5), (3,7) named under run 10 came from a finder with a printing fault; the certified ones are at (1,1), (1,3), (1,5).
6 nodes: 43 of 75 settled (search 19 minutes, certificate and separate check afterwards) with sets of 1 or 2 leaves (guess nearly all: wrong). In each of the 32 others one far place at a time is missing. 7 nodes not tried.

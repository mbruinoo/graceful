# Expected before the runs, and what came out

All guesses were written before the run they speak about (22 Dec 2026).

## The builder

One line with a gap under every arc (throat), v on 0. Each step puts new nodes into that gap at one placed node q. Then leaves by sorted gaps and clones.
"One pass" = one fixed order of choices. "Best of R" = R passes with random choices among the same rules.

Guess about the wall: big trees die because a waiting node sinks ("q too deep"), not because of leaves.

## Run 1: all trees to 14 nodes, every branch node as v (pieces of at most 8 nodes, so that the table does not do everything)

Guess: 97 % at 14 nodes, best of 20. Strict order (no inner leaf before the end): 70 %.

## Run 2: random trees, best of 10, pieces of at most 12

| model | 30 | 50 | 100 | 200 |
|---|---|---|---|---|
| uniform random trees | 85 % | 60 % | 20 % | 2 % |
| caterpillar-like | 98 | 95 | 85 | 70 |
| lobsters | 95 | 85 | 60 | 30 |
| many nodes of degree 2 | 60 | 30 | 5 | 0 |
| one or several crowded nodes | 85 | 70 | 40 | 15 |
| legs-only | 60 | 30 | 5 | 0 |
| no leaf at distance 1 from another branch | 60 | 30 | 5 | 0 |

## Run 3: the same after two repairs (leaves of v may go into a filling; what is left goes in node by node at sorted gaps, alone or in pairs)

Guess: small trees to 14 nodes: 100 % with pieces of 12, 99 % with pieces of 8. Random, 60 passes: 30 nodes 98 %, 50 nodes 85 %, 100 nodes 25 %, 200 nodes 2 %.

## Run 4: lemmas taken for granted, one at a time (nothing is built; counts only)

A: a leaf can always go in at the end. L: bare legs of 2 or more nodes can always go in at the end, at any node.
S: any branch of 13 or more nodes can start on every slot of its side (any-slot lemma for all branches).
Guess at 100 nodes: S raises most (thin 2 % to 60 %), L a little (to 10 %), A only for leafy kinds (+10 %).

Found: S wins by far (100 nodes: thin 3 to 70 %, legs-only 0 to 70 %, uniform 3 to 77 %, lobsters 3 to 77 %). A: only crowded, farleaf, lobster. L: legs-only 0 to 23 %.

## Run 5: slot sets, bottom up (slots.py)

For every rooted branch keep the SET of slots its root can take in a throat line. Rules: exact table to 12 nodes; inside out (t to far - 1 - t);
joining two roots by an edge; a top piece of at most 12 nodes with one big branch hung on one of its nodes. Nothing is granted.
Guess at 100 nodes: thin 40 %, legs-only 35 %, uniform 40 %, caterpillars 80 %. Guess for the sets themselves: at 30 nodes 80 % of all slots are reached.

Found (run 5): first version 12 % at 100 nodes (guess far too high); with two hung branches 57 %; with segments composed like matrices and turned inside out:
83 to 100 % at 100 nodes, crowded 54 %, lobsters 71 % (guess far too low).

## Run 6: the same at 200 and 400 nodes

Guess: slots of long branches fill up, so the rate RISES with size: 90 % at 200 for all but crowded (50 %) and lobsters (75 %); the same at 400.

Found (run 6): 200 nodes: 67 to 100 %, crowded 54 % (guess 90, too high): the rate does not rise with size for uniform, thin and legs-only trees.

## Run 7: legs first, leaves last with slot sets: hold back leaves above 1, 2 or 3 per node and up to three small tips, build the rest by slot sets, then sorted gaps, one or two nodes at a time

Guess at 100 nodes: crowded 54 to 90 %, lobsters 71 to 90 %, others 95 %. At 200: 85 %.

## Run 8: two or three bare legs hung on one node q TOGETHER (two.py), q with t slots behind it

One leg C alone fits iff t < far(C). One after the other: t < far(A), then t + near(A) < far(B).
Guess: together they fit, throat kept, for every t up to far(A) + far(B) - 1, few exceptions.
Found (run 8): the guess is wrong with the throat kept (two together reach no deeper than one). But as the LAST step, throat given up, k legs with M nodes together fit for
every t up to M - k, the most that counting allows, except when all legs have 2 nodes, for (3,3) and for (2,2,2,3): one less. All sets of 2 to 4 legs with at most 12 nodes.

## Run 9: the same last step for two arbitrary branches, and what it would be worth at v (two.py br, two.py worth)

Guess: any two branches with M nodes, up to 9 nodes: t up to M - 2 minus a little, more exceptions when crowds of leaves. Worth: repairs 90 % of "v, no order fits".
Found (run 9): "last two at once" repairs 23 of 27 "v, no order fits" failures (rnd26 to rnd200). Two arbitrary branches, 4 to 9 nodes: 353 of 397 pairs fit for every t to M - 2; the misses have crowds or are small.

## Run 10: two bare legs with 13 to 20 nodes together, all t to M - 2 (two.py big)

Guess: no exception.
Found (run 10): no exception, 746 cases, M = 13 to 18 and 20.

## Run 11: how few zigzag runs do such fillings need? (runs.cpp: a run = arcs turning left, right, left with lengths going down by 1 each time, or up by 1)

Guess: a bounded number, about 6, whatever the size; then finitely many formulas could prove it.
Found (run 11): 3 or 4 breaks for most cases at M = 10, 13, 16; more than 4 for 0, 11 and 31 cases, mostly small a or t near M - 2. M = 20 was stopped at 90 seconds. Bounded or not: not settled.

Found (run 7 and the final builder): 100 nodes 87 to 100 % (guess about right, legs-only and lobsters lower); 200 nodes 70 to 100 % (guess 85 %). At 15 nodes everything is built.

## Run 12: classical gluing alone (glue.py), asked for by the helm: the same trees, pieces of at most 13 nodes by search

Two trees glued at nodes on 0, one with a throat (Huang, Kotzig, Rosa 1982). v leaves 0 unless the gluing is done deeper than v.
Guess at 100 nodes: graceful with v anywhere: caterpillar-like 60 %, uniform 5 %, lobsters 10 %, others 5 to 20 %. With v on 0: about half of that. At 200: near 0 but for caterpillars.

Found (run 12): v anywhere at 100 nodes: caterpillar-like 100 % (guess 60, too low), lobsters 35 (guess 10), uniform, thin and legs-only 0 (guess too high). v on 0: 0 to 12 %. At 200 only caterpillar-like and a few lobsters: as guessed.

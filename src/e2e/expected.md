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

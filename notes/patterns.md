# Patterns that keep coming back

A running list of things seen more than once, including in runs that failed. Each line says what recurs, how many
times it has shown up, and where. Nothing here is a result: every line is a hunch with a tally, kept so that the
tenth sighting is recognised as the tenth. Add a sighting whenever a run ends, built or not.

| # | What keeps happening | Sightings | Where |
|---|---|---|---|
| 9 | When the vertex count is odd the missed bridges have a "doubled tree plus leaves on the odd labels" labelling (7 of 7); when it is even none does (0 of 15). | 22 cases | `zero/bridge3.out` |
| 1 | The first counterexample to a candidate rule is the middle of a two-star (often the 7-vertex one with 3 leaves on one side and 1 on the other). | 5 | leaf-last (LOG 142-145), length <= 2, branch on consecutive labels (154), block bridge construction (155), "last leaf hangs on a neighbour of 0" |
| 2 | Every failure of "one leaf can be added last" is at a vertex with exactly two neighbours; vertices with three or more never fail. | 1 exhaustive (n <= 12) | `zero/lastmove2_12.out` |
| 3 | A search places all but the last one to three vertices within seconds, then spends almost all its time there. | 1 tree measured (74 of 75 placed inside 25 s, built at 67 s); seen by eye on the others | `zerolive/depth75.csv` |
| 4 | Trees left undecided at a short time limit build when given 5 to 10 times longer; none has yet been shown impossible. | 7 of 7 so far | `zerolive/rerun75_part*.out` |
| 5 | The more short branches hang on the 0 vertex, the longer the last leaf has to be. | 4 sizes (6, 8, 10, 15-20 legs) | `leaflast/famk.out` |
| 6 | Star plus two 2-legs: branch-last is impossible with 2, 4, 6, 8 leaves and possible with 3, 5, 10. Not a clean parity pattern; unexplained. | 7 members | `leaflast/branchk.out` |
| 7 | Restricting a step to its simplest form (solid block, single leaf) loses only a few percent of cases, and the lost ones are two-star-like. | 3 | h5c (12 of 1837), bridge.py (19 of 238), leaf-only H5 (10 of 4757) |
| 8 | My predictions about *which* vertices a move helps are usually wrong; predictions about *where it first fails* (two-stars) are usually right. | 5 wrong, 2 right | LOG "Expected / Actual" lines, 142-155 |

| 10 | With one or two leaves at a time, undecided searches at 75 vertices stop on average 2 vertices short (4 short when 0 is on a leaf); with single leaves only they stop about 20 short. | 84 undecided attempts | `tools/runsdb.py`, zerobuild/out |
| 11 | At 75 vertices, 0 on a bridge is the hardest kind to build (29 of 59 undecided at the short limit) and 0 on a deep vertex with three or more neighbours the easiest (14 of 51). | 221 attempts | same |
| 12 | Builds at 75 vertices come after about 20 restarts of the search from scratch, not from one long search. | 7 of 7 | `zerolive/rerun75_part*.out` |

| 13 | Three hand shapes (block; dilation; dilation plus one leaf) cover most deep bridges: 120 of 123 at 10 vertices, 327 of 335 at 11, 864 of 884 at 12. An earlier line here said "all but one"; that came from a truncated list. | exhaustive n <= 12 | `zero/bridge4.out` |
| 14 | Withdrawn: "undecided trees have 0 on a leaf and need peeling". The same trees build directly in seconds with a different random seed. What recurs instead: the seed matters more than the tree (0.02 s to undecided at 40 s on one tree). | 27 of 27 built when 4 seeds race | `zerolive/rerun75_part2*.out` |

| 15 | New brackets land in the middle of the line and almost every bracket crosses the midpoint; the few short brackets sit in small bundles near the two ends. First noticed by the author watching the live view. | 1 search measured: 83% of inserts in the middle two fifths; 69 of 74 brackets cross the midpoint | `zerolive/frames_r75_9_bridge.jsonl` |

| 16 | The hard two-star labellings are dilations: a small graceful tree with labels multiplied by d (2 at 7 vertices, 3 at 10), leaves on the remaining labels. Anick 2016, Lemma 1, proves the divisor structure for two-stars. | 2 by hand + his theorem | LOG 164 |

| 17 | At 75 and 100 vertices the block shape exists for about 90% of random bridges, always with the large half as the block; when it does not, the small half plus the bridge has no labelling in which every bracket crosses one gap. | 3 of 3 failures, 5 of 5 successes checked | `doubling/blockbridge_all.out` |

| 18 | Where leaf moves with 0 fixed fail (3-leg spiders, one leg about two-thirds of the tree), inserting whole legs at 0 in increasing order of length works at once. The same order works for every three-leg spider tried. | 8 of 8 failing spiders; 710 of 710 three-leg spiders up to 30 vertices | `leaflast/spider3g.out`, `leaflast/spider3all.out` |

## Questions these raise
* 1 + 7: is "two-star-like" a definable class, and does one extra move handle all of it?
* 3: what do the last vertices have in common (leaf on a deep vertex? neighbour of 0?). The depth log does not record
  which vertex is stuck; the next searcher should.

## What a search looks like
![One full search on a 75-vertex tree with 0 held fixed](figs/search_75_vertices.gif)

One complete search (tree `r75_9_bridge`, 0 on a bridge, one or two leaves at a time): 403,910 positions tried in 27 s,
sampled every 0.04 s into 653 frames, ending in a full build. Red bracket = just placed; blue bar = placed now; red tick =
furthest so far. Made by `tools/relay/frames_gif.py` from `src/attack2/explore/zerolive/frames_r75_9_bridge.jsonl`.
Seen here: a fast first sprint, long stretches building up and tearing down in the upper range, and a few falls back to
about 20 placed before the run that goes through.

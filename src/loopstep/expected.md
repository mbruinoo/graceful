# Expected first, then got

Steps down: a leaf; a true pair (two leaves together); a fold (one cycle of pi, size = its length). K = longest fold allowed; leaves and pairs are always free. Target: the star.

1. (folds only, from T to the star) E: the least step size is exactly the least longest cycle, no saving from order; so it grows at least like log n on thin trees (README 30).
2. (mixed towers, all rooted trees to 13 nodes) E: v of degree 3 or more: K = 0 always (S). v of degree 1 or 2: K = 1 suffices wherever T has a line at all.
3. (paths, every line, v anywhere, to 28 nodes or so) E: K = 1 enough for every position of v; the number of lines with a K = 1 tower grows, but a falling share.
4. (spiders 14, 6, 1 and the other 22-node failures) E: K = 1 or 2.
5. (thin trees at 36, 37 nodes) E: K = 2 enough; the earlier misses are sampling.
6. (written after 2 and 3 came out: can two nodes of one loop always trade lengths, one of them going straight onto v?) E: yes for small loops at small sizes, a failure for loops of 3 at 13 or 14 nodes, from the shape a above c above b.
7. (is there a two-bracket step for every line, once the branch may be hung by any of its nodes?) E: yes, by taking the smallest slot not on v.
8. (one bracket at a time, shortest slots onto v first) E: works.
9. (one bracket at a time, longest first) E: works with few jumps.
10. (one bracket straight onto v, for a chosen branch of a tree) E: a few exceptions per size.

# Got

1. As expected, and worse at the end of a path: linear in N for infinitely many N.
2. As expected for degree 3 or more. For degree 1 or 2 wrong: two trees at 11 nodes need K = 3, two at 12 more than 3.
3. Wrong: K = 1 fails at 20 nodes. K = 2 has a line for every position to 23 nodes. The shares fall, as expected, but faster and faster.
4. Wrong as far as a sample goes: found with K = 3, not with 1 or 2.
5. Not settled. On paths of 34 and 38 nodes the samples have none with K = 2, one with K = 3 at 34.
6. As expected: 13 nodes.
7. As expected; argued for all sizes.
8. Wrong: stuck at 6 nodes.
9. As expected: no failure.
10. As expected.
11. (one bracket at a time: make slot 0 or N a leaf, take it off, go on) E: deg 0 + deg N can always be lowered in a few jumps. Got: yes, 0 failures; at most 4 jumps exhaustively to 10 nodes, 5 once in the random runs.

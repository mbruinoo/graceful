# Expected results, written before the first run (1 Jan 2027)

A *request* is (T, v, p): v the root with 3 or more neighbours, p another node that is not a leaf. It is *stuck* if no
ready labelling of T comes from a ready labelling of a smaller request by putting one leaf back.

1. **Which are stuck.** None with a leaf on p (p then has 3 or more neighbours) or on v (v then has 4 or more): the
   repository's Lemma 1 (a leaf on v or p never loses a ready labelling) does those for all sizes. So the stuck
   ones have bare or single-child p and legs or small branches, as at 6 to 11 nodes. Share keeps falling to about
   1% at 13; the number keeps growing (roughly like the number of trees with no leaf on v or p that are small branches
   all round: slowly, but without end).
2. **Other steps.** Two leaves at once and a leg of 2 nodes clear most stuck requests; allowing v to drop to 2
   neighbours or p to become a leaf clears the 6-node one. Some fixed set of steps of at most 3 nodes clears all to 13.
3. **Choice.** The least share (best leaf, least over requests) falls toward 0 as n grows.
4. **Gap.** No strengthening of "ready at p" makes every labelling of the smaller tree extend: README 32 already
   says so for long thin spiders.

## Two-leaf lemma (pairs.cpp), written before the first run

No position has share 1 in every instance, apart perhaps from pieces hung on v (Lemma 1's picture: v sits on the end
of the line, so something long can be added beside it). Single instances with share 1 will exist and grow slowly; no
descriptor will be all-share-1 at two sizes in a row. Nearest to 1: two leaves on one child of v, or on p's child.

# Brief: referee A for Theorem P (long stretches, any number of leaves), and the writer's next step

31 Dec 2026, acting helm.

## Unit 1: referee A. Model: Sonnet (tables, a case distinction and own programs; the frame is Proved)

**Claim.** [`src/blurred/PENDANT.md`](../../src/blurred/PENDANT.md), Theorems P and P2. It stands on [`weave_B.md`](../proofs/weave_B.md) and [`spread_B.md`](../proofs/spread_B.md), both **Proved**: take them as given.

**Attack.**
1. Lemma 2: both tables by hand, and with your own program (all odd k up to 7, all allowed a, several c; every sum, every position of the two next rows, where every strand goes; that the own leaf's strand and the strand of v belong to different arcs whenever the row is used).
2. Lemma 3: cases (α), (β), the last step; leafy nodes with two neighbours; the centre being a node that lost leaves; own program over random shapes and colourings, checking the final statement only.
3. §4 item 2 (m−1 in place of 2L in every place where `spread_B` §3 uses it), item 4 (caps of up to 2(w+1), z₂ with lost leaves), item 7 (side of z₂), the constant 720. In `spread_B` §3 a stage has at most 1.02w edges: where is that used, and do lost leaves disturb it?
4. Does anything in `spread_B` §§4–6 use that places or numbers go on without blocks of leaves in between?
5. Smallest trees: T′ with three leaves and one leafy node with two neighbours; T′ a path with leafy inner nodes (a caterpillar); an end that lost exactly one leaf.
6. End to end: two or three whole trees with your own code and your own final check, w = 27 or 243, with an odd node with many lost leaves and a broom.

Do not run the page's programs before your verdict. Runs of a minute or so. **Report** `tools/meet/referee/pendant_A.md`: stands / stands with these words / breaks at, with the smallest case.

## Unit 2: the writer goes on with leafy ends. Model: the stronger one (no known route; the session holds the whole construction)

**Missing step.** Three or more end nodes of T′ with lost leaves. With it: *every tree which, after taking away all leaves, has only long stretches, has a graceful labelling.* That is a natural class, with busy nodes.

**Ideas.** (a) windows for a branch node and a broom on opposite sides, w ≥ 13, more than two rows; use the freedom to choose which branch node (or a pair, or an odd node) goes with which broom. (b) two brooms on different sides at once with one node of degree 4 or two of degree 3. (c) a broom keeps one of its leaves in T′: it is then a node with two neighbours in T′ and a stretch of one edge; [`WEAVE_SHORT.md`](../../src/blurred/WEAVE_SHORT.md) puts a cluster of short pieces into two rows (a bounded one; unrefereed). (d) graceful in place of α: the last shortest lengths, or the middle, may take the brooms' blocks. (e) hold the brooms back and put their blocks at both ends of the construction, at 0 and at the first node above the gap (Chen, Lu, Yeh), by identifying positions there.

**Ends the attempt:** a count that forbids every such window for all w; then write it down and stop. Write in `PENDANT.md` as a new part, *unrefereed*. No long exhaustive search: feel for the walls.

**Prior work:** as in the page; `WEAVE_SHORT` §7; in our notes "broom" also stands for double stars and forked ends (`src/lobster`, README §43): look there first. Diameter-6 trees with all branches alike: Superdock 2014; brooms on equal legs: grep `LITERATURE.md` for "banana" and "olive".

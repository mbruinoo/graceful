# The joined page carried out on a real tree (1 Jan 2027 UTC)

**The plan of [the joined page](proofs/middle_case.md) has produced graceful labellings, checked independently, on three hub trees of 2,000 and 4,000 nodes, but only with one step added that is not on the page. No step was seen to lack room for any reason other than small size and small constants.** Status: **Observation** (the trees and constants below). It says nothing about the page's constants. At 10,000 nodes and above there is no full success.

Code: [`src/middle/`](../src/middle/): [`plan.py`](../src/middle/plan.py) (trees, opening, selection, finish), [`match.cpp`](../src/middle/match.cpp) (step 7), [`check.py`](../src/middle/check.py) (independent check from the edges and numbers), [`run.sh`](../src/middle/run.sh) (the three successes). Written from the joined page and [the opening](proofs/opening_B.md). Reader B's [newer text](proofs/middle_case_B.md) was looked at for §§6 and 7 only; the order of the steps is the same. No code or text of Folz was read or used. No picture: the plan does not run on 30 nodes (at 1,000 step 4 already fails).

## Where the program leaves the page

1. **Step 7 takes placed leaves up again** (`reopen=1`). Every leaf placed by the selection or by steps 1 to 5, at a parent that is not a site and has no open window, is lifted and becomes a further row of the last step. In the successes this adds 324, 654 and 646 rows to about 390 to 780 open windows. **All three successes need it:** without it the same runs stop at step 7 with 2, 5 and 3 lengths missing.
2. Step 7 is not Lemma R: a local search that exchanges numbers among 2, 3 or 4 rows, with a growing weight on missing lengths.
3. The selection is plain greedy, node by node, not Lemma Q on whole pieces. A node draws 60 numbers from the law (complement of its placed neighbour, plus the shift), then 60 from the middle third (§4.3); if all fail, it and what hangs on it are drawn again as a piece of their own, 6 passes.
4. Before that, each unused length above 0.8M is given to some edge (**longest first**). Without this, about 30% of the top lengths stayed unused and step 4 failed.
5. No exchange (§4.1), no ladder or pairs (Lemma C).
6. Marks are the entries of random disjoint rows (a, x, |x−a|), not Lemma R's packets: A is 1.25 rows per window, x lies in the middle fifth with chance 0.4, and 60% of the numbers a spare could take in step 1 are marked.
7. Steps 2 to 6: if no marked middle number with marked lengths is left, any free middle number, then any free number.
8. Step 4: if no window has x in [0.4j, 0.6j], then x in [0, j], or the mirror image at the top.
9. Openings: routes A and C only (B not coded), small constants. Route C: paths of 32 (or 20) nodes found by random walks, spares on any even position, all unused spares offer.

Constants of the successes: S = 0.03n, windows 0.2H (`tau`), sites on every 2nd number, degree above 40 is a site, shift R = 0.03H, step 1 repairs j < S/10.

## A full success: one hub with legs, 4,000 nodes (seed 1)

One hub; legs of 1, 2 or 3 nodes; one node saved for parity; route A with the hub on 0.

| step | used | had |
|---|---|---|
| opening | S = 120 longest lengths, no jumps | 1,512 usable neighbours of the hub; M = 3879 |
| windows | 776 leaf windows | 1,392 eligible |
| selection | 2,497 of 2,944 nodes placed; 747 top lengths by longest first, 29 not | after it 1,386 lengths free, 10 above 0.8M |
| 1 | 1 missing length | 24 offers, at least 18 could pay |
| 2, 3 | nothing (no balls) | |
| 4 | 9 long lengths into windows, 7 of them outside x in [0.4j, 0.6j] | 729 open windows; the page's own list was empty at least once |
| 5 | 604 nodes, at most 2 placed neighbours | 331 needed an unmarked number, 195 of them one outside the middle: **the marked middle numbers ran out** |
| 6 | 1 node | the same |
| 7 | 1,430 rows (654 leaves taken up again) | complete after 29 s |

The other two: 2,000 nodes (seed 2, 712 rows, 3 s) and 4,000 nodes (seed 2, 1,422 rows, 5 s). Rerun: `sh src/middle/run.sh`.

## Other trees and larger sizes: where it stopped

All with `reopen=1`, `tau=0.2` unless said. One run each; other seeds and settings behaved alike in kind.

| tree | n | stopped at | used / had | why |
|---|---|---|---|---|
| hub with legs | 4,000 (seeds 3, 4) | 7 | 3 of about 1,430 lengths missing | search |
| hub with legs | 10,000 (seeds 2, 3) | 7 | 5 of 3,548; 4 of 3,570 (220 s; each was once at 1) | search |
| one node of even degree (hub, stars of 2 leaves) | 4,000 (seeds 1 to 4) | 7 | 2 to 4 of 1,213 | search; steps 1 to 6 pass, parity right |
| 12 hubs of middling degree, legs of 2 | 4,000 | 7 | 3 to 5 of about 1,500 (`J1=4`) | search; with step 1 reaching only S/10, step 4 fails |
| 12 hubs | 20,000 | 7 | 6 of 7,443 | search |
| random tree (route C) | 4,000 | 1 | 15 of 16 offers used, length M−20 has none (`J1=4`) | offers |
| random tree | 20,000 | 1 | 67 of 95 used, M−92 has none (`J1=4`) | offers |
| one node of even degree (random, degrees 1 and 3) | 20,000 | 1 | 34 of 63 used, M−42 has none | offers |

With the default `J1` the two route C families and the 12 hubs stop at step 4 instead (seen at 4,000 nodes, and at 20,000 for the two route C families): no open window takes a length M−j with a small j (4 to 40).

## Is any of this more than size?

* **Steps 1 and 4 (route C).** The selection misses several hundred of the top lengths; the page's bound is 215δj + 80ωH with δ astronomically small. Step 1 has Q = qS offers, and q is about the reciprocal of the path length: 16 offers at n = 4,000. Step 4 needs the share of top lengths still missing to be below the share of anchors times the share of free numbers; the greedy selection does not get there, Lemma Q would only in the limit. **Size.**
* **Steps 5 and 6.** The page needs at most about δH nodes here. The program has 15 to 25% of the tree: nodes the selection missed and the leaves of fed components. So the marked middle numbers run out. The fallback always found a number. **Size.**
* **Step 7.** Lemma R needs M beyond any computer. The substitute, with leaves taken up again, stalls with 2 to 6 lengths missing. The necessary conditions looked at on one stalled instance (parity; a few hundred possible partners for every anchor, number and length; Hall's condition for the long lengths) showed no obstruction. A weakness of the search, not shown to be one of the plan. A SAT solver on a few hundred released rows did not close them either.
* **A note on the order, not a fault.** Step 1 comes after the selection, so the selection must leave the spare's numbers alone. The page says this (list 1, number in P). The program failed there until it marked them.

**Not run:** path windows (so the short lengths spent before step 4 are untested), route B, the exchange, Lemma C, Lemma Q, Lemma R, trees of 100,000 nodes and more.

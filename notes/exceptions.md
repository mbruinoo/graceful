# Where adding one leaf gets stuck (1 January 2027)

Brief: [exceptions](briefs/2027-01-01_exceptions.md), follow-up of the [stocktake](rules_stocktake.md). One Sonnet session, one program ([`src/exceptions/`](../src/exceptions)), not refereed. Everything here is an **Observation** at the sizes given. Sizes are nodes of the tree T already there, before the new leaf y.

## Result first

* **Two leaves at once clear every stuck request on 12 to 15 nodes.** On these sizes, every request except one nameable family is reached by putting back one leaf or two onto a ready labelling of a smaller request.
* **The stuck ones are not a short list:** 1, 3, 6, 15, 18, 28, 31, 42, 52, 62 at 6 to 15 nodes. Their share keeps falling (25% to 0.04%), and no pattern names them all.
* **This is not yet an induction.** The step works from *some* smaller labelling. From the one an induction hands over it is certain only when the leaf goes back on v or on p (README §38, Lemma 1). Among the other requests, a handful at each size (0 to 7) have a leaf that every ready labelling accepts.
* **It cannot hold up for all sizes as a chain.** [§32](../README.md#32-the-zigzag-trap-no-tower-of-leaves-and-pairs) (Proved) says that no hypothesis whatever, carried through steps of one leaf or a pair with v kept on 0, reaches long thin spiders from finitely many starts.

![a request no single leaf reaches, cleared by two leaves together](../figures/exceptions.png)

([script](../src/figs/exceptions.py); it re-checks the labellings.)

**Words.** A *request* is (T, v, p): root v with 3 or more neighbours, on 0, and a node p that is not a leaf. It is met by a labelling [ready](../GLOSSARY.md#ready) at p. A *step* takes nodes off T so that what is left is still a request, from a ready labelling, leaving a ready labelling. A request is *stuck* if no single leaf gives a step. *Share*: of the ready labellings of the smaller request, the part into which the leaf can be put back with p still ready.

## 1. The stuck requests

The counts at 6 to 11 agree with the stocktake's separate Python program. Every request on 6 to 15 nodes has a ready labelling.

| nodes | requests with a leaf to remove | stuck | share | stuck and not cleared by two leaves |
|---|---|---|---|---|
| 6 | 4 | 1 | 25% | 1 |
| 7 | 18 | 3 | 17% | 2 |
| 8 | 63 | 6 | 9.5% | 1 |
| 9 | 204 | 15 | 7.4% | 6 |
| 10 | 635 | 18 | 2.8% | 2 |
| 11 | 1,936 | 28 | 1.4% | 3 |
| 12 | 5,828 | 31 | 0.53% | **0** |
| 13 | 17,398 | 42 | 0.24% | **0** |
| 14 | 51,643 | 52 | 0.10% | **0** |
| 15 | 152,682 | 62 | 0.04% | **0** |

* **Never stuck:** a leaf on v (v keeping 3 neighbours) or on p (p staying inner) can be put back. This is Lemma 1, and it held with share 1 in every such case (85,889 at 15 nodes).
* **What the stuck ones look like** (to 14): mostly few nodes that are not leaves (47 of 52 at 14 nodes have at most 6 counting p), small stars or legs round v, or v with two leaves and one larger branch. Many different shapes, so no list by name.
* **The one family with nothing to remove** (one per size): v with two leaves and one long bare leg, p next to its tip. It has to be built directly.
* **The 15 left at 6 to 11 nodes** after two leaves, with `[ ]` for p: `((())()[()])`; `((())(())[()])`, `((())()([()]))`; `(((())[()])()())`; `((((()))[()])()())`, `(((())(()))()[()])`, `(((())([()]))()())`, `(((()))((()))[()])`, `((())(())[(()())])`, `(()()[(()())(())])`; `((((()()))[()])()())`, `(((())[(()())])()())`; `((((())(())[()]))()())`, `(()()[(((()())(())))])`, `(()()[(()()()())(())])`.

## 2. Other small steps

Stuck requests cleared by each kind of step alone (a request can be cleared by several). "Out of scope" steps start from a smaller case that R does not claim.

| nodes | stuck | two leaves | pendant path of 2 | three nodes | leaf, v left with 2 neighbours (out of scope) | leaf, p left a leaf (out of scope) |
|---|---|---|---|---|---|---|
| 9 | 15 | 9 | 6 | 10 | 8 | 10 |
| 11 | 28 | 25 | 2 | 21 | 12 | 18 |
| 13 | 42 | 42 | 4 | 35 | 18 | 27 |
| 15 | 62 | 62 | 4 | 49 | 25 | 40 |

* Two leaves is by far the best single addition. The two may be on one node or on two; neither kind alone is enough (at 14 nodes: 50 of the 52 with a pair on one node, 34 with a pair on two).
* **All of one leaf, two leaves, path of 2, three nodes and the two out-of-scope steps together** still leave `((())(())[(()())])` (9 nodes) and `(()()[(((()())(())))])` (11 nodes). So no fixed set from this list clears everything at small sizes; from 12 on, one and two leaves do, apart from the family above.
* **A change of v** cannot come from removing nodes (v stays on 0). It would need a different kind of move, and none was tested.

## 3. How much choice there is

Single leaf, best leaf, least over the requests that are not stuck:

| nodes | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|
| least share | .50 | .33 | .14 | .067 | .063 | .032 | .0093 | .016 | .0053 | .0008 |

The median is 1 (more than half the requests are Lemma 1 cases). The least goes towards 0, so **a count of labellings will not prove the step** by a fixed margin.

## 4. What a proof would still need

1. **A labelling chosen by construction** for the requests Lemma 1 does not cover. "Some ready labelling of the smaller tree extends" is what section 1 measures; an induction gets one it did not choose.
2. **The obvious strengthening does not close it.** "The smaller tree has a labelling ready at p *and* at the node that gets the leaf back": the share of requests with a leaf of share 1 is then 86,304 of 152,620 at 15 nodes, hardly above the 85,889 Lemma 1 cases. The least share is .009.
3. **§32 rules out the whole kind** for a chain: whatever property is carried, some long spiders with v at the centre have no labelling built by leaves and pairs. So R would need thin trees built directly (as paths and spiders can be) and a step claimed only away from them. Where "thin" has to begin is not known; nothing here shows a stuck-after-two-leaves request on 12 to 15 nodes outside the one family.
4. **Worth a unit, if wanted:** a two-leaf lemma (which pairs can always be put back on a ready labelling). Lemma 1 is the model, and section 2 says a pair is what the stuck ones need.

A test of the step on longer three-leg spiders (16 to 20 nodes) was tried and gave nothing: the search was too slow to tell "no labelling" from "not found". Not claimed either way, and not kept.

## 5. The counting rule: literature and one try

* [OEIS A006967](https://oeis.org/A006967) counts graceful labellings of paths. The listed terms to 20 never go down (equal at 3 and 4 only). The entry gives lower bounds on growth; no statement that the counts always increase was shown.
* Adamaszek, [*Efficient enumeration of graceful permutations*](https://arxiv.org/abs/math/0608513): exponential lower bound 2.37^n, by gluing; no monotonicity statement found in its text. Aldred, Širáň, Širáň 2003 (bound (5/3)^n): known here only as that paper cites it.
* A short web search found nothing about the number of labellings not dropping when a leaf is added.
* **By hand, paths.** Adding a node at an end of the line uses only labellings whose path end is numbered 0 or n − 1. The gluing lemma in Adamaszek's paper, with its smallest piece, gives G(r + 2; 0) ≥ G(r; 0) (paths with one end numbered 0, two nodes longer). Steps of one, and the other end numbers, are not reached. **Classical** in method; nothing new.

## Expected, and what happened

Written first: [`expected.md`](../src/exceptions/expected.md). Held: no stuck request with a leaf on v or p; the number grows slowly and the share falls (lower than the 1% guessed at 13); the least share goes towards 0. Failed: "some fixed set of small steps clears all" (not at 9 and 11 nodes).

## Run

From `src/exceptions`: `g++ -O2 -std=c++17 -o BIN exc.cpp` (BIN outside the repository), then `python3 run.py BIN OUTDIR steps 6 14` (about 3 min) and `python3 run.py BIN OUTDIR share 6 15` (about 5 min). For 15 nodes in steps: `BUDGET=360 python3 run.py BIN OUTDIR steps 15 15`, repeated until it finishes (each part is kept; about 25 min in all). The lists of stuck requests are written to OUTDIR.

## 6. Is there a second Lemma 1, for two leaves? Not found

Brief: [two-leaf lemma](briefs/2027-01-01_two_leaf_lemma.md). Program: [`pairs.cpp`](../src/exceptions/pairs.cpp). **Observation**, one program, trees of 8 to 14 nodes.

**Result.** No place for a small piece was found that takes it back into every ready labelling, outside the cases Lemma 1 already has. The attempt ends here, by the brief's stop.

Pieces tried: two leaves (on one node or two), a pendant path of 2, a node with its two leaves. Requests: no leaf on v (v keeping 3) or on p (p staying inner). A *place* says where the piece hangs as seen from v and p (on v, on p, a child of v or of p, and so on) and whether that node was a leaf, had one child or more.

| nodes | requests holding such a piece | with some place of share 1 |
|---|---|---|
| 10 | 283 | 26 |
| 11 | 862 | 49 |
| 12 | 2,582 | 54 |
| 13 | 7,668 | 66 |
| 14 | 22,664 | 104 |

* **By place:** at 10 to 14 nodes no place has share 1 in all the requests that hold it. At 8 and 9 a few do (one or two requests each), none of them at both sizes.
* **Told apart by the number of leaves on the node** (`FINE=1`), one thing does repeat: two more leaves on a node with many leaves, in a tree with very little else. "A child of p with 4 leaves" has share 1 at 11 and 12 nodes (1 of 1, 2 of 2) and then 1 of 7 at 13; "a node below a child of v with 4 leaves" 2 of 2 at 12, then 5 of 10. So it is the large leaf count beside a tiny rest, not the place. README §38 has a lemma of that kind (large leaf count on a neighbour of v).
* **What this leaves.** Step 3 of the brief (a smallest counterexample to R*) has nothing new to say. The choice of labelling in section 4 still has only Lemma 1 for a sure case.
* **Expected** (written first, [`expected.md`](../src/exceptions/expected.md)): no place with share 1 in every instance. Held. The nearest was guessed to be two leaves on one child of v or on p's child; "a child of p" and "a node deeper down" with many leaves came nearest.

Run: `g++ -O2 -std=c++17 -o BIN pairs.cpp`, then `BIN 12` or `FINE=1 BIN 14` (under a minute each). The drawing and ready-test code moved from `exc.cpp` to [`common.h`](../src/exceptions/common.h), shared by both.

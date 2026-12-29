# Referee A on GUESTS.md (29 Dec 2026)

**Verdict: stands with a small repair.** Theorem 1, Theorem 2 and the README §43.8 version with guests survive. No
counterexample. One hypothesis needs to be stated without depending on a reading direction.

## The repair: "tight pair" depends on which way a stretch is read

A tight pair is "δ > 4 for the first and π > 4 for the second". This changes with the order. Example: X = a star with
8 leaves joined by the leaf on place 2 (π = 2, δ = 5); Y = a guest with π ≥ 5 (u's side at least 11 nodes). Read X, Y:
tight. Read Y, X: not tight. A stretch in §43.8 has no given direction, and the proof fixes one itself: the part A is
read from its far end toward the junction (Theorem 2 needs the free run next to a). So a stretch that satisfies the
hypothesis as drawn, with only n₁ nodes between Y and X, can be read as X, Y, and that run is then asked for place δ_X ≥ 5
and depth π_Y ≥ 5, which is not a pair of Statement D.

**Fix (either one):** call two neighbouring guests tight if both have δ > 4 and at least one has π > 4; or say that in
§43.8 a chosen stretch is read toward the junction that chose it. Guests of at most 10 nodes are never tight under
either wording, so the headline example is unaffected.

## Smaller wording points

* The example says "a lobster spine with 67 or more nodes between neighbours": it must also say that the runs have no
  three bare spine nodes in a row and are mixed (the Words table has this; the example and the first paragraph do not).
* §4.3 "A part of 3β + 10 nodes has": the part must also be long enough for D (at least 67). It is, since B contains a
  run, so β ≥ 22. Worth one line.

## The points of the brief

1. **Requests to runs.** Every row is a pair of D. The mixed "place at one end, depth at the other" rows work because the
   side has at least M + 4 nodes and δ ≤ M − 2, so the large number counted from the same end is at least 5; π ≤ (M − 2)/2.
   Side counts hold for a short side (a side of a run has at least (n − 1)/3 nodes). Letter 0 does not matter here:
   runs of at least 67 nodes and mixed have no excluded pair.
2. **Stacking.** Rechecked both joining rules (j = i+1: π = δ; j = i+2: π = δ + β). Turning a guest is free. Deep u
   gives the tight pair; the cut with (δ, depth 1) and (place 1, π) is right.
3. **Theorem 2.** q ≥ G + 1 keeps the other number nonzero, and d in {1, 2} avoids the equal place. Right.
4. **§43.8.** §4.1 and §4.2 hold as stated (the shortest beginning has at most 3|B| + 47 nodes, leaving n₁ + 3
   guest-free). m = 1 always is right: δ = 0, β ≤ |B|, and A is either guest-free with side at least β + 6 or handled by
   Theorem 2. The bound 3|B| + n₁ + 50 covers U's letter, a part of max(n₁, 3β + 10) and b. Case (b), both kinds of Y,
   and the doubly chosen stretch: nothing missing in the text; built below.

## Own program ([`guests_A/`](guests_A/), `sh tools/meet/referee/guests_A/run.sh`)

Written from the page; I read the writer's `check.cpp` but used none of it. Own search for the runs; guests are
caterpillars with their drawn α-labelling (stars, paths, double stars, brooms; 2 to 30 nodes; u often the deepest node);
every whole tree is tested from the definition, with the end places asked for.

| what | trees | right | wrong | a piece not found | largest |
|---|---|---|---|---|---|
| Theorem 1 (two seeds) | 120 | 120 | 0 | 0 | 805 |
| Theorem 2 (two seeds) | 120 | 120 | 0 | 0 | 1,079 |
| §43.8, case (b), S to a spine end | 8 | 8 | 0 | 0 | 895 |
| §43.8, case (b) with (Q) below | 8 | 6 | 0 | 2 | 1,615 |
| §43.8, a doubly chosen stretch, with (P) below | 8 | 6 | 0 | 2 | 1,548 |

"Not found" is my search giving up on one run of 177 to 217 nodes; no whole labelling was wrong. My §43.8 builds label
long guest-free parts as several shorter runs, give the junction pieces guests of at most 14 nodes, and give the
outweighed branches guests too. Tight pairs are spaced in both orders (the repaired hypothesis). Controls: two places
exchanged in a finished labelling, refused 119 of 120 (Theorems) and 20 of 20 (junctions); the one accepted exchange
was not looked into.

## Own lead

The fix above (unordered tight pair) costs a long run only where one guest has π > 4 and its neighbour δ > 4. Not
pursued further: since each guest may be taken with any α-labelling that suits, a star or caterpillar guest can often
be relabelled to put u near an end, which removes tightness for those guests altogether (not checked for other trees).

## Prior work

One search (two queries: "alpha-trees attached to a caterpillar"; "path-like trees, pendent paths, equivalent
α-trees"). **Read: search summaries only**; the EJGTA paper (Barrientos 2020, "Alpha graphs with different pendent
paths") is blocked from this session and stays unread. Nothing in the summaries states the guests theorem.

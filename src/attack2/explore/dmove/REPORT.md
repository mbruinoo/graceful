<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Conjecture D fails: the smallest failing 3-leg spider is S(6,13,20) on 40 vertices

**Main finding.** D moves alone cannot build every tree from one edge. The spider with legs 6, 13 and 20 (n = 40) has no D-only build. Two independent exhaustive searches agree:
- `dfind.cpp` searched every option and found nothing.
- `dexh.cpp` is a new, plain search written from the definition. It does not use IC2, does not merge symmetric cases and does not use hashing. It reached NONE after 93,636 states.

**Status: Conjecture D Fails.** The smallest failing 3-leg spider is S(6,13,20). Every 3-leg spider on 20, 21 and 30–39 vertices was built. I did not look for smaller counterexamples among other kinds of tree.

More failures, all confirmed NONE by `dexh`:
- 10 spiders at n = 50: (5,19,25), (6,16,27), (6,17,26), (6,18,25), (7,15,27), (7,16,26), (7,17,25), (7,18,24), (8,17,24), (9,15,25).
- legmove's thin100_15, which is the spider (7,75,17), at n = 100. `lfind D` also searched it to the end and found nothing.

All 10 of the n = 50 failures can be built once single-leaf insertion is allowed too (L + D). S(6,13,20) can as well (`lfind LD`, 0.4 s). L + D did not build thin100_15 within 60 s; that is a cap hit, not a proof that no build exists.

**Rule found (Observation): S(a, b, b+1) is D-buildable for all a, b by a fixed recipe.** Every spider failure I saw has no two legs whose lengths differ by exactly 1 (S(6,13,20) has none, for example).
- **The labelling.** Each leg takes one block of consecutive edge lengths. Write m = a+b+c, centre label C = a+b+1, and list each leg from the centre outwards:
  - leg A: C−a, C−1, C−a+1, C−2, … (lengths a, a−1, …, 1)
  - leg B: b, C+1, b−1, C+2, … (lengths a+1, …, a+b)
  - leg C: 0, m, 1, m−1, … (lengths C, m, m−1, …, a+b+2)
- **Building it backwards.** Remove the tips of legs B and C together, one D step each time, until leg B is gone. What is left is the zigzag path below.
- **The new points.** At spider step k they sit ⌈k/2⌉ from the bottom of the rail and ⌊k/2⌋ from the top, possibly mirrored (labels x → m−x). From k = 2 on, both points are inside the rail.
- **Checked.** `spiderrule.py` builds the chain and replays it forwards from the definition: lengths 1..m once each, every step a D move, and the result is the target tree. It passed for all a, b ≤ 40 (1,600 spiders) and for sizes n = 159 to 1,002, including S(333,333,334) and S(500,250,251).
- **Limits.**
  - The same formula with legs b, b+2 or b, b (b odd) does not peel this way.
  - A hand argument by counting lengths looks short, but I have not written it, so this stays an Observation.
  - The labelling itself is probably known (Huang–Kotzig–Rosa-style spider labellings). I did not check the literature.

**Paths (written argument, not refereed).** Take Rosa's zigzag labelling Z(m) = 0, m, 1, m−1, … Delete both end vertices and close up the labels: the result is the mirror image (x → m−x) of Z(m−2). So every path is built by D moves from 0–1 or 0–2–1. The gap pairs alternate (0, middle) and (middle, top). Because each step uses an end gap, every step splits into two single-leaf insertions. `pathrule.py` replays this up to n = 1,001.

**Ladder 10/20/40/80** (`ladder_show.out`). The finder built S(1,k,k), S(k,k,k) and S(2,k,k) quickly at every size. The balanced spiders needed only 8 to 281 search nodes. Their final labellings are the block-zigzag shape above, which is where I got the formula.

**Faster finder** (`dfind.cpp`). For each g1, g2 sweeps right while the straddle word is updated incrementally. This lists every valid gap pair in O(m²) per search node instead of O(m³). `MOVES=LD` adds single-leaf insertion.
- **IC2 at large m:** 553,194,429 gap pairs were tested against direct injectivity at placements with m up to 199, with 0 mismatches. It is still an Observation, but now with much more evidence.
- **The search, not the move test, is now the limit.** Results vary a lot by random seed. On one leafy n = 80 tree, `dfind` and `lfind` were about equally slow, even though `dfind` is much faster per node.

**D only, 16 random trees per family (seed 3), 30 s cap.** "Not built" below means the cap was hit; none of these runs searched a tree to the end, except thin100_15 above.

| family | n = 100 | n = 200 |
|---|---|---|
| thin | 2 built / 14 not built | 0 / 16 |
| uniform | 2 / 14 (5–6 with move-order heuristics) | 0 / 16 |
| leafy | 3 / 13 | 0 / 16 |
| caterpillar | 14 / 2 | 2 / 14 |
| random 3-leg spiders | 9 / 7 | 4 / 12 |
| paths | 100 and 101 built | 200 and 201 built |
| complete binary | 99 built; 100 and 127 not built | 199, 200 and 255 not built |

None of the 7 spiders not built at n = 100 has two legs differing by 1.

**L + D at n = 100, same cap:** thin 5, uniform 10, leafy 10, spiders 10 built out of 16. I did not run L + D at n = 200.

**Replays.** `../legmove/verify.py` replayed every claimed build in `samples/*.out`: 1,429 builds, 0 bad.

**Where it breaks.** Conjecture D (D only, from one edge) fails among 3-leg spiders from n = 40, and failures get more common with size. The natural repair is "L + D from one edge". It survives every D-failure I could check (thin100_15 is unresolved), but the finder stalls at n = 100–200 on thin trees.

Everything is in /home/user/graceful/src/attack2/explore/dmove/; nothing was committed.
- **Code:** `dfind.cpp`, `dexh.cpp`, `gen.py`, `pathrule.py`, `spiderrule.py`, `showspider.py`, `par.sh`, `runfam.sh`, `run.sh` (reruns everything)
- **Expectations:** `EXPECTED.txt` (X1–X9, each marked RIGHT or WRONG)
- **Outputs:** `pathrule.out`, `spiderrule.out`, `ladder_show.out`, `verify.out`, `t15_dexh.out`, `t15_lfind.out`, `samples/` (1.8 MB in all; no file is over 1 MB)
- **Do not commit:** the binaries `dfind` and `dexh`.

Note: legmove's `REPORT.md` and its "Conjecture D" statement now need the Fails entry with S(6,13,20). I did not edit any file outside `dmove/`.

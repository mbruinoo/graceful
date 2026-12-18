# Building a tree with label 0 pinned on v (18 Dec 2026)

**What was found.**

1. **Pinning 0 fails, and the smallest failure is a 3-leg spider centre.** The 3-leg spider S(17,7,1) (n = 26) has a
   graceful labelling with its centre at 0, but no build from one edge keeps 0 on the centre throughout, using L, D, P
   and T moves (full T window). The search ran to exhaustion in 0.3 s. The four other 3-leg spiders with n ≤ 30 that
   fail this way are S(20,5,3), S(20,6,3), S(21,4,4) and S(21,7,1). With L + D only, the smallest failures are
   S(14,6,1) and S(15,5,1) (n = 22). With L + D + P, the smallest is S(16,6,1) (n = 24). The brute-force checker in
   `brute.py` confirmed both of those independently. Status: **Fails** for "pinned 0, L + D + P + T", with smallest
   recorded example S(17,7,1). This is the smallest example among 3-leg spiders only. Trees on 14 to 25 vertices were
   not searched exhaustively.
2. **Up to n = 13 there is no such failure.** For all trees on n ≤ 13 vertices and every vertex v that can carry 0 in
   some graceful labelling, there is an L + D + P + T build from one edge at v that keeps 0 on v. The check covers
   every vertex orbit (12,486 pairs at n = 13). Every pair that failed has no graceful labelling with 0 on v at all;
   `zerograce` checks this by exact backtracking. Status: **Observation**, all trees n ≤ 13.
3. **Smallest examples where a richer move set is needed**, all exhaustive over n ≤ 13 and every vertex orbit:
   * L only fails, L + D builds: the centre of the path P5 (n = 5).
   * L + D fails, L + D + P builds: n = 10. Here v has degree 2 and lies between the centre of a star K(1,6) and a
     path of two edges (`a10_80`; edges 1-0, 1-2..1-7, 0-8, 8-9; v = 0).
   * L + D + P fails, L + D + P + T builds: n = 10. This is the two-star middle K(1,4) – v – K(1,3) (`a10_83`). Its build
     is L, P, D, T, so the last move is a T.
4. **On random trees, L + D with 0 pinned almost always builds up to n = 75.** The searcher gives out at n = 100.

| n | L built / exhausted / undecided | L + D built / undecided | L + D + P + T built / undecided |
|---|---|---|---|
| 20 | 35 / 45 / 0 (of 80) | 80 / 0 | 80 / 0 |
| 30 | 11 / 57 / 12 | 80 / 0 | 80 / 0 |
| 50 | 0 / 18 / 62 | 80 / 0 | 80 / 0 |
| 75 | 0 / 0 / 80 | 78 / 2 | 78 / 2 |
| 100 | 0 / 0 / 44 run (the rest not run) | 21 / 59 | 36 / 44 |

Each size has 20 random Prüfer trees for each of four kinds of v, 80 instances in all. The kinds are: leaf; internal
with a leaf neighbour; deep of degree 2 ("bridge"); deep of degree 3 or more. No random instance under L + D or richer
moves ever came back "exhausted". Every miss is a timeout, so "undecided".

* **Kinds of v.** L-only at n = 20 built 12/20 leaf, 8/20 leaf-neighbour, 5/20 bridge and 10/20 deep≥3 instances. With
  L + D, no kind was harder than another at n ≤ 75. At n = 100, L + D + P + T built 11/20 leaf, 11/20 leaf-neighbour,
  8/20 bridge and 6/20 deep≥3. Those differences are within what search luck explains.
* **Times.** For L + D builds, the mean time was 0.02 s at n = 30 (max 0.2 s) and 1.0 s at n = 50 (max 10 s). At n = 75
  it was 6 to 17 s per successful pass, with the latest success at 54 s. At n = 100 a pass took 12 to 21 s, with the
  latest success at 59 s. The budget was a 20 s first run, then passes of 30 s and 60 s with fresh seeds, plus 30 s each
  for L + D + P and L + D + P + T on what was left. Success keeps arriving with more time. This is search weakness, not
  evidence of failure.
* **L only collapses.** At n = 20 and 30, more than half of the instances were *exhausted*: the search finished and
  proved that no L-only build with 0 pinned exists. At n ≥ 50, L-only builds nothing.

**Structured families** (v = centre or root; rows separated by `/` are per size):

* **3-leg spiders** with random legs. They are the one family with genuine failures:
  * At n = 50, 75 and 100, 9 of the 12 are exhausted under L + D (at n = 30, 2 of 4). Seven are also
    exhausted under L + D + P + T (window 12): S(30,4,15), S(32,13,4), S(55,1,18), S(6,20,73), S(62,1,36), S(85,13,1) and S(1,44,54).
  * L + D + P builds S(19,8,2), S(2,21,6), S(49,24,1) and S(11,29,9), which L + D cannot build (each LD verdict is
    exhausted).
  * An exhaustive sweep over all 710 3-leg spiders with n ≤ 30 found 98 exhausted under L + D, 19 under L + D + P and
    5 under L + D + P + T. The L + D failures grow with n: 2 at n = 22 and 25 at n = 30, out of 75.
* **4-leg spiders.** 4/4 built at n = 20 and 30, 3/4 at n = 50, 2/4 at n = 75 and 0/4 at n = 100. Every miss is a
  timeout, none exhausted.
* **Caterpillars, v a spine vertex.** 4/4 at n = 20, 30 and 50, 4/4 at n = 75 (one of them was found only in the L + D + P run; its L + D verdict is a timeout), and 0/4
  (timeouts) at n = 100.
* **Complete binary trees, v = root.** Built at 7, 15 and 31 vertices; timeouts at 63 and 127. L only is exhausted
  (fails) already at 7 and 15 vertices.

**Why it matters.** The known Observation lets label 0 arrive late or move: some L, D, P, T placement has 0 on v. The
pinned version is the natural induction hypothesis: grow from v outward and never touch v's label. It holds through
n = 13. It breaks on 3-leg spider centres with one long leg, about 2/3 of n, from n = 26 on. So any induction that pins
0 at v has to allow 0 to move, or has to treat spider-like centres separately. It cannot be the whole hypothesis.

## Method

* **`zb.cpp`** is a randomised DFS over labelled subtrees of T that contain v, with lab[v] = 0.
  * Moves insert points only at gaps ≥ 1, so 0 never moves.
  * L moves use the Lemma IC count-and-sum test. Two-point moves (D and P) and T use the general k-point rule from
    [PROOF_IC2 Addendum 2](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/legmove/PROOF_IC2.txt):
    stretched lengths d + c_d must be distinct, and the new brackets take the missing lengths. T is limited to
    windows g3 − g1 ≤ 12 (`W3`), which is the full range for n ≤ 13. For the spider failures it was rerun with
    `W3=40`.
  * Children are ordered by fewest orphans plus the receiver-distance potential (`HEUR=2`), with a dead-state memo,
    restarts and a time cap.
  * `RESERVE=1` strips v's leaves, and the leaves of v's only neighbour when v becomes a leaf. Both can always be
    added last, at gap m+1 and gap 1. Runs with `RESERVE=1` never count as "exhausted"; only plain runs give that
    verdict.
  * The structure was borrowed from
    [ldsearch.cpp](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/smallest_ld/ldsearch.cpp).
* **`verify.py`** replays every build from the definitions, independently of `zb.cpp`. At each step it checks the
  subtree, gracefulness, that 0 is on v, and the move type. **All 57,104 chains in `chains/` pass.**
* **`brute.py`** is an independent exhaustive search in Python, used for small n. It agreed with zb on:
  * every random n = 9 instance under L, L + D and L + P;
  * all n = 10 instances under L;
  * the 11 L + D + P-exhausted pairs at n ≤ 11 under L + D + P + T;
  * S(14,6,1) under L + D and S(16,6,1) under L + D + P (both exhausted).
  The T verdict at n = 26 rests on zb alone.
* **`zerograce.cpp`** decides by exact backtracking whether any graceful labelling puts 0 on v.
* **Expectations** were written in `EXPECTED.txt` before the runs.
  * Right: L-only collapses, and L + D is near 100% at small n.
  * Wrong: I expected no exhausted failures beyond n = 20. In fact 3-leg spider centres fail outright.
  * Wrong: I expected bridges to be the hardest kind. Among random trees, no kind was clearly harder than another.

## Dead ends with the searcher

* Restarts with a small fixed node limit built 0 of the 27 hard n = 75 instances; more noise or a preference for
  moves of either size did no better.
* The receiver-distance potential took that to 6/27 at 10 s and 15/27 at 60 s.
* The end-game guess was wrong. In successful n = 50 builds, the vertex the last move hangs on is almost always in the
  middle of the label range, not near 0 or m. The last move was a D in 50 of the 80 builds.
* The search usually reaches one vertex short of the target and then backtracks a long way. That is where it gives
  out at n ≈ 100.

## Files

* `gen.py` makes the random and family instances; `gen_all.py` lists every tree and vertex orbit.
* `run.sh` and `pipeline.sh` run the passes; `agg.py` builds the table from `out/*.out`.
* `endstat.py` gives the end-game histogram.
* Instances are in `inst/`, raw verdicts in `out/` and verified builds in `chains/`.
* `out/sp3all_*.out` and `out/sp3_fullT_LDPT.out` hold the spider sweep.
* `out/all*_*.out` holds the exhaustive n ≤ 13 runs.

## Next

1. Find what 0-pinning loses on S(17,7,1). List the reachable placements one step short and see which receiver is
   missing. Then try the cheapest relaxation: allow one insertion at gap 0 (0 moves to a new leaf of v, or v moves to
   1), and see whether every 3-leg spider is rescued.
2. Look for a pinned-0 statement with an exception class: "pinned works unless v is a spider-like centre with one leg
   ≥ 2n/3". Test it on 4-leg spiders and on lobsters at n ≤ 30 by exhaustion, where the searcher is exact.
3. For scale, the searcher needs an end-game repair step, for example local relabelling of the last few vertices,
   rather than deeper DFS. Without one, n = 100 stays mostly undecided.

<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Report: lobster2 (walk may feed points it inserted)

**Answer to (a): yes.** All 4 trees in `../lobster/e5_fail_all.txt` are built by one walk, starting from the single vertex H_0 (exhaustive DFS, `f8_fail4.out`).
- Three of them also come out of a readable three-phase rule (Z, below). For the smallest, n=30 (hubs with 3,1,5,2 arms), the walk is (`z_fail4.out`):
  - phase 1 `R+[hub1] L0[hub2] R+[hub3]`
  - phase 2 `L+ L0 R0 R0 R0 R+ R+ L+ R0 R0 R+` (each step makes an arm)
  - phase 3 `(R+ L0)^7 R+`
- The fourth tree, [0,4,1,3,0,2] (n=32), needed the unrestricted search; its walk is in `f8_fail4.out`.
- From spine-only seeds, 3 of the 4 are built; the fourth needs the spine plus one hub leaf (`f1.out`, `f2.out`).

Every claimed build was replayed insertion by insertion with `conv.insert`, which checks Lemma IC from scratch, and the final tree was compared to the target by networkx isomorphism. Expectations were written before each run and marked in `EXPECTED.txt` (F1–F13).

**Two-stack form of the walk** (argument in `PROOF.txt` §1, to be refereed; it is a restatement of band2 Lemma 2.1):
- The labels left of the gap form one stack and the labels right of it form another, both with their tops at the gap. Both receivers sit at the same depth r.
- A feed puts the new point on top of one stack.
  - If it goes to the stack opposite the fed receiver, r stays and the other receiver moves one step up.
  - If it goes to the same stack, r grows by one and the other receiver moves one step down.
- The fed receiver never moves, and old vertices never change order. At constant r the walk is a pair of queues with delay r−1.

**Answer to (b) and (c): Construction Z for the corona of a caterpillar, built from one vertex** (`PROOF.txt` §2, conditional, to be refereed).
1. Build the spine at r=1. The hubs alternate between the two stacks.
2. Walk on the grid of left hubs × right hubs, creating every arm. Feeding a row hub moves the column pointer by ±1, and vice versa. The arms pile up on the stack tops, so the pointers only ever stand on hubs.
3. Zip `(R+ L0)^l R+`: every vertex still owed something (a hub's own leaf, an arm's leaf) gets exactly one feed, from the bottom up. The stack sizes satisfy rho = l+1 automatically.

The conditional statement is: if the hub grid has such a walk, the corona is built. Whether that walk exists is an Euler-trail (T-join) parity condition; `PROOF.txt` §3 sets out the reading.

**Where the rules break** (thrown at n=50/100/200; every assembled walk replayed):

| Rule | n≈50 | n≈100 | n≈200 |
|---|---|---|---|
| Z, exact DFS over the grid walk (`rook.py`) | 25/30 | 14/30 | 2/30 |
| Z, monotone staircase, random coronas (`stairdp.py`, exact DP) | 23/30 | 5/30 | 1/30 |
| Z, monotone staircase, every hub 2–4 arms | 12/30 | 10/30 | 1/30 |

- Some of the DFS misses at 100 and 200 are the search budget, not structure: one case with 15 hubs timed out at 1e5, 1e6 and 4e6.
- The monotone failure is the old staircase rigidity again, now on hub lines only.
- Smallest failures of Z (130 of 336 fail with ≤4 hubs and ≤3 arms each):
  - corona(0,0,0), n=6: hubs with no arms give the pointers nothing to move on.
  - corona(1,1), n=8, the smallest with every hub having an arm: the grid is a single point.
- Pushing some of each hub's arms during phase 1 as spacers (Z') fixes 4 of the 5 exhaustive n=50 failures. It never fixes the two-hub cases with both arm counts odd ([1,1], [1,3], [3,5], [7,9]), nor [7,10,5] or [5,5,5].
- Unrestricted one walk from one vertex (`gtree.py`, any tree, every start vertex):
  - All 15 random coronas at n=30 are built, plus corona(7,10,5) and corona(5,5,5).
  - corona(3,5) and corona(5,7) have no walk starting at H_0 (exhaustive), but do have one starting at an arm of H_0.
  - The blind search hits its budget at n≈50 (6 OK, 14 timed out) and at n=100 (0 of 10). So "one walk from one vertex" is an Observation on the trees tried, not a sweep. The n=40 batch was stopped by hand.
- Smaller dead ends: spine-only seeds can never build the 4-vertex path; a constant-r conveyor from the spine built 0 of the 4 trees and 3 of 20 at n≈30.

**Worth refereeing:**
- Lemma S (short).
- Theorem Z (conditional): the points to check are the zip induction and rho = l+1.

**Suggested next step (not run):** build the grid walk for Z explicitly as a staircase plus rectangles. A rectangle flips the parity of two rows when its width is odd, and of two columns when its height is odd. The check is whether hubs with 0 or 1 arms leave room. Choosing the start vertex well (an arm start fixes the odd two-hub cases) is a second open thread.

Nothing is committed; `run.sh` regenerates the outputs. The n=100/200 Z outputs (`z_100.out`, `z_200.out`) were not saved, only their summary lines; `run.sh` rebuilds them in about 5 minutes. I wrote no `REPORT.md` (subagent rule); the text above is the report.

Files are in /home/user/graceful/src/attack2/explore/lobster2/:
- PROOF.txt
- EXPECTED.txt
- run.sh
- gwalk.py, sweep.py, trace.py, rook.py, stairdp.py, single.py, gtree.py
- f1.out, f2.out, f4.out, f8_fail4.out, z_fail4.out, stairdp.out, f8_50.out, f8_100.out, f11.out

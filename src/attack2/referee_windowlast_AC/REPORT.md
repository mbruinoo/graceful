<!-- Helper hand-back, saved verbatim by the coordinator. -->

Both tables and all six proof steps are correct as written.

Corrections: none are needed for correctness. Two wording points:
- Q step 6 lists L3, L5, L8 as empty at m=1. That is right, but L4 = {5} is not empty. This is harmless, and the unions still hold.
- P at m = 1, 2 fails because the leg count is wrong. The ranges collide, and P is not claimed there.

What I ran (scripts in /home/user/graceful/src/attack2/referee_windowlast_AC/: mychk.py, partA.py, partA2.py):
1. **Rebuild from the definition.**
   - I typed both tables myself as (type, outer range, d(x), inner(x)).
   - My checker tests that the labels are exactly m+1..m+2k, that the inners and d's are exactly m+1..m+2k, and that d < inner.
   - I also confirmed the checker rejects mutated legs.
   - Q passes for every m = 1..1000 (0 failures).
   - P passes for every m = 3..1000 (0 failures).
   - My legs are identical, as sorted lists, to famq.Q_legs and famp.P_legs for every m in range (0 differences).
   - The type check passes everywhere: the sum rows have inner = outer + d, and the difference rows (L6, L7, L9 in Q; L5, L7, L8, L10, L11, L12 in P) have inner = outer − d.
2. **Every set named in the proofs, m = 1..400 for Q and m = 3..400 for P.**
   - I compared each group's outers, d's and inners with the stated intervals, including the step-2 parity runs.
   - Examples: Q L2 inners are 9m+4, 9m+6, …, 11m+4, and L1 inners are 9m+5, …, 11m+3. P L3 ∪ L4 inners are [5m+3, 7m−2] ∪ {7m}.
   - I checked X, Y, Z1, Z2, their sizes, their disjointness, and that the union is [m+1, 13m+2] for Q and [m+1, 13m−2] for P.
   - There are 0 mismatches. The edge cases Q at m = 1, 2 and P at m = 3, 4 are inside these ranges and pass.
3. **The six inequalities.**
   - The Q difference-leg inequalities (3m+1 < 5m+1, m+1 < 7m+2, 4m+1 < 5m+2) hold for every m ≥ 1.
   - P's 2m < 5m+2, m+1 < 7m−1, 3m+1 < 5m, 4m < 5m+1 and 2m+1 < 7m+1 hold for every m ≥ 1.
   - P's 4m+1 < 5m−1 holds exactly when m ≥ 3. I asserted this equivalence for m = 3..400, and it matches the report's "needs m ≥ 3".

**PART B: No gap found.** Every (m, k) with 3 ≤ m ≤ 80 and 2m+1 ≤ k ≤ 6m+4 has a valid block built from repository code. That is 13,260 cases, with 0 "no code found" and 0 "code produced an invalid block". Wording of the claim is accurate.

Code used for each line (all loaded by file path):
- **k = 2m+1:** topblock2/construct.py `rotation(m)`.
- **2m+2 ≤ k ≤ 4m+2:** `cpsum.solve(m, s)` in explore/cpsum/cpsum.py, then the two frames in explore/topblock3/unified.py.
  - `lower(m, s, sig)` gives k = 2m+1+s for s = 1..m+1.
  - `upper(m, s, sig)` gives k = 4m+2−s for s = 0..m. The upper half 3m+3..4m+2 comes from `upper`.
  - frame.py and gframe.py are not the builders; unified.py is. frame.py supplies only `cp_target` and `is_cp`.
- **Even k in 4m+2..6m+4:** window/even.py `E_legs(m, u)`, u = 0..m+1.
- **k = 6m+3:** window/r3.py `R3_legs`.
- **Odd k in 4m+3..6m−3:** windowodd/famg.py `G_legs(m, v)`, v = 0..m−3.
- **k = 6m−1 and k = 6m+1:** windowlast famp.py `P_legs` and famq.py `Q_legs`.

Coverage map, one row per m and one letter per k from 2m+1 upward (r rotation, l band lower, u band upper, E even, R R3, G odd family, P, Q):
```
  3 rllluuuuGEPEQERE
  4 rlllluuuuuGEGEPEQERE
  ...
 12 rlllllllllllluuuuuuuuuuuuuGEGEGEGEGEGEGEGEGEGEPEQERE
```
- Every row has the same shape: r, then l for k ≤ 3m+2, then u up to 4m+2, then alternating G and E, ending in PEQERE.
- No row contains "." or "X". The full map for m = 3..80 is in partB_out.txt.

Other facts:
- 156 cases are covered by more than one source and all agree, for example k = 4m+2 by both `upper` and E.
- Every call of `cpsum.solve` for m ≤ 80, 0 ≤ s ≤ m+1 returned a solution, so there were no exceptions.
- The whole run takes about 5 seconds. I wrote the scripts with sys.dont_write_bytecode set and removed the __pycache__ directory I created. Scripts and outputs are in the folder named above, and I wrote no report file.

Scope: Part B checks m ≤ 80 only. For larger m it relies on the written proofs of the cited families. For Q and P, Part A covers the proofs symbolically and by rebuild to m = 1000.

<!-- Helper hand-back, saved verbatim by the coordinator. -->

top3c report: even k in the window [2m+10, 16m+6]

### What I found
1. **No explicit family was found.** I did not close any part of the window for every m. Everything below is either a reduction, small-m data, or a dead end.

2. **Stacking interval blocks cannot help (Proved, one line).** A block at offset M has at least 2M+1 legs (Lemma N3). Put a bottom block of k1 ≥ 2m+1 legs under any top block at offset m+3k1. The total is then k ≥ 2m+1+7k1 ≥ 16m+8, whatever the parities or families (O, F1, F2, L4–L8). So any route into the window needs a construction whose label set is not an interval, or a split below the top.

3. **How far insertion can reach (Proved from the split bound in top3/REPORT.md §4).** Take a block with k_s legs and a split at T. Insert F1/O at offset T, which needs at least 2T+1 legs. Since T ≥ m + 2k_s/3 and k_s ≥ 2m+1, every resulting block has k ≥ 2m+1+7k_s/3 ≥ (20m+10)/3. So hole insertion can never reach the band [2m+10, ≈6.7m]; that part needs direct even constructions. The best this route can give is a *perfect ladder*:
   - k_s = 3h legs and T = m+2h, with h odd so that k_s is odd;
   - inserting F1/O(T, t) then gives **every even k ≥ 2m+7h+1**;
   - at h = m+2 (m odd) that is **9m+15**; at h = m+3 (m even) it is **9m+22**.
   - The previous helper found no ladders with h < m+2 at m ≤ 3.

4. **Small-m data for this route (Observation, m ≤ 12).** CP-SAT finds a perfect ladder with h = m+2 (m odd) or h = m+3 (m even) for every m ≤ 12.
   - Each one is checked from the definition by my own checker, including the split.
   - Each was hole-inserted with F1(T) and O(T, t) for t ≤ 5, and every resulting block was re-checked.
   - For each m ≤ 12, the threshold for even k drops from 16m+8 to 2m+7h+1:

     | m | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
     |---|---|---|---|---|---|---|---|---|---|---|---|---|
     | new threshold | 24 | 40 | 42 | 58 | 60 | 76 | 78 | 94 | 96 | 112 | 114 | 130 |
     | old 16m+8 | 24 | 40 | 56 | 72 | 88 | 104 | 120 | 136 | 152 | 168 | 184 | 200 |

   - Only m ≤ 12 is covered, by stored solver blocks in `ladders.json`. This does **not** give a statement for every m.

5. **Restated ladder problem (true by inspection; this is the picture to aim at).** Work in shifted coordinates: values T+y with y ∈ U = [1,7h], and B = [m+1, m+2h].
   - A perfect ladder is the same thing as:
     - for every shift s ∈ B, two *arrows* q_s → q_s+s and p_s → p_s+s with p_s > q_s;
     - p_s+s is a first label; q_s+s is not;
     - h *short legs* (a, b, c) whose two lengths together tile B;
     - such that the p's and q's tile R = U ∖ F, where F is the 3h first labels;
     - and the q-heads together with the short legs' b, c also tile R.
   - Sum identity: Σp = ΣB + Σb + Σc.
   - In this form the arrows chain from b/c values to first labels, which is a Skolem-type pairing problem. Ladders are plentiful. At m = 7, h = 9, fixing every q_j = j+κ is still SAT for κ = 2..7 and UNSAT for κ ≥ 8. At m = 11, κ = m−2 and m−3 are SAT, while κ = m and m−1 are UNSAT. So a one-parameter q-run is compatible with ladders; the p-matching is the part that has not been made regular.

### Dead ends (kept)
- **Family H fails.** At m = 2, 3 the regularity-objective solver found the same clean shape:
  - short legs a_i = i, b_i = m+h+2i, c_i = h+i (and c_h = 2m+4h);
  - q_j = j+m+1.
  - With this shape the remaining p-matching is INFEASIBLE for every m from 4 to 8 at h = m+2 and h = m+4, and at m = 1 (`pmatch.py`).
- **Band layout (R = [1,4h]): UNSAT for (m, h) = (m, m+2), m = 1..6.** Observation only; my hand argument covers only the sub-case where b and c are both in [1,2h].
- **Frame "A = [1,h], q_j = j+h": UNSAT at m = 5, 7, 9.** With an extra hand-designed p-run R1 it is also UNSAT.
- **Joint piecewise-affine ansatz (`joint.py`): UNKNOWN after 600 s.** This was 5/3/3 pieces with slopes and offsets shared across m = 5, 7, 9. The model is too loose to solve; it needs a hypothesised piece layout.
- **Regularity-objective solutions do not repeat.** These minimise the number of nonzero second differences. With q fixed to j+3 at m = 5, 7, 9 the solutions show no common piece structure. Pieces that recur: p with step −2 against first labels with step −1, and p with step +2 against first labels with step +3.

### Suggested next step
Fix a layout from the restatement in (5) by hand: one q-run q_j = j+κ, then p in about three runs with slopes ±2, and short legs in two runs. Then solve only for the integer offsets, jointly over several odd m. A perfect-ladder family at h = m+2 would make every even k ≥ 9m+15 explicit for odd m (9m+22 for even m), cutting the window to about [2m+10, 9m+22]. The band below about 6.7m needs a direct even construction whatever happens.

### Files
All in `/home/user/graceful/src/attack2/explore/top3c/`:
- `check.py`: my own checker, split finder and insertion.
- `ladder.py`: the perfect-ladder CP-SAT model.
- `table.py` and `ladders.json`: the m ≤ 12 table and its stored blocks. Re-run with `python3 table.py 90 12`.
- `reg.py`, `regH.py`, `regq.py`, `pmatch.py`, `band.py`, `frame1.py`, `ans1.py`, `scanq.py`, `scanq2.py`, `joint.py`: the searches behind the dead ends.

Nothing is committed; there is no `__pycache__` and no binaries.

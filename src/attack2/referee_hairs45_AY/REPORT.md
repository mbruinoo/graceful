<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee AY (second referee): no gap found in Theorem PW or Theorem LB. I did not read any referee_* directory. I read README §13 and §15 and REPORT.md, including its Corrections section. I did not read the helper's code (pwfam.py, pwproof.py, lines.py). The only helper files I opened are the stored outputs scan_L4.out and scan_L5.out, and I only parsed them.

Checker: `/home/user/graceful/src/attack2/referee_hairs45_AY/check_AY.py`. Run it with `python3 -B check_AY.py 300`. It is independent and was rebuilt from the formulas in REPORT.md. __pycache__ is removed, there are no binaries, and nothing is committed.

**Theorem PW: no gap found.**
- The four tables (m = 4a+3, 4a, 4a+1, 4a+2) are fully stated, with the run endpoints and the shift d for every run. The rule σ(r) = 2m+2 − (r+d) is also stated.
- Numeric check: I built σ from the tables for every m with 3 ≤ m ≤ 300. For each m the runs partition R_m = [1,2m+1]∖{m+1} with no overlap, σ is a permutation of R_m, and the jumps r − σ(r) are exactly [−m,m]∖{0}, each once. Empty runs occur only at small a, and no run has negative length. This covers all four residues and every small case (m = 3, 4, 5, 6, 8, 9 included).
- Symbolic check: I wrote my own chaining proof with run endpoints as affine functions of a. It covers the domain runs, the image runs, and the sum runs per parity class, with the even class split at the hole 2m+2. It confirms that every d has an even a-coefficient. It also confirms that the interval ordering and the nonemptiness hold for all a ≥ a0, with a0 = 2 for residues 0, 1, 2 and a0 = 1 for residue 3. That proves PW for all m ≥ 8 (residue 0), m ≥ 9 (residue 1), m ≥ 10 (residue 2) and m ≥ 7 (residue 3).
- The small cases left to direct evaluation are m = 3, 4, 5, 6, as in the Corrections section. The main text of the proof still says "m = 3, 4, 5, 6, 8, 9". That is harmless, because m = 8 and 9 are in fact covered by the chains. I suggest dropping 8 and 9 from that sentence.
- I mutated one table entry and the symbolic checker caught it, so it does reject wrong tables.
- Wording: the proof says "each run starts at the previous run's end plus the step". This is correct as stated.

**Theorem LB: no gap found.**
- For every m with 3 ≤ m ≤ 300, L ∈ {4,5} and s ∈ {1,2} (k = 2m+2 and 2m+3), I built the block from the stated formulas: translated σ for the 2m k-step legs, the stated translations a_0 (1, 3, 2, 1), and the gadget tables. That is 1192 blocks. Each was checked from the definition, with k legs of L edges hung at 0 and these tests:
  - the labels are exactly m+1..m+kL;
  - the lengths are exactly m+1..m+kL;
  - the lengths strictly decrease outward along every leg.
- Columns: the translated R plus the gadget columns P = [1,k]∖R exactly tile [1,k], as claimed.
- Argument re-derived: K-leg jumps e fill length columns c = k+e over [m+1+s, m+k]∖{k}. The gadget lengths are exactly the leftover columns {m+1..m+s} ∪ {k}. The decreasing property follows from k ≥ 2m+2 > m+2. I found no flaw.
- Stored certificates: all 12 cases with m ≤ 2 are present and pass the definition check: L = 4, 5 with (m,k) = (0,2), (0,3), (1,4), (1,5), (2,6), (2,7). I also re-verified all 152 SAT lines in scan_L4.out and scan_L5.out.
- At m = 0 the explicit gadget formulas alone, with an empty core, also give valid blocks for L = 4, 5 and s = 1, 2. This supports the "gadget alone is the block" remark.

**Corrections (wording only):**
1. The statement "Proved here, not yet refereed" is now out of date. Two referees (AW and AY) have found no gap.
2. The Theorem PW proof text should say the direct small cases are m = 3, 4, 5, 6, matching the Corrections section.
3. Literature for PW and LB is still unsearched (no web access), so no novelty claim.

**Not independently checked:** the Corollary "any graceful T with 0 at v" (it follows from the definition of a top block, and I did not re-derive it). The Observation threshold table, the dead ends, and `fatten.py` were also not re-run.

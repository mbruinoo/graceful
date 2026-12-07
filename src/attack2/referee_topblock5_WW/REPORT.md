<!-- Helper hand-back, saved verbatim by the coordinator. -->

Every lemma used is offset-free. The closure numbers match bases5.json exactly. My own code rebuilt every k up to 3000 and found no failures.

There are two corrections. "The stored range cannot be avoided" is labelled Proved, but it only holds for single merges inside this recursion. The class starts L_e are minima only by computer search, so they stay at Observation (see item 4).

**1. topblock4's lemmas hold for any offset m (no m = 1, 2 restriction)**
- **Classes.** A block is in E_e(T) at offset m when it is a top block at offset m, T is a split, and top − 2T = e. Here top = m + 2k, so k = T + (e − m)/2.
  - topblock4 writes "E_e(m)" in its definitions and "E_e(T)" in L4. These are the same object; only the parameter shown differs. That is a notation slip, not a gap.
- **Congruences needed.** Only two:
  - e ≡ m (mod 2). This is automatic from top = m + 2k.
  - T ≡ −e (mod 3). This is L1.
  - The merge needs no congruence on m, e or T, and the families only need T ≥ 1.
- **L1 and L2 never use m.** The merge only uses that each equation is low+low=low or low+high=high relative to T. I re-derived both:
  - The merged labels tile [m+1, top] in four bands: B low, H low, B high, H high.
  - Each equation picks up the same shift on both sides.
  - On a difference leg x is low, so x < u survives the shift.
  - All of B ends up at or below S + t_B, so S + t_B is a split. The excess is 2(j − S) − e.
- **Classes for odd m are {1, −1, 3}.** Each k lies in exactly one of them, because k + (m + e)/2 runs over three consecutive integers.
- **Merge as used.** Take B in E_p(T) at offset m, and H_{s+1} at offset T with j = 2T + s + 1 legs and split S = 2T + s. The result has:
  - split S + T + p = 3T + s + p;
  - excess 2(s + 1 − s) − p = 2 − p = e;
  - top 6T + 2s + 2 + p = 2T′ + e (consistent);
  - offset m, because B's low labels are untouched.
- **Families, re-proved by hand for general T:**
  - H_2 (ladder): outers [T+1, 2T+1] ∪ [2T+3, 3T+3]; inners {2T+2} ∪ [3T+4, 5T+4]; the d's are exactly the outers; split 2T+1 holds. Valid for all T ≥ 1.
  - H_5 (referee AA's explicit form): before the shift, sums give [4n+8, 6n+10] plus 2n+4 and 3n+5, all degrees are 2 for n ≥ 4, and the shift is legitimate. Valid for T ≥ 4.
  - H_8: degrees, the sum tiling of [3T+11, 5T+16], the difference leg (u, x) = (T+2, T+1), and split 2T+7 all check. Valid for T ≥ 6.
  - The recursion only uses sources with T ≥ L_p ≥ 12, so no machine check of the families is needed for m = 3 or 5.
- **Nothing needs adding.** L4's general closure bound "3L_partner + 12" (which referee AA flagged) is not used here. topblock5 uses its own bound 3L_p + p − 2, which is correct.

**2. The closure argument checks line by line**
- **Source lemma.**
  - The candidates (T′ − p − s)/3 for s = 7, 4, 1 are t, t+1, t+2 with t = (T′ − p − 7)/3. These are integers because T′ ≡ −e ≡ p + 1 (mod 3).
  - Exactly one candidate is ≡ −p (mod 3).
  - If T′ ≥ 3L_p + p − 1 then t ≥ L_p − 8/3, so t ≥ L_p − 2. The source is ≡ L_p (mod 3), so it is ≥ L_p.
  - The source is ≤ (T′ − p − 1)/3 < T′, because p ≥ −1 and T′ ≥ 1.
  - Strong induction over all three classes together is then sound.
- **Stored ranges against bases5.json (checked by my program):**

| m | e | needed range [L_e, 3L_p + p − 2] | stored | missing |
|---|---|---|---|---|
| 3 | 1 | [17, 50] | 12 blocks | none |
| 3 | −1 | [22, 37] | 6 blocks | none |
| 3 | 3 | [12, 63] | 18 blocks | none |
| 5 | 1 | [29, 86] | 20 blocks | none |
| 5 | −1 | [34, 73] | 14 blocks | none |
| 5 | 3 | [24, 99] | 26 blocks | none |

- **Translation to k:**
  - m = 3: classes cover k ≡ 0 (mod 3) from 12, k ≡ 1 from 16, k ≡ 2 from 20. The k ≥ 7 left uncovered are exactly 7, 8, 9, 10, 11, 13, 14, 17, which is the stored direct set.
  - m = 5: classes cover k ≡ 2 (mod 3) from 23, k ≡ 0 from 27, k ≡ 1 from 31. The k ≥ 11 left uncovered are exactly 11–22, 24, 25, 28, which is the stored direct set.
  - Counts are 44 blocks for m = 3 and 75 for m = 5, as the report says.
  - The report's worked bounds (53 ← sources ≥ 15, 40 ← ≥ 10, 66 ← ≥ 20, 89 ← ≥ 27, 76 ← ≥ 22, 102 ← ≥ 32) are all correct.
- **Necessity of k ≥ 2m+1.** topblock2's Lemma N argument (k² ≥ km + k(k+1)/2) checks. My exhaustive search independently finds no block for k ≤ 2m at every m ≤ 5, and finds one at k = 2m+1.

**3. My own verification (ww.py)**
- My checker is written from the definition: labels and numbers {u, |u−v|} each tile m+1..m+2k, and |u−v| < u on every leg. I wrote my own H_2, H_5 and H_8 from the texts, my own merge from L2, and my own recursion.
- H_2, H_5 and H_8 are valid with split 2T+c−1 at offset T for every T = 1..400.
- All 44 + 75 stored blocks are valid with the right size. Every class block has its key's split, excess and residue.
- Every stored class block has exactly two splits, T and the top. This confirms the report's "no hidden recursive structure" remark.
- Rebuilding every k = 7..3000 (m = 3) and k = 11..3000 (m = 5): all valid. Every class block has its split T and excess e, and every target had exactly one admissible s.

**4. Side claims**
- **"L_e are exact minima" is computed only.** The report correctly marks it Observation.
  - The solver's UNSAT answers come from CP-SAT. The "LP infeasible" evidence is a floating-point HiGHS phase-1 run. No exact rational Farkas certificate is checked, so it is supporting evidence, not a certificate.
  - My exhaustive search (exh.py, tested against naive enumeration for every split, m ≤ 3, 2k ≤ 10) independently confirms UNSAT for:
    - m = 3, e = 1: T = 8, 11, 14
    - m = 3, e = −1: T = 10, 13, 16
    - m = 3, e = 3: T = 9
    - m = 5, e = 1: T = 14
  - It also finds a block at (m = 3, e = 3, T = 12). The larger cases did not finish and I stopped them, including (3, −1, 19), which matters for L_{−1} = 22.
  - None of this affects the theorems, which only need the stored blocks.
- **"The stored range cannot be avoided" should not be labelled Proved.** The computation in the report is right: a single L2 merge with a source in a used class at split T_src gives T′ ≥ 3T_src − 2 + e_src, by Lemma N on H and d = (e′ + e_src)/2 ≤ 3. But this only shows the stored range is needed by this particular recursion. It does not cover:
  - sources in other excess classes (e = 5, −3, …);
  - merges of non-class blocks, or iterated mixed constructions;
  - constructions that are not merges at all.
  - Suggested rewording: "A single merge from a used class cannot produce a class-e block below about 3·min L, so this recursion needs its base up to about 3L. Whether some other construction avoids it is not known."

**Corrections**
- Downgrade or reword the "cannot be avoided" item as above.
- Result items 1 and 2 say "Proved" and then add that it still needs two referees. Under CLAUDE.md that is a contradiction in the status word. State it once, for example as pending referees.
- topblock4 uses "E_e(m)" and "E_e(T)" for the same class. Write E_e(T) at offset m.
- For m = 3 and m = 5 the families need only their hand proofs, since T ≥ 12. The "machine checks for small T" are not needed and could be noted as such.

**What I ran** (all in `/home/user/graceful/src/attack2/referee_topblock5_WW/`, bytecode off, no `__pycache__` left)
- `python3 -B ww.py 3000 400`: family checks, stored-block checks, closure ranges, k coverage, and the full rebuild.
- `t_count.py`: completeness test of the exhaustive search against naive enumeration.
- `t_exh.py`: Lemma N cases for m ≤ 5.
- `t_unsat.py` (calls `exh.py`): the small UNSAT cases listed above.
- Other files: `ww.py` (checker, families, merge, recursion), `exh.py` (exhaustive search).

I did not read any referee_topblock5_* folder, made no web access, and edited no other files.

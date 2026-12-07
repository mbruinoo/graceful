<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee AZ report on the one-gap cut rule. No gap found in any of (1)-(5). Two small omissions in the write-up; neither affects a claim.

**Checker.** `/home/user/graceful/src/attack2/referee_cutrule_AZ/check.py` (plus `fails.py`).
- It is written from the definition and does not reuse the helper's code or `legs.h`.
- It enumerates every graceful labelling by edge set (trees on labels 0..m, bracket lengths 1..m each used once). Counts are m=1..7: 1, 2, 4, 12, 40, 164, 752.
- For each labelling it tries every u (every label 0..m), every p in 0..m+1, and k = 1..K. It builds the stretched lengths and requires them to be distinct. It then searches by DFS over all pairings of the 2k gap cells and all choices of which end attaches to u, requiring the 2k leg lengths to be exactly the unused set.
- It compares the result with the predictions of Theorem P (all k works; k=1 and k=2 imply the parity condition; k=1 works iff k=2 works), Theorem C forward (d=t+1 works for every k≥2t+1) and Theorem C negative (nothing works for k≤2t at a clean cut).
- Ranges: m ≤ 7 with k ≤ 5 (54,144 triples at m=7, 7.9 s), and m ≤ 5 with k ≤ 8.
- Result: 0 violations of any prediction, and no k=1 versus k=2 mismatch.
- Theorem C forward was tested for k up to 5 at m ≤ 7 and up to 8 at m ≤ 5. The k=2t+1 case was reached for t ≤ 2 at m ≤ 7 and t ≤ 3 at m ≤ 5.
- `__pycache__` removed. There are no binaries. I did not commit anything.

**Verdicts.**

1. **Validity and residue-system lemma (§1): no gap found.** I re-derived it.
   - The stretch is valid iff no crossing length c has c+w ≤ m with c+w non-crossing, i.e. C is closed under +w inside [1,m].
   - In each residue class the sorted members are x_1<…<x_s ≤ m, plus one y in (m,m+w]. The used lengths are the non-crossing lower part, the shifted upper part, and y. The single unused element is the class minimum of C, or y if C misses the class. So R is a complete residue system.
   - The w>m consequence also holds. Elements of R that are ≥ w can only be first lengths, and first lengths lie in [d, d+w−1], so every non-crossing length is below d.

2. **Theorem P forward: no gap found.** I re-derived R, the nested pairs and the first-length set. Check the cases 2e=2 and 2e∈{m+1,m+2}. Both are consistent.

3. **Converse for k=1 and k=2: no gap found, with the corrected ordering.**
   - k=2: the three matchings of 4 consecutive cells give second lengths {1,1}, {2,2} and {3,1}. Only (0,3)(1,2) has distinct differences, so the sum bound is not needed.
   - Then 1 and 3 are in R. Since 1 is in R only if 1 ∈ C, the unit bracket crosses. Closure under +4 puts every odd length ≤ m in C.
   - The first lengths are the two even elements of R, one from each nested pair. They are consecutive evens, which forces the crossing evens to be exactly those ≥ 2e. Also d ∈ {2e−1, 2e}. The same holds for k=1.
   - The brute force found no counterexample at m ≤ 7.

4. **Theorem C: no gap found.**
   - R = [t+1, t+w]. The reflection c ↦ |c−u'| is an isometry of the gap onto [t+1, t+w] exactly when d = t+1.
   - The k ≥ 2t+1 bound follows from the sum bound k·t + k(k+1)/2 ≤ k². At t=0 it rests on Theorem P, not Theorem 15.1.
   - Theorem 15.1's top block is legs 0–a–b using exactly the labels and lengths m+1..m+2k. I confirmed that is what the pull-back needs.

5. **Fails example (m=4; brackets 0–1, 0–3, 0–4, 2–4; u = vertex labelled 2): no gap found.**
   - Brute force (`fails.py`) finds no working (p, k) for p = 0..5 and k = 1..8.
   - The w>m argument needs a pass over every p. §3's table lists only p = 1..4. It omits p = 0 and p = 5 = m+1.
   - Both have C = ∅ and non-crossing set {1,2,3,4}, with d = 3, so non-crossing lengths 3 and 4 are ≥ d and both cuts fail.
   - Note that p=0 has nothing crossing, since a < p is impossible. The table should therefore say "p = 0..m+1".

**Corrections to the write-up.**
- Add the two rows p = 0 and p = 5 (C = ∅, d = 3) to the Fails table in §3 of `REPORT.md`.
- Statement (5) is about the one-gap move from that labelling only, as the Corrections section already says.
- The "Converse" step in the main text still reads "sum bound forces {1,3}". The Corrections section fixes this. The main text could be edited to match.
- The coverage claims for n ≤ 12 are Observations from the helper's programs. I did not re-run them. My range is m ≤ 7 (n ≤ 8) for the triples above.
- Literature: not searched.

Status recommendation: Theorems P and C, the converse for k=1,2, and the Fails example have two referees (AV and AZ) with no gap found. By the CLAUDE.md rule they qualify for **Proved**, apart from the Coverage and k0 tables, which stay Observations.

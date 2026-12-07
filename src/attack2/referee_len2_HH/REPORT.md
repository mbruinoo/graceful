<!-- Helper hand-back, saved verbatim by the coordinator. -->

I found no gap in the claim that the six caps are valid and that the rule reaches every k. The claims hold in every check I ran. The written argument is complete for c = 3 and c = 2. For c = 5, 6, 8 and 9 the core step is asserted, not shown. The verdict is mine alone; no second referee has read it.

Code is in /home/user/graceful/src/attack2/referee_len2_HH/. It is written from REPORT.txt only, and I did not import rule.py. No other file was edited, no __pycache__ or binaries remain, and there were no outside requests.
- ref_rule.py: caps, stored tables, the recursion, orientation of cycles, and a checker that works from the definition.
- sym_check.py: symbolic bookkeeping with n as a symbol.
- controls.py: negative controls.
Run each with `python3 -B`.

**Reading of the report (my interpretation).** REPORT.txt is ambiguous on one point, and I resolved it as follows.
- The leg for an oriented edge o->x has labels (o+x, o) and lengths (o+x, x). This is the reading under which (1) holds; the "numbers (o+x, x)" in the graph-form paragraph are lengths.
- The difference leg o*->x* has labels (i*, o*) and lengths (i*, x*), so it goes up twice.
- The stored token "a-b" means a difference edge with o*=a, x*=b and label a-b. The report never defines this.
- I hand-checked the reading on cap_5(0): it gives a valid k=5 deal.
- The checker takes only the leg labels (a,b). It requires the labels to be 1..2k once each, the lengths a and |b-a| to be 1..2k once each, and a > |b-a| in every leg.

**1. Numerical checks (all from the definition)**
- Rule: every k = 1..5000 (m up to 10000) passes, with 0 failures.
  - For k = 2 mod 3 there is exactly one leg that goes up twice; every other leg alternates.
  - For k = 0 mod 3 the split T=k holds at every step. Every sub-graph was asserted to be a split before shifting.
- Caps, pattern only (no stored tables), standalone, n = 0..3000:

| Cap | n that fail | Passes for |
|---|---|---|
| 3 | none | all n ≥ 0 |
| 2 | none | all n ≥ 0 |
| 5 | 0 | all n ≥ 1 |
| 6 | 0 | all n ≥ 1 |
| 8 | 0..6 | all n ≥ 7 |
| 9 | 0..6 | all n ≥ 7 |

- All stored tables pass as standalone caps: cap_6(0), cap_5(0), cap_8(0,3,6) and cap_9(0,3,6).
- The report's n0 values (0, 4, 14, 1, 4, 14) are sufficient but not sharp. Every n between the true thresholds and n0 passes.
- The stored tables are exactly what covers n = 0, 3, 6 for c = 8 and 9, because the pattern fails there. The only small n the rule uses are multiples of 3: cap_2(0), cap_5(0,3), cap_6(0,3), cap_8(0,3,6,9,12) and cap_9(0,3,6,9,12). The two lists are identical: the report's small-case list for n < n0 is complete and everything on it passes.
- Imprecision in the report: VERIFIED says the only cap_8/cap_9 failures are at n = 1, 2, 4, 5. The pattern also fails at n = 0, 3, 6. This is covered by the stored tables and by the Limits paragraph, but VERIFIED is inaccurate as written.

**Negative controls**
- Cap mutations: I applied 204 mutations (beta ±1, g ±2, dropping each table entry, and shifting each entry by 1 in either coordinate). The numeric check at n=60 rejects all 204 and the symbolic check rejects all 204, so the two agree.
- Deal checker: it rejects swapped outer labels, a reversed leg, a bumped label, a dropped leg, a duplicated leg and a repeated length.
- Corrupting the stored cap_9(3) makes k=18 fail; restoring it makes k=18 pass.
- Reversing the orientation of the difference edge gives an invalid deal.

**2. Symbolic check (n symbolic; sym_check.py prints every family)**
- Method: every vertex-degree and edge-label contribution is written as an interval or arithmetic progression with endpoints a+b·n.
  - The line is cut at all endpoints. On each gap and each cut point, usage is deg/2 plus the number of edge labels.
  - Usage must equal 1 on [n+1, 2n+c-1] ∪ [3n+c, 6n+2c], and 0 elsewhere.
  - Degrees must be 0 or 2. Step-2 parities do not depend on n.
- N*(c) is the smallest n from which the order of all cut points is fixed. If usage is correct on that order, it is correct for every n ≥ N*.
- Result: no problems for any cap, with N* = 2, 6, 16, 3, 6, 16 for c = 3, 6, 9, 2, 5, 8.
- I checked that these symbolic pieces equal the actual cap graph at n = 20, 31 and 50.
- Combining this with the numerical sweep gives:
  - for c = 8 and 9, pattern valid for all n ≥ 7, with n = 7..15 by direct check and n ≥ 16 symbolically;
  - for c = 5 and 6, valid for all n ≥ 1;
  - for c = 2 and 3, valid for all n ≥ 0.
- Families (j is the high index, v the low index, h = n+h3):
  - c=3: high j=1..n+1 (3n+4..4n+4); low v=j+0 (n+1..2n+1) and v=j+1 (n+2..2n+2); the cross edge supplies 3n+3. The pieces tile with nothing left over.
  - c=2: high j=1..n (backbone) plus j=n+1 (top table); low n+1..2n and n+2..2n+1. The difference edge needs i*-x* = 2n+1 > 0 and o* = i*+x*.
  - c=6: bottom j=1 (3n+7), backbone j=2..n (3n+8..4n+6), top j=n+1..n+2 (4n+7..4n+8); low v=j (n+2..2n) and v=j+3 (n+5..2n+3). The small edge (1,3) supplies label 2n+4, which is the one low label not used as a vertex.
  - c=5: the same shape as c=6. The difference leg needs i*-x* = 2n+4 > 0.
  - c=9: bottom j=1..5 (3n+10..3n+14), backbone j=6..n-2 (3n+15..4n+7), top j=n-1..n+3 (4n+8..4n+12); low v=j-1 (n+5..2n-3) and v=j+6 (n+12..2n+4).
  - c=8: bottom 3n+9..3n+13, backbone 3n+14..4n+6, top 4n+7..4n+11; low v=j-2 (n+4..2n-4) and v=j+5 (n+11..2n+3). The difference leg needs i*-x* = n+2 > 0.
- Split T=3n+c for c = 3, 6, 9: the small low-low sums are ≤ T for n ≥ 0 and the cross sums are ≤ T because p+q ≤ c. The backbone's lowest label, 4n+(c+2(J0+1)+beta), exceeds T. That label is 4n+5, 4n+10 and 4n+20 for c = 3, 6, 9. The table entries are covered by the same usage check.

**3. Is the argument in REPORT.txt complete for a reader?**
- Cap 3 and cap 2: yes. The ladder description, the list of ranges, and the cross edge or difference edge are enough to verify by hand.
- Caps 5, 6, 8 and 9: no. These steps are asserted, not shown:
  - the "n-free check" that the bottom and top tables give exactly the missing high sums and the missing low degrees. The report defers it to `prove_cap(c)` in rule.py and says "small enough to redo by hand" without doing it. For c = 8 and 9 each table has 9–10 entries plus the end-region bookkeeping, so the claim is not obvious;
  - the claimed n0 formula, and that the middle region is untouched for n ≥ n0. This is true as a sufficient condition, and my N* computation reproduces it with a margin;
  - the split property for c = 6 and 9 when the cap is added;
  - the base of the induction for the small cases, which relies on stored tables and "direct machine checks". Those are computation, not an argument.
- The report also leaves three things undefined or misleading:
  - the orientation convention (leg labels versus lengths) is inconsistent between the graph-form paragraph and (1);
  - the "a-b" notation in the stored difference edges is never defined;
  - the stored cap_5(0) difference edge (3-1) does not follow the o*=4n+6 formula, because those are absolute labels at n=0.
- Overall, the statement "valid for every n from the threshold" is correct. Its proof as written is complete for c = 2 and 3, and a computer check of finite tables for c = 5, 6, 8 and 9. The status word "proved" fits only if the finite table checks count as a proof.
- No referee has reviewed it; the report says so itself.

<!-- Helper hand-back, saved verbatim by the coordinator. -->

The argument in `src/rules/len2/REPORT.txt` is a complete proof for all n and all k. The only parts left to machines are finitely many explicit small tables. I found no mathematical gap. The general-n step of every cap is a finite, n-free bookkeeping check. I redid it by hand for all six caps (below). I also re-proved it with my own symbolic check, which proves the identity for every n at once rather than over a range. Each cap from its threshold, and the rule for every k, therefore has a complete written proof modulo a finite machine check: the stored tables cap_6(0), cap_9(0,3,6), cap_5(0), cap_8(0,3,6) and the direct small cases (each has at most 21 edges and can be checked by hand). This supports upgrading README §15's "verified with a written argument", which README line 1238 also relies on, if the second referee agrees.

**Code:** `/home/user/graceful/src/attack2/referee_len2_GG/referee.py`. It is written from the REPORT text only and does not import `rule.py`. Another process has already committed it, in commit 5c1a85d. I edited no other file and left no `__pycache__`. A `__pycache__` folder was already present in `src/rules/len2/` before I started, and I left it alone.

**1. What `prove_cap` proves.** It checks n-free data: the bottom and top tables, the multisets of high sums in each parity class, the degrees in the two end regions, the holes and the cross labels. Together with the "at least g rungs" argument, this does prove each cap for all n ≥ n0. It is not a numeric range check. There are three small gaps in the code:
- It does not check that the first and last backbone sums lie in [smin, 2n+c]. For the given data: 2J0+2+β ≥ smin, and lastB ≤ smaxp.
- It does not check that the backbone's low vertices stay in [1, n+c−1], that is J0+1+β ≥ 1 and h3−J1+β+g ≤ c−1.
- It does not check i* > x*.

All three hold for the given data; I checked them by hand. So these are omissions of exposition, not errors.

**My own n-free check (`referee.py sym`).** For n ≥ n0, a cap is a union of single points a·n+b and arithmetic progressions (step 1 or 2) whose start and length are affine in n. I check one multiset identity, D + 2·Lab = 2·L:
- D is the multiset of edge endpoints, Lab the multiset of edge labels, L the target label set.
- The identity holds exactly when every label is either a vertex of degree 2 or an edge label used once, and nothing outside L is used.

Write X = x^n. Each progression contributes x^start(1 − x^(step·L))/(1 − x^step), which is valid whenever its length is ≥ 0. After multiplying by (1 − x²) the identity becomes an equality of Laurent polynomials in X and x, so it holds for every n. Results:
- It holds for all six caps.
- In a mutation test, 180 of 180 single-entry changes to the tables were caught.
- The only condition is backbone length n+h3−J0−J1 ≥ 0. So the true threshold is n ≥ J0+J1−h3 (0, 1, 7, 0, 1, 7 for c = 3, 6, 9, 2, 5, 8), lower than the REPORT's n0 = g+J0+J1−h3 (0, 4, 14, 1, 4, 14). The direct checks of cap_5(3), cap_6(3), cap_8(9,12) and cap_9(9,12) are therefore already covered by the general argument.

The split at 3n+c (c = 3, 6, 9) needs no table check. Small sums are ≤ 2n+c−1, the cross sum equals 3n+c, every other edge is low+high with the high end > 3n+c, and there are no high-high edges.

**2. Hand bookkeeping.** Low vertex v means n+v, with v' = v−n. High vertex j means 3n+c+j. Sum s means label 4n+c+s.

- **c=3** (holds for all n ≥ 0)
  - Backbone: j = 1..n+1 is joined to v = j and v = j+1.
  - Low vertices: v = 1 and v = n+2 have degree 1 from the backbone. The cross edge {n+1, 2n+2} (label 3n+3) completes both.
  - Sums: 2j gives 2..2n+2 and 2j+1 gives 3..2n+3. Together they are [2, 2n+3], i.e. labels [4n+5, 6n+6], directly above the high vertices [3n+4, 4n+4].
- **c=6** (general pattern from n ≥ 1; REPORT n0 = 4)
  - Backbone: j = 2..n, joined to A: v = j (2..n) and B: v = j+3 (5..n+3).
  - Low vertices, bottom: v=1 from small + cross; v=2 from A + (1,2); v=3 from A + small; v=4 from A + (1,4).
  - Low vertices, top: n+1, n+2, n+3 from B + (1,1), (2,2), (2,3); n+4 is the hole 2n+4; n+5 from (1,5) + cross.
  - High vertices: j=1 from the bottom table; j=n+1 and j=n+2 from the top table.
  - Sums, even: 4..2n, then 2n+2 and 2n+4 (top).
  - Sums, odd: 3 and 5 (bottom), 7..2n+3, then 2n+5 (top). The top table also gives 2n+6.
  - Together they tile [3, 2n+6]. Cross gives 3n+6.
- **c=9** (from n ≥ 7; REPORT n0 = 14)
  - Backbone: j = 6..n−2, A: v = j−1 (5..n−3), B: v = j+6 (12..n+4).
  - Bottom region v = 1..11 (backbone degree [v ≥ 5]):
    - v=1: two small edges.
    - v=2: table entries (4,2) and (5,2).
    - v=3: table + cross.
    - v=4: table + small.
    - v=5: table + A.
    - v=6: small + A.
    - v=7..11: table + backbone.
    - High j = 1..5 each get 2 entries.
    - Bottom sums {4,5,6,7,8,9,10,12,14,16} = the odd sums < 11 and even sums < 18, from 4 up. That is exactly what A (11, 13, ...) and B (18, 20, ...) leave.
  - Top region v' = −2..8 (B gives degree 1 for v' ≤ 4):
    - The table gives one more edge to each of v' = −2..4.
    - v'=5 and v'=7 are holes (2n+5, 2n+7).
    - v'=6: table + cross.
    - v'=8: two table entries.
    - j' = 1..5 each get 2 entries.
    - Top sums are s = 2n−2+s', with s' ∈ {−1,1,3,5,6,7,8,9,10,11}. That is the odd s' > −3 and even s' > 4, up to 11 (s = 2n+9).
  - Cross gives 3n+9.
- **c=2** (from n ≥ 0)
  - Backbone: j = 1..n, joined to v = j and v = j+1.
  - Top: (4n+3, 2n+1).
  - Difference edge: 4n+3 → n+1, label 3n+2.
  - Sums: 2..2n, 3..2n+1 and 2n+2 tile [2, 2n+2].
  - i* = 3n+2 > x* = n+1.
- **c=5** (from n ≥ 1; REPORT n0 = 4)
  - Same as c=6 except: no cross edge; the top-table entry (1,5) is dropped; there is a difference edge 4n+6 → n+1 with label 3n+5.
  - v=1 gets small + difference edge. j=n+1 gets (1,1) + difference edge.
  - Sums: evens 4..2n, 2n+2, 2n+4; odds 3, 5, 7..2n+3, 2n+5. Together they tile [3, 2n+5].
  - Low block [n+1, 2n+4] with hole 2n+4.
- **c=8** (from n ≥ 7; REPORT n0 = 14)
  - Backbone: j = 6..n−2, A: v = j−2 (4..n−4), B: v = j+5 (11..n+3).
  - Difference edge: 3n+10 (j=2) → n+4, label 2n+6.
  - Bottom region v = 1..10:
    - v=1: (5,1) + small.
    - v=2: (2,2) and (3,2).
    - v=3: small + cross.
    - v=4: difference edge + A.
    - v=5..10: table + backbone.
    - High j=2 gets (2,2) + the difference edge; every other j ≤ 5 gets 2 table entries.
    - Bottom sums {4,5,6,7,8,9,11,13,15} = the even sums < 10 and odd sums < 17, from 4 up.
  - Top region v' = −3..7:
    - B covers −3..3, and the table gives one more edge to each.
    - v'=4 and v'=6 are holes: 2n+4 (small) and 2n+6 (i*).
    - v'=5: table + cross.
    - v'=7: two table entries.
    - Top sums s' ∈ {−2,0,2,4,5,6,7,8,9,10} = even s' > −4 and odd s' > 3, up to 10 (s = 2n+8).
  - Cross gives 3n+8. i* = 2n+6 > x* = n+4.

I could complete every step; nothing is left open.

**3. Independent numeric check** (from the definitions, own code):
- `referee.py caps 2000`: each general cap_c(n) for every n ≤ 2000.
  - The general pattern fails only at n=0 for c = 5 and 6, and at n = 0..6 for c = 8 and 9. c = 2 and 3 never fail.
  - Every cap the rule actually uses (n ≡ 0 mod 3, stored table where one exists) passes.
- `referee.py rule 6000`: every k ≤ 6000, checked by dealing m..1 one number at a time. Each is valid, with exactly one leg going up twice iff k ≡ 2 (mod 3).
- `referee.py spot`: k = 99999, 100000–100002, 299999–300001 and 531441–531443 are all valid.

**4. Coverage of every k.**
- If k ≡ 1 (mod 3), the rule uses k−1 ≡ 0, plus a loop at k.
- Otherwise k mod 9 is one of 0, 2, 3, 5, 6, 8, so c ∈ {9, 2, 3, 5, 6, 8}, k ≥ c, and n = (k−c)/3 ≡ 0 (mod 3) with 0 ≤ n < k. So G(n) ∈ C0(n) by strong induction from the empty graph.
- Label sets: shifting [1, 2n] by n+c−1 above n gives [1, n] ∪ [2n+c, 3n+c−1]. The cap adds [n+1, 2n+c−1] ∪ [3n+c, 6n+2c], so together they make [1, 2k].
- Split at k: the shifted part lies wholly below 3n+c, and the cap has split 3n+c.
- The shift lemma and graph = deal (§1, including the difference-edge leg (i*, x*) with tips i* then o*) are correct.

**5. Verdicts.**
- **cap_3, cap_2:** complete written proof for all n ≥ 0. This includes cap_2(0), which the REPORT checks by machine; it is covered by the general argument.
- **cap_6, cap_5:** complete written proof for n ≥ 1, plus the stored n=0 table. The REPORT's threshold of 4 is conservative; the general argument already gives n ≥ 1.
- **cap_9, cap_8:** complete written proof for n ≥ 7, plus the stored n = 0, 3, 6 tables. These are a finite machine check, each table checkable by hand. The REPORT's threshold of 14 is conservative.
- **The rule:** complete proof for every k, modulo those finite stored-table checks.

**Exposition fixes worth making in REPORT.txt:**
- State the three missing side conditions on backbone ranges in §3 and in `prove_cap`.
- Note that the thresholds can be lowered to J0+J1−h3.
- The REPORT says "checked k ≤ 1500" while README §15 says k ≤ 6000; I have now independently confirmed k ≤ 6000.

<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee BJ report on §2 of src/attack2/explore/zero/REPORT.md (2.1–2.7)

I found no mathematical gap in any of 2.1–2.7. Every statement matched my own exhaustive tests. All the problems are in the wording, and most of them are in 2.3.

## Findings

**1. 2.1 Leaf peel: NO GAP FOUND.**
- (⇒) Length m must be the edge 0–m. The only edge at the vertex labelled 0 is v–w, so f(w) = m.
- T − v then uses exactly the labels 1..m (graceful means all m+1 labels are used) and the lengths 1..m−1.
- Map g = (m−1) − (f − 1) = m − f. This gives labels 0..m−1 with w at 0.
- (⇐) is the same map run backwards, with v at 0 and length m.
- The degenerate cases T = K2 and T − v a single vertex are fine.
- The worked example checks.

**2. 2.2(a): NO GAP FOUND.** It follows even more directly: f(w) = m, then take the complement.

**3. 2.2(b): NO GAP FOUND.**
- Use induction along the path. p_i is a leaf of T − {p_0..p_{i−1}} because deg p_i = 2 for 1 ≤ i ≤ L−1.
- If w is the far end of a path, what remains is a single vertex. So the result also says every end of a path carries 0, which is consistent.
- The zigzag picture (0, m, 1, m−1, …) and the example check.

**4. 2.3 Divisor rule: NO GAP FOUND in substance; several WORDING fixes needed.** My hand reconstruction follows.
- Notation: C is the star centre at m, Y is the centre at y, W is C's leaf set, d = m − y. d lies in [1, m−1].
- Lengths at C are m − W = [1, m−1] \ ({d} ∪ (m − Z)).
- So the lengths at Y, together with {y}, must equal {d} ∪ (m − Z), all distinct.
- Applying x ↦ m − x gives φ(Z) ∪ {d} = Z ∪ {y}, with φ injective and d ∉ φ(Z). That is exactly "φ: Z → (Z \ {d}) ∪ {y} is a bijection".
  - (a) WORDING: this derivation is missing from the report. It is the heart of the proof and needs the one line above.
- (b) WORDING: "d ∈ Z" is true only when y ≠ m/2.
  - When y = m/2, d = y is the label of Y itself, so d ∉ Z, and the target set is just Z.
  - The justification given ("d at C would repeat length y") is correct once d ≠ y is noted.
  - Put the case split y = m/2 versus y ≠ m/2 first.
- (c) Chain argument: complete, but compress less.
  - Termination: φ is injective and d has no preimage, so d, φ(d), … never repeats, and it must stop at y.
  - "Never returns from above y": for z > y, φ(z) = m + y − z, which lies in (y, m). So once the chain is above y it stays in (y, m) and cannot reach y.
  - Hence every chain element is below y and φ adds d at each step. The chain is d, 2d, …, y − d, which needs d < y (so d < m/2) and d | y, hence d | m.
  - This also excludes y < m/2: there d > y, the chain starts above y and never ends.
  - Elements of Z off the chain form φ-cycles. Below y, φ strictly increases and never comes back, so the cycles lie in (y, m). There φ is the involution z ↦ m + y − z, so the cycles are mirror pairs or the fixed point m − d/2.
  - That fixed point is an integer only when d is even. With d odd, the d − 1 cells of (y, m) split into pairs, so j is even. In all cases j ≤ d − 1.
- (d) Case y = m/2: correct.
  - φ(Z) = Z. Any z < y has no preimage, because below y φ(z) = z + y > y, and above y the image is again above y.
  - So Z lies in (y, m) and is a union of pairs or the midpoint. d = m/2, the staircase is empty, and the formula gives |Z| = j.
  - Wording: define the staircase as {kd : 1 ≤ k ≤ m/d − 2}. Written as "{d, …, y−d}" with y = d, it reads as containing d = y.
- (e) Converse: correct, but "runs the steps backwards" should show the count.
  - Lengths at Y are m − φ(Z) = {d} ∪ (m − (Z \ {d})).
  - Lengths at C are m − W.
  - Together they give [1, m−1] \ {y}. Adding y and m gives exactly 1..m.
  - Realisability: d odd, j even uses j/2 of the (d−1)/2 pairs. d even, j even needs j ≤ d − 2, which holds. d even, j odd uses the midpoint plus (j−1)/2 pairs.
  - The other star automatically gets m − 2 − |Z| leaves.
- (f) WORDING: "plus the midpoint when d is even" sounds compulsory. It is optional and used exactly when j is odd. For example m = 12, d = 4, j = 2 gives Z = {4, 9, 11}, which is valid.
- (g) Symmetric choice: the statement covers it, because it says "a or b equals …". The real situation is sharper, and I suggest restating:
  - Claim: for a > b the larger star must sit at label m. The rule is equivalent to "b = m/d − 2 + j".
  - Proof: suppose a = m/d − 2 + j with j ≤ d − 1 and a ≥ (m−2)/2. Then (d−2)(m/d − 2) ≤ 0, so d ≤ 2 or d = m/2.
  - d = 1 forces b = 0.
  - d = 2 and d = m/2 each force a = b.
  - Status: my hand argument, and arithmetically confirmed for a + b ≤ 600 (no case where only a matches).
- (h) Status wording: the section header says **Proved** (own argument), while the 2.3 attribution line says **Classical** (Van Bussel's Theorem 3, wording not compared). Pick one status per CLAUDE.md. "Centre" is also used both for w and for the star centres; say "the vertex w".

**5. 2.4: NO GAP FOUND.** It is 2.2(b) with p_L = w, and T − {p_0..p_{L−1}} = D(a,b), followed by 2.3. L = 0 is 2.3 itself.

**6. 2.5: NO GAP; WORDING.**
- (Z) ⇒ (Z°): a D′ end with L ≥ 1 is a leaf, so a non-leaf failing vertex has L = 0, which makes it the D-centre.
- (Z°) ⇒ (Z) needs an explicit induction on n, which "peel leaves with 2.1" does not spell out:
  - Let leaf v fail in T. By 2.1, w fails in T − v. A single vertex never fails.
  - If w is not a leaf of T − v, (Z°) gives T − v = D(a,b), so T = D′(a,b,1).
  - If w is a leaf of T − v, induction gives that (T − v, w) is a D′(a,b,L) end, so T = D′(a,b,L+1).
  - "Whose D fails 2.3" then follows from 2.4.
- The induction only uses smaller trees, so the equivalence also holds for each bound "n ≤ N". It is worth saying so, because that is what transfers the evidence.
- The attributions "Van Bussel's Conjecture 6" and "he proved diameter ≤ 4" were not checked by me.

**7. 2.6: NO GAP FOUND, given README Theorem P.**
- The base labelling is graceful: lengths 4..m from 0, 3 and 2 from w = 3, and 1 from 1–2.
- At p = 2 (crossing means one end < 2 and one end ≥ 2) every edge crosses, including 1–2. So e = 1 and d = 3 − 2 + 1 = 2 ∈ {1, 2}.
- The example checks. As the report says, it is anyway implied by the Classical diameter-4 result, since this tree has diameter 4.

**8. 2.7: NO GAP FOUND.**
- Let M = m(T) + 2 and give R the labels shifted by 2, so they run 2..M−2 with p_2 at 3.
- The new edges have lengths M (v–p1), M−1 (v–x), M−2 (x–y) and M−3 (p1–p2). R gives 1..M−4.
- Labels {0, 1, M−1, M} ∪ [2, M−2] are all distinct.
- The leg count is right: one leg plus 15.5's ≥ 2(m+2)+1 further legs gives ≥ 2m+6 in total. The example checks.

## Checks run

All code is my own, written from the definitions, in /home/user/graceful/src/attack2/explore/referee_zero_BJ/.

- **core.py** has a tree generator (leaf extension plus canonical form) and an exhaustive DFS search for a graceful labelling with f(v) = c.

- **`python3 check_peel.py 11`** (all trees, n ≤ 11, 83 s). Tree counts were 1, 1, 2, 3, 6, 11, 23, 47, 106, 235. Failing rooted orbits for n = 6..11 were 1, 1, 3, 3, 4, 5, matching the report's table. Output:
  `{'peel': 2298, 'peel_bad': 0, 'a': 2298, 'a_bad': 0, 'b': 3351, 'b_bad': 0, 'l27': 611, 'l27_bad': 0, 'l27_noR': 26}`
  - 2.1: 2298 leaf tests, 0 mismatches.
  - 2.2(a): 0 failures.
  - 2.2(b): 3351 path/endpoint tests, 0 mismatches.
  - 2.7: 611 constructions built from searched R-labellings with p2 at 1, all graceful. In 26 cases R had no such labelling.
  - The n ≤ 9 run gives the same with 0 failures (409 / 409 / 620 / 106).

- **`./drule_check 22`** (C++, 48 s). It enumerates every assignment with w = 0 for all a ≥ b ≥ 1 with a + b ≤ 22, without assuming a centre sits at m. Output:
  `cases=121 agree=121 ruleYes&searchNo=0 ruleNo&searchYes=0 labellings=294 structViolations=0 y=m/2 labellings=188`
  - Both directions of the iff were checked separately: rule says yes but search finds nothing happened 0 times, and rule says no but search finds a labelling happened 0 times.
  - On every graceful labelling the code checked that a centre is at m, that d ∈ Z when y ≠ m/2 and d ∉ Z when y = m/2, that φ is a bijection onto (Z \ {d}) ∪ {y}, that Z = staircase ∪ mirror-closed U ⊆ (y, m), the parity rule, j ≤ d − 1, d | m, and d < m/2 or y = m/2. There were 0 violations.
  - Failures per m: m = 5: 1, 7: 2, 9: 1, 10: 1, 11: 4, 13: 5, 14: 2, 15: 3, 17: 7, 19: 8, 21: 5, 22: 4, 23: 10. Through m = 17 this reproduces the 13 Van Bussel Table 1 entries quoted in the report.
  - Every passing case has a labelling with the larger star at m (68 of 68). Only 11 also allow the smaller star at m.
  - The full fail list is in drule_fail_list.txt.

- **`python3 check_construction.py 600`**. The report's converse construction was built for every allowed (a, b, d, j) with a + b ≤ 60: 878 labellings, 0 not graceful. Arithmetic check for a + b ≤ 600: 0 cases where only a matches, which supports the simplification in point 4(g).

- **`python3 check_dprime.py 13`**. 2.4 by generic search on every D′(a,b,L) with n ≤ 13: 86 cases, 0 mismatches with the rule.

- **`python3 check_26_25.py 30 30 11`**.
  - 2.6 via my own implementation of the one-gap move at p = 2: 900 cases (a, k ≤ 30), 0 failures.
  - 2.5 data, all trees n ≤ 11: 19 failing vertices (17 orbits). 0 non-leaf failures that are not D-centres, and 0 failures that are not D′ ends.

- **`python3 check_26_brute.py`**. D(a,1) plus k legs is graceful by plain search in all 16 cases with n ≤ 13.

- **`python3 check_examples.py`**. All six worked examples in §2 are graceful, with lengths exactly 1..m: 2.1 path and its peeled form, 2.2(b), 2.3 D(4,3), 2.6 with a = 2 and k = 1, and 2.7 D′(4,1,2) plus a leg.

Nothing was committed or pushed.

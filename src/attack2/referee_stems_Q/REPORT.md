<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Referee Q: anyA/REPORT.md §1–2

**Verdict:** I found no mathematical error. The odd-A identity and the odd-A correction formula can both be derived by hand, so "fitted numerically" can be removed. There are three gaps in the write-up, all fixable: a step in (c) is misjustified, a hypothesis J ≥ 2 is missing from (b), and one argument is missing from §2. I supply the missing argument below. There are also some wording fixes. No core I found or enumerated violates any claim.

My code is in /home/user/graceful/src/attack2/referee_stems_Q/ (run with `python3 -B`). I did not read the anyA .py files, and I edited and committed nothing.
- `qcore.py`: my own checker for T, B, S, K, P, O, plus Dn, X, H and the formulas.
- `qsat.py`: my own CP-SAT model of core data. The number of opposite leaves n is fixed; paths or full layers can optionally be fixed.
- `t1_stored.py`, `t2_algebra.py`, `t3_enum.py`, `t4_feas.py`, `t5_J1.py`: the tests listed in the last section.

### 1. The downward-length identity: no gap found, odd A now fully derived

**General derivation, both parities, with opposite leaves.** Notation:
- n opposite leaves, s = qJ − n same-side leaves.
- L is the sum of the same-side leaves, X the sum of the opposite leaves, H the sum of their hubs, Σh the sum of all hubs.
- U and Dn are the total lengths of same-side leaves above and below their hub.
- S(x,y) is the sum of the integers in [x,y].

By (S), U + Dn = s(s+1)/2 and U − Dn = L − (qΣh − H). So 2Dn = s(s+1)/2 − L + qΣh − H.

*Odd A = 2a+1* (hub and same-side leaves on top, opposite leaves at the bottom):
- T = (a+1)J + s, B = aJ + n, K = AJ + n.
- (P) gives Σh = J(T−s−1) = J((a+1)J−1). Here T − s = (a+1)J, the number of path tops, whatever n is.
- (T): S(0,T−1) = P′top + Σh + L, where P′top is the sum of the path tops other than the hubs.
- (B): S(1,B) = Pbot + X.
- (K): every non-hub path coordinate lies in two path co-lengths, the hub in one, and c_0 = 0. So 2(P′top + Pbot) + Σh + X + H = S(0,K−1).
- Eliminating gives **4Dn = s(s+1) − T(T−1) + K(K−1)/2 − B(B+1) + (2q+1)Σh + X − 3H.**
- With n = 0 (s = qJ, T = (a+1+q)J, B = aJ, K = AJ): the J² coefficient is −(a+1)² − 2q(a+1) + (2a²+4a+1/2) + 2q(a+1) + (a+1) = a + ½. The J coefficient is q + (a+1+q) − (2a+1)/2 − a − (2q+1) = −(a + ½). So **4Dn = A·J(J−1)/2**, that is, Dn = AJ(J−1)/8.
- With n > 0: the n-terms add up to n(2(a+1)J + J) − n²/2 − 7n/2, which equals n((A+2)J − 4) − n(n−1)/2. This is exactly the report's odd-A formula. **It is derived, not only fitted.**

*Even A = 2a* (hub and same-side leaves at the bottom, opposite leaves on top):
- T = aJ + n, B = aJ + s, K = AJ + n, Σh = J(B−s) = aJ².
- The same elimination gives 4Dn = s(s+1) − B(B+1) + K(K−1)/2 − T(T−1) + (2q+1)Σh + X − 3H.
- This equals aJ(J−1) + 2aJn − n(n−1)/2 + X − 3H, the report's formula.
- The identity uses only the sum forms of T, B, S, K and P. It does not use (O).

**Machine checks of section 1:**
- Both closed forms equal the elimination formula identically. I checked this on a grid that determines the polynomials (`t2_algebra.py`).
- Dn, the report's formula and my derived formula agree on all 75 stored cores (47 mixed, 28 all same-side), and all 75 pass my checker.
- They also agree on 5,110 cores enumerated with my own model: A ≤ 6, J ≤ 4, q ≤ 2, every n. This enumeration is capped at 200 solutions per (A,J,q,n) and limited to 20 s each, so it is not exhaustive.

**Wording fix:** "fitted numerically, not derived" should become "derived from the four sums; the derivation is in referee Q's report".

### 2. Consequences (a), (b), (c)

**(a) Congruences: no gap found.**
- For odd A, 8 | J(J−1), so J ≡ 0, 1 (mod 8). For A ≡ 2 (mod 4), 4 | J(J−1), so J ≡ 0, 1 (mod 4).
- Proposition 22.3 is the case A = 3, q = 1, all on top. Theorem 20.6 is the case A = 2, q = 1, T = J, where the leaves f(h) are at the bottom with the hub. Both are genuine special cases.
- **Wording fix:** "explains why A = 3 cores must mix sides" should add "unless J ≡ 0, 1 (mod 8)". All-same-side A = 3 cores exist at J = 8, 9, 16, 17 (`certs_A3q1.jsonl`).
- CP-SAT, all leaves on the hub's side: INFEASIBLE in every case below that violates the congruences.
  - A = 3: J = 2..6 for q = 1, 2. J = 7 timed out at 40 s.
  - A = 5: J = 2..5, q = 1.
  - A = 6: J = 2, 3, q = 1, 2.
  - A = 2: J = 2, 3, 6 for q = 1, 2, and J = 7 for q = 1. J = 7 with q = 2 timed out.

**(b) Hole bound: steps correct, closed form correct. Gap: it needs J ≥ 2 and q ≥ 1.** Here is each step written out.
- *Window.* By (P), c_A = (next-J cell) − δ.
  - Even A: c_A ∈ [B−s−J+1, B−s+J−1] = [(a−1)J+1, (a+1)J−1].
  - Odd A: c_A ∈ [T−s−J, T−s+J−2] = [aJ, (a+2)J−2].
  - In both cases this is 2J−1 cells. Call the top cell W.
- *Below the hub.* (O) gives c_{k−2} < c_k for k ≥ 3. So on each stem the path coordinates on the hub's side form an increasing chain ending at that stem's own hub:
  - even A: c_2 < c_4 < … < c_A;
  - odd A: c_1 < c_3 < … < c_A (c_1 is on top, the hub's side).
  - So every such coordinate is ≤ its hub ≤ W. This holds in both parities; for A = 1, 2 it is trivial.
  - Note that (O) gives "below its own hub", not "below every hub". The argument only needs ≤ W, and that suffices.
- *Exactly J−1 holes.* The hub's-side cells up to W number (a+1)J − 1 in both parities: [1,W] for even A, [0,W] for odd A. The path coordinates on that side number aJ (even) or (a+1)J (odd), so J−1 cells are left, and they are leaves. All leaves are on the hub's side here.
  - This needs W inside the side: (a+1)J−1 ≤ (a+q)J for even A, and (a+2)J−2 ≤ (a+1+q)J−1 for odd A. Both hold when q ≥ 1.
  - The phrase "exactly J−1 cells below the top of the window are leaves" should say "among the hub's-side cells ≤ W (W included)".
- *Lower bound.* Dn = Σ_{f<h}(h−f) ≥ Σ_{holes}(h_f − f). Same-side leaves that are not holes add ≥ 0, and holes above their hub add negative terms. Then h_f ≥ the minimum hub.
- *Sum of the holes.*
  - Even A: S(1,W) − Pbot = (a+1)J(J−1)/2, with Pbot = a(a+1)J²/2.
  - Odd A: S(0,W) − Ptop. Here Ptop = AJ(AJ−1)/4 + Σh/2 − aJ(aJ+1)/2 = ((2a²+6a+3)J² − (4a+3)J)/4, so the sum of the holes is ((2a+5)J − 4)(J−1)/4.
- *Closed form.* Dn − LB = ((12−A)J − 8)(J−1)/8 exactly, in both parities. I verified this identically.
- **Gap (missing hypothesis): J ≥ 2.** At J = 1 the bound is vacuous, and all-same-side cores exist for every A. CP-SAT finds them for A = 12, 13, 16, 20, for example path (0,1,1,2,2,…,6), leaf 7, δ = 2. So "A ≤ 11" must read "for J ≥ 2".
- The thresholds "A = 9, 10, 11 need J ≥ 3, 4, 8" are correct.
- CP-SAT finds no counterexample:
  - A = 12, J = 2, 3, q = 1, 2: INFEASIBLE.
  - A = 13, J = 2, 3: INFEASIBLE.
  - A = 11, J = 2, 3: INFEASIBLE. J = 4 timed out at 40 s.
- The hole chain (window, chain ≤ W, J−1 holes, Dn ≥ Σ(h−f)) was checked directly on the 28 stored cores it applies to.

**(c) Correct formula, but one step is misjustified.**
- The inequality as stated, ((6−a)J−4)(J−1) + n((a+1)J−1) ≥ 0, does **not** follow from "every opposite co-length is at least the minimum hub" alone. That step gives X + H ≥ n·minhub, and with it the bound has an extra +n(n−1)/2 on the left.
- The stated formula needs X + H ≥ n·minhub + n(n−1)/2. This is true: the n opposite co-lengths are distinct by (K) and each is ≥ h ≥ (a−1)J+1. I verified this identically.
- **Fix:** say "the n opposite co-lengths are distinct and each is at least the minimum hub".
- **Scope:** the bound is proved only for even A, and only when s ≥ J−1 (which makes W ≤ B). Two passages overstate this:
  - "for A ≥ 12, about (a−6)J/(a+1) opposite leaves are needed";
  - §4, "for A ≥ 12 it needs about one opposite leaf per stem".
  - Both should carry "even A, s ≥ J−1". Odd A with opposite leaves, and cores with s < J−1, are not covered.

### 3. Section 2

**Odd A, full layers: no gap found.**
- The alternating sum gives c_A = Σ_k (−1)^{A−k}(c_{k−1}+c_k). Over full layers this gives Σc_A = aJ² + J(J−1)/2.
- (P) gives J((a+1)J−1), because T − s equals the number of path tops for any n. The two agree only when J(J−1)/2 = 0.
- CP-SAT confirms: A = 3, 5, J = 2..4, q = 1, 2, every n, all INFEASIBLE.
- Positive control: A = 4 with full layers is feasible at J = 3, 4, 5.

**Theorem 22.8 path continued, A ≡ 2 (mod 4): no gap found.** The continued path is c_{2i+1} = (i+1)J − 1 − j and c_{2i} = (i−1)J + 1 + 2j.
- Odd-index bottoms (i odd) cover the odd numbers of [1, (a+1)J−1]; the hubs are odd.
- Even-index bottoms cover the even numbers of [J+1, aJ−1].
- So the even same-side leaves are the evens of [2, J−1] together with the evens of [aJ+1, aJ+s]; aJ is odd, so the second set has ⌈s/2⌉ elements.
- Each even leaf against an odd hub has an odd length, and [1,s] has only ⌈s/2⌉ odd values. Hence J = 1.
- If s < J−1, the path itself leaves [1,B], so (B) fails anyway. The argument also covers A = 2.

**A ≡ 0 (mod 4), A ≥ 8, all same-side: no gap found.**
- The even cells [2, J−1] are non-path bottom cells, hence same-side leaves, and they lie below every hub ≥ (a−1)J+1.
- So Dn ≥ (J−1)((2a−3)J+1)/4 > aJ(J−1)/4 once a ≥ 3.

**Gap: "So that path pattern only works at A = 4" was not proved.** The report excluded A ≡ 0 (mod 4), A ≥ 8 only with every leaf on the hub's side. Opposite leaves were not ruled out. Here is the missing argument (my own):
- In this pattern the path tops are exactly [0, aJ−1], and the path co-lengths are exactly [0, AJ−1].
- So the opposite leaves are the top cells [aJ, aJ+n−1], giving X = aJn + n(n−1)/2.
- Their co-lengths are exactly [AJ, AJ+n−1], giving X + H = 2aJn + n(n−1)/2, so H = aJn.
- Substituting into the even formula: 4Dn = aJ(J−1) + 2aJn − n(n−1)/2 + aJn + n(n−1)/2 − 3aJn = aJ(J−1). So Dn = aJ(J−1)/4 for every n.
- The even-hole bound above still holds (opposite leaves sit on top), so the pattern fails for every a ≥ 3 and every n.
- With this addition, "only A = 4" is proved: odd A by the layer argument, A ≡ 2 (mod 4) by parity, A ≡ 0 (mod 4) by the above.
- CP-SAT confirms: pattern fixed, J = 5, every n, 65 runs (65 runs from the six rows), all INFEASIBLE:
  - A = 6, q = 2, 3;
  - A = 8, q = 2, 3;
  - A = 12, q = 2.
- Positive control: the pattern is feasible at A = 4, J = 5, 7.

### What was run

| Check | Range |
|---|---|
| Algebra identities | Exact; the grids determine the polynomials (`t2_algebra.py`) |
| Stored cores | All 75 (`t1_stored.py`) |
| Enumerated cores | 5,110 cores, A ≤ 6, J ≤ 4, q ≤ 2, every n; capped, not exhaustive (`t3_enum.py`, about 140 s) |
| Feasibility runs | `t4_feas.py`, `t5_J1.py`; INFEASIBLE / UNKNOWN as listed above; time limits 15–40 s |

All runs were under 10 minutes and used at most 3 workers.

**Not checked:** the literature, and the §1 consequence-(a) remark that this "explains why A = 6, J = 7 found nothing". That remark holds only if that search was restricted to cores with every leaf on the hub's side; I did not check how the search was set up.

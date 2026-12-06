<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Referee R: anyA/REPORT.md sections 1 and 2

### Verdicts

| Claim | Verdict |
|---|---|
| Dn = A·J·(J−1)/8, all core leaves on the hub's side, even A and odd A | **No gap found.** I re-derived both parities and checked them by exact arithmetic. |
| Congruences (odd A: J ≡ 0, 1 mod 8; A ≡ 2 mod 4: J ≡ 0, 1 mod 4) | **No gap found.** |
| Hole bound ((12−A)J−8)(J−1) ≥ 0, so A ≤ 11 (A = 9, 10, 11 need J ≥ 3, 4, 8) | **No gap found, with caveats.** The argument is correct. The caveats are in item 3 below. |
| Section 2, no full co-length layers for odd A | **No gap found, with a definitional caveat.** See below. |

I did not referee the odd-A opposite-leaf correction formula, which the report says was fitted numerically. I did not read any `.py` under `anyA/` or `referee_stems_Q/`.

### 1. Derivation of Dn

Setting: every core leaf is on the hub's side, so s = qJ and K = J(A+q) − s = AJ. The co-lengths are therefore exactly the path co-lengths, and (K) says they are [0, AJ−1]. Let Σh be the sum of the hubs, P_top and P_bot the sums of all path coordinates on each side (hubs included), and L the sum of the same-side leaf coordinates.

**Even A = 2a.** The hub is at the bottom. Path tops are c_1, c_3, …, c_{A−1}, which is aJ coordinates. Bottoms are c_2, …, c_A, also aJ. So T = aJ and B = (a+q)J.

1. **(P):** c_A + δ ranges over [B+1, B+J] and δ over [s+1, s+J]. So Σh = J(B − s) = aJ². This uses only the sums of the two sets in (P).
2. **(K):** c_0 = 0, each c_k with k < A is in two co-lengths, and each hub in one. So 2(P_top + P_bot) − Σh = Σ[0, AJ−1] = aJ(2aJ−1).
3. **(T):** P_top = Σ[0, aJ−1], because the top coordinates are exactly [0, T−1] and all of them are path tops. Hence P_bot = a(a+1)J²/2.
4. **(B):** the bottom coordinates are [1, (a+q)J]. They are the path bottoms plus the leaves, so L = Σ[1, (a+q)J] − P_bot.
5. **(S):** write d = c_f − hub. Then U + Dn = Σ|d| = Σ[1, qJ], and U − Dn = Σd = L − qΣh. The second uses that each stem has q leaves, so the hubs are counted q times each.
6. **Result:** 2Dn = Σ[1, qJ] − L + qaJ². The q-terms cancel, leaving aJ(J−1)/2. So Dn = aJ(J−1)/4 = AJ(J−1)/8.

Hypotheses used: (P), (K), (T), (B), (S). Not used: (O) and the pairing of δ with hubs.

**Odd A = 2a+1.** The hub is on top. Path tops number (a+1)J, path bottoms aJ. So T = (a+1+q)J and B = aJ. The bottom side has no leaves, so by (B) the bottom coordinates are exactly the path bottoms and P_bot = Σ[1, aJ].

1. **(P):** hubs on top give Σ[T, T+J−1] − Σ[s+1, s+J] = J(T − s − 1). With T − s = (a+1)J this is Σh = J((a+1)J − 1).
2. **(K):** P_top + P_bot = (Σ[0, AJ−1] + Σh)/2.
3. **(T):** L = Σ[0, T−1] − P_top.
4. **(S):** the same formula as before gives 2Dn = Σ[1, qJ] − L + qΣh. The q-dependence cancels again, leaving AJ(J−1)/4.

I checked the algebra in exact rationals on a 693-point grid with a = 0..8, q = 0..6, J = 1..11. The expressions have low degree, so this suffices. Both parities give exactly AJ(J−1)/8.

**Congruences.** Dn is a sum of integers.
- A odd: 8 divides AJ(J−1). Since A is odd and gcd(J, J−1) = 1, one of J, J−1 is divisible by 8.
- A = 2m with m odd: 4 divides J(J−1), so J ≡ 0, 1 mod 4.
- A ≡ 0 mod 4: no condition.
- By-product the report does not state: q = 0 forces Dn = 0, so AJ(J−1) = 0. There are no q = 0 cores with J ≥ 2.

### 2. Hole bound

Steps checked.
- **Window:** from (P), c_A = (c_A + δ) − δ lies in [T−s−J, T−s+J−2] for a top hub. For a bottom hub it lies in [B+1−s−J, B+J−s−1]. That is exactly 2J−1 cells. The report says this without a derivation, and the derivation is that interval-minus-interval step.
- **Path coordinates below the hub:** (O) gives c_1 < c_3 < … < c_A on the top chain. On the bottom chain, c_2 > c_0 = 0 holds automatically because bottom coordinates are ≥ 1, and then c_2 < c_4 < … by (O). So every same-side path coordinate is below its hub, hence ≤ the window top.
- **Count of holes:**
  - Even A: the window top is (a+1)J−1, giving cells [1, (a+1)J−1], and there are aJ path bottoms. The difference is J−1 holes.
  - Odd A: the window top is (a+2)J−2, giving cells [0, (a+2)J−2], and there are (a+1)J path tops. The difference is J−1 holes.
  - In both cases every non-path cell on that side is a same-side leaf, because all leaves are same-side and (T)/(B) say each cell is used once. So the holes are exactly J−1 distinct leaves. Σholes is fixed: it equals the sum of the cells minus the sum of the path coordinates on that side, which is known from the sums above.
- **Lower bound:** Dn ≥ Σ_holes max(0, hub − hole) ≥ Σ(hub − hole) ≥ (J−1)·w_low − Σholes. Here w_low is the bottom of the window, which is (a−1)J+1 for even A and aJ for odd A.
- **Closed form:** Dn − [(J−1)w_low − Σholes] = ((12−A)J − 8)(J−1)/8, exactly, for both parities. I checked this in exact rationals on the grid above. It has to be ≥ 0.
- **Conclusions I confirmed:**
  - A ≥ 12: fails for all J ≥ 2.
  - A = 11: needs J ≥ 8.
  - A = 10: needs J ≥ 4.
  - A = 9: needs J ≥ 3.
  - A ≤ 8: no constraint for J ≥ 2.
  - The report's "checked for A ≤ 40, J ≤ 300" is correct. I reproduced it with my own sums, comparing the sign of the direct sums to the closed form.

**Caveats and wording fixes**
1. The argument needs q ≥ 1, so that the window top lies inside the side.
2. The argument needs J ≥ 2. The factor J−1 only drops out for J ≥ 2.
3. The inequality is slack = ((12−A)J−8)(J−1)/8, not /16. If the report writes the slack, it should use /8.
4. "Window of 2J−1 cells" should say it comes from taking c_A+δ and δ independently, which is weaker than the true joint constraint. This is harmless.
5. "Holes" should be defined as the non-path cells of the hub's side up to the window top.
6. The step "Dn ≥ Σ(hub−hole)" holds even if some hole is above its hub, because then that term is negative and the sum over holes is only smaller than the sum of the nonnegative parts. The report should say so, since a reader may wrongly assume every hole is below its hub.

### 3. Section 2: no full co-length layers for odd A

Define layers as: edge k from the centre has its J co-lengths forming exactly [(k−1)J, kJ−1]. Then:
- c_A = Σ_k (−1)^{A−k}·co_k, with c_0 = 0.
- Summing over stems: Σc_A = Σ_k (−1)^{A−k}(J²(k−1) + J(J−1)/2).
- For A = 2a+1 this is aJ² + J(J−1)/2.
- (P) forces J((a+1)J − 1).
- Equality holds only for J = 1. For J ≥ 2 the two sums differ by J(J−1)/2, because aJ² + J(J−1)/2 − (a+1)J² + J = J(1−J)/2.

I checked this for A = 1, 3, …, 11 over the grid. For even A the two sums agree (aJ²), so layers are not excluded by this argument, consistent with the report.

**Which hypotheses are used.** (K) and the layer assumption are used. (P) is used only through Σc_A = J(T−s−1) with T−s equal to the number of path tops, (a+1)J. This holds for any q and any opposite leaves, since the hub is on top and opposite leaves sit at the bottom. So "any q and any sides" is correct. The claim "tops cannot help" is correct.

**Wording fix.** State the layer convention. If layers were ordered differently, for example from the hub, the alternating sum would change. Say the claim concerns the layer order by edge index k from the centre. It also covers A = 1.

### 4. Computational checks

Code is in `/home/user/graceful/src/attack2/referee_stems_R/`: `check_stored.py`, `algebra.py`, `holes.py`, `coreenum.py`, `runbatch.sh`. Output files `out_*.txt` and `batch.out` are left there.

**Stored cores** (my own hypothesis checker, written from §22):
- `certs_A3.jsonl`, `certs_A3q1.jsonl`, `certs_A4.jsonl` and `certs_A3q1_mixed.jsonl`: 75 lines, and all 75 satisfy (T), (B), (S), (K), (P), (O).
- 28 of them have every leaf on the hub's side: A = 3 q = 1 with J = 8, 9, 16, 17 from `certs_A3q1`; A = 4 q = 1 with J = 3..22, 24, 26; and A = 3 q = 1 with J = 8, 9 from the mixed file.
- Dn = AJ(J−1)/8 holds on all 28, with 0 failures.
- On those 28 I also confirmed: the hubs lie in the 2J−1 window, same-side path coordinates are below the hub, there are exactly J−1 holes, and Dn ≥ Σ(hub−hole) ≥ (J−1)w_low − Σholes.

**Exhaustive enumeration** of cores with all leaves on the hub's side, by backtracking over all coordinate assignments (stems ordered by c_1, leaves ordered within stems, δ solved by permutation search). Each result lists the number of cores found, up to stem order and with one δ per core. The identity Dn = AJ(J−1)/8 held on every core found, which is the only thing a nonzero count can test:
- A = 2, q = 1: J = 4 has 12 cores and J = 5 has 44. J = 2, 3, 6 have 0, matching J ≡ 0, 1 mod 4.
- A = 4, q = 1: J = 3 has 1 core and J = 4 has 27. J = 2 has 0, as does the (J ≡ 2, 3) pattern generally for A ≡ 0 mod 4.
- A = 4, q = 2: J = 3 has 2 cores. J = 4 timed out (200 s).
- All other runs below returned 0 cores. They are consistent with the congruence, though for those cases the congruence is not the only obstruction:
  - A = 1: J = 2..5 (q = 1, 2 where run), and J = 8, 9 with q = 1.
  - A = 3, q = 1: J = 2..5. The J = 6 run did not finish. None of these J is ≡ 0, 1 mod 8.
  - A = 3, q = 2: J = 2, 3, 4.
  - A = 5, q = 1: J = 2, 3.
  - A = 6, q = 1: J = 2, 3. A = 6, q = 2: J = 2.
  - A = 8, q = 1: J = 2.
- A = 1 and A = 2 were also run without (O); the counts were unchanged.
- Timed out (200 s), not completed: A = 3 q = 2 J = 5; A = 4 q = 1 J = 5; A = 4 q = 2 J = 4; A = 5 q = 1 J = 4; A = 6 q = 1 J = 4; A = 6 q = 2 J = 3; A = 8 q = 1 J = 3, 4; A = 12 q = 1 J = 3, 4.

**Limits of these checks.** The enumeration reaches only small J. It does not reach a case where the mod 8 condition is satisfied and a core exists with A odd, so the congruence is checked only as "no core where it fails, and the identity holds where cores exist". The congruence itself is established by the derivation above, not by enumeration. The hole-bound claim A ≤ 11 is checked by the algebra, not by enumeration, since A ≥ 12 is out of reach for the search. I did not check the odd-A with opposite leaves formula (c) of the report.

### 5. Overall
No mathematical gap in sections 1(a), 1(b) or 2. The only fixes are wording: the /8 slack constant, the q ≥ 1 and J ≥ 2 conditions, the layer convention, and the derivation of the 2J−1 window.

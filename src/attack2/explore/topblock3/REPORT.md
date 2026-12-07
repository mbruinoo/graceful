<!-- Helper hand-back, saved verbatim by the coordinator. -->

TOP BLOCKS FOR 2m+2 <= k <= 4m+2: REPORT (topblock3)

RESULT
1. **Duality theorem (Proved, full argument below).** The whole band 2m+2 <= k <= 4m+2 reduces to one sum-permutation problem, CP(m,s), for 0 <= s <= m+1. One solution σ of CP(m,s) gives two explicit top blocks at offset m:
   - k = 2m+1+s legs (lower frame, needs s >= 1);
   - k = 4m+2−s legs (upper frame, needs s <= m).
   Taken over all s, these k values fill [2m+2, 4m+2].
2. **Explicit CP solutions (Proved).** They give these explicit top-block lines for every m:
   - k = 4m+2 (s=0, rotation)
   - k = 2m+2 and 4m+1 (s=1, five translation pieces)
   - k = 2m+3 and 4m (s=2, seven pieces; m = 4 or m >= 6)
   - k = 3m and 3m+3 (s = m−1, boustrophedon)
   - k = 3m+1 and 3m+2 (s = m, identity)
   - k = 3m+2 (s = m+1, identity). This gives 3m+2 for all m; B3 had it for m odd only.
   - A sparse two-parameter family BQ adds more points (e.g. m=40 gets s ∈ {13, 14, 31, 32, 37..41}).
3. **Observation, m <= 60.** For every m <= 60 and every 0 <= s <= m+1, CP(m,s) has a solution, found by CP-SAT feasibility. Hence top blocks exist for every 2m+2 <= k <= 4m+2 with m <= 60. Every block was built by the frame and checked by two independent checkers: topblock2/check.py (from the definition) and topblock2/deal_check.replay. Log: cpobs_1_60.log, 60/60 True.
4. **Still open.**
   - An explicit CP(m,s) for general s, in particular 3 <= s <= m−2. This is exactly what blocks a full two-parameter construction of 2m+4..3m−1 and 3m+4..4m−1.
   - The window 4m+3 <= k <= 6m+4. The frame does not reach it, and hole insertion provably cannot reach 4m+3..6m+2 (dead end 7 below).
   - Explicitly proved and checked lines fill the whole band only for m ∈ {1,2,3,4,7}.

DEFINITIONS
- A leg is (inner u, outer v) with d = |v−u| < u.
- A block at offset m with k legs is valid iff three conditions hold:
  - the labels {u} ∪ {v} = [m+1, m+2k];
  - {d} = {v} (the set of outer labels);
  - d < u for every leg.
- CP(h,s), for 0 <= s <= h+1: n = 2h+1−s, c = n+1. Find a permutation σ of [1,n] with {i+σ(i)} = [c−h, c+h] \ {c−s+1, c−s+3, …, c+s−1}.
- Equivalent form of CP, with q = h+1−s. The target is the union of:
  - the evens in [q+1, 2n+1−q];
  - the odds in [q+1, 2q];
  - the odds in [2n+2−2q, 2n+1−q].

FRAME THEOREM (Proved)
Data:
- 1 <= t <= 2m+1, P ⊂ [1,2m+1] with |P| = t, w0 = 3m+1+t, k = 2m+1+t.
- A bijection f: [1,t] → P.
- A bijection g: P → [1,t].
- A permutation σ of [1, 2m+1−t].

Legs:
- (B) inner w0+m+i+f(i), outer m+i, d = w0+f(i), for i = 1..t.
- (W) inner 2m+1+t+e−g(e), outer w0+e, d = m+g(e), for e ∈ P.
- (C) inner 2m+2t+i+σ(i), outer m+t+i, d = m+t+σ(i), for i = 1..2m+1−t.

Conditions:
- G1: {i+f(i)} = [m+2, m+1+t].
- G2: {e−g(e)} = [m+1−t, m], and 2g(e) < m+1+t+e for every e.
- G3: {i+σ(i)} = (m+1−t) + ([1,2m+1] \ P).

Claim: under G1–G3 the legs form a valid block with k = 2m+1+t.

Proof.
- Outer labels: {m+i} ∪ {m+t+i} ∪ (w0+P) = [m+1, 3m+1] ∪ (w0+P).
- d = outer:
  - {m+g(e)} = [m+1, m+t], because g is a bijection onto [1,t];
  - {m+t+σ(i)} = [m+t+1, 3m+1];
  - {w0+f(i)} = w0+P, because f is a bijection onto P.
- The inner labels must fill the rest of [m+1, m+2k] = [m+1, 5m+2+2t], which is D ∪ (w0 + ([1, 2m+1+t] \ P)) with D = [3m+2, w0].
  - (W) inners are 2m+1+t + (e−g(e)), which by G2 is exactly D.
  - (B) inners are w0 + m + (i+f(i)), which by G1 is exactly w0 + [2m+2, 2m+1+t].
  - (C) inners are w0 + (i+σ(i)) − (m+1−t), which by G3 is exactly w0 + ([1,2m+1] \ P).
  - These three sets are disjoint and their union is that complement, since P ⊂ [1,2m+1].
- Order d < u:
  - (B): w0+f < w0+m+i+f holds.
  - (C): m+t+σ < 2m+2t+i+σ holds.
  - (W): m+g < 2m+1+t+e−g is the second clause of G2. ∎

DUALITY (Proved)
(a) Lower frame, 1 <= s <= m+1, k = 2m+1+s.
- Choices:
  - t = s;
  - P = comb {m+2−t, m+4−t, …, m+t};
  - f(i) = m+t+2−2i;
  - g(m−t+2j) = j;
  - core = σ, a solution of CP(m,s).
- G1: f is a bijection onto P, and i+f(i) = m+t+2−i runs over [m+2, m+1+t].
- G2: e−g = m−t+j runs over [m+1−t, m]. The order clause reads 2j < 2m+1+2j, which always holds.
- G3: with n = 2m+1−s and c = 2m+2−s:
  - (m+1−t) + [1,2m+1] = [c−m, c+m];
  - (m+1−t) + comb = {c−s+1, …, c+s−1}.
  - So G3 is exactly CP(m,s).

(b) Upper frame, 0 <= s <= m, k = 4m+2−s.
- Choices:
  - a = m−s and t = m+1+a = n;
  - P_up = [1,a] ∪ {a+1, a+3, …, 2m+1−a} ∪ [2m+2−a, 2m+1], which has |P_up| = t;
  - core = identity on [1,s];
  - g(j+σ(j)−a−1) = j;
  - f(i) = σ(t+1−i) − i + m + 1.
- CP(m,s) shifted by −(a+1) reads {j+σ(j)−a−1} = [1,2m+1] \ {a+2, a+4, …, 2m−a} = P_up. So g is a bijection P_up → [1,t].
- G2:
  - e−g = σ(j)−a−1 runs over [−a, m] = [m+1−t, m];
  - the order clause reduces to j < 2m+1+σ(j), which always holds since j <= t <= 2m+1.
- G1: put j = t+1−i. Then f = σ(j)+j−a−1 ∈ P_up, which is bijective, and i+f(i) = σ(j)+m+1 runs over [m+2, m+1+t].
- G3 with the identity core: {2i : i <= s} = −a + {a+2, …, 2m−a} holds.

(c) Coverage: (a) gives k ∈ [2m+2, 3m+2] and (b) gives k ∈ [3m+2, 4m+2]. ∎

EXPLICIT CP SOLUTIONS (all Proved by bookkeeping; code in cpfam.py)
- **s=0, rotation.** σ(i) = i+h+1 for i <= h, and i−h for i >= h+1.
  - Sums: odds h+3..3h+1 and evens h+2..3h+2 (by parity of h). Together they are all of [h+2, 3h+2].
  - Images: [h+2, 2h+1] ∪ [1, h+1].
- **s = h, h+1, identity.** The target is exactly {2i}.
- **Lemma B (boustrophedon).** Let x_0 < … < x_{L−1} be a progression with difference r and L >= 3. Take the single cycle that goes up along the even indices (x_{2j} → x_{2j+2}), turns at the top, and comes down along the odd indices (x_{2j+1} → x_{2j−1}, then x_1 → x_0).
  - Sums: x_{2j}+x_{2j+2} = 2x_{2j+1} and x_{2j+1}+x_{2j−1} = 2x_{2j}.
  - The bottom turn gives 2x_0+r and the top turn gives 2x_{L−1}−r.
  - Total: {2x_1, …, 2x_{L−2}, 2x_0+r, 2x_{L−1}−r}.
- **s = h−1.** Apply Lemma B on [1,n] with r=1. Sums: 3, 4, 6, …, 2n−2, 2n−1, which is the target for q=2.
- **BQ.** Setup: Q = ⌊q/2⌋, r = q if q is odd and q−1 if q is even. Require n−Q ≡ 0 mod r and n−Q >= 2r.
  - Construction: zigzag on each class a, a+r, …, n−Q+a for a = 1..Q, and identity elsewhere. The classes are disjoint because Q < r.
  - Even sums: 2x for x ∈ [Q+1, n−Q], which equals the evens in [q+1, 2n+1−q].
  - Low odd sums: {2a+r} = the odds in [q+1, 2q].
  - High odd sums: {2(n−Q+a)−r} = the odds in [2n+2−2q, 2n+1−q].
  - BQ covers every s >= h−1, plus sparse points. It is the only identity-plus-zigzag design with one common difference r. Proved: the matching of low ends a to high ends b needs a+b ≡ n+1 (mod r) with a, b ∈ [1,Q] and 2Q < r+1, which forces b = Q+1−a, i.e. n−Q ≡ 0 mod r.
- **s=1, h even, p = h/2, n = 4p.** Target [2p+1, 6p+1] \ {4p+1}.

  | i range | σ(i) | sums |
  |---|---|---|
  | [1, p] | i+2p | evens 2p+2..4p |
  | p+1 | p | 2p+1 |
  | [p+2, 2p+1] | i+2p−1 | odds 4p+3..6p+1 |
  | [2p+2, 3p] | i−2p−1 | odds 2p+3..4p−1 |
  | [3p+1, 4p] | i−2p | evens 4p+2..6p |

  The images tile [1, 4p].
- **s=1, h odd, p = (h−1)/2, n = 4p+2.** Target [2p+2, 6p+4] \ {4p+3}.

  | i range | σ(i) | sums |
  |---|---|---|
  | [1, p] | i+2p+1 | odds 2p+3..4p+1 |
  | p+1 | p+1 | 2p+2 |
  | [p+2, 2p+2] | i+2p | evens 4p+4..6p+4 |
  | [2p+3, 3p+2] | i−2p−2 | evens 2p+4..4p+2 |
  | [3p+3, 4p+2] | i−2p−1 | odds 4p+5..6p+3 |

  The images tile [1, 4p+2].
- **s=2, h even >= 4, p = h/2, n = 4p−1.** Target [2p, 6p] \ {4p−1, 4p+1}.

  | i range | σ(i) | sums |
  |---|---|---|
  | [1, p−2] | i+2p+1 | odds 2p+3..4p−3 |
  | p−1 | p+2 | 2p+1 |
  | p, p+1 | fixed | 2p, 2p+2 |
  | [p+2, 2p+1] | i+2p−2 | evens 4p+2..6p |
  | 2p+2 | 2p+1 | 4p+3 |
  | [2p+3, 3p+1] | i−2p−2 | evens 2p+4..4p |
  | [3p+2, 4p−1] | i−2p+1 | odds 4p+5..6p−1 |

  The images tile [1, 4p−1].
- **s=2, h odd >= 7, p = (h−1)/2, n = 4p+1.** Target [2p+1, 6p+3] \ {4p+1, 4p+3}.

  | i range | σ(i) | sums |
  |---|---|---|
  | [1, p] | i+2p+4 | evens 2p+6..4p+4 |
  | [p+1, p+3] | i−1 | 2p+1, 2p+3, 2p+5 |
  | [p+4, p+5] | i−6 | 2p+2, 2p+4 |
  | [p+6, 2p+2] | i+2p−1 | odds 4p+11..6p+3 |
  | [2p+3, 2p+5] | i−1 | 4p+5, 4p+7, 4p+9 |
  | [2p+6, 3p+2] | i−2p−5 | odds 2p+7..4p−1 |
  | [3p+3, 4p+1] | i−2p | evens 4p+6..6p+2 |

  The images tile [1, 4p+1].
- **Code checks** (cpfam.py, h <= 300): rot, ident and s1 have 0 failures; s2 fails exactly for h = 1, 2, 3, 5, as the proof predicts. For h <= 3, s=2 is the identity or the boustrophedon. For h = 5, s=2 has only a solver solution.

CHECKS (all from the definition, with two checkers)
- famcheck.py (log famcheck_60.log, 20 KB): every explicit family pushed through unified.blocks_from_cp and checked by check.py and replay for all m <= 60. No failures. The explicit lines alone fill the band for m ∈ {1,2,3,4,7}.
- cpobs.py (log cpobs_1_60.log): Observation, full band 2m+2..4m+2 for every m <= 60, as stated in RESULT 3.
- unified.py main: the same, using a translation-continuity solver, for m <= 10.

DEAD ENDS (kept)
1. Run-frame and triomino parametric searches (param*.py, runparam*.py, sweep2.sh): every SSS..SDDD run shape gives None for k = 2m+3.
2. Cyclic-shift segment tilings (seg.py): the 3-segment pattern for P = m+2 exists only for m ≡ 2 mod 3. P = 3m+1 has a 2-segment family, recorded in seg.py.
3. XY cores (xyz.py, xyz2.py): no solutions for k = 2m+3.
4. Arm/φ cross matching (phi.py): infeasible on every instance tried.
5. Core identity plus annulus rotation (annulus.py): no hits.
6. Translation-only CP for small q (s near h−2..h−5): the number of pieces grows with h. For q = 3 the solver uses period-4 chains with ±2q jumps.
   - Sum-imbalance lemma (Proved): with identity in the middle, no bounded end patch solves q = 3, because the end sum mismatch is 3.
   - The runcpk and runcp subcone searches (R = 8, 2D) returned nothing before timing out.
7. Hole insertion (C1) (Proved impossible for the window): it always gives k_total >= 2k+2m+1 >= 6m+3, so it cannot reach 4m+3..6m+2.
   - Reason: a split at T needs T >= m + k/2, because each leg has exactly one summand <= T and each small label is a summand at most twice.
   - The frame blocks have no splits except k = 4m+2 at 3m+1.
8. Upper-frame G1 with 4 general affine pieces (runupper.py): None. This was superseded by duality, which makes G1 equal to CP.

FILES (all in /home/user/graceful/src/attack2/explore/topblock3/; no binaries, __pycache__ removed, logs 3 KB and 20 KB)
- **Key files:**
  - unified.py: frame, lower, upper, blocks_from_cp; the duality.
  - cpfam.py: explicit CP families and their h <= 300 check.
  - boust.py: Lemma B and BQ.
  - famcheck.py and famcheck_60.log: explicit blocks, m <= 60.
  - cpobs.py and cpobs_1_60.log: the Observation, m <= 60.
  - frame.py: cp_target, is_cp.
  - gframe.py, gmix.py, upper.py: frame conditions G1–G3.
  - corecp.py.
- **Exploration and dead-end files:**
  - trifree.py, seg.py, param.py, param2.py, param3.py, runparam.py, runparam2.py, runparam3.py, sweep2.sh
  - smooth2.py, xyz.py, xyz2.py
  - enumall.py (m=3, k=9 has 368 blocks; m=4, k=11 has 2932)
  - sumperm.py, sumperm2.py, cpline.py, cpparam.py, runcp.py, runcpk.py, pmatch.py, runupper.py
  - phi.py, annulus.py, obs.py, splits.py

NOTE: The topblock3 directory is already tracked in git (an earlier commit by the parent). cpobs_1_60.log now shows as modified (it holds the completed run), and cpfam.py, famcheck.py and famcheck_60.log are already in the index. I made no commits. I did not touch README.md, CLAUDE.md, INTUITION.md, LOG.md or topblock2.

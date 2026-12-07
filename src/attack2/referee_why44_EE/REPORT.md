<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report (EE) on Theorem W: (L,2,1) has no valid deal exactly on the stated residue set

**Verdict.** I found no mathematical gap. Every step of the proof can be completed, and I filled each missing step myself (below). Two things stop it being "Proved" yet:
- **The written text is a sketch in part (a).** The mirror case, Claim K and the three D = 2 sub-cases are one-liners, and the constants contradict each other: the sub-cases need a, b ≤ 65 to be ruled out, but Claim K at m ≥ 520 only gives K = 60 (8·65 + 40 = 560).
- **Part (b) rests on `mstar.py`, which is not a valid argument as written** (its list of sign tests is incomplete). My own certificate replaces it: the true threshold is m > 288. That is below the author's 330, so the conclusion stands.

**Recommended status once the write-up is completed:** Theorem W is proved modulo listed finite computations: exhaustive deal search for 33 ≤ L ≤ about 560, and a symbolic case check. Not "Proved" as the text now stands.

Code is in `/home/user/graceful/src/attack2/referee_why44_EE/`: `exh.cpp`, `cert.py`, `rows.py`. Binaries went to /tmp; there is no `__pycache__`, and I edited no other file.

---

### 1. Part (a): the alternation theorem

**Window lemma: follows.**
- The k−1 earlier lengths are exactly the lengths above D that are not in S, which gives the count s.
- |Lo| − |Hi| ∈ {0,1} gives lo + hi − m = s_low − s_high + {0,1}, which is in [−3,4].
- The shadows of the holes inside W are 1..D−1, so the outside holes cast exactly S∩(D,m].

**First turn: follows.** q ± d_{k+2} < lo is right. "Ends by step k+3 ⇒ D ≤ 5" follows by counting the interior labels.

**Case D ≥ 12, turn from lo: follows after decoding.** The notation g₁, g₂ is undefined in the text. My reconstruction:
- Let u₀, u₁, u₂, u₃ be the numbers of S-lengths skipped between D, d_{k+1}, …, d_{k+4}. Since f = 2 and s ≥ 2, Σu ≤ 3 − s ≤ 1.
- Then r = lo − 1 − u₁ and y = hi − 4 − (u₀ + 2u₁ + u₂).
- Going up from y passes hi when D ≥ 12; this is exactly where 12 comes from.
- Going down lands on lo − u₁ + u₃, which must be > lo. So u₃ = 1 and u₁ = 0, hence s = 2 and t = 0.
- After that, D+1 = shadow(lo−1) is a or b, so lo = D and q = 1, then p₁ = hi and k = 2, so D − 1 = 2. Contradiction. Every step checks.

**Mirror case (turn at hi): only sketched, but true.** The stated inequalities "5D < m+11, 3D ≥ m−3" are not derived anywhere. Direct reconstruction:
- Here k is odd and both outside holes lie above hi, so lo + hi = m − 2.
- shadow(hi+1) = D+1 forces lo ≤ D.
- q = hi + D − 1 is a high hole facing x_{lo+3−D} = lo+3−D, so its shadow is 3D − 4.
- 3D − 4 must lie inside W, so lo > 2D − 4, which gives D < 4. Contradiction, for every m.

**Case D ≤ 11: sketched, with inconsistent constants, but completable.**
- *Shadow bound.* Every free label lies within 2D of W (there are at most two outside positions and every step is < D). The shadow formula with |lo+hi−m| ≤ 4 then gives shadow ≤ 5D+2 ≤ 57. The report says 5D+1 ≤ 56; the difference is harmless.
- *Claim K, my proof.*
  - If a ≤ K, a is a low hole with shadow ≥ m − 2K − 1, so its shadow is b or e.
  - (i) shadow(a) = b: b is high with shadow ≥ m − 4K − 4, so that shadow must be e. Then c = b − e ≤ 4K + 4 < lo, so a, b, c and q are four outside holes.
  - (ii) shadow(a) = e: then shadow(b) = b, so c = b − e ≤ 2K + 1, again four outside holes.
  - If b ≤ K: shadow(b) = a, so a is high, and shadow(a) ≥ m − 4K − 4 must be b or e, both ≤ K.
  - This works for m ≥ 8K + 24. With K = 57 that is m ≥ 480.
- *Rest of the case.* shadow(q) = e, so f = 1 and the walk ends at q, so D = 5 − s:
  - D = 4: e < D, contradiction.
  - D = 3: a or b ≤ 2, contradicts Claim K.
  - D = 2: e = 3 and the single interior label is a, b or c.
    - If it is b or c, the partner is within 3 of W, so a = its shadow ≤ 12, contradicting Claim K.
    - If it is a (≈ m/2), the shadow equations put b and c about m/12 or m/8 apart, which is impossible since |b − c| = 3, once m is above a few hundred.
- *Corrected statement.* The hand proof covers m ≥ 480 with my constants, or m ≥ 560 with the report's. The report's "m ≥ 520" is not consistent with its own "≤ 65".

**Computer range for alternation.** The repo only documents alldeals = spiral21 for L ≤ 829 (§3(b)). The "33 ≤ L ≤ 1000" in §3(a) is not backed by any file. L ≤ 829 is enough, since it is above 557.

**My independent check.** `exh.cpp` enumerates the short legs first, then does a DFS on the long leg; it is a different method from alldeals. For 3 ≤ L ≤ 200:
- There are exactly 58 non-alternating deals, the last at L = 32, all turning at D ≤ 7. There are none for 33 ≤ L ≤ 200.
- The L with no deal are 44, 59, 89, 125, 149, 185, 194, which is exactly the formula.
- I tried one exhaustive run at L = 1034 and stopped it unfinished after 46 CPU-minutes, so there is no result there.

### 2. Part (b): classification of spiral deals

**Bounded-defect lemma: proved.** The one-line proof can be written out:
- Low hole: the j-th largest element of X is f = m+1−j−#(holes>f), which gives δ = 1 + #(holes<h) − #(holes>f) ∈ [−1,3].
- High hole: symmetric, δ ∈ [−2,2].
- Core hole: 2h − m ∈ [−2,3], tighter than the report's |2h−m| ≤ 5 and inside spiral21's box of [−6,18]. Its shadow is ≤ 3.
- "Alternating ⟺ spiral" also holds: decreasing alternating lengths give nested positions.

**`mstar.py` is not a proof.** Its list of sign tests leaves out two things:
- comparisons of a shadow with a length when the candidate's real sides differ from the sides its system assumed;
- the dependence of |Lo| on the parity of m.

So the per-candidate period is lcm(det, 2), up to 54, not det.

**My certificate replaces it.** `cert.py` builds all 324 systems and the full defect box: 170,923 distinct (P,Q), with |det| ∈ {1,…,15,18,21,27} and none singular. For every integral residue class of m mod lcm(den, 2), it runs the Spiral-Lemma deal test symbolically in m, recording every place where two affine forms cross. Results:
- **For every candidate, alive or dead, the status is constant for all m > 288 in its class** (the worst crossing is 288). This is below the report's m* = 330, so the report's claim is true even though its tool is not sound.
- **Exactly 22 (P,Q) survive, in 44 classes, and they are identical to `typetable.TYPES`.**
- **The union of those classes has period 90090 in m. Checked over one full period beyond 288, it equals the complement of the Theorem W set, with 0 mismatches.**

**On the search to L = 20000.** It is not what the proof rests on, and it does not cover a full period of the union (90090). That gap is closed by the residue comparison above. What the proof actually needs below the threshold is a direct check for m ≤ 288. My concrete run over all candidates for m = 36..400 matches the formula exactly.

**Proved versus computed:**
- *Proved:* the bounded-defect lemma, the reduction to finitely many candidates, and eventual periodicity.
- *Computed, exact and finite:* the symbolic path certificate (threshold 288), the period comparison, and the small-m spiral search.

### 3. Part (c): the existence rows

**Hand algebra for general p** (holes, sides, facing labels, shadows):
- **≡1 (7)**, m = 7p+4, holes {7p+4, 3p+2, 2p+1}:
  - 7p+4 lies above everything, faces 0, shadow m = a.
  - 3p+2 is low with j = 3p+1, faces 4p+3, shadow p+1 = e.
  - 2p+1 is low, faces 5p+3, shadow 3p+2 = b.
  - The faced labels are in Hi because 3p+1 ≤ ⌊(7p+2)/2⌋.
- **≡2 (9)**, m = 9p+5, p ≥ 1:
  - Lo lies inside [0, 5p+1], so all three holes are high.
  - a = 5p+2 has 4p+1 labels above it, faces 4p+1, shadow p+1 = e.
  - b = 7p+3 has 2p+1 above, faces 2p+1, shadow 5p+2 = a.
  - c = 8p+4 has p+1 above, faces p+1, shadow 7p+3 = b.
- **≡5 (11)**, m = 11p+8, p ≥ 1:
  - All three holes are low, since 5p+3 < |Lo|.
  - a = 3p+2 faces 8p+7, shadow 5p+5 = b.
  - b = 5p+5 has j = 5p+3, faces 6p+6, shadow p+1 = e.
  - c = 4p+4 has j = 4p+3, faces 7p+6, shadow 3p+2 = a.
  - At p = 0, b and c are core holes, and the deal is still valid.
- All of these match the table.

**By code from the definition** (`rows.py`; it builds the spiral long leg and checks labels, lengths and monotonicity directly, without the Spiral Lemma):
- All 12 rows are valid for every p in range up to p = 500.
- Every L in 3..1450 outside the failing set is covered by some row, and no row hits a predicted failure.

**General p by symbolic check.** `cert.py` also shows every one of the 22 types is a deal for all m in its class beyond m ≤ 34.

### 4. What may be called what

- **Proved:**
  - the window lemma;
  - Case D ≥ 12, both directions (the mirror only after my reconstruction is written in);
  - the bounded-defect lemma;
  - all 12 existence rows for general p (A–E already refereed; F, G and I(≡5 mod 11) checked here by hand; the rest by the author's algebra plus my symbolic check);
  - the residue arithmetic: failing set ≡ 5, 14, 35, 44 (mod 45) etc., 2112 per 45045, density 64/1365.
- **Proved modulo listed finite computations, once the D ≤ 11 case is written out:**
  - Theorem W, the alternation theorem and the spiral classification.
  - The computations are: (i) exhaustive deal search for 33 ≤ L ≤ 557 (alldeals to 829; mine to 200); (ii) the symbolic certificate in `cert.py` (threshold m > 288, 22 types, period-90090 comparison); (iii) the spiral search for m ≤ 288.
- **Observation:** the "L ≤ 1000" exhaustive failure list (44 values), and alternation for 830 ≤ L ≤ 1000, which is not documented.
- **Requested fixes before promotion:**
  - write out the mirror case, Claim K with constants, and the three D = 2 sub-cases;
  - replace "m ≥ 520" by a consistent threshold (480 with K = 57 from 5D+2);
  - replace `mstar.py` with a complete argument or with `cert.py`;
  - correct "computer for 33 ≤ L ≤ 1000" to the range actually documented (≤ 829);
  - in §2, read "period det" as lcm(det, 2), because of parity.

Files:
- `/home/user/graceful/src/attack2/referee_why44_EE/exh.cpp`
- `/home/user/graceful/src/attack2/referee_why44_EE/cert.py`
- `/home/user/graceful/src/attack2/referee_why44_EE/rows.py`

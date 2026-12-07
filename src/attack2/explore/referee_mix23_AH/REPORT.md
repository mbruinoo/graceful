<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report AH on `src/attack2/explore/mix23/REPORT.md`

I found no gap in M1 or M2. M3 has one small gap, at offset m = 0, which is easy to repair (below). My own program confirms every number I re-derived.

### (M1) Rot3, §2: no gap
I redid every computation by hand.

- **Parameters.** p = 4n−2m−1, q = 2m+1−2n, and p + q = 2n.
- **p ≥ 1.** 7n ≥ 6m+3 gives n ≥ (2m+1)/3, so 4n ≥ 2m+2 for m ≥ 1. Also p − n = 3n−2m−1 > 0.
- **Lemma R.** Correct.
- **Lemma S.**
  - **Odd n = 2h+1:** CP(h,0) has sums exactly [h+2, 3h+2].
  - **Even n = 2h:** CP(h,1) has size 2h+1−1 = 2h = n, and its target is [c−h, c+h] minus {c} with c = 2h+1. That is [h+1, 3h+1] minus {2h+1}, as cited.
  - The five-piece tables in `topblock3/REPORT.md` match this:
    - h even, p = h/2: [2p+1, 6p+1] minus {4p+1}.
    - h odd, p = (h−1)/2: [2p+2, 6p+4] minus {4p+3}.
    - These tables also work for h = 1 (p = 0).
  - **What the proof needs:** only that π is a bijection with distinct sums lying in [s₋, s₊]. Here s₊ = ⌊3n/2⌋+1, and s₋ = h+2 (n odd) or h+1 (n even).
- **V ⊆ [1,p].**
  - Lower end: s₋ ≥ 3m+3−3n. For n odd this is 7n ≥ 6m+3. For n even it is 7n ≥ 6m+4, which is the same condition by parity.
  - Upper end: s₊ ≤ n+m+1 ⇔ ⌊n/2⌋ ≤ m. This holds.
- **Labels.** ρ maps onto [5n−p+1, 5n] and ρ₃ onto [3n+1, 3n+q], with 3n+q = 5n−p. The tips are [2n+1, 3n]. So the ranks used are exactly [1, 5n].
- **Differences.**
  - (a) = (5n−p) ± (p−1)/2 = [3m−n+2, 3n+m].
  - (b) = (2m+1−n) ± (m−n) = [m+1, 3m+1−2n].
  - (c) = [3m−2n+2, 3m−n+1].
  - Their sizes are q, n, p. Taken in the order (b), (c), (a) they are consecutive, so they tile [m+1, m+3n].
  - The first lengths are [m+3n+1, m+5n].
  - All differences are positive: ρ(x) > p ≥ x, and every tip is above p because p ≤ 2n.
- **Decreasing lengths.** n+2m+2 > 3n ⇔ n ≤ m.
- **Sharpness.** With E = O = n we get N = 5n and N−k = 3n. The coin bound becomes 6mn ≤ 3n(2n−1) + n², which is 7n ≥ 6m+3.
  - At equality n is odd and μ = (n+1)/2, so V = [1, n].
- **Corollary.** ⌈(6m+3)/7⌉ ≤ m ⇔ m ≥ 3, so k ≤ 2m < 2m+1.
  - For m = 1 and m = 2 no n is admissible. The statement "for every m ≥ 1" is therefore empty there; saying "m ≥ 3" would be clearer.

### (M2) The lift, §3: no gap
- **Bookkeeping.** E = E'+p, so E−m = E'−m'. The frame gives O' ≤ k'−m', so a = k'−m' ≥ 0. p = 2R'−1 ≥ R' ≥ 1.
- **First labels.** They tile [R+1, R+k] because k'+c = k−p.
- **New valleys** occupy [k'−m'+1, k'+R'], and k'+R' ≤ k.
  - The part [k'−m'+1, k'] holds inner sources that are not inner valleys, since inner valleys are ≤ k'−m'. These sources were tips of length-2 legs. Each keeps its first label and its σ−x length (counted under "inner"), and gains a third edge (counted under the odd comb).
  - The part [k'+1, k'+R'] holds rotation sources.
- **Tips.** The inner tips move to [R−O'+1, R] and the new tips go to [k+1, k+c] = [k+1, R−O']. So the tips are exactly [k+1, R].
- **Differences.**
  - Inner: [m+2c+1, m'+R], using R−R' = p+2c and m = m'+p.
  - Rotation: [R+m'+1, R+m], using (p−1)/2 = R'−1.
  - Reversal: R'+3c+1−2j, which is the even comb {m+2, …, m+2c}.
  - New valleys: (m+c)+c+1−2i, which is the odd comb {m+1, …, m+2c−1}.
  - These are consecutive and tile [m+1, m+R].
- **Decreasing lengths.** σ ≥ R+1 > R ≥ t.
- **Frame kept.** The largest valley is a+c = k'+R' = k−m.
- **Wording.** "Roles inside [1,k] are free" is informal. The precise point is the sentence above about the sources that become valleys.

### (M3) §4: one gap at m = 0
**What checks out.**
- Put X = 4k−2Y and Y = 2m+1. Then k ≥ c(m) ⇔ X ≥ √2·Y.
- k = c(m) ⇔ X−4 < √2·Y. When X ≥ 4 this is (X−4)² < 2Y², that is D < 8X−16. The inequality is strict because 2Y² is never a square.
- I re-derived the transformation by hand from R' = 2k'−m'−v₀. It is X ↦ 3X+4Y−4v₀, Y ↦ 2X+3Y−4v₀, D ↦ D+4v₀(2X+4Y)−16v₀². The step identity is also correct.
- The term 8X+16Y−16v₀ is ≥ 0 for v₀ ≤ 2, since X ≥ 2 and Y ≥ 1.

**The gap.** The rule in §0 item 3 is stated for any frame-Φ block with k = c(m), but the step "k = c(m) ⇒ D < 8X−16" needs X ≥ 4. That fails at m = 0.
- For the base (0,0,1): X = 2, D = 2, 8X−16 = 0, so D < 8X−16 is false even though k = 1 = c(0).
- My scan finds (m, k) = (0, 1) to be the only failure of the equivalence for m < 3000.
- The other direction (D < 8X−16 ⇒ k = c(m)) holds for every X, so the lifted blocks are not affected.

**Repair.** Add "m ≥ 1" to the rule.
- For m ≥ 1, Y ≥ 3, so X ≥ √2·3 > 4.
- The two m = 0 frame blocks, (3,1,2) and (2,1), lift to (3,3,3) and (1,2,1). Both have exactly c(m) legs (checked), and the induction runs from there.
- The table already starts its induction at m ≥ 1, so the stated orbits stand.

**Table wording.**
- The bases (1,2,1) and (2,4,1) already have exactly c(m') legs (c(1) = 3, c(2) = 5), and so does (0,0,1) (c(0) = 1). "First lifted block with exactly c(m) legs" is accurate, but "itself" would also be true for those rows.
- §0 lists the sequences only from m ≥ 3. That is fine, but say so.

### Independent check
Files are in `/home/user/graceful/src/attack2/explore/referee_mix23_AH/`. I wrote everything from the written formulas and imported nothing from mix23.

- **`check.py`**, about 26 s:
  - **Lemmas.** Lemma R for every odd p < 2000. Lemma S for every n ≤ 1000, including the exact sum sets of CP(h,0) and CP(h,1).
  - **Rot3.** Built and checked from the definition (labels, lengths, decreasing lengths, E = O = n) for every 1 ≤ m ≤ 300 and every admissible n: **6,493 blocks, all pass**.
  - **c(m) offsets.** 2⌈(6m+3)/7⌉ equals c(m) at exactly the 44 offsets stated, the largest being 136, and is never more than 3 above c(m).
  - **Sharpness and corollary.** The coin bound at E = O = n is equivalent to 7n ≥ 6m+3 for all m, n < 400. ⌈(6m+3)/7⌉ ≤ m for 3 ≤ m < 10⁵.
  - **The four bases.** Each is checked and in frame. Each orbit is lifted up to m ≈ 8·10⁵: every lift is checked from the definition, is in frame, keeps v₀, and has exactly c(m) legs. The sequences match the report: 3, 20, 119, 696, 4059, …; 8, 49, 288, 1681, …; 13, 78, 457, 2666, …; 18, 107, 626, 3651, ….
  - **Algebra.** The (X, Y, D) identities hold on 20,000 random triples. The c(m) equivalence fails only at (m, k) = (0, 1).
- **`extra.py`.** The m = 0 leg (2,1) lifts to (1,2,1), (8,9,6), (49,50,35), (288,289,204), all with k = c(m). Only one Rot3 block with m ≤ 60 is in frame Φ: (m, n) = (3, 3), the only one with n = m. Its two lifts pass the check.
- **`extra2.py`.** It reads only the data in `mix23/framescan_opt.out`. All 89 stored frame-Φ blocks pass the check and are in frame. I lifted each three times: 267 lifted blocks, all valid and in frame, v₀ kept. c(m) was preserved in all 171 cases where it applies.

### Wording corrections
1. §0 items 1–3 say "Proved … not yet refereed". Per CLAUDE.md, "Proved" needs two referees. Once the second referee agrees, cite the referees and drop that clause.
2. §2 step 4: the first length is m + A when A is a rank, so write the lengths as "m+A, A−v, t−v".
3. §2: "for every m ≥ 1" is empty for m = 1, 2. State the theorem for m ≥ 3, or note that this is automatic.
4. §2: "holds since n ≤ 2m" should read "since ⌊n/2⌋ ≤ m" (n ≤ m is more than enough).
5. §4: add the hypothesis m ≥ 1 (equivalently X ≥ 4) to the rule, and add the m = 0 remark from the repair above.

Nothing was committed. There are no binaries or `__pycache__` in the referee folder.

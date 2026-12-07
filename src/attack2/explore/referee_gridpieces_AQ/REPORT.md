<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee AQ: gridpieces REPORT, items 1–3

## Verdicts
**(A) No gap in the mathematics. I filled in two presentation steps.** The (L,2,2,2) rule gives a valid deal for every L ≥ 1. My hand argument covers every L except L = 2, and I checked L = 2 by hand.

**(B) The statement is under-specified as written, but true. I repaired it.** Below is a precise statement with a full proof. The report's "q ≥ k" is correct, but only because the core puzzle bounds the hole offsets, and the report never shows that bound.

**(C) No gap. The bound is better than the report claims.** For odd k ≥ 3 the odd-k rule is valid by hand for every L ≥ (k−1)/2 in the class L+k ≡ 1 (mod 3). Theorem 15.1 (Proved in the README) covers L ≤ (k−1)/2. So the "band covered only by the check for k ≤ 41" is empty.

**(D)** My programs, written from the definitions, agree with every claim. They also show that (k−1)/2 is exactly the smallest L at which the odd rule works.

The Spiral Lemma is marked **Proved** in README §13 (line 830). Its hypotheses are: X ⊂ {0..m} contains 0, and the leg is x₀, x_N, x₁, x_{N−1}, … . Lo is the lower ⌈(N+1)/2⌉ elements of X and Hi is the rest. A hole above min Hi with j elements of Hi above it faces x_j.

## (A) The (L,2,2,2) rule
**Long leg.** It is defined precisely, by reference: "spiral" is the Spiral Lemma's sequence over X = {0..m} minus the six short labels, and `spiral.py` builds the same sequence. Fine.

**Shadows and second lengths.** I recomputed all three classes by hand and they are correct:
- m = 3p: shadows p+3, p, p−1; second lengths p, p−1, p+3.
- m = 3p+1: shadows p+2, p+1, p; second lengths p+1, p, p+2.
- m = 3p+2: shadows p+3, p+2, p−1; second lengths p−1, p+3, p+2.

The L = 21 grid example (holes 18, 16, 15; shadows 12, 9, 8) is also correct.

**Gap 1, supplied: the lemma's conditions.** The report says "from the inequalities for p ≥ 6", but the inequalities are not written. Here they are.
- Write each class as a Tops instance with k = 3 and M = m−3 = 3q+ρ, where q = p−1:
  - m = 3p: G = {0, 2, −1}, ρ = 0.
  - m = 3p+1: G = {0, 1, 2}, ρ = 1.
  - m = 3p+2: G = {0, 2, 3}, ρ = 2.
- Conditions (a) and (b) of the Tops Lemma below then reduce to:
  - m = 3p: p ≥ 3, i.e. L ≥ 3.
  - m = 3p+1: p ≥ 2, i.e. L ≥ 1.
  - m = 3p+2: p ≥ 3, i.e. L ≥ 5.
- So the hand argument covers every L except L = 2.
- L = 2 by hand (m = 8): the short legs are 0→6→5, 0→7→2 and 0→8→4, and the long leg is 0→3→1. The lengths are 6,1 / 7,5 / 8,4 / 3,2: each of 1..8 once, and each leg decreasing. Valid. (Hole 2 lies between max Lo and min Hi there, so the general formula does not apply, but the deal is valid.)
- So "p ≥ 6" can be replaced by the explicit bounds above, and the finite program check is not needed.

**Gap 2, supplied: strict decrease along the long leg.** §2 never says it. It follows from the Spiral Lemma's proof:
- The aᵢ increase, the bⱼ decrease, and every element of Hi is above every element of Lo.
- So bⱼ − aⱼ₋₁ > bⱼ − aⱼ > bⱼ₊₁ − aⱼ > 0.
- The short legs need m−t > m−t−c, which holds because c > 0.

**Proof of the whole rule.** By the Spiral Lemma, the spiral uses the lengths {1..m} minus the six shadows. The six short-leg lengths are exactly those shadows: the top first lengths equal their own labels, and the second lengths match as listed above. So every length 1..m appears once. Labels 1..m appear once by construction.

**Status.** With these two pieces it is a complete argument. It still needs a second referee before it can be called **Proved**.

## (B) The Tops Lemma, stated precisely
**Statement.** Let:
- k ≥ 1, q ≥ 1, ρ ∈ {0,1,2};
- M = 3q+ρ, m = M+k, L = M−k ≥ 1;
- G a set of k distinct integers, and t : G → {0..k−1} a bijection;
- r(g) = #{h ∈ G : h > g}.

Assume:
- **(core)** the multisets {g + t(g)} and {2ρ + k − 2g − r(g)} are equal;
- **(range)** (a) q ≥ max G − ρ, and (b) q ≥ ρ − k + 3 − 2·min G.

Then the following is a valid deal of (L, 2^k):
- the k short legs 0 → m−t(g) → 2q+g, for g ∈ G;
- the long leg spiralling over X = {0..m} minus the 2k short labels.

**Proof.**
1. **Labels.** By (a), every hole c = 2q+g satisfies c ≤ M < m−k+1. So the holes lie below the tops, and |X| = L+1.
2. **Top holes.** They are above everything, so they face 0, and each shadow is the label itself, which is that leg's first length.
3. **Ordinary holes face x_j.** |Lo| = ⌈(L+1)/2⌉. Condition (b) is equivalent to ⌈(L+1)/2⌉ < c_min = 2q + min G. Hence:
   - Lo = {0, …, |Lo|−1};
   - min Hi = |Lo|, and every hole is above it;
   - j = #(Hi above c) ≤ |Hi| − 1 ≤ |Lo| − 1 < c_min, so x_j = j.

   The report's separate condition "no hole ≤ j" is therefore implied by (b), not an extra hypothesis.
4. **Shadows.** j = (m−c) − k − r(c) = M − c − r(c). So the shadow of c is 2c − M + r(c) = q + 2g − ρ + r(g).
5. **Second lengths.** The second length of the leg through c is m − t − c = q + ρ + k − t(g) − g.
6. **Matching.** Second lengths and shadows agree as multisets exactly when (core) holds.
7. **Conclusion.** The Spiral Lemma gives every length once. Strict decrease holds as in (A). ∎

**Why "q ≥ k" suffices.** This is the missing step in the report. Comparing the largest and smallest elements of the two sides of (core) gives, with a = max G and b = min G:
- a + 2b ≤ 2ρ + 1;
- a + 2b ≥ 2ρ + 2 − k;
- 2ρ + 1 ≤ 2a + b ≤ 2ρ + k.

From these, max G ≤ (2ρ + 3k − 2)/3, and min G ≥ ⌈(2ρ + 4 − 3k)/3⌉. Then:
- (a) needs q ≥ max G − ρ, which is less than k.
- (b) needs q ≥ ρ − k + 3 − 2·min G, which is at most k−1, k, k−1 for ρ = 0, 1, 2.

So q ≥ k implies (range) for every core solution, which proves the report's claim. The report does not say that (range) depends on G, so "q ≥ k" read without the core puzzle is under-specified. My version is the precise one.

**Sum obstruction.** 3·ΣG = k(2ρ+1): correct, from Σt = Σr = k(k−1)/2. It obstructs only this construction (all holes at 2q+g under (range)), not deals in general. The report's wording is consistent with that.

## (C) The odd-k rule
**Core puzzle, by hand.** Take G = {g_r = (k+1)/2 − r}, so that r(g_r) = r, and t_r = 2r mod k, which is a bijection for odd k. With ρ = 1, the right-hand side is 1 + r, so it runs over {1..k}. The left-hand side is:
- (k+1)/2 + r for r ≤ (k−1)/2, giving [(k+1)/2, k];
- r − (k−1)/2 for r ≥ (k+1)/2, giving [1, (k−1)/2].

The two pieces together are again {1..k}, so (core) holds for every odd k.

**Range, by hand.** (a) gives q ≥ (k+1)/2 − 1 = (k−1)/2, and (b) gives q ≥ 1. So for k ≥ 3 the rule is valid for every L = 3q + 1 − k ≥ (k−1)/2 in the class. L = (k−1)/2 itself lies in the class. For k = 1 the rule is valid for L ≡ 0 (mod 3), L ≥ 3.

**Combined.** Theorem 15.1 (Proved) gives (L, 2^k) for k ≥ 2L+1, i.e. L ≤ (k−1)/2. So for every odd k ≥ 3 and every L ≥ 1 with L + k ≡ 1 (mod 3), a valid deal exists, by a complete argument (unrefereed). Corrections to the report:
- "conditions hold for L ≳ 2k" should be "for L ≥ (k−1)/2".
- The band said to be covered only by the k ≤ 41 check does not exist.
- Nothing in (C) depends only on the program.

## (D) Programs
My files are in `/home/user/graceful/src/attack2/explore/referee_gridpieces_AQ/`, written from the definitions with my own checker.

**`ref.py`, the (L,2,2,2) rule.** Every L = 1..5000 gives a valid deal.

**`ref.py`, the odd rule** (odd k ≤ 25, L ≤ 600 in the class L+k ≡ 1 (mod 3)):

| k | smallest valid L | invalid L in the class |
|---|---|---|
| 1 | 3 (k=1: L ≡ 0 mod 3, L ≥ 3) | none |
| 3 | 1 | none |
| 5 | 2 | none |
| 7 | 3 | none |
| 9 | 4 | 1 |
| 11 | 5 | 2 |
| 13 | 6 | 3 |
| 15 | 7 | 1, 4 |
| 17 | 8 | 2, 5 |
| 19 | 9 | 3, 6 |
| 21 | 10 | 1, 4, 7 |
| 23 | 11 | 2, 5, 8 |
| 25 | 12 | 3, 6, 9 |

- For every k ≥ 3, the smallest valid L is exactly (k−1)/2, which is the hand bound.
- Every invalid L is below (k−1)/2, and Theorem 15.1 covers those.
- In no case did the range conditions hold while the deal failed.

**`tops_test.py`, the Tops Lemma.**
- The shadow formula held on 11,583 random instances (k ≤ 12) with (range) true, plus a second pass of 3,000 random G, with 0 mismatches.
- For every core solution with k ≤ 4 and G in a wide window, the deal is valid whenever (range) holds, and whenever q ≥ k (q < 40). The number of solutions is 1, 1, 5, 2 for k = 1, 2, 3, 4, with offset spread at most 2k−2, as the bound above predicts.

`__pycache__` is deleted, no binaries were built, and nothing was committed or edited.

## Items 4–5
Nothing in them is presented as proved:
- Item 4 calls itself "an interpretation, not a new proof".
- Item 5 and the "every L, 3 ≤ k ≤ 8" claim are labelled **Observation**, with bounds.

One small risk: the Q4 table column "covered by explicit rule" for k = 4..8 could be read as proved. It is computer-found families, and §4 correctly gives their status as Observation.

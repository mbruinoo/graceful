<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE REPORT: topblock2/REPORT.md (referee XX)

SUMMARY
I found no mathematical gap in any of the eleven items, and no counterexample to any of them. Item D's argument is correct, but one sentence is garbled and two steps are left implicit; the full reconstruction is below. There are also four wording problems:
- Lemma N says "the block is forced" when only its shape is forced.
- B3's rotation parameter is stated two ways. Both work.
- D says "recursion cannot close this band", which is broader than what D proves.
- C3 "additivity" is never stated precisely. My reading is below, and it holds.

As a side result, the D bound k ≥ 4m+3 is valid but not sharp. In every case I searched, the smallest block that contains a hole has k = 6m+5 (m ≤ 5). That is exactly where the ladder wrapper starts.

All code is my own, written from the definition. It is in src/attack2/referee_topblock_XX/: tb.py, families.py, rules.py, enum.cpp, holeR.cpp, brute.py, and output in results/. There are no binaries and no __pycache__ there. Note: the coordinator committed this directory while my runs were still going (commit ca1f6d9). Since then results/enum.txt and results/rules.txt have been completed locally but not committed.

DEFINITION USED
A block is a list of legs (u, v). It is valid when:
- the labels {u, v} are exactly [m+1, m+2k];
- the numbers {u} ∪ {|u−v|} are exactly [m+1, m+2k];
- |u−v| < u on every leg.

The exhaustive enumerator (enum.cpp) goes from the top value down. At each value w, either w is an inner label (a sum leg w = v + x) or w is an outer label whose leg is a difference leg w = u + x with x < u. The independent brute force (brute.py tries every inner set and every bijection) gives the same counts at (m,k) = (1,3..6), (2,5), (2,6) and (3,7): 2, 2, 4, 22, 6, 18, 28.

Exhaustive coverage:
- m=1: k ≤ 13
- m=2: k ≤ 13
- m=3: k ≤ 13
- m=4: 9 ≤ k ≤ 13

PER ITEM

(N) Lemma N: no gap found.
- Σ(b−a) over the pairs is at most (sum of the top k labels) − (sum of the bottom k labels) = k².
- ΣO is at least k(m+1) + k(k−1)/2.
- Together these give k ≥ 2m+1.
- At equality both bounds are tight. So O = [m+1, 3m+1], each pair has one element in each half, and the outer labels are the bottom half. Hence u > v, every leg is a sum (zigzag) leg, and I = the top half.
- Wording: "the block is forced" should say "the shape is forced". There are 2, 6 and 28 distinct blocks at (m,k) = (1,3), (2,5), (3,7).
- Exhaustive check: there are 0 blocks for every k ≤ 2m. At k = 2m+1, every block has this shape (m = 1..4).

(Z) Zigzag-only necessity: no gap found.
- Σ(u−v) = ΣO gives ΣI = 2ΣO.
- ΣI + ΣO = k(2m+2k+1), so 3ΣO = k(2m+2k+1).
- Exhaustive check: of more than 6 million blocks, none is zigzag-only with 3 ∤ k(2m+2k+1).
- Negative control: every (m,k) with 3 ∤ k(2m+2k+1) had 0 zigzag-only blocks, e.g. (1,4), (1,5), (2,7), (3,11), (4,13). Every case enumerated with 3 | k(…) had some zigzag-only blocks.

(B1–B5) Families: no gap found. I checked every family against the definition for m = 1..60 (B3 for odd m only), using my own transcription of the report's formulas. By hand, the pairs partition the interval, the differences equal the outer labels, and the order condition holds; m = 1 needs no special case in any family.
- B1: the inner labels 2o+m+1 (o ≤ 2m) and 2o−m (o > 2m) interleave to fill [3m+2, 5m+2].
- B2: the closing leg (u = 2m+2, v = 3m+3, x = m+1) satisfies m+1 < 2m+2.
- B3: the difference legs have u = 2m+2j and x = 2m+2−j < u.
  - Rotation parameter: the report says "(m+1)/2" and the addendum says r = (m−1)/2. Both work.
  - With σ(c) = c+r (mod m), the sums 2c+r split into two step-2 progressions whose union is [(m+3)/2, (3m+1)/2] for either choice.
  - Parity is necessary for this recipe. For every even m ≤ 60 and every rotation r, the recipe fails (negative control).
- B4: checked by hand. The diffs fill [3m+2, 5m+1], the sums fill [7m+3, 9m+2], and 6m+2 is the loop's inner label.
- B5: no gap found.
- Negative control: 1,971 random mutants (swapped inner/outer labels, shifted labels, exchanged outer labels) were all rejected.

(C1) Hole insertion: no gap found.
- Each equation a+b = c gets +2j on both sides or on neither.
- In a difference leg, x ≤ T is forced: x > T would make [u>T] + [x>T] = 2. So the order condition survives.
- The new split is T+2j, because [·>T+2j] after insertion equals [·>T] before it, and H's own equations all lie at or below T+2j.
- Computed splits: the ladder's are exactly {2m+1, m+2k}, B5's are {3m+1, m+2k}, and B1, B3 and B4 have only the top split. The stated splits hold for all m ≤ 60.
- The ladder wrapper's condition k ≥ 6m+5 is right: (2m+1, j) needs j ≥ 4m+3.
- Random compositions: 2,153 C1 insertions (H itself sometimes composite) were all valid, and all had split T+2j.
- Negative control: 714 of 714 insertions at a non-split T were invalid.

(C2) Ladder cap: no gap found.
- The labels tile [m+1, m+2(k+2T+2)].
- The ladder's translated part is consistent: for the closing leg, d + (T+1) = Y_{T+1}.
- The new split is 2T+1.
- Random compositions: 2,423 caps, all valid, all with split 2T+1 and k+2T+2 legs.

(C3) Anchor/triomino lemma: no gap found.
- The legs (y+p, p) and (y ± π(p), y) have outer labels A ∪ {y} and x-values {y} ∪ π(A), so these sets are equal.
- Order: y−π(p) ≥ m+P+1 > π(p). The condition π(p) ≠ p is needed only for "up" triples, and the report has it.
- The ladder (P = m+1, cyclic π) and B5 (P = 2m+1) decode exactly into anchor form for all m ≤ 40.
- I solved the tilings by exact cover for m ≤ 3 and P ≤ m+6 (cyclic and random π); all 779 resulting blocks were valid.
- The search is complete, and confirms that cyclic π has no tiling at (m,P) = (1,3) and (3,5).
- "Additivity" is never stated precisely. My reading: a tiling for (m, P1, π1) and a tiling for (m+P1, P2, π2) concatenate, after translation, into a tiling for (m, P1+P2, π1 ⊔ π2). This holds: 90 concatenations, all valid.
- Note: this gives k ≥ 6m+8, so additivity does not reach the window either.

(C4) Reduction theorem: no gap found. The induction is strong induction on k, over all m at once.
- k = 2m+1 and 2m+2 are constructed (B1, B2).
- 2m+3 ≤ k ≤ 6m+4 is assumed. That range includes 3m+2 (m odd), 4m+1 and 4m+2, which are in fact constructed, so the window could be stated minus those.
- k ≥ 6m+5 is reduced by the ladder wrapper to (2m+1, k−2m−2). There, k−2m−2 ≥ 4m+3 = 2(2m+1)+1 and k−2m−2 < k.
- No k ≤ 6m+4 is ever obtained by recursion.
- "Equivalent" is correct. The window must hold for every m, so this is not a reduction to finitely many cases; the report says so in (6).

(D) Hole obstruction: no gap in substance. One sentence is garbled and two steps are implicit, so here is the full argument.

Setup:
- H sits on [h+1, h+2j], with j ≥ 2h+1 automatically by Lemma N.
- b = h−m, B = [m+1, h], H0 = h+2j, U = (H0, m+2k].
- The remaining legs R have their labels and their numbers both equal to B ∪ U.

The easy cases:
- If b ≥ m+2, then k > j ≥ 2m+2b+1 ≥ 4m+5.
- If |U| ≥ H0+2, counting gives 2k ≥ 9m+16, so k ≥ 4m+6.
- From here on, b ≤ m+1 and |U| ≤ H0+1, so U+U exceeds the top label.

The argument:
(i) No label of B is inner. A sum leg would give u ≥ 2m+2 > h. A difference leg v = u+x with x < u ≤ h forces x ∈ B, so v ∈ [2m+2, 2m+2b−1]. That interval lies inside the hole (it needs m+b−1 ≤ 2j). This is the step the report garbles.
(ii) Each outer label v ∈ B is on a sum leg u = v+x. A difference leg is impossible because v < 2m+2. If x ∈ B, then u ∈ [2m+2, 2m+2b], inside the hole. So x ∈ U and u ∈ U.
(iii) An outer label w ∈ U has x ∉ U: a sum would exceed the top, and a difference with x < u would give w > 2x > top. So x ∈ B.
(iv) The values in B are numbers only as x-values. The legs from (ii) take their x in U. So the legs from (iii) are in bijection with B: there are b of them, R has 2b legs, and |U| = 3b.
(v) Let Y be the x-values of the B-legs, b distinct elements of U. Each y = u−v ≤ H0+3b−m−1. So 3b−m−1 ≥ b, that is b ≥ (m+1)/2. Hence k = j+2b ≥ 2m+4b+1 ≥ 4m+3.

Computational test:
- Exhaustive enumeration (enum.cpp, m ≤ 4, k ≤ 13): no block with k ≤ 4m+2 contains a top block on any proper sub-interval, at h > m or at the bottom h = m.
- R does not depend on H, so in holeR.cpp I enumerated the R-structures on B ∪ U exhaustively, for every (h, j ≥ 2h+1). For m = 1..12 there is none for any k ≤ 4m+2. This covers the full claim for m ≤ 12, not only blocks I could list.
- Positive control: the hole detector does fire. m=1, k=11 has 28 blocks with a hole at h=3, j=7, e.g. (23,3) (22,19) (21,2) (18,20) + H; m=1, k=12 has 42 and k=13 has 368.
- Bottom sub-blocks (h = m) are not covered by the claim but are harmless. The rest would be a top block at offset m+2j, which forces k ≥ 12m+6.

Observation (beyond the report): the smallest k admitting any hole is k = 6m+5 for m = 1..5 (holeR, exhaustive). It always has b = m+1 and h = 2m+1, the ladder-wrapper position. So the true threshold seems to be 6m+5, not 4m+3. I tried sum-counting to show b = m+1 and got only b ≥ (m+2)/4, so this stays an Observation.

Wording: "Recursion cannot close this band" overstates the result. D rules out every construction whose output contains a contiguous sub-interval top block, which covers C1 and the stacking. C2 is ruled out separately (k ≥ 4m+5), and C3 additivity too (k ≥ 6m+8). Other recursions, such as fattening or non-contiguous sub-blocks, are not covered by D.

NOT REFEREED
I did not referee the following: the dead-end claims in E (including E5 "Proved"), Observation (5) (the window for m ≤ 9, a CP-SAT result), Observation (6) (closure counts), or anything in the helper's code, which I did not open.

FILES (src/attack2/referee_topblock_XX/)
- tb.py: the checker, splits, families, C1, C2, C3.
- families.py: the families for m ≤ 60, splits, negative controls.
- rules.py: random C1/C2 compositions, non-split controls, C3 decoding, exact-cover tilings, additivity.
- enum.cpp: exhaustive enumeration, testing N, Z and holes.
- brute.py: independent count cross-check.
- holeR.cpp: exhaustive test of D through the R-structures.
- results/: families.txt, rules.txt, enum.txt, holeR.txt.

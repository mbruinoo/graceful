<!-- Helper hand-back, saved verbatim by the coordinator. -->

TOP BLOCKS FOR k LEGS OF LENGTH 2 AT OFFSET m — REPORT

RESULT FIRST
I did not reach the full theorem, an explicit block for every m ≥ 1 and every k ≥ 2m+1. What I did get:
(1) The "only if" half is now **Proved**: a top block at offset m with k legs of length 2 needs k ≥ 2m+1. Zigzag-only blocks need 3 | k(2m+2k+1) (**Proved**, necessity only).
(2) Five explicit families, each **Proved** (short argument below; checked by two independent checkers for all m ≤ 40):
- k = 2m+1 (rotation)
- k = 2m+2 (ladder)
- k = 3m+2 for m odd (odd-rotation core)
- k = 4m+1 (two strands)
- k = 4m+2 (sum/difference block)
(3) Three composition lemmas, all **Proved**: hole insertion at a split, which contains the ladder wrapper; the ladder cap; and an anchor/triomino reformulation for even k. Consequence, the reduction theorem (**Proved**): the full statement for all (m, k) is equivalent to the window 2m+3 ≤ k ≤ 6m+4, for every m.
(4) A negative result (**Proved**, argument below): no block with k ≤ 4m+2 contains a top block at a higher offset on a sub-interval. So no hole or wrapper recursion can ever reach 2m+3 ≤ k ≤ 4m+2. That band needs a genuinely two-parameter direct construction, and I did not find one.
(5) **Observation**: every window case exists, all m ≤ 8 and 2m+1 ≤ k ≤ 6m+4. Found by CP-SAT and each re-checked from the definition by two checkers. This extends the earlier bound (m ≤ 5, k ≤ 2m+12). The m = 9 run had not finished when I stopped.
(6) **Observation**: for m = 1, the explicit families plus the proved composition rules alone (no search, no fattening) give every k with 26 ≤ k ≤ 900. The only misses below 900 are k = 7, 8, 9, 10, 13, 14, 20, 21, 22, 25, and the solver finds all of those. For m = 2 there are 32 misses up to 900, the largest 144; for m = 3 there are 58, the largest 155. So "m = 1 for all k" is not proved: the rules reach unboundedly high offsets, where the window is open.

NOTATION
A leg is written (inner label u, outer label v). Its numbers are u and x = |u−v|, where x is itself an outer label. Graph form: v "points to" x.
- Sum (zigzag) leg: u = v + x.
- Difference (up) leg: v = u + x, with x < u.
Labels = numbers = [m+1, m+2k] automatically for length-2 legs: first numbers are the inner labels, second numbers are the outer labels. So the problem is: choose O ⊂ [m+1, m+2k] with |O| = k and a permutation of O so that the sums or differences are exactly the complement of O.

A1. Lemma N (Proved): k ≥ 2m+1.
- Write each leg as a pair a < b. The differences b − a are exactly the outer labels, each once.
- So ΣO = Σb − Σa ≤ (sum of the top k labels) − (sum of the bottom k labels) = k².
- Also ΣO ≥ the sum of the k smallest labels = k(m+1) + k(k−1)/2.
- Hence k² ≥ km + k(k+1)/2, so k ≥ 2m+1.
- At k = 2m+1 the block is forced: O = [m+1, 3m+1], every leg is zigzag, and the inner labels are the top half.

A2. Zigzag-only (Proved, necessity): if every leg is zigzag, Σ(u − v) = ΣO, so ΣI = 2ΣO and 3ΣO = k(2m+2k+1). Sufficiency is still only the earlier Observation.

B. EXPLICIT FAMILIES (all Proved; construct.py)
B1. Rotation, k = 2m+1.
- Outer block [m+1, 3m+1]; o points to o+m+1 for o ≤ 2m, and to o−m otherwise.
- Inner labels: 2o+m+1 (the odd steps 3m+3 … 5m+1) and 2o−m (3m+2 … 5m+2). These two step-2 progressions interleave to fill [3m+2, 5m+2].
- The targets cover O once.

B2. Ladder, k = 2m+2.
- X_j = m+j and Y_j = 2m+2+j, for j = 1 … m+1.
- X_j points to Y_j: inner 3m+2+2j.
- Y_j points to X_{j+1}: inner 3m+3+2j.
- Together these fill [3m+4, 5m+4].
- Closing edge: Y_{m+1} points to X_1 as an up move, inner 2m+2 > m+1.
- Labels: X | {2m+2} | Y | sums, which tile [m+1, 5m+4].

B3. k = 3m+2, m odd.
- X = [m+1, 2m+1] points to Y_i = 4m+2+i (sums 5m+4 … 7m+4, step 2).
- Y_j points to X_{m+2−j} by difference (2m+2 … 4m+2, step 2).
- The odd cells z_c = 2m+1+2c (c = 1 … m) carry a rotation by (m+1)/2 on c. Their sums are 4m+2+2(c+σc), which fill 5m+5 … 7m+3 (step 2).
- Everything interleaves into [m+1, 7m+4].

B4. Two strands, k = 4m+1.
- X = [m+1, 3m+1], with 3m+1 a loop (inner 6m+2). Y1 = [5m+2, 6m+1], Y2 = [6m+3, 7m+2].
- X_i points to Y2_i: inner 7m+2+2i. X_{m+i} points to Y1_i: inner 7m+1+2i. Together these fill [7m+3, 9m+2].
- Y1_i points to X_{m+1−i}: inner 3m+2i. Y2_i points to X_{2m+1−i}: inner 3m+1+2i. Together these fill [3m+2, 5m+1].
- Labels tile [m+1, 9m+2].

B5. Sum/difference block, k = 4m+2.
- X = [m+1, 3m+1], D = [3m+2, 5m+2], Y = [5m+3, 7m+3], T = [7m+4, 9m+4].
- π(i) = 2i for i ≤ m and 2i−(2m+1) otherwise, so π(i) − i runs over [−m, m].
- X_i points to Y_{2m+2−π(i)}: inner 8m+4+i−π(i), which fills T.
- Y_j points to X_{π(j)}: inner 4m+2+j−π(j), which fills D.

C. COMPOSITION LEMMAS (Proved)
Split. T is a split of a block if every leg equation a + b = c (a sum leg v + x = u, or a difference leg u + x = v) has [a>T] + [b>T] = [c>T].

C1. Hole insertion. Let S be a block (offset m, k legs) with split T, and H any top block at offset T with j legs.
- Add 2j to every label of S above T, and put H on [T+1, T+2j]. The result is a block at offset m with k+j legs.
- Proof: each equation either changes on neither side or gains 2j on both sides. Two summands above T are excluded by the split. The order condition x < u survives because x > T would force u > T as well.
- The result has split T+2j.
- Special cases: the top split T = m+2k gives the old stacking TB1. The ladder has split 2m+1, which gives the **ladder wrapper**: (m, k) follows from (2m+1, k−2m−2) whenever k ≥ 6m+5. B5 has split 3m+1.

C2. Ladder cap. Let S have split T.
- Shift the labels above T by T+1.
- Add the ladder with X = [T+1, 2T+1], d = m+2k+T+2, Y = [d+1, d+T+1] and sums [d+T+2, d+3T+2].
- The result is a block at offset m with k+2T+2 legs, and it has split 2T+1.
- Proof: as in C1, plus the fact that the ladder's upper part can be translated, because every ladder edge joins X to Y.

C3. Anchor/triomino lemma (even k).
- Take anchors A = [m+1, m+P] and a permutation π of A.
- Suppose [m+P+1, m+4P] is partitioned into triples, one per anchor p, each either {y, y+p, y+π(p)} (with π(p) ≠ p) or {y−π(p), y, y+p}.
- Then the legs (y+p, p) and (y ± π(p), y) form a block with 2P legs at offset m.
- Each triple can be translated freely, so tilings of blocks of anchors can be concatenated (additivity).
- The ladder and B5 are special cases.
- CP-SAT with cyclic π (p → p+1) solves the tiling for every m ≤ 4 and m+1 ≤ P ≤ m+15, except (m, P) = (1, 3) and (3, 5) (tri.py).
- Tilings with P < m+1 are impossible, by Lemma N.

C4. Reduction theorem (Proved). If the window 2m+3 ≤ k ≤ 6m+4 holds for every m, then every k ≥ 2m+1 holds.
- Proof by strong induction on k, using the ladder wrapper: for k ≥ 6m+5, take j = k−2m−2. Then j ≥ 4m+3 = 2(2m+1)+1, so (2m+1, j) is a valid smaller case.

D. NEGATIVE RESULT (Proved)
Claim: suppose a block (offset m, k legs) contains a top block H at offset h > m on a label interval [h+1, h+2j], with j ≥ 2h+1. Then k ≥ 4m+3.

Argument. Let b = h − m and U = the labels above H.
- If b ≥ m+2, then k ≥ j ≥ 4m+5.
- If |U| > h+2j+1, a direct count gives k ≥ 4m+6.
- Otherwise:
  - Every label in B = [m+1, m+b] is outer. A sum of two labels is too large; a difference with both ends in U would need a second number below m+b, but that number lies in U.
  - Every leg of B goes by a sum into U, because B+B lands inside the hole.
  - No edges run between two labels of U: their sums are too big, and the differences land in the hole or break x < u.
  - So the U-outers are exactly b labels, and they point back into B.
  - The sums B+Y lie in U, so Y ⊂ [H0+1, H0+3b−m−1], where H0 = h+2j is the top of the hole. This interval must hold b labels, so b ≥ (m+1)/2.
  - Therefore k = j + 2b ≥ 2m + 4b + 1 ≥ 4m+3.

Consequence: the band 2m+3 ≤ k ≤ 4m+2 contains only blocks with no hole, and caps also only produce k ≥ 4m+5. Recursion cannot close this band; it needs a two-parameter direct family. (Fattening by an odd K, README Theorem 13A in top-block form, reaches only k ≡ 0 mod K with m ≡ h mod K.)

E. DEAD ENDS (kept)
1. O a single interval: only k = 2m+1 (**Proved**: up moves are impossible and the sum condition forces it).
2. A rotation over two or three runs of outer labels (vrot.py): only k = 6m+3 for two runs, none for three (m ≤ 4). Rigid.
3. A tiling by rotation, ladder and sum/difference blocks with fixed parameters (blocks.py): sparse.
4. Constant-size caps at a split: the only one is a rotation block R(T, r), which needs 2T = m+2k'+r. It has no split itself, so it can be used only once.
5. Extending at the top by rerouting r legs through 2r new top labels (o → y → x with y = u+x, new inner 2u): impossible. The 2u are all the evens of the new labels, which forces Σ o_i = r, but each o_i ≥ m+1. (**Proved**)
6. Sub-block holes inside the anchor tiling (hole2.py): none in the window for small a. The only hits use sub-blocks below their own lower bound, which Lemma N excludes. Tilings with P < a are impossible (tpgen.py).
7. Partitions into doubling pairs {b, 2b} and quadruples {x, y, x+y, 2x+y}, i.e. all cycles of length ≤ 2 (quad.py): they exist for roughly k ≥ 2m+10 (m ≤ 5) but fail near the boundary. They also contain 3-fold Skolem-type tilings, which are hard to construct explicitly.
8. Heuristic, not proved: any fixed arrangement of slope-1 runs gives as many equations as unknowns, so at most a one-parameter family. This is why every explicit family found is linear in m. Smoothness-optimised solver solutions (smooth.py, trirun.py) show no bounded-piece family.

F. CHECKS
- verify.py checks every family for m ≤ 40, plus wrappers around every family at offset 2m+1, a double wrapper, hole insertion for m ≤ 15, and caps at every split. That is 822 blocks, all valid under both check.py (from the definition) and deal_check.py (which replays the deal from the largest number down, one number at a time).
- observe.py: every window case 2m+1 ≤ k ≤ 6m+4 is found for m ≤ 8 (m = 8 took 125 s). The m = 9 run had not finished when I stopped.

FILES (src/attack2/explore/topblock2/, no binaries or logs)
- construct.py: the families, wrap, cap, insert_hole, is_split.
- verify.py, check.py, deal_check.py: the checks.
- solve.py: CP-SAT existence search.
- observe.py: the window check.
- closure2.py: coverage of the rules.
- tri.py: anchor triominoes.
- tpgen.py, hole2.py, quad.py, vrot.py, blocks.py: dead ends.
- show.py, smooth.py, fixO.py, trirun.py: exploration.

Not done: the two-parameter construction for 2m+3 ≤ k ≤ 6m+4, and legs of length 3 or mixed lengths 2 and 3. No literature search was done; per the brief, no novelty is claimed. README, CLAUDE.md, INTUITION.md and LOG.md were not touched.


---
Addendum (final hand-back, 6 Dec): the window 2m+1 <= k <= 6m+4 exists for all m <= 9 (CP-SAT, each solution re-checked; m = 9 took 594 s); spot solves (m,k) = (10,21), (10,40), (10,60), (20,41). B3 rotation parameter r = (m-1)/2. Otherwise as above.

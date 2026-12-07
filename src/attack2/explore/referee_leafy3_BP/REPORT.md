<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE BP: report on src/attack2/explore/leafy3/REPORT.md (statements marked "Proved, awaiting referees")

VERDICT
- Ladder lemma, both halves including receiver labels: NO GAP FOUND. The written proof covers the a-half. The b-half is its mirror image, and the proof should say so. Two wording fixes are listed below.
- Theorem 3A, rules S2R′ and S2R: NO GAP FOUND. All label and parity arithmetic checks out. The rules together cover every three-arm parameter set with β ≥ 1.
- Theorem 3A, one-run cases (Theorem D plus appended arm, and T3): NO GAP FOUND in the mathematics. The written T3 proof is too compressed to count as written. My reconstruction is below and should replace it. There are also three wording fixes for T3.
- Corollary 3S: NO GAP FOUND. Three wording fixes are listed below. The Theorem D exception is correct but unnecessary.
- Code check: my own code executed every rule literally, recomputing the crossing set from scratch at every insertion. No failures and no uncovered parameter set.

LADDER LEMMA
Reconstruction of the a-half. Let gap g be usable with length r, and feed the left receiver g−r x times.
- Each feed inserts at label g. So the point inserted at step t (t = 0..x−1) ends at label g+x−1−t, with bracket length r+x−1−t. Equivalently, the point at label g+t has bracket [g−r, g+t] of length r+t, as the report says.
- The old crossing brackets have lengths r..m. They become r+x..m+x and span gaps g..g+x.
- An old non-crossing bracket has both ends ≤ g−1, or both ends ≥ g (then shifted to ≥ g+x). Either way it crosses none of the gaps g..g+x.
- The new bracket [g−r, g+t] crosses gap g+i iff t ≥ i.
- So the crossing set at gap g+i is {r+i..m+x}. By Lemma IC the receivers are g−r (the fed vertex, whose label never moves) and g+r+2i−1.

The b-half: feed the right receiver y times. The point inserted at step t sits at label g+t, joined to the fed vertex at final label g+r−1+y, with length r+y−1−t. The crossing set at gap g+y−i is {r+i..m+y}. The right receiver is the fed vertex. The left receiver is g+y−r−2i, as stated.

The lemma holds for every graceful placement, not only buildable ones, and for every gap 0..m+1.

Wording fixes:
(1) The receiver g+r+2i−1 (a-half) and the receiver g+y−r−2i (b-half) are receivers only when they lie in 0..m+x (or 0..m+y). Add "when it exists". The b-half proof should say it is the mirror image.
(2) The "Picture" sentence "a fed vertex can therefore be paired next only with vertices of the right parity, within a distance equal to its number of children" overclaims. The lemma shows that these rungs exist. It does not show they are the only options, and the distance bound is set by the size of the current block, not by the total number of children. Either say "can be paired with" or mark the sentence heuristic.

THEOREM 3A: ROW SEED
Edges: (l, m) for l = 0..s3−1, (c, m), and (c, c+i) for i = 1..β+2, with c = s3 and m = s3+β+3.
- The brackets form a nested chain, so by Lemma IC(iii) the seed is built by end insertions.
- Explicit build: start from the edge c–u1. Make β+1 top insertions joined to label 0 (c). Add one more top insertion: u3. Then make s3 bottom insertions joined to the top (u3).
- So the seed counts as zero runs, and "at most two runs" means caterpillar + 2 runs. This is counted correctly.
- β ≥ 1 is needed for the centre leaf at c+2.

S2R′ (needs s1 even)
- Gap c+2 has crossing set {2..m}, so r = 2. The receivers are c and c+3 = u2.
- The b feeds u2. The gap moves to c+3, and the left receiver becomes c+1 = u1.
- a^{s1} feeds u1. The a's insert at label c+3, so u2 moves from c+4 to c+4+s1.
- On the ladder from gap c+3 (r = 2), rung i has right receiver c+3+2+2i−1 = c+4+2i. This equals u2 iff i = s1/2.
- So run 2 is at gap c+3+s1/2 with r = 2+s1/2, as stated.
- When s2 = 1, run 2 is empty and the build has one run. This is harmless; inside Theorem 3A, s2 ≥ 4 anyway.

S2R (needs only s2 odd; s1 can have any parity)
- After b^{s2} at gap c+2, the b-half gives rung i with left receiver c+s2−2i. This equals c+1 = u1 iff i = (s2−1)/2.
- So run 2 is at gap c+(s2+5)/2 with r = (s2+3)/2. Correct.
- The case s2 = 1 (rung 0) also works.

Coverage: if any arm is even, S2R′ applies with that arm as u1. Otherwise S2R applies with any arm as u2. Together with the one-run cases, every β ≥ 1 parameter set is covered.

THEOREM 3A: ONE-RUN CASES
Theorem D with arms (1, s): M = 1, and the condition β+2 ≥ 3 holds for β ≥ 1. The third arm is then added by end insertions, which Lemma E moves before the run.

T3: reconstruction (the report's one-sentence "How T3 works" is not a proof). Throughout, g = s3−t3 (see wording fix (b)).
1. The seed brackets are nested: (0,c+t1) ⊃ … ⊃ (0,c) ⊃ (1,c) ⊃ … ⊃ (j,c) ⊃ (j,j+t3) ⊃ … ⊃ (j,j+1). So the seed is a caterpillar placement.
2. For 1 ≤ g ≤ j, the crossing set at gap g is {c−g+1..m}, so r = c−g+1.
3. The left receiver g−r = −z is missing, so b^z feeds c z times. Its new children enter the left queue after old label g−1. After z pops the left pointer is at label 0 = u1.
4. a^{t3+1} feeds u1. The right pointer walks c−1, …, c−t3 (u3's leaves) and reaches j = u3. It stays among old labels because j ≥ g.
5. b^{s3−t3} feeds u3. The left pointer reaches label s3−t3 = g, which is the first new child of c (it needs z ≥ 1, which holds because c ≥ 2g).
6. a^{s2} feeds that child, which becomes u2.
7. Counts: u1 has (s1−t3−1)+(t3+1) = s1 leaves, u3 has t3+(s3−t3) = s3, and c has (j−1)+z−1 = 2d+t3 = β leaves.

T3 wording fixes:
(a) The report never says which arm is u1. T3 needs s1 ≥ t3+1. This holds automatically if u3 is the smallest arm, and either of the other two arms can be u1; both choices were tested. State it.
(b) Under s3 ≤ d+2t3+1, the formula min(s3−t3, d+t3+1) always equals s3−t3. Simplify it to g = s3−t3.
(c) "Every s3 in [2, 2β+1] has a valid d; the intervals overlap."
   - The rule also sends s3 = 1 with β even to T3. That case is covered by d = β/2, whose interval is [1, β/2+1], but the claim should say [1, 2β+1] for even β.
   - For β = 2 the intervals [3,5] and [1,2] only abut. Say "their union is [2 or 1, 2β+1]" instead of "overlap".
   - Proof: consecutive intervals for d and d+1 join iff β ≥ d+2.

COROLLARY 3S
- u3 must be the seed arm, which forces S2R′ or S2R (never T3 or Theorem D+append, where u3 is not at an end). The statement should say this.
- u3 stays on top: in both rules every insertion is at an interior gap (≤ m), so the vertex at the top label never changes. I checked u3 is on top after the runs in every case.
- The flip of a buildable placement is buildable, and runs mirror under it (a and b swap). The report does not state this; it should.
- The rest of the leg, v2..vL with their leaves, is a caterpillar with first spine vertex u3, which now sits at label 0. So Theorem G applies, and the graft by alternating ends feeds the right vertices.
- The end insertions commute ahead of the runs, giving caterpillar + 2 runs. I replayed the reordered build and got the identical placement. The commutation argument should be stated.
- The Theorem D (1,1) exception is correct but not needed: S2R with s2 = 1 also works.

CHECKS RUN
All code is new and independent of the helper's: src/attack2/explore/referee_leafy3_BP/bp.py and build_bp.py.
- Every insertion recomputes the crossing set, checks the stated r, and checks which named vertex is fed.
- Seeds are checked as end-built by peeling ends.
- Final trees are compared with the target by an AHU canonical form.
- Every build has its end insertions moved first and is replayed by vertex names.

1. `python3 ladder_bp.py 10 5` → ladder_bp.out
   - Covers all graceful tree placements, all usable gaps 0..m+1, both sides, x = 1..5.
   - Tree placement counts: n = 9: 4020; n = 10: 23,576.
   - n = 10: 3,290,560 rungs and 4,518,506 receiver insertions checked; 0 failures (about 53 s).
2. `python3 three_bp.py 6 10` → three_bp_6_10.out, and `python3 three_bp.py 8 14` → three_bp_8_14.out
   - Rules executed as worded, with every allowed role assignment and every valid d.
   - β ≤ 6, arms ≤ 10: 1,320 parameter sets, 3,550 builds, all correct. By rule: ThmD+append 165, T3 1,025, S2R′ 115, S2R 15.
   - β ≤ 8, arms ≤ 14: 4,480 parameter sets, 13,682 builds, all correct.
   - Uncovered parameter sets: none.
3. `python3 rules_bp.py 9 6` → rules_bp.out
   - Each rule on its full hypothesis domain (β ≤ 6, ordered arms ≤ 9): S2R′ 1,944, S2R 2,430, T3 3,294, ThmD+append 243; all valid.
   - The d-intervals cover [2, 2β+1] for β ≤ 2000, and include 1 exactly when β is even.
   - The only abutting (non-overlapping) consecutive pair is β = 2.
4. `python3 spider_bp.py` → spider_bp.out
   - 17,280 spiders (β ≤ 4, short arms ≤ 6, long leg of 1–4 skeleton vertices with 1–3 leaves each).
   - All built, all ≤ 2 runs (3,360 one-run, 13,920 two-run), all reorderable to caterpillar + runs.
   - S2R alone also handles every all-odd case, including both short arms equal to 1.
5. `python3 examples_bp.py` → examples_bp.out
   - Example 1 (S1;4,4,4 by S2R′): seed and final placement match examples.out label for label. Fed sequence: u2, u1×4, then u2×3.
   - Example 2 (S1;3,3,3 by T3): d = 0, t3 = 1, g = 2, j = 2, c = 4, r = 3, z = 1, word baabbaaa. Seed and final match. Fed sequence: c, u1, u1, u3, u3, then the new child of c ×3.

Nothing was committed or pushed. The unrelated modified seeds/part15_*.out files were left alone.

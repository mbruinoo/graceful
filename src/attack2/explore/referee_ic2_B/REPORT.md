<!-- Helper hand-back, saved verbatim by the coordinator. -->

**Verdict: IC2 is exactly right as a statement about the stretched lengths, and I found no mathematical gap. The write-up is incomplete in three places (below). The end-gap corollary is true, and I proved it independently.**

**Where the argument is.** There is no separate written argument. EXPECTED.txt has no IC2 text. REPORT.md line 23 is the whole proof: "Injectivity forbids the patterns '10', '21' and '2?0', and those force the form." The free-length formula has no proof at all, and neither does the corollary.

**Precise statement checked.** Take a placement P with labels 0..m and brackets (lo,lo+d), d=1..m. Insert points at gaps g1 ≤ g2 in 0..m+1. The new labels are p1=g1 and p2=g2+1, and old label z moves to z+#{i: z≥g_i}. A bracket straddles gap g iff lo<g≤lo+d. Define w_d ∈ {0,1,2} as the number of gaps straddled, and s_d = d+w_d.
- (i) The s_d are pairwise distinct iff w_1…w_m matches 0^a (1|20)* 2^b. Then a is the number of leading 0s and b the number of trailing 2s.
- (ii) In that case {1..m+2} \ {s_d} = {a+1, m−b+2}. These two are distinct since a+b ≤ m.
- (iii) A D move is two new leaves at p1 and p2, each attached to an old vertex. It is graceful iff (i) holds and the two new bracket lengths are exactly {a+1, m−b+2}.
- When g1=g2 (adjacent new points) the word has no 1s, so it is 0^a (20)^k 2^b.
- Which new bracket gets which free length is not determined by the criterion. Both assignments occur, for g1<g2 and for g1=g2. The pair is (left point, right point) = (small, large) or (large, small), depending on where the leaves attach.
- (i) and (ii) hold for any m brackets of lengths 1..m, not only trees. (iii) is the only part that needs the tree.

**Tests.** I wrote my own code and did not reuse brute.py.
- `ic2test.py` checks (i), (ii), (iii) and the length-set claim by brute force. Every graceful D move in 0..m+1 is checked directly against a direct graceful test of the final labelling.
- It covers all tree placements for m ≤ 7 (about 41k placement/gap-pair cases at m=7). It also covers random placements: m=8 to 10 with 300 each, including full D-move enumeration, and m=11 and 12 with the criterion and free lengths only.
- Result: 0 mismatches in all of it. No D move ever occurs when the stretched lengths are not distinct, and every D move's new lengths equal {a+1, m−b+2}.
- `realise.py` tests whether each criterion-satisfying pair gives a real D move. `corol.py` tests the corollary. Both ran on all placements m ≤ 7 and on random placements up to m=11 or 12.

**Proof check.**
1. Collisions. s_d=s_e with d<e needs w_d−w_e=e−d ∈ {1,2}. That is (e−d=1: "10" or "21") or (e−d=2: "2?0"). So distinct iff the word avoids those three patterns. Complete.
2. Forcing the form.
   - "10" is forbidden, so after a nonzero letter any 0 must follow a 2.
   - "2 2 0" is forbidden by "2?0", and "21" is forbidden. So after "22" only 2s can follow.
   - A 2 not followed by 0 is therefore followed by 2s to the end, which is the tail 2^b.
   - A 2 followed by 0 is a tile "20", and the next letter is in {1,2} by "2?0".
   - A 0 after a nonzero letter must be the 0 of a tile.
   - So the form follows. The converse is a direct check. The parse is unique: a is the maximal run of leading 0s and b the maximal run of trailing 2s, since a tile ends in 0.
   - The write-up says "those force the form" without this case analysis. It is correct but terse.
3. Free lengths a+1 and m−b+2. This is unproved in the report. The proof is short:
   - Leading zeros give s=1..a.
   - Tail 2s give s=m−b+3..m+2.
   - Each "1" at d sends d to d+1. Each "20" at (d,d+1) sends {d,d+1} to {d+2,d+1}, which is {d,d+1} shifted by 1.
   - So the middle block a+1..m−b maps onto a+2..m−b+1, and the free values are a+1 and m−b+2. I verified this by brute force too.
4. Where "20" appears (overtaking) is correct as a description.

**End-gap corollary: true, with an independent proof.** Take a D move with a new point at gap 0.
- The final labelling has 0..m+2, and the unique edge of length m+2 is (0, m+2). Label 0 is a new leaf, so that leaf's edge is the length-(m+2) edge.
- Deleting that leaf and shifting every label down by 1 leaves all other lengths unchanged. They are exactly 1..m+1, so the result is graceful.
- That result is P plus the other leaf, which is a legal single-leaf insertion. The end leaf is then an end insertion.
- Gap m+1 is symmetric: the leaf at label m+2 joins to 0 and nothing shifts.
- Brute force agrees. In all D moves with an end gap, one of the two deletions is graceful (12,378 of 12,378 at m ≤ 7, 1,768 of 1,768 on the random sample). Among interior-interior moves, about 53% are non-splittable (23,708 of 44,476).

**Corrections needed.**
1. **Add the proofs.** Put in the case analysis for the form, the shift argument for {a+1, m−b+2}, and the end-gap proof above (it is only a few lines). The corollary is currently "proved here" with no proof text.
2. **"Drawable" overstates it.** The criterion is necessary for a D move and says nothing about attaching the leaves. Not every pair satisfying it gives a D move. At m ≤ 7, 975 of 25,314 such pairs fail. In the random sample at m=8 to 12, exactly one pair per placement fails, 1,000 of 1,000.
   - The failing pair is always (g1,g2)=(0,m+1). The two new points are then labels 0 and m+2, and the length-(m+2) edge would join them. That is a two-leaf-free 2-path edge, not a D move.
   - Every interior-interior pair that meets the criterion is realisable by some D move in all cases tested. That is an Observation (m ≤ 7 exhaustive, random m ≤ 12), not proved.
   - Suggest saying "necessary and, apart from (0,m+1), observed sufficient".
3. **State which new bracket gets which length.** Say that the criterion fixes only the set {a+1, m−b+2}. For g1=g2 both assignments occur.
4. **Define "straddle" in the statement.** Use lo<g≤hi, with gaps as in README Lemma IC, and say that new points sit at labels g1 and g2+1.
5. **Status word.** "Observation, m ≤ 7" understates it, because the criterion is proved for all m. Once the proofs are added it can be Proved for (i) and (ii), pending a second referee. The brute.out "ic2" column counts pairs tested with no mismatch, not valid moves. That is easy to misread.

Files are in /home/user/graceful/src/attack2/explore/referee_ic2_B/: ic2test.py, realise.py, corol.py. Nothing was committed.

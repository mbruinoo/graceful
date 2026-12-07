<!-- Helper hand-back, saved verbatim by the coordinator. -->

BO REFEREE REPORT (leafy2 REPORT.md)

VERDICT: NO GAP FOUND in Lemma E, Theorem D (with the extra-arm remark and both corollaries) and the Reduction R1-R3. Lemma C is correct for r >= 2, but its receiver claim is stated wrongly for r = 1. That needs a wording fix, and nothing downstream is affected.

--- Lemma C (conveyor): WORDING FIX, no mathematical gap ---
I rederived the crossing-set argument by hand and it holds. Old crossing brackets stay crossing and have lengths r+1..m+1. The new bracket crosses the new gap with length r. Brackets that did not cross lie wholly on one side and still do not cross. Gap indices, the g = 0 and g = m+1 boundaries, and the end-insertion clause all check out. The gap-0 case of the end clause (index g+1) and the top-insertion case are correct. Even g = 0 right-feed works.

The fix concerns the receiver claims at r = 1.
- Left feed: the report says the right receiver of the new gap is "the vertex at old label g+r-2". For r = 1 that is old label g-1, which is the left receiver a itself. The true right receiver is the new leaf (new label g).
- Right feed: the report says the left receiver is "the vertex at old label g-r+1". For r = 1 that is b itself. The true left receiver is the new leaf.

Suggested text: "for r >= 2 ...; for r = 1 the other receiver is the new leaf." The queues have length 0 in that case. The claim "same receiver again" (a after an a-feed, b after a b-feed) holds for every r >= 1.

checklemma.py does not catch this. For r = 1 it only asserts that the expected label set is a subset of {ng-r, ng+r-1}, and it never checks identity.

The only place r = 1 occurs in Theorem D is k = 1 (M = 0). There the word is b^{s1}, only the same-receiver clause is used, and it is fine. I ran this.

--- Lemma E (ends first): NO GAP FOUND ---
Hand check:
- An interior conveyor insertion (1 <= g <= m) fixes label 0, so a top insertion attaches to the same vertex before or after.
- It also keeps the top vertex on top, since the old label m >= g shifts to m+1. So a bottom insertion attaches to the same vertex either way.
- The gap stays interior afterwards: g or g+1 is at most m+1 = m'.
- By Lemma C's end clause the gap is still usable with the same r and the same receiver vertices (this is where r >= 1 is enough).

The swap is of adjacent pairs, giving identical labelled placements, so repeated swaps terminate with all ends first.

Two wording points: say "interior gap at its time of use", and say that the first conveyor gap must itself be interior. The report's last bullet covers the case where the gap is an end gap.

I also executed the swap on every interior insertion and both end types, for all graceful placements with n <= 9. The resulting edge sets were identical in all 83,000-odd checks (the sum of the "Lemma E swaps" column below).

--- Theorem D: NO GAP FOUND ---
I reconstructed the proof by hand.
- Setup: the star has c at 0 and leaves 1..K. Gap r has crossing set {r..K}, so it is usable, with 1 <= r <= K (r <= K because K >= 2M+1 >= M+1). The receivers are label 0 and label 2r-1 <= K.
- Left pointer: a b-feed advances it. It is at label t after t b-feeds. The left queue holds c at index 0, star leaves at indices 1..r-1, and new points after that.
- Right pointer: an a-feed advances it. It is at label 2r-1-t after t a-feeds. Star leaves sit at indices 0..r-1, labels 2r-1 down to r.
- Fed indices: the j-th right arm is fed at index L_1+...+L_{j-1}. The j-th left arm is fed at index R_1+...+R_j >= s_1 >= 1, so c is never fed.
- Index bounds: all fed indices are <= M = r-1, so only original star leaves are fed. This is the only place M and b+k >= 2M+1 are used. The left and right fed labels are disjoint (1..r-1 versus r..2r-1), and all are <= K.
- Counts: the indices strictly increase because every s_i >= 1, so each fed leaf receives exactly s_i leaves.
- Centre and result: c is never fed and label 0 is never moved, since gap >= 1 throughout. The b unfed star leaves are c's leaves. The result is a centre with b leaves and k arms of sizes s_i.

Checks on the definition and small cases:
- The definition of M (the j = 1 empty sum gives 0) is fine. Say "(= 0 for j = 1)" explicitly.
- k = 1: M = 0 and r = 1. Verified; for example b = 0, s = (1): the placement is P3 and the word is "b".
- k = 2, b = 0, arms (1,1): M = 1 and K = 2 < 3, so the hypothesis correctly excludes it.
- The inequality is exactly what is needed. I found no spot where it is too weak.

Naming clash: the letters a/b (receivers) clash with the leaf count b. Suggest renaming the letters to L/R, or the leaf count to b_c.

Extra-arm remark: correct. Directly: a top insertion adds y joined to c, then t bottom insertions each join y, because the top vertex stays y. This is a caterpillar grafted at c, as Theorem G allows (m >= 2 holds since n >= 3). Tested for t = 0..3.

Corollaries, with hand arithmetic:
- Corona of K_{1,k}: b = 1, all s_i = 1. M = floor(k/2) for all k >= 1 (checked for odd and even k). The condition 1+k >= 2 floor(k/2) + 1 holds for every k. Correct.
- Spider with an odd number k of legs, all of length 2: b = 0, s_i = 1, M = (k-1)/2, so 2M+1 = k. The condition holds with equality. For even k it fails (K = k < k+1), consistent with the "odd" restriction. The centre is at 0.

The report's worked example reproduces exactly (see below).

--- Reduction R1-R3 (Z* only at hard vertices): NO GAP FOUND ---
The proof is by induction on n. The non-hard members of the domain are:
(a) a non-leaf with >= 2 leaf neighbours;
(b) a non-leaf with exactly one leaf neighbour and exactly one non-leaf neighbour;
(c) a leaf with a sibling leaf.
These cover the whole domain apart from hard vertices.

- R1: T minus one leaf of z is still leafy, because z keeps a leaf. If z becomes a leaf, T minus the leaf is K2, where z at 0 is trivial. A top insertion joins the label-0 vertex, which is z, and z stays at 0. OK.
- R2: T minus z minus its leaf stays leafy, because y keeps one of its other leaves. Only y's neighbourhood changes. The degenerate case is T = P4, giving K2, which is fine. Then a top insertion makes z join y, a bottom insertion makes the leaf join the top vertex z, and the flip puts z at 0. The mirror of a buildable placement is buildable, since the usable-gap criterion is symmetric. OK.
- R3: T minus z is leafy because p keeps a leaf. The degenerate case is T = P3. A top insertion joins p, and the flip puts z at 0. OK.

Wording fix: say explicitly that the base of the induction is K2 and P3, and that the induction hypothesis is Z* for all smaller leafy trees at arbitrary vertices, including hard ones. This is where a hard vertex of the smaller tree is used.

I did not examine the report's later claim that R1-R3 only ever produce caterpillars.

--- CHECKS RUN (own code, independent of lib.py) ---
File: /home/user/graceful/src/attack2/explore/referee_leafy2_BO/bo.py. It tracks vertex identity by id, not by label.

Command: python3 bo.py C 9
It enumerates all graceful tree placements (counts 1, 2, 4, 12, 40, 164, 752, 4020 for n = 2..9; this matches the README). For each usable gap and each existing receiver it:
- inserts and checks the result is graceful;
- checks the new gap is usable with the same r, and that the same-receiver claim holds;
- checks the other receiver is the old vertex at g+r-2 (or g-r+1) when r >= 2, and the NEW LEAF when r = 1;
- checks end insertions after it, and the Lemma E swap.
Output, n = 2..9, every row ending "failures 0":
- n=5: 58 interior insertions, 16 r=1 cases, 116 end-after checks, 116 swaps.
- n=8: 4042, 264, 8084, 8084.
- n=9: 20712, 836, 41424, 41424.

Command: python3 bo.py D 20
- 2067 parameter multisets (b, k, arm sizes with n <= 20).
- 2122 orderings satisfying b+k >= 2M+1 were executed. Every step was checked for usability of gap r and a graceful result, c was never fed, and label 0 stayed c.
- The fed vertices are star leaves with counts equal to the s_i.
- The final tree has c with exactly b leaves and k arms of sizes s_i.
- 8488 further runs appended an extra arm (t = 0..3) by end insertions, and all were graceful with the correct degrees.
- 15568 orderings failing the inequality were not run.
- Assertion failures: 0.
- The n <= 15 run gave the same result: 493 multisets, 402 orderings, 1608 extra-arm runs.

Command: python3 bo.py ex
Output: word bbab, M 2, r 3, and the placement "0-1 0-2 5-8 2-6 4-9 3-9 0-7 0-8 0-9". It matches the report's worked example as a set of edges, and all 9 lengths are distinct.

Nothing was committed or pushed. Only the one new file above was written.

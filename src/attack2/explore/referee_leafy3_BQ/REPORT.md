<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE BQ: leafy3 (Ladder lemma, Theorem 3A, Corollary 3S)

VERDICT
- Ladder lemma: NO GAP FOUND. One wording fix.
- Theorem 3A, S2R' and S2R: NO GAP FOUND (mathematically). The written proof is far too compressed, and one unstated fact is needed (beta >= 1).
- Theorem 3A, one-run cases (D case and construction T3): NO GAP FOUND. There are four wording fixes (listed below). One of them is a missing side condition, s1 >= t3+1.
- Corollary 3S: NO GAP FOUND. The Theorem D special case is not needed, and the proof depends on the rules rather than on the statement of Theorem 3A.
- Uncovered three-arm parameter sets with beta >= 1: none. Run over beta 1..7, arms 1..14 and over beta 1..5, arms 1..9.

I reconstructed every proof by hand and then tested each one with my own code. It checks every insertion from the definition (the m+1 bracket lengths are exactly 1..m+1) and does not use Lemma IC or Lemma C as an oracle.

1. LADDER LEMMA
Hand check, a^x:
- The new points sit at g..g+x-1, and the point at g+t has bracket [g-r, g+t], so its length is r+t.
- The old crossing brackets become lengths r+x..m+x and cross every gap g..g+x.
- The new bracket of point t crosses gap g+i iff t >= i.
- So the crossing set at gap g+i is r+i..m+x. The receivers g'-r' = g-r and g'+r'-1 = g+r+2i-1 follow from Lemma IC.
- b^y is the mirror image of a^x. I re-derived it independently: the new brackets have lengths r+y-1-t, and the crossing set at gap g+y-i is r+i..m+y.

Wording fixes:
- (a) Say "by mirror image" for the b^y case. The written proof covers only a^x.
- (b) State the hypotheses: the feeds are legal (left receiver g-r >= 0, respectively right receiver g+r-1 <= m), and "the right receiver exists iff g+r+2i-1 <= m+x" (the left analogue for b^y).
- (c) Say that the receivers follow from Lemma IC applied at gap g+i with length r+i, since Lemma IC says "exactly these".
- The lemma also holds at the end gaps g = 0 and g = m+1. Tested.

2. THEOREM 3A

Row seed. The seed is buildable. Its brackets form a chain ordered by length: [c,c+1] inside [c,c+2] ... inside [c,T] inside [c-1,T] ... inside [0,T], with T = c+beta+3. It is nested, so it is built by end insertions (README §15 (iii)). The report never says this.
- I also checked it by peeling end vertices in code.
- The T3 seed is nested too, by the same argument.

S2R' (some arm even, put it as u1; the others are arbitrary). I verified every index:
- In the seed, gap c+2 has crossing set 2..m. The shortest crossing bracket is [c,c+2], which exists because beta >= 1 gives a centre leaf at c+2.
- The receivers are c and c+3 = u2.
- After b, the gap is c+3, r = 2, and by Lemma C (r >= 2) the left receiver has moved from c to c+1 = u1. That is the "pops c" step.
- a^{s1} is then a ladder with g' = c+3, x = s1, r = 2. The right receiver of rung i is c+4+2i. For i = s1/2 this is c+4+s1, which is u2's label (u2 goes c+3, then c+4 after b, then c+4+s1 after the a-insertions at c+3).
- The rung gap is c+3+s1/2 with r = 2+s1/2, as stated.
- Run 2, b^{s2-1}, feeds u2, so u2 ends with 1+(s2-1) = s2 leaves.
- The parity of s1 is genuinely needed (see the check below).

S2R:
- b^{s2} at gap c+2. Rung i of the b-ladder has left receiver g+y-r-2i = c+s2-2i.
- This equals c+1 = u1 iff s2 is odd, giving i = (s2-1)/2. The gap is c+(s2+5)/2 and r = (s2+3)/2, as stated.
- a^{s1} then feeds u1.

Coverage argument:
- S2R' needs only that u1 is even, with s2 and s3 arbitrary.
- S2R needs only that s2 is odd, with s1 and s3 arbitrary.
- Every triple has an even or an odd entry, so beta >= 1 is the only hypothesis. The report does not state this argument.
- The label "S2R (all arms odd)" is misleading. It is stronger than needed: it only needs s2 odd.

Wording fixes:
- Say beta >= 1 is used (the centre leaf at c+2 gives r = 2).
- Say "S2R' if some arm is even, else S2R", so coverage is explicit.
- State the two rung computations above.

One-run case s3 = 1, beta odd (Theorem D):
- The arms must be taken as the ordered pair (1, s), size-1 arm first. Then M = s_1 = 1 and beta+2 >= 3 holds for every beta >= 1.
- The third arm is appended by Theorem G. The written text says "(1,s)" without noting that the order matters.
- Only the ordered pair (1, s) works as a fix. D with (s, 1) needs beta+2 >= 2s+1.

T3. Reconstructed by hand, with t3 = beta-2d:
- The seed brackets are nested. Gap g (g <= j) has crossing set c-g+1..m, so r = c-g+1.
- The right receiver is c. The left receiver is virtual (label 2g-c-1 = -z < 0) until it arrives at u1 = 0 after z right feeds.
- b^z feeds c.
- a^{t3+1} feeds u1 (the left pointer stays on the fed vertex). The right pointer walks back t3+1 steps from c, over u3's t3 leaves, to u3 = j, since c = j+t3+1.
- b^{s3-t3} feeds u3, which ends with s3 leaves. The left pointer walks from 0 over labels 1..g-1 and reaches new_1, the first new child of c, after exactly g steps.
- g = s3-t3 is needed. a^{s2} then feeds new_1, which becomes u2.
- The total number of right feeds is z+(s3-t3) = c+1-g = r. This is the written "after r pops".
- Count of c's leaves: (j-1) seed leaves + z new, minus u2, equals beta.

Wording fixes:
- The min() in g = min(s3-t3, d+t3+1) is redundant. Under s3 <= d+2t3+1 it always equals s3-t3 (checked on 3,719 admissible (beta,d,s3) triples, 0 exceptions). It is not merely harmless: the proof needs g = s3-t3 exactly. The admissibility conditions are exactly g >= 1 and z >= 1.
- Unstated requirement: s1 >= t3+1 (needed for "s1-t3-1 leaves of u1 above c"). It holds when u3 is the smallest arm (s1 >= s3 >= t3+1), but this is never stated.
- "The intervals [beta-2d+1, 2beta-3d+1] overlap" is slightly false. They overlap for beta >= 3 but abut without overlapping for beta = 2 (d = 0 gives [3,5], d = 1 gives [1,2]). The union is still all of [2, 2beta+1], and it also contains 1 iff beta is even.
- The text should say d ranges over 0..floor(beta/2) (t3 >= 0), and that every admissible d works (tested).
- The report says s3 = 1 with beta odd cannot use T3 because t3 >= 1 forces s3 >= 2. It does not give this reason.

3. COROLLARY 3S
- Using rules S2R'/S2R with u3 forced as the long-leg arm covers every pair (s1, s2) of short arms.
- If either short arm is even, make it u1. Otherwise both are odd, and S2R with u2 = either short arm works.
- The special case "both short arms have one leaf, use Theorem D with arms (1,1)" is therefore unnecessary. It is a valid alternative, not an error.
- 3S depends on the rules S2R'/S2R, in which u3 is any arm and stays on top (all gaps used are interior). It does not depend on the statement of Theorem 3A, which says nothing about u3 on top. The T3 constructions do not keep u3 on top, so they cannot be used in 3S.
- The flip preserves buildability by mirror symmetry; add one sentence saying so.
- The graft: after the flip u3 is at label 0.
  - Each new spine vertex is an end insertion attached to the vertex at the opposite end.
  - Leaves of the current spine vertex go in at the opposite end before the next spine vertex. This is the alternating order.
  - Theorem G justifies this. The proof should say that the long leg is the caterpillar with u3 as first spine vertex and the leaves of w_i as legs.
- beta >= 1 is needed.

CHECKS RUN (all in /home/user/graceful/src/attack2/explore/referee_leafy3_BQ/; nothing committed)

(1) Ladder lemma, all graceful placements for n = 2..9.
- Command: `python3 ladder_test.py 9 5 | tee ladder.out`
- Output: 4,995 labelled graceful placements (n=9: 4,020). 28,017 usable (placement, gap) pairs, including 9,990 at the end gaps 0 and m+1. For each pair, a^x and b^y with x, y <= 5, and every rung 0..x (0..y). 359,160 rung checks for a and 359,160 for b. In each, the full set of valid attachment vertices and the new length is computed by definition and compared with the claimed pair {fed vertex, other receiver} and length r+i. Failures: 0 ("NO COUNTEREXAMPLE").
- Mutation test: changing the right receiver label to g+r+2i is caught at once, so the test has teeth.

(2) Theorem 3A rules executed exactly as written.
- Commands: `python3 threearm_test.py 5 9 | tee threearm.out`, and `python3 threearm_test.py 7 14 | tee threearm_big.out`.
- Each insertion is checked graceful by definition. The gap is checked usable with the stated r (crossing set r..m) before each run. The final tree is compared with the target by canonical form. Seeds are checked buildable by peeling end insertions.
- Output for beta 1..5, arms 1..9 (825 unordered triples): S2R' 1,620 executions, S2R 2,025, T3 1,272, D 243. Uncovered by the two-run rules: []. One-run claim (smallest arm <= 2beta+1) holds for 745 sets, all built. Failures: 0.
- Output for beta 1..7, arms 1..14 (3,920 triples): S2R' 9,604, S2R 9,604, T3 7,532, D 784. Uncovered: []. One-run claim: 3,339 sets, all built. Failures: 0.
- Every role assignment allowed by the rules was tested for S2R'/S2R, and every admissible d for T3.
- The tests confirm that the build works. They do not test the converse (that s3 > 2beta+1 needs two runs), which is the report's Observation and not part of this assignment.

(3) Side conditions. Command: `python3 extra_checks.py | tee extra.out`
- S2R' with odd s1 fails in 324 of 324 cases (beta <= 3, arms <= 6), so the parity condition is genuinely needed.
- T3's min() is redundant (0 of 3,719).
- The d-intervals cover [2, 2beta+1] for all beta <= 59 (and also 1 for even beta). For beta = 2 they abut without overlapping.

(4) Corollary 3S. Command: `python3 cor3s_test.py 3 6 3 | tee cor3s.out`
- Build the three-arm tree by S2R'/S2R with u3 as the seed arm, flip, then graft a long leg by alternating end insertions. beta <= 3, short arms <= 6, u3 <= 6, long leg with 1, 2 or 3 extra spine vertices of <= 3 leaves each. Every step is checked from the definition, and the final tree is compared with the target.
- Output: spiders tested 14,742, failures 0. Both short arms having 1 leaf is covered without Theorem D.

Not tested: beta = 0 (not leafy, and the row seed fails there), and four or more arms (outside scope).

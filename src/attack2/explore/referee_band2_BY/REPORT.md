<!-- Helper hand-back, saved verbatim by the coordinator. -->

VERDICT: no gap found. PROOF.txt closes the gaps the earlier referee listed: the pointer-state invariant, the capacity inequalities, the start gadget as a general construction, and the small cases. I found nothing wrong, and only minor presentational nits (end of report). I could not check one claim, the §10 replay results, because I was told not to read other code. The proof does not depend on it. I re-derived everything by hand from Lemma IC and the text's rules, and ran three full hand examples.

I wrote only src/attack2/explore/referee_band2_BY/hand_check.py. It is my own simulator: explicit edge lists, the crossing set recomputed at every gap, gracefulness checked after every move. I used it to confirm my hand arithmetic and to replay the text's examples (a)-(f). I did not edit other files and did not commit.

Status wording: the file says "becomes Proved when two referees have re-read THIS text". I recommend Proved for D(β; s_1..s_k), β ≥ 1, buildable with c at 0, once the second referee agrees. Gracefulness there is Classical, and the buildability is what is new. The novelty is unchecked against the literature, which the file does not claim.

STATEMENT BY STATEMENT (all "derived" unless noted)
- §1, Lemma IC: cited from README §15 (refereed), used correctly. The receivers in P' labels are h−r' and h+r'−1.
- §2, Lemma 2.1: derived. I re-derived all four rows. Bracket lengths after feeding L are r (gap g) and r+1..m+1; after feeding R the crossing sets are r+1..m+1 at gap g and r..m+1 at gap g+1. The receivers are L, R, R+2 for feed L and L−1, R+1, L+1 for feed R, all matching the table.
- §2, case r = 1 and missing receivers: derived. The "new point is the receiver" labels are checked, and "usability needs no receiver" is right because Lemma IC always supplies at least one.
- §2, Corollary 2.2: derived.
- §3.1, band star: derived. I checked gap p+1 crosses exactly [0,j] for j = p+1..p+q, so r = p+1. The receivers are 0 and 2p+1, which is top index p+1 and exists because q ≥ p+1. The case p = 0 gives r = 1.
- §3.2, invariant (I1)/(I2): derived, and this was the earlier gap. The new point lands at label g = p+1+y. Labels below g stay fixed. The next gap is g (x+1) or g+1 (y+1), so the gap never passes an old vertex. I1 follows, and I2 follows from Lemma 2.1. (r ≥ p+1 is never actually used, which is harmless.)
- §3.3, formulas (S): derived. b = p+1+y−r and t = r−x. I re-derived the pointer ranges, including the "no vertex" and "band point" cases.
- §3.4, four moves: derived. I re-derived each (b,t) update from (S) and from the table.
- Rule F and Lemma 3.1: derived.
- §3.5, excursions: derived. Both moves feed the same vertex because an H move fixes t and a V move fixes b. The claim that either order is safe is right; b = −1 is harmless. The nested excursion count is right.
- §4, coordinates and Lemma 4.1 (lines consecutive): derived, and the proof is brief but complete. I checked row 1, the end row/column overshoot, and the last turn with rho_T = 0.
- §4, Lemma 4.2 (parity): derived.
- §5.1, words: derived. Counts: A gets s_A, S gets s_S.
- §5.2, p, q, kappa: derived. This was an earlier gap and it is now closed. I re-derived that 2p+1 = nrows+ncols+|nrows+1−ncols|. I also verified the global count: centre leaves = 2p+1+β−κ−nrows−ncols+#none = β. The text counts via the κ definition, which gives the same thing. Also (K) with nC−nR = T mod 2.
- §5.3, Rule F along the walk: derived. The bounds on rows (≤ nrows ≤ p), columns (≤ p+1 ≤ q) and B_j ≥ 1 for j ≥ 2 hold, and nothing is fed at the overshoot.
- §6, Types 0, A, B: derived. I re-derived the arm counts (x turn arms plus the straights fill E, and the odd arms fill O positions), sr−sc, and κ for each type. Type B's forced kind of the last turn is correct.
- §6, Lemma 6.1: derived, and the capacity inequality is correct. ceil((x−1)/2) = floor(x/2) ≤ floor((T−1)/2) because T−1 ≥ x when O ≥ 1. The C count is also fine. d' ∈ {−1, 0}, so κ ≤ 1 in both types. This was an earlier gap and it is closed.
- §6, Lemma 6.2 and the summary table: derived (E ≡ 1 mod 4 gives κ = 0, E ≡ 3 mod 4 gives 2, E even gives 1). I checked E = 5 by hand: rows 1, 2, columns 0, 1, 2, p = 2, κ = 0.
- §7, gadget: derived, and no longer only an example. Choosing G and F, the Type B plan on E−1 ≡ 2 mod 4 arms (T odd, δ = 1, κ' = 1, turn 1 a C-turn with ρ = 2, F on straight row 1), and the word W_1' are all justified. The trace is right (t goes to p+2 and back, G is fed by the nested excursion), the arm counts hold, and G needs q ≥ p+2, which holds since β ≥ 1. The counting "G costs nothing" is right: total centre leaves = κ' + (β−1) = β. The E−1 = 2 case works.
- §8, theorem: derived. The case selection is exhaustive (E = 0; O = 0 and E ≡ 3 mod 4; else Type A/B). The final-tree identification is right. Small cases k = 1 and k = 2 are derived and consistent with (e) and (f). The β ≥ 2 remark is right.
- §9, examples (a)-(f): the words follow the rules, and my script reproduced every listed edge list and checked gracefulness. Text example (b) also matches the gadget trace.
- §10, replay: asserted. It is evidence, not proof, and the text does not use it as a step. I did not run or read it.
- §11, change list: accurate.
- Wrong: none.

HAND EXAMPLES (insertion by insertion; (g,r,b,t) is the state after the move, i.e. for the next move)

1. O = 1, E = 2 (even), β = 1: arms 1, 2, 2 (D(1;1,2,2)), Type B, x = 1, T = 2.
   - Plan: turn 1 is a C-turn on the odd arm a1 (ρ = 1, column 0). Turn 2 is an R-turn with the even arm A (ρ = 2, row 1) and the even arm S on straight column 1. δ = 0, d' = 0, κ = |δ+d'| = 0. nrows = 1, ncols = 2, p = 1, q = p+1+β = 3.
   - Blocks: bottom label 1 = A; top index 1 = S, top index 2 = a1, top index 3 = centre leaf.
   - Word: H+ | V+ H+ H- V+.
   - Star: edges 0-1..0-4. Start (g,r,b,t) = (2,2,0,2); the gap crosses lengths 2, 3, 4, so IC holds.
   - H+ feeds label 3 (a1): [2,4], new lengths 1,3,4,5,2, state (3,2,1,2).
   - V+ feeds label 1 (A): [1,3], lengths 1,4,5,6,3,2, state (3,2,1,1).
   - H+ feeds label 4 (S): [3,5], state (4,2,2,1).
   - H- feeds S: [4,6], state (4,3,1,1). The crossing set is 3..8, so r = 3.
   - V+ feeds label 1 (A): [1,4].
   - Final: 0-1 0-7 0-8 0-9 1-4 1-6 2-8 3-7 5-7. Lengths are exactly 1..9. The tree is c with leaves {9} and arms 1 (two leaves), 7 (two) and 8 (one).
   - At each step the crossing set was exactly r..m (IC), and the new (b,t) matched formula (S). The script agrees.

2. All even, E = 3 ≡ 3 mod 4, gadget: β = 1, A = 4, F = 4, G = 2.
   - Plan: p = 1, q = 3. Bottom 1 = F, top 2 = A, top 1 = centre leaf, top 3 = G. Word W_1' = H+ H- H+ V- H+ H- V+ V- V+ H+ (10 moves).
   - Star 0-1..0-4. Start (g,r,b,t) = (2,2,0,2). State after each move:
   - H+ → (3,2,1,2)
   - H- → (3,3,0,2)
   - H+ → (4,3,1,2)
   - V- → (5,4,1,3)
   - H+ → (6,4,2,3)
   - H- → (6,5,1,3)
   - V+ → (6,5,1,2)
   - V- → (7,6,1,3)
   - V+ → (7,6,1,2)
   - H+ → final.
   - At every step the crossing set of the gap was r..m (checked by hand, for example {4..8} before the 5th move and {5..10} before the 7th). Every feed is on the intended vertex: A at the labels of top index 2, F at label 1, G at the label of top index 3.
   - Final edges: 0-1 0-12 0-13 0-14 1-4 1-6 1-8 1-9 2-13 3-13 7-13 11-13 5-14 10-14. Lengths are 1..14. F = 1 has 4 leaves, A = 13 has 4, G = 14 has 2, and 12 is a centre leaf.
   - The gadget indeed feeds G exactly twice, through the nested excursion.

3. k = 1, s = 3, β = 1: p = 0, q = 2, word H+ H- H+.
   - Star 0-1, 0-2, start (1,1,·,1), the r = 1 case.
   - H+ feeds label 1: [1,2], edges 0-2 0-3 1-2.
   - H- feeds label 2: new point at 2, [2,3], state r = 2.
   - H+: [2,4].
   - Final: 0-4 0-5 1-4 2-4 3-4, lengths 4,5,3,2,1. The arm 4 has 3 leaves and 5 is the centre leaf.
   - All three crossing sets equalled r..m.

SMALL NITS (none affect correctness)
- §3.2 proves r ≥ p+1 but never uses it.
- §5.2 and the Theorem prove that β leaves sit in the block via "κ + (β−κ)". The global count is only implicit in the definition of κ; I verified it independently and it holds.
- The line "(with this order b never becomes negative)" is fine; it is not needed.

Files: /home/user/graceful/src/attack2/explore/band2/PROOF.txt (refereed), /home/user/graceful/src/attack2/explore/referee_band2_BY/hand_check.py (my checking script).

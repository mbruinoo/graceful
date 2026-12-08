<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee BX report on src/attack2/explore/band2/PROOF.txt

VERDICT: no gap found. The text is a complete proof that a careful reader can follow without code. Every step is either derived in the text or follows in one line from what is there. I found nothing wrong. There are four minor wording points (below); none affects correctness. My independent implementation, written from the text alone, replays the construction with literal Lemma IC checks and has 0 failures.

STATEMENT BY STATEMENT

§1 Lemma IC as restated, and the right-receiver remark: derived. It matches README §15, and the new label g+r is correct.

§2 Lemma 2.1 table. All four rows recomputed by hand: derived.
- Crossing sets: the C brackets straddle the new point; brackets outside C stay inside [0,g-1] or [g+1,m+1]; the new bracket crosses only the gap on its own side. Correct.
- r = 1 paragraph: derived. The receiver labels in P' coordinates are right, and the new point is the receiver in rows 1 and 4.
- Missing receivers: derived. Usability comes only from crossing sets, and Lemma IC only needs the fed receiver to exist.
- Corollary 2.2: derived.
- Minor point (a): Lemma 2.1 assumes 1 ≤ g ≤ m, but the walk never says so. It does follow from (I1)/(I2): g = p+1+y, which is at least 1 and at most p+n+1 ≤ m because q ≥ 1. Asserted implicitly, trivially true.

§3
- 3.1 band star, its buildability by top insertions, start gap p+1 with r = p+1, and right receiver at top index p+1 (also for p = 0): derived.
- 3.2 (I1)/(I2) induction: derived. The gap only steps over the point just inserted.
- 3.3 formula (S): derived. b = p+1+y−r and t = r−x checked. The "where the pointers can be" list is derived: b ≤ p+y and t ≥ 1−x.
- 3.4 four moves: each new (b, t) recomputed from (S) and from the Lemma 2.1 table: derived. The sign convention is consistent.
- Rule F and Lemma 3.1: derived.
- 3.5 "either order is safe": I checked this hard, and it is derived and true for X_H and X_V.
  - H+H− and H−H+ both feed top index t twice, because an H move never changes t. Both leave (x, y, r) at (x+1, y+1, r+1), so (b, t, g) afterwards is identical.
  - The same holds for V moves with b.
  - The unfed pointer may point at no vertex (b = −1, or t > q), which is harmless.
  - Minor point (b): the claim does NOT extend to the outer pair of the nested excursion V− X_H^j V+. Reversed, it becomes V+ X_H^j V−, which feeds top index t−1 instead of t+1. My control runs fail Rule F or the leaf counts on 4 of 4 gadget cases. The text never claims the reversal is safe and fixes this order. But the sentence "There is therefore no 'unsafe' order" sits right next to the nested definition. One clause such as "the outer pair of the nested excursion is not reversible" would prevent a misreading.

§4
- Picture coordinates and "first run horizontal": derived.
- Lemma 4.1 (consecutive lines, nrows = nR+sr, ncols = nC+sc, the overshoot): derived. Rows change only in C-turns, rho ≥ 1 for j < T, and turn columns are strictly increasing.
- Lemma 4.2 parity: derived. The fact that no other word feeds a turn's line follows from its proof: R-turn X_H moves sit at U_j+1, and C-turns make no V moves on the turn row.
- The consequences: derived, but used only as motivation.

§5
- Words: counts checked: derived.
- 5.2: p = max(nrows, ncols−1); (p−nrows)+(p+1−ncols) = |nrows+1−ncols|; nC−nR = T mod 2; formula (K): all derived. q ≥ p+1 holds.
- 5.3 Rule F along the walk: derived. B_j ≥ rho_1 ≥ 1 for j ≥ 2, rows ≤ nrows ≤ p, columns map to top indices 1..p+1, and the overshoot is never fed.

§6 (O, E) analysis. Every inequality re-derived by hand.
- Type 0: kappa = 1−delta. Derived.
- Type A (E odd): the counts x, x−1 straights and O remaining positions, and sr−sc = d'. Derived.
- Type B (E even, E ≥ 2): the forced side of the last straight, and kappa = |delta+d'|. Derived.
- Lemma 6.1 (O, E ≥ 1): capacity floor((T−1)/2) ≥ floor(x/2) = ceil((x−1)/2) ≥ floor((x−1)/2) uses T−1 ≥ x. Then d' ∈ {−1, 0} and kappa ≤ 1. Derived; the closed forms are correct.
- Lemma 6.2 (O = 0): d' = 1−delta, giving kappa = 2(1−delta) in Type A and 1 in Type B. Derived.
- Search for a bad (O, E): I found no pair where the prescription is ambiguous in a way that matters, impossible, or costs more than 1. The free choices (which even arms are turns, which arm is last, which positions, the order of odd arms) never change kappa. The only cost-2 case is O = 0, E ≡ 3 mod 4. My control confirms kappa = 2 there without the gadget (E = 3, 7, 11), which is why §7 is needed.
- Arithmetic check for all O, E ≤ 200: 0 cases with kappa > 1, and the gadget gives kappa = 1 every time.

§7 gadget
- E−1 ≡ 2 mod 4, so x' is odd, T is odd and delta = 1. Turn 1 is a C-turn with rho = 2 and straight row 1 holding F. Derived.
- The trace of W_1': derived. The H moves are at top indices p+1 (A) and p+2 (G ≤ q); the V moves are at bottom label 1 (F, and p ≥ 1). It returns to the same (b, t) as the plain W_1.
- Counts for A, F and G: derived. Total centre leaves = beta: derived.

§8
- Theorem: derived.
- k = 1: p = 0, r = 1 at the start, kappa = 0. Derived.
- k = 2, cases (2,0), (1,1), (0,2): nrows, ncols, p and kappa recomputed. Derived.
- beta ≥ 2: derived. Under the fixed order, t visits only p+2 and only between the two moves of an excursion.
- Final tree is exactly D(beta; s): derived. This needs the line-exclusivity from Lemma 4.2 and the identity |block| = lines + kappa + (beta−kappa).

§9: all six worked examples (a)–(f) are reproduced exactly by my implementation, both the word and the edge list, and all six edge lists are graceful.

§10: not checked. I was told not to read proofcheck.py.

Minor point (c): §3.5 says the replay "runs both orders". I cannot confirm that without reading proofcheck.py. My own replay does run both orders for X_H and X_V.

Minor point (d): the Status paragraph states the procedure correctly. Under CLAUDE.md the result becomes Proved only once two referees agree.

MY IMPLEMENTATION: src/attack2/explore/referee_band2_BX/
- replay.py: plan, lines, blocks, words, a literal Placement class, and the build.
- extra.py: the §9 examples, large random cases and the controls.
- big.py: k ≈ 150.
- Output files: replay.out, extra.out, big.out.

At every move the replay checks:
- the crossing set of the gap, computed from the edge list, is exactly r..m (Lemma IC);
- r ≥ p+1, g = p+1+y, and the formula (S) for b and t;
- the blocks are where (I1) says;
- Rule F;
- the IC receiver on the named side is the intended block vertex;
- the placement is graceful after the insertion.

At the end it checks: c is at 0, each arm got s_i leaves, and the tree is exactly D(beta; s) (beta leaf neighbours, arm sizes as a multiset, vertex count).

Results (expected before running: 0 failures):
- Every multiset with k ≤ 6 and sizes 1..5, at beta = 1 and 2: 461 multisets each, 3688 replays in all. Each multiset ran 4 times, with random free choices and all 4 combinations of X_H/X_V order. 0 failures.
- Large random vectors, 180 of them: 6 parity profiles (including E ≡ 3 and 1 mod 4 with O = 0), k up to 63, sizes up to 25, beta 1–3, max m = 940. 0 failures.
- Four further vectors with k = 120–151 (including a gadget case at k = 151), m up to 2763. 0 failures.
- Controls:
  - Reversing the outer pair of the nested excursion: caught 4 of 4.
  - Random single sign flips: 153 of 200 caught. The other 47 still pass every check, so they are other legal builds; this is not a sign of weak checking.

WHERE I HAD TO GUESS (none affects correctness):
1. Which even arms are turn arms, which is last, and which fill the straights: unspecified, so I chose at random. Any choice works.
2. Which C and R positions hold the even turns in Lemma 6.1: I chose at random, as the word "any" in the text allows.
3. The order inside the nested gadget excursion: I kept V− … V+ fixed and reversed only the inner X_H and the simple X_V (see minor point (b)).
4. In the gadget, "F among them" combined with "assign F to straight row 1": I read this as F being one of the x' straight arms, never a turn arm. That is the only consistent reading.
5. Labelling: the text's "label" of a vertex is its position in the current placement, which I recompute after every insertion.

I did not edit any other files and did not commit.

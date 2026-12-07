<!-- Helper hand-back, saved verbatim by the coordinator. -->

No gap found in PROOF.md. I ran every checkable statement against data from my own code. Every statement that could be tested held, with no counterexample. What I could not check independently is the exhaustive range 363 ≤ L ≤ 475.

Code and results are in /home/user/graceful/src/attack2/referee_why44_MM/ (`RUN.txt` lists the commands; outputs are in `results/`). Binaries are removed from /tmp. I used no code from why44 or other referee folders. For one cross-check I read the helper's data file `explore/why44/results/alldeals_21_3_600.txt`, which is not a referee report.

**Coverage verdict.**
- Exhaustive search covers 3 ≤ L ≤ 362 (mine) and 3 ≤ L ≤ 475 (the document's C1).
- The alternation proof holds for m ≥ 479, i.e. L ≥ 476.
- The classification certificate holds for m > 288 (tight box: m > 88).
- I find no uncovered interval, and 476 is adjacent to 475 with no gap.
- The cross-check that the helper's C1 deal counts equal my spiral-deal counts covers 33 ≤ L ≤ 475 (see item 4).
- The one real dependency is that non-alternating deals do not exist for 363 ≤ L ≤ 475. That rests on C1 alone, since the hand proof needs m ≥ 479.

**1. Exhaustive enumeration (own C++ DFS over leaf, 2-leg and signs of the forced long leg).**
- **Range:** complete for every L from 3 to 362, 1094 deals. The runs for L = 3..150, 151..307, 301..340 and 341..362 were chained; the overlap L = 301..307 agrees between two runs.
- **(a) No-deal list:** L = 44, 59, 89, 125, 149, 185, 194, 215, 224, 275, 284, 314, 320, 350, 359. This equals the rule exactly on 3..362. The per-L deal counts equal the helper's `alldeals` counts for every L in 3..362.
- **(b) Window lemma:** tested on all 189,460 (deal, alternating prefix k) pairs. I checked (a) positions outside the window, (b) |U| = s and the shadow bijection onto S∩(D,m], (c) the identity and range of lo+hi−m, (d) and (d′) the δ formulas and ranges, the step count L−k = D+s−4, Σu_j ≤ 3−s, D ∉ S, and s = t+f. No failures. The range of lo+hi−m actually reaches both −3 and 4, so it is tight.
- **(c) Non-alternating deals:** 58 in total, the largest at L = 32, none for 33 ≤ L ≤ 362. The window width D at the first turn is at most 7 (D=2: 25, 3: 15, 4: 8, 5: 4, 6: 4, 7: 2). Turns are 28 at lo and 30 at hi. Facts F1 and F2 and "q is free" hold on all 58, with f = 1 in 36 cases and f = 2 in 22.
- **(d) Spiral deals:** 1036 spiral deals. Lemma 3.1 (the leg equals the spiral over X), the Spiral Lemma shadow multiset, the side criterion, the low, high and core formulas of Lemma 3.2 including δ ranges, and core 2h−m and shadow ≤ 3 all hold. No failures.

**2. Section 4, the twelve rows.**
- I implemented the rows from the text and checked 9,732 deals from the definition, covering every L in each class up to 5000. No failures.
- Every row's first L is the first member of its class that is ≥ 3. The remark about row F in the document is unnecessary but harmless: F's first value is 8.
- I checked all 10,809 tabulated entries (side, j, faces, shadow, which length) for p up to 300, plus the quoted side inequalities. The only mismatches are 4 entries at p = 0 in rows I and K. The document itself restricts those tables to p ≥ 1 and treats p = 0 separately; I confirmed that case (core holes, shadows {1,2,5} and {1,2,4}). Row M's p = 0 spiral matches the text.
- Each row's (a,b,c) formula equals the type the table marks (A, B, C, D, E, F, G, H, I, J, K, M).

**3. Section 0, residue arithmetic.**
- The two forms of the theorem agree for every L in [0, 90090).
- The period is 45045 (minimal) with 2112 failures per period, and 2112/45045 = 64/1365 exactly.
- The first failures are 44, 59, 89, 125, 149, 185, 194.
- The CRT values 5, 14, 35, 44 are correct, and the union of the twelve row classes is exactly the complement of the failing set.
- The quoted counts 20 (L ≤ 475), 26 (≤ 600), 47 (≤ 1081) and 234 (33..5000) are correct.

**4. Sections 3 and 5, classification.**
- I enumerated the 324 systems independently. None is singular, and |det| takes the values 1..15, 18, 21, 27. I get 19,790 distinct (P,Q) in the tight box and 170,923 in the wide box, matching the document.
- **Completeness:** I wrote an O(1) spiral test using the README Spiral Lemma and checked it against the definition for m ≤ 60. Brute force over all triples (a,b,c) for 4 ≤ m ≤ 478 gives exactly the same set of spiral deals as the tight-box candidates. It also equals the exhaustive alternating deals for L ≤ 150. Both the exhaustive and the brute-force data show the helper's C1 deal counts equal my spiral-deal counts for every L in 33..475.
- **Stabilisation:** I evaluated all candidates for m ≤ 1500 (tight) and m ≤ 4000 (wide). The last outcome change over all candidate residue classes is m = 64 (tight, bound 88) and m = 264 (wide, bound 288).
- **Alive classes:** there are exactly 44 classes and 22 types, equal to the document's table including moduli, with 8 distinct moduli (6, 10, 14, 18, 22, 26, 30, 42) and lcm 90090. The union of alive classes over one full period of 90090 has 0 mismatches with the complement of the Theorem W set.
- **Per m ≤ 600:** the candidates that give real deals show no deal exactly at the 26 failing L ≤ 597. For m > 88 the types giving deals are exactly those predicted by the documented classes. Non-documented candidates give deals only for m ≤ 64.
- **Unmarked types:** all 10 types marked "—" lie inside the union of the row classes.

**5. Hand constants.**
- The bound 5D+2 = 57 at D = 11 is correct, and both the g < lo and g > hi derivations give exactly 5D+2.
- Claim K: the binding condition is c < lo, which needs m > 8K+22, so m ≥ 479 = 8K+23. All other conditions are weaker (they need m > 172, 245, 289, 347, 287 and 244). All hold at m = 479 and the binding one fails at 478. One loose observation: since c ≠ lo, the true threshold is m = 478 or lower, which does no harm.
- The D = 2 sub-cases (α) and (β): max σ(c) = 12 in both orientations, as stated.
- The D = 2 sub-case (γ): the four c−b formulas are verified. The true maximal real m with |c−b| = 3 is 55, 67, 40 and 28, against the text's 66, 78, 40 and 28. The text's bounds are therefore valid but looser than necessary.
- I also re-derived §2.2 and §2.3 (D ≥ 12) step by step and found no error.
- I re-read the proofs of Lemma 1(b)–(d′) and Lemma 3.2 and found no error. The data-independent parts (Lemma 3.4's decision-tree argument and the D ≥ 12 case) are only logic-checked, not data-tested.

**Wording nits, not gaps.**
- The F-row remark ("except row F, whose class also contains L = 1") is unnecessary.
- The text says the (γ) bounds hold for m > 78, which is right but not tight.

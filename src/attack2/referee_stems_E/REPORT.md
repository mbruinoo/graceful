<!-- Helper hand-back, saved verbatim by the coordinator. -->

VERDICTS
1. Theorem S (oriented Skolem sequence gives a centre-0 growth placement of S(J,2,M) for every M >= 1): no gap found. The argument closes. Wording fixes are listed below.
2. Hooked families, J=3, J=6, J=7, every M >= 1 (including M=1 and M=2): no gap found. All three close, and I wrote each argument out myself (below). The report's written arguments are incomplete. J=3 has no argument at all, only a pointer to "Theorem K4". J=6 is only "same structure". J=7 is a sketch with two imprecise sentences (see fixes). As written, the report does not support "Proved" for J=3 or J=6. It does once the arguments below, or equivalents, are put in the README.
3. J=8, M=1 search solution: no gap found. It is valid, by hand and by machine. The J=8 claim for M >= 2 cannot be refereed from the report, because the report does not state the formula. It points to J8_LOW in families.py, which I was told not to read. That part cannot be written up as Proved from this text.

MACHINE CHECKS
My own code is in /home/user/graceful/src/attack2/referee_stems_E/. ref.py is the checker and family generator. osk.cpp is the oriented-Skolem enumerator. I compiled to /tmp, so no binaries are in the repo. I did not read the files in the centre0 directory.
- The checker builds the labelled tree from the definition. It tests that labels are a permutation of 0..m, that lengths are a permutation of 1..m, and that centre-mid > mid-hub > every hub-leaf length, strictly.
- J=3, 6, 7, each family from the report text: no failures for every M = 1..300.
- J=8, M=1 stems (24,8;2) (23,9;1) (22,7;12) (21,10;13) (20,11;4) (19,6;16) (18,14;15) (17,5;3): accepted. By hand: the labels are 0, hubs {5,6,7,8,9,10,11,14}, leaves {1,2,3,4,12,13,15,16} and mids 17..24. Leaf lengths are {1,2,3,5,6,7,8,10}. Mid-hub lengths are {4,9,11,12,13,14,15,16}. Centre-mid lengths are 17..24. Every leaf length is below its own mid-hub length, and every mid-hub length is at most 16.
- My independent enumeration of oriented Skolem sequences gives counts J=1..13: 1,0,0,1,1,0,0,0,3,0,0,40,96. This matches the report: J=4: 1, J=5: 1, J=8: 0, J=9: 3, J=12: 40, J=13: 96. It also gives 0 for J = 2, 3, 6, 7, 10, 11.
- Theorem S construction applied to all enumerated sequences. That is 1, 1, 3, 40 and 96 sequences for J = 4, 5, 9, 12, 13. M = 1..12 and M = 40. No failures.
- The explicit J=4 stems in the report (from "Theorem K5") pass for M = 1..29. I did not check that Theorem K5 or K4 is what the report says.
- Mutation test: 756 of 840 random label swaps were rejected. The other 84 are swaps of two leaves of the same hub, which gives the same tree. So the checker is not loose.

CLAIM 1: THEOREM S, LINE BY LINE
- The definition of an oriented Skolem sequence follows.
- The construction follows. Hub h_i is a_i for L and b_i for U. The first leaf is the other end of the pair. Leaves are v_i+Jt for t=1..M-1. The mid is JM+v_i. So there are 1 + (M-1) = M leaves.
- (P) follows. Cells 1..2J are exactly the pair ends, which are the hubs and first leaves. For each t, {v_i+Jt : i} = [J(t+1)+1, J(t+2)] because {v_i} = [J+1, 2J]. For t=1..M-1 these tile [2J+1, JM+J]. The mids JM+v_i fill [JM+J+1, JM+2J] = [.., m]. Together with 0, this is 0..m exactly once. At M=1 the middle range is empty, [2J+1, 2J], and nothing breaks.
- (L) "v_i - h_i = i in both orientations" follows. For L it is b_i-a_i. For U it is (b_i+i)-b_i.
- (L) "hub i's leaf lengths are i+Jt for t=0..M-1" follows, but the sentence glosses a distinction. The t=0 leaf is the first leaf. It is at v_i for L and at a_i for U. For U, v_i itself is not a leaf. It is just the starting point of the progression. The length of the first leaf is i in both cases. Leaves with t>=1 are at v_i+Jt, so their length is i+Jt.
- (L) "over all i these are 1..JM" follows. i+Jt with 1<=i<=J and 0<=t<=M-1 is a bijection to [1, JM].
- (L) The mid-hub lengths JM+i give JM+1..JM+J. The centre-mid lengths JM+v_i give JM+J+1..m. Both follow.
- (D) follows. The centre-mid length JM+v_i exceeds the mid-hub length JM+i because v_i > J >= i. Every leaf length is at most i+J(M-1) = JM+i-J < JM+i.
- Verdict: closes.
- Wording fixes:
  - State the t=0 leaf case explicitly, as above.
  - State that ranges with hi < lo are empty, so M=1 is covered.
  - Say the vertex count is 1+J+J+JM = m+1.
  - Add the definition of "growth placement" from Theorem 7 to the statement.
  - "Skolem 1957" is Skolem's paper on distributions of integers in pairs with given differences. The report says the citation was not checked, so check it before it goes in the README.
  - The "layered placements need J ≡ 0,1 (mod 4)" claim and its sum argument are not in my assignment and I did not referee them. Do not rely on them.

CLAIM 2: THE ARGUMENTS I WROTE
Convention: c+p[lo..hi] = {c+pt : lo<=t<=hi}, and it is empty if hi < lo.

J=3 (m=3M+6). Stems are (mid, hub; leaves):
- (m, 2; 7+3[0..M-1])
- (m-1, 4; 5+3[0..M-1])
- (m-3, 3; {1} ∪ 6+3[0..M-2])

Labels:
- Cells 1..4 are leaf 1 and hubs 2, 3, 4.
- Residue 2: hub 4 gives 5..3M+2.
- Residue 0: hub 3 gives 6..3M.
- Residue 1: hub 2 gives 7..3M+4.
- The leftover cells 3M+3, 3M+5 and 3M+6 are the mids m-3, m-1 and m.
- So 0..m is covered once.
- M=1 gives labels 0..9 as {0; 1; 2,3,4; 5; 7; 6,8,9}. This is correct.

Lengths, by residue mod 3:
- r0: 3..3M-3 (hub 3 leaves 6+3t-3, empty at M=1), then 3M (mid-hub of hub 3), 3M+3 (centre-mid of hub 3), 3M+6 (centre-mid of hub 2).
- r1: 1..3M-2 (hub 4), 3M+1 (mid-hub of hub 4), 3M+4 (mid-hub of hub 2).
- r2: 2 (hub 3's leaf 1), 5..3M+2 (hub 2), 3M+5 (centre-mid of hub 4).
- Each class is a full progression with no gap, so lengths are 1..3M+6 once.

Decrease:
- Hub 2: 3M+2 < 3M+4 < 3M+6.
- Hub 4: 3M-2 < 3M+1 < 3M+5.
- Hub 3: max(2, 3M-3) < 3M < 3M+3.
- It closes.

J=6 (m=6M+12). Stems:
- A (6M+12, 5; {1} ∪ 9+6[1..M-1])
- B (6M+11, 7; 7+6[1..M])
- C (6M+10, 8; 4+6[1..M])
- D (6M+9, 4; 5+6[1..M])
- E (6M+8, 9; {6} ∪ 8+6[1..M-1])
- F (6M+6, 3; {2} ∪ 6+6[1..M-1])

Labels:
- 1..9 are hubs 3, 4, 5, 7, 8, 9 and leaves 1, 2, 6.
- For cells >= 10, residues mod 6 split as follows.
  - r4: C gives 10..6M+4, then mid 6M+10.
  - r5: D gives 11..6M+5, then mid 6M+11.
  - r0: F gives 12..6M, then mids 6M+6 and 6M+12.
  - r1: B gives 13..6M+7. The next value 6M+13 exceeds m.
  - r2: E gives 14..6M+2, then mid 6M+8.
  - r3: A gives 15..6M+3, then mid 6M+9.
- The six classes start at 10..15 and each is a full progression up to m. No overlap, no gap.
- 6M+7 is a leaf of hub 7, not a mid.
- At M=1 the F progression is empty, so 6M+6 = 12 is a mid. Fine.

Lengths:
- A: leaves 4 and 10..6M-2 (r4), mid-hub 6M+7 (r1), centre-mid 6M+12 (r0).
- B: leaves 6..6M (r0), mid-hub 6M+4 (r4), centre-mid 6M+11 (r5).
- C: leaves 2,8..6M-4 (r2), mid-hub 6M+2 (r2), centre-mid 6M+10 (r4).
- D: leaves 7..6M+1 (r1), mid-hub 6M+5 (r5), centre-mid 6M+9 (r3).
- E: leaves 3 (r3) and 5..6M-7 (r5), mid-hub 6M-1 (r5), centre-mid 6M+8 (r2).
- F: leaves 1 (r1) and 9..6M-3 (r3), mid-hub 6M+3 (r3), centre-mid 6M+6 (r0).

By class:
- r0: 6..6M, 6M+6, 6M+12.
- r1: 1, 7..6M+1, 6M+7.
- r2: 2, 8..6M-4, 6M+2, 6M+8.
- r3: 3, 9..6M-3, 6M+3, 6M+9.
- r4: 4, 10..6M-2, 6M+4, 6M+10. The element 4 is the A leaf at length 4, and 10..6M-2 are A's t>=1 leaves.
- r5: 5..6M-7, 6M-1, 6M+5, 6M+11.
- Each class has step 6 with no gaps, so lengths are 1..6M+12 once.

Decrease:
- Largest leaf length < mid-hub < centre-mid for each stem.
- A: max(4, 6M-2) < 6M+7 < 6M+12.
- B: 6M < 6M+4 < 6M+11.
- C: 6M-4 < 6M+2 < 6M+10.
- D: 6M+1 < 6M+5 < 6M+9.
- E: max(3, 6M-7) < 6M-1 < 6M+8. At M=1 this is 3 < 5.
- F: max(1, 6M-3) < 6M+3 < 6M+6.
- It closes, including M=1 and M=2.

J=7 (m=7M+14). I verified every line of the report's residue table by hand. It is correct, including its tight case. The report's table covers lengths only. The labels part needs the fuller statement below.

Labels:
- 1..12 are hubs 2, 5, 6, 7, 8, 10, 11, leaves 1, 3, 4, 12, and leaf 9 (= 2+7 of hub 2).
- For cells >= 13, by residue mod 7:
  - r6: hub 10 gives 13..7M+6, then mid 7M+13.
  - r0: hub 5 gives 14..7M, then mids 7M+7 and 7M+14.
  - r1: hub 7 gives 15..7M+8.
  - r2: hub 2 gives 16..7M+2, then mid 7M+9.
  - r3: hub 11 gives 17..7M+3, then mid 7M+10.
  - r4: hub 6 gives 18..7M+4, then mid 7M+11.
  - r5: hub 8 gives 19..7M+5, then mid 7M+12.
- Each is a full progression up to m. The class starts, 13..19, are consecutive.
- 7M+8 is a leaf of hub 7.
- At M=1 the hub 5 progression is empty, so 14 = 7M+7 is a mid.
- At M=1 the hub 11 progression is empty, so 17 = 7M+10 is a mid.
- At M=1 the hub 6 and hub 8 progressions are empty, so 18 = 7M+11 and 19 = 7M+12 are mids.

Lengths: the report's r0..r6 table is correct as given. Check the empty cases:
- r6 at M=1 is {6, 13, 20}, which is 7M-1, 7M+6, 7M+13.
- r2 at M=2 is {2, 9, 16, 23}, with the 9..7M-5 range being the single value 9.
- Every residue class is a full step-7 progression from its smallest element up to at most m.

Decrease:
- The report's check is correct.
- Leaf maxima are 7M-4, 7M-8 (or 1), 7M+1, 7M-5 (or 2), 7M, 7M-2, and 7M-3 (or 4).
- Mid-hub lengths are 7M+4, 7M+2, 7M+5, 7M+6, 7M+8, 7M+3, 7M-1.
- Centre-mid lengths are 7M+14, 13, 12, 11, 10, 9, 7.
- Each triple is strictly decreasing. The tight one is hub 8: max(4, 7M-3) < 7M-1.
- It closes.

WORDING FIXES NEEDED BEFORE THE README SAYS "Proved"
1. State the empty-range convention (hi < lo means empty). Say explicitly that M=1 and M=2 follow from the general argument. Do not rely on "M=1 was also checked by hand".
2. J=7 (P) says "From 13 upward each residue mod 7 belongs to one hub. Cell 7M+7 is the lowered mid, and 7M+9..7M+14 are the other mids." This is imprecise in three ways.
   - Each residue class also contains mid labels.
   - Cell 9 is below 13 but is hub 2's leaf.
   - 7M+8 is a leaf of hub 7.
   Replace it with the residue-by-residue label table above.
3. Replace the J=6 sentence "same structure" with an actual argument, e.g. the one above.
4. For J=3, do not cite "Theorem K4" or "Rule U" in the README unless they are defined there. Give the stems and the residue argument above.
5. The J=8 formula for M >= 2 is not in the report. Do not claim it without the explicit table, or a finite-check statement with a bound. The M=1 solution can be stated as Proved by direct inspection.
6. Status: per CLAUDE.md, Proved needs two independent referees with no gap. This is one referee. The machine check is Observation for M <= 300 (J=3, 6, 7), and covers all enumerated oriented Skolem sequences for J = 4, 5, 9, 12, 13 up to M = 12 and M = 40. The written arguments are the proof. The machine check does not replace them.
7. Novelty is unchecked, as the report itself says. I did not search the literature.

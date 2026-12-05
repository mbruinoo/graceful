<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee D report on src/attack2/explore/centre0/REPORT.md, for S(J,2,M) with the centre at 0.

VERDICTS
1. Theorem S (oriented Skolem sequence of order J gives a growth placement of S(J,2,M) for every M >= 1): no gap found.
2. Layered placements need J = 0 or 1 (mod 4): no gap found. The report only sketched it; I rebuilt the full argument (below) and it closes.
3. Hooked families: no gap found for J = 3, 6 or 7, for every M >= 1. I wrote out the J = 6 argument myself and it closes. I also checked the written J = 7 argument line by line. J = 3 had no argument in the report, so I wrote one (below).
4. Counts of oriented Skolem sequences (orders 4, 5, 8, 9, 12, 13 give 1, 1, 0, 3, 40, 96): correct.

CLAIM 1: THEOREM S (no gap found)
- (P) Labels: correct. Note that when M = 1 the range t = 1..M−1 is empty and so is [2J+1, JM+J]; the argument still holds. In orientation U, v_i = b_i + i is a cell that belongs to a different pair. It is used only as an offset (v_i + Jt with t >= 1), so nothing is labelled twice.
- (L) Lengths: correct. The first leaf has length b_i − a_i = i in both orientations. The leaf at v_i + Jt has length i + Jt. The mid–hub length is JM + i. The centre–mid length is JM + v_i, which covers [JM+J+1, m].
- (D) Strict decrease: correct. JM + v_i > JM + i because v_i >= J+1 > i. The largest leaf length i + J(M−1) is less than JM + i.
- Machine check: for every oriented Skolem sequence of order J in {1, 4, 5, 9, 12, 13} (1 + 1 + 1 + 3 + 40 + 96 sequences), my own checker accepts the construction for M = 1..25. For J = 4, 5, 9 it also accepts it for M = 1..60.
- My checker tests the definition directly: the labels are 0..m once, the lengths are 1..m once, lengths strictly decrease away from the root, and the edges can be added longest first with one new vertex each time.
- Wording fixes:
  - Say "t = 1..M−1, empty when M = 1".
  - Note that J = 1 is also covered, since order 1 has an oriented Skolem sequence.
  - The citation is Th. Skolem, "On certain distributions of integers in pairs with given differences", Math. Scand. 5 (1957) 57–68. It is still marked "citation not checked" in the report, so check it before it goes in the README. The mod-4 condition it gives is necessary for an oriented Skolem sequence to exist, not for a centre-0 placement to exist. The sentence should say so.

CLAIM 2: LAYERED NECESSITY (no gap found)
Full argument. Layered means: centre labelled 0, the mids are the top J labels JM+J+1..m, and the leaf lengths are exactly 1..JM.
- Each centre–mid length equals the mid's label, so those lengths are JM+J+1..m. That leaves JM+1..JM+J for the J mid–hub edges.
- Hubs and leaves fill 1..JM+J, so every mid is above its hub. Summing mid − hub over the J stems gives Σ mids − Σ hubs = Σ_{k=1..J} (JM+k). With Σ mids = Σ_{k=1..J} (JM+J+k), this gives Σ hubs = J².
- Each hub has exactly M leaves. Then Σ over leaves of (leaf − hub) = Σ_{1..JM+J} − J² − M·J².
- The leaf lengths |leaf − hub| sum to JM(JM+1)/2. This equals Σ(leaf − hub) + 2D, where D is the total length of leaves whose label is below their hub.
- Solving: 2D = J² − J(J+1)/2, so D = J(J−1)/4. D is an integer, so J(J−1) = 0 (mod 4), which means J = 0 or 1 (mod 4).

Machine check (layered_brute.py). This is an exhaustive count of layered graceful labellings, without the decreasing condition, so a zero is stronger than the claim needs:
- 0 labellings for J = 2 (M = 1, 2, 3), J = 3 (M = 1, 2, 3), J = 6 (M = 1) and J = 7 (M = 1).
- Positive control: 12 labellings for J = 4, M = 1; 64 for J = 4, M = 2; 44 for J = 5, M = 1. Every one of them has Σ hubs = J² and D = J(J−1)/4.

Wording fixes:
- Define "layered" explicitly, including "centre at 0".
- Say the argument never uses the decreasing condition; it is a fact about graceful labellings alone.
- Say it rules out only layered placements. The hooked families are not layered: J = 7 has a leaf of length 7M+1 > JM.
- Replace "comparing Σ lengths = Σ labels" with the two concrete sums above.

CLAIM 3: HOOKED FAMILIES (no gap found)
J = 6, written out. m = 6M+12. Stems: A(mid 6M+12, hub 5), B(6M+11, 7), C(6M+10, 8), D(6M+9, 4), E(6M+8, 9), F(6M+6, 3).

(P) Labels.
- Cells 1..9 are 1 (A leaf), 2 (F leaf), 3 (F hub), 4 (D hub), 5 (A hub), 6 (E leaf), 7 (B hub), 8 (C hub), 9 (E hub).
- From 10 upward, by label residue mod 6:
  - r4: C leaves 10..6M+4, then C's mid 6M+10.
  - r5: D leaves 11..6M+5, then B's mid 6M+11.
  - r0: F leaves 12..6M, then F's mid 6M+6, then A's mid 6M+12.
  - r1: B leaves 13..6M+7.
  - r2: E leaves 14..6M+2, then E's mid 6M+8.
  - r3: A leaves 15..6M+3, then D's mid 6M+9.

(L) Lengths, by residue mod 6:
- r0: B leaves 6..6M; centre–mid of F (6M+6) and of A (6M+12).
- r1: F's first leaf 1; D leaves 7..6M+1; mid–hub of A (6M+7).
- r2: C leaves 2..6M−4; mid–hub of C (6M+2); centre–mid of E (6M+8).
- r3: E's first leaf 3; F leaves 9..6M−3; mid–hub of F (6M+3); centre–mid of D (6M+9).
- r4: A's first leaf 4; A leaves 10..6M−2; mid–hub of B (6M+4); centre–mid of C (6M+10).
- r5: E leaves 5..6M−7; mid–hub of E (6M−1); mid–hub of D (6M+5); centre–mid of B (6M+11).
- Each class is complete. At M = 1 the empty ranges are A's 10..4, E's 5..−1 and F's 9..3, and the classes are still complete.

(D) Strict decrease.
- Centre–mid exceeds mid–hub on every stem: 6M+12 > 6M+7, 6M+11 > 6M+4, 6M+10 > 6M+2, 6M+9 > 6M+5, 6M+8 > 6M−1, 6M+6 > 6M+3.
- Largest leaf versus mid–hub: A max(4, 6M−2) < 6M+7; B 6M < 6M+4; C 6M−4 < 6M+2; D 6M+1 < 6M+5; E max(3, 6M−7) < 6M−1 (tightest, gap 2; at M = 1 it reads 3 < 5); F max(1, 6M−3) < 6M+3.
- The argument closes.

J = 7. I re-derived every residue line in (L) and every inequality in (D), including the M = 1 empties: hub 11's 6..−1, hub 8's 11..4, hub 6's 12..5 and hub 5's 9..2. All correct. The tightest case is hub 8: 4 < 6 at M = 1, and 7M−3 < 7M−1 in general.
- Wording fix in (P): "from 13 upward each residue mod 7 belongs to one hub" is not literally true. Hub 2's class starts at 9. Classes r0, r2, r3, r4, r5 end in mids (r0 in two: 7M+7 and 7M+14). Class r6 also ends in a mid (7M+13), and r1 ends in a leaf (7M+8). Replace the sentence with the explicit label table:
  - r6: 13..7M+6 (hub 10), then 7M+13.
  - r0: 14..7M (hub 5), then 7M+7 and 7M+14.
  - r1: 15..7M+8 (hub 7).
  - r2: 9..7M+2 (hub 2), then 7M+9.
  - r3: 17..7M+3 (hub 11), then 7M+10.
  - r4: 18..7M+4 (hub 6), then 7M+11.
  - r5: 19..7M+5 (hub 8), then 7M+12.

J = 3, argument supplied. m = 3M+6. Stems: (m, hub 2; 3t+4 for t = 1..M), (m−1, hub 4; 3t+2 for t = 1..M), (m−3, hub 3; 1 and 3t for t = 2..M).
- Lengths by residue mod 3:
  - r2: 2 (first leaf of hub 3), 5..3M+2 (hub 2), 3M+5.
  - r1: 1..3M−2 (hub 4), 3M+1, 3M+4.
  - r0: 3..3M−3 (hub 3), 3M, 3M+3, 3M+6.
- Labels: 1..5 directly. Then r0: 6..3M, 3M+3, 3M+6. r1: 7..3M+4. r2: 5..3M+2, 3M+5.
- Decrease: 3M+6 > 3M+4 > 3M+2; 3M+5 > 3M+1 > 3M−2; 3M+3 > 3M > max(2, 3M−3).
- M = 1 by hand: labels (9,2;7), (8,4;5), (6,3;1) give lengths {9,7,5}, {8,4,1}, {6,3,2}, which are 1..9 once and decrease along every path.

Machine check: my own checker accepts J = 3, 6 and 7 for M = 1..60. Mutation test: 2100 random label swaps in the J = 3, 6, 7 families (M = 1..7). Every swap the checker accepted gives back the same labelled tree, so no real change was ever accepted.

CLAIM 4: COUNTS (correct)
- osk.cpp enumerates Skolem sequences, then all L/U markings, from the report's definition.
- Skolem sequence totals: 6, 10, 504, 2656, 455936, 3040560 for J = 4, 5, 8, 9, 12, 13. These are twice the published counts up to reversal (3, 5, 252, 1328, 227968, 1520280), which is a sanity check on the enumerator.
- Oriented sequences: 1, 1, 0, 3, 40, 96, matching the report. J = 1 gives 1; J = 2, 3, 6, 7 give 0 (no Skolem sequences).
- At every order checked, each Skolem sequence has at most one valid marking. So it makes no difference whether you count sequences or (sequence, marking) pairs. Still, the README should say which it counts.
- Suggested status: "Observation (exhaustive enumeration)" or just "computed". The J = 16 and 17 existence claims were not refereed.

STATUS FOR THE README
Once the wording fixes are in and the second referee agrees, these can be marked Proved: Theorem S, the layered mod-4 necessity, and the J = 3, 6, 7 families. Novelty has not been checked against the literature. Skolem sequences are a standard tool in graceful labelling, so do a literature check before any novelty claim.

FILES (all in /home/user/graceful/src/attack2/referee_stems_D/; nothing committed; this directory is gitignored under src/attack2/; the binary was built in the scratchpad)
- ref.py: my checker, the three families and the Theorem S builder.
  - `python3 ref.py 60` checks J = 3, 6, 7 and Theorem S for J = 4, 5, 8, 9.
  - `./osk J print | python3 ref.py 25 J` checks every oriented sequence of order J.
- osk.cpp: the oriented Skolem enumerator. `./osk J` prints the counts.
- layered_brute.py: the exhaustive layered search. `python3 layered_brute.py J M`.

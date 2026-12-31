# Referee C on "different lengths for every tree" (distinct_B_31dec.md), 31 Dec 2026

## Verdict formed from the clean page alone
*(Committed before the first writer's page, the reports of referees A, or any other program was opened.)*

* **Theorem 1: no gap found.** Both parts, n − C·n^(9/10)·L and n − C·n^(8/9)·L^(1/4), follow from the page as written.
* **Theorem 2 with c = 1/130: no gap found.**
* **§7, c = 1/101: the sizes as printed fail one inequality.** With h = n^(3.025c), w = n^(1.025c), m = n^(5.025c) the term hw/m is n^(−0.975c), and it must be below n^(−c).
  **Mended by m = n^(5.075c):** then every inequality is strict, least slack 0.025c, as the page claims. A misprint, or a slip in one number; the value c = 1/101 stands.

*(Written afterwards. The misprint is confirmed: reader B's own program used m = 203/40 = 5.075. Corrected on the page. README 48 states both theorems correctly, and nothing there changes.)*

## What was pressed, line by line

| point | outcome |
|---|---|
| Order of the constants | Works. A₀ is fixed first, then the failure exponent K of the matching lemma (it depends only on the exponent of n in the lemma), then C₁ in ρ, then C. Theorem 1 needs no "large n" beyond what C absorbs; Theorem 2 needs strict exponents only |
| (F1)–(F4), (★) | Correct for all y ≥ Z_H at once, so parents may depend on the dealing. Each coin enters at most three terms |
| Matching lemma | Correct. Padding gives degree exactly Δ and no repeated pair; the errors add, with sum at most C/A₀; "no triple is favoured" uses Σ εP/D_i ≤ C(P/Δ)^(1/3) |
| Round lemma | Correct: both sums of squares, codegree 2κ, w+1 parent blocks for one length, and the "two ends" count (all intervals have B lengths, so of two that meet, each holds an end of the other) |
| Reserve of Theorem 1 | Correct: Res∩b is asked only after X_j∩b is used up, and the total asked over all rounds is below ρB/2 |
| Table of Theorem 1, both cases | Every line recomputed: largest exponents −1/10 and −1/9 |
| Theorem 2: Γ = 1, (3), (4), reserve | Correct: |f| = |f′|+|f_T| keeps the main term n_j/m; left-overs enter through earlier rounds only |

**Two hypotheses to write out (wording only).** The round lemma uses that every parent's number is at least Z_H, and that Z ≤ CM. Both hold wherever it is applied.

**Awkward trees, by hand.** One huge star: one high hub at number 0, all loss is in round H. √n stars of √n: all centres are low, κ is about √n/m + L. A path: no low or high crowding, all loss is hubs, E and small rounds. Two brooms: two high hubs. Pieces all of one size: nothing on the page uses unequal sizes.

## Program

[`construct_C.cpp`](check_distinct_C/construct_C.cpp), written from the page alone, builds the numbering of Theorem 1. (Matching: random greedy, not the bites.)

* **Structure.** All 376,460 rooted trees on 4 to 16 nodes, so every tree with every choice of root, four parameter sets each ([output](check_distinct_C/small_16.out)); 13 families at 300 to 12,000 nodes ([seed 1](check_distinct_C/big_1.out), [seed 2](check_distinct_C/big_2.out)). About 370 million assertions, none failed:
  windows one-sided, π one-to-one, (★), codegree ≤ 2κ, numbers 0..n−1 used once, served lengths all different, and *lost edges = exactly the sum of the lines of the table*.
* **At these sizes the reserve often runs short** (nearly always at 16 nodes or fewer). The page promises enough only for large n. The program then takes any free number, and children of such a node do not try.
* **Estimates.** Largest measured value divided by the page's bound with constant 1: (F1) 0.96, (F3) 0.63, (F4) 0.63, excess at numbers and at lengths 0.09, R(d) 0.59, round H 0.23, loads 0.45. The matching left fewer over than the first sum of the lemma alone in nearly every case.
* **What this does not say.** Nothing about the exponent 9/10: C·n^(−1/10)·ln n is above 1 at every size run.
* [`matching_C.cpp`](check_distinct_C/matching_C.cpp) ([output](check_distinct_C/matching_C.out)): the padding of the matching lemma is regular with no repeated pair. Its bites at Δ = 28 and 64 are too small to test the 1/3.
* [`exponents_C.py`](check_distinct_C/exponents_C.py) ([output](check_distinct_C/exponents_C.out)): all tables in exact fractions. This found the misprint.

## Lead: one strip per hub (argument written here, **not refereed**)

**Claim.** Every tree: at least n − C·n^(8/9)·L different lengths (now 9/10). Theorem 2 for every c < 1/90, for example c = 1/91 (now 1/101).

*Change.* Drop the strips of equal size g. In every block give high hub s **one** strip, of ⌊B·k_s/k⌋ numbers, in the same place in each block; the few numbers left at the end of a block belong to no strip, and π is undefined there.
π is still a shift inside each strip, so it is one-to-one. (★) still holds: y/2 lies between two numbers of one strip, which fixes the strip, hence the hub. (F1)–(F4) use nothing else about strips.

*Round H.* Hub s has at least q_H(B·k_s/k − 1 − ℓ(s)) places in a block in the mean, and k_s/m tops. The shift is now lost once per hub and block, not once per small strip. So with q_H = k/M, (1) becomes

  u_H ≤ C(m|H|² + √(m|H|nL) + m|H|L).

*Theorem 1.* h = n^(1/9), m = n^(2/9), w ≈ √m, k* = n^(2/3), so |H| ≤ n^(1/3). Then m|H|²/n = n^(−1/9); round 0 gives (k*/n)^(1/3)L = n^(−1/9)L; the fourth root gives n^(−1/9)L^(1/4); every other line is at most n^(−1/9).

*Theorem 2.* With q_H = (1+θ)k/M the surplus θk_s/m covers both the shift, at most 7|H|, and the chance error √(k_sL/m) + L, once m|H|/k* < n^(−c) and m/k* < n^(−2c) in powers of n. Then round H leaves nobody over.
With c = 1/91: h = n^(3.02c), w = n^(1.02c), m = n^(5.06c), k* = n^(48.6c), thin below n^(1−6.04c). All inequalities are strict (exact fractions). The binding pair is round 0 at low hubs against the shift at high hubs.

*Program.* The same assertions pass with this change ([to 12 nodes](check_distinct_C/small_12_onestrip.out), [families](check_distinct_C/big_1_onestrip.out)). Five hubs, 12,000 nodes: tops left over in round H fall from 1,688 to 363.
**Next:** one reader for this section; it is a page.

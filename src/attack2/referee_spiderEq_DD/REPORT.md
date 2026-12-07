<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE REPORT: No gap found in the claim. The two formulas and the three small cases are correct, and the proof is correct. The proof as written is not complete for a reader to follow, though (item 3).

I wrote the code in /home/user/graceful/src/attack2/referee_spiderEq_DD/ (ref.py, sym.py). I left no __pycache__ or binaries. I edited no other file. I did not read the helper's .py files. I read only REPORT.md, and I made no outside requests.

**1. Independent numeric check (ref.py, run as `python3 -B ref.py 3000`)**
- My checker works from the definition: centre 0, labels are exactly 1..m, edge lengths (including the centre-to-first-vertex edge) are exactly 1..m, strictly decreasing outward. It also tests that each stated "number" equals the actual |difference|.
- Both formulas pass for every a = 0..3000. That covers K = 4..6005, and a = 0 (K = 4, 5) and a = 1 (K = 6, 7) are included.
- The small cases K = 2 and K = 3 pass as printed.
- K = 1: the report gives only the numbers 4, 3, 2, 1, with no labels. The path with labels 4, 1, 3, 2 is valid, so the claim holds. I derived those labels myself.
- Negative controls: I shifted each label of each leg by ±1, for a in {0, 1, 2, 5, 30} in both families. All 1576 perturbations were rejected. Also rejected: a perturbed small case, two swapped labels, and reversed numbers on a leg.

**2. Symbolic proof (sym.py, sympy 1.14, a as a symbol)**
- (a) Every label equals the signed sum of the numbers, as a polynomial identity in a, u, v. This holds for A, B and every patch leg in both families.
  - A and B legs use signs (−,+,−).
  - The patch legs do NOT all follow the alternating pattern. Even case: T1 is (−,+,+), T2 is (−,+,−), T3 is (−,−,+). Odd case: T1 is (−,+,−), T2 is (−,−,−), T3 is (−,+,+), T4 is (−,+,−).
  - In every leg the first move is +, from the centre at 0, so the level-1 label equals the level-1 number. This checks out.
- (b) Interval bookkeeping. Each level of each family is written as an interval, and the single-vertex pieces are the patch legs. I verified symbolically that consecutive pieces satisfy hi_i + 1 = lo_{i+1}, that the first lo is 1, the last hi is m, and the sizes sum to m. The pieces are therefore disjoint and tile [1, m] for all a ≥ 0. Empty intervals at a = 0 are covered, because the chain identities are polynomial. The parity pieces are checked by hand: the even and odd families combine to an interval, as the report says.
  - Even numbers (19 pieces, in order): 1; [2, 2a+2] (B evens with A odds); 2a+3; 2a+4; [2a+5, 3a+4]; 3a+5; 3a+6; [3a+7, 4a+6]; 4a+7; 4a+8; 4a+9; [4a+10, 5a+9]; [5a+10, 6a+10]; 6a+11; [6a+12, 7a+12]; 7a+13; 7a+14; [7a+15, 8a+15]; 8a+16.
  - Even labels (19 pieces, in order): 1; 2; [3, 2a+3] (B odds with A evens); 2a+4; 2a+5; [2a+6, 3a+5]; 3a+6; 3a+7; [3a+8, 4a+7]; 4a+8; 4a+9; [4a+10, 5a+9]; 5a+10; [5a+11, 6a+11]; 6a+12; [6a+13, 7a+13]; 7a+14; [7a+15, 8a+15]; 8a+16.
  - Odd numbers (23 pieces): 1; [2, 2a+2]; 2a+3; 2a+4; 2a+5; [2a+6, 3a+6]; 3a+7; [3a+8, 4a+8]; 4a+9; 4a+10; 4a+11; [4a+12, 5a+12]; [5a+13, 6a+12]; 6a+13; 6a+14; 6a+15; [6a+16, 7a+15]; 7a+16; 7a+17; 7a+18; 7a+19; [7a+20, 8a+19]; 8a+20.
  - Odd labels (23 pieces): 1; 2; 3; [4, 2a+4] (B evens with A odds); 2a+5; 2a+6; 2a+7; [2a+8, 3a+8]; 3a+9; [3a+10, 4a+10]; 4a+11; [4a+12, 5a+12]; 5a+13; 5a+14; [5a+15, 6a+14]; 6a+15; 6a+16; [6a+17, 7a+16]; 7a+17; 7a+18; 7a+19; [7a+20, 8a+19]; 8a+20.
  - The report's printed interval lists agree with these tilings. The odd case lists levels only as merged intervals, not per family.
- (c) Strict decrease: every successive difference in every leg is linear in (a, u) or (a, v). I evaluated each at the two endpoints of the range (u = 1 and u = a with a ≥ 1; v = 1 and v = a + 1 with a ≥ 0) and found it positive. This covers all A, B and patch legs in both families, including a = 0 and a = 1.
  - At a = 0 the A family is empty and B has the single leg v = 1.
  - The tightest A condition is 3a+5−u > 2u+1, i.e. u ≤ a. The tightest B conditions are 6a+11−v > 2v (even) and 3a+7−v > 2v (odd), both with v ≤ a+1.

**3. Is the written proof complete for a person to follow? No, but nothing in it is wrong.**
These lines are asserted and not shown:
- Odd case, labels: no alternating-sum lines are given at all. The report says "Same layout", but the odd A and B formulas are not verified.
- Even case, B: "the same three lines give 2v+1, then 6a+12+v, then 6a+12−v" are not written out.
- Patch legs: "four explicit moves each" is shown only for even T3. The other six patch legs are not shown. Their sign patterns differ from the A/B pattern: even T1 ends with an up move, odd T3 has (−,+,+), and so on. The report's remark that A and B go "up, down, up, down" is true, but nothing says the patches differ.
- Even case, numbers: the pieces are said to be "consecutive", but the order of the 19 pieces is never listed. The reader must work out that 2a+3, 2a+4, 3a+6 and the others fall into the gaps.
- Even case, numbers, level 4: the merge of the A odd numbers and the B even numbers into [2, 2a+2] is stated, not argued. Similar parity merges are not mentioned in the label lists.
- Odd case: the interval lists are given with no assignment of pieces to families and levels, so the check cannot be followed without redoing it.
- Strict decrease: only one or two inequalities per family are given. The following are not stated: the rest of the A and B chains, T1, T2 and T4, and the T3 inequality m/4 > 1, which needs a ≥ 0 (m/4 = 2a+4 ≥ 4).
- Level-1 label = level-1 number (the first move is up from 0) is never stated.
- a = 0 and a = 1 are not discussed. The degenerate empty A family at a = 0 is handled implicitly by the interval notation.
- K = 1 has no labels given. K = 2 and K = 3 are "found by search, each checked", which is acceptable.
- The helper scripts named in the report (`rule4even.py` and the rest) were not consulted.

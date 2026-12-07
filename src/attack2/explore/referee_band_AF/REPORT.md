<!-- Helper hand-back, saved verbatim by the coordinator. -->

Verdict: the combined argument (topL §1 plus the referee_topL_AD repair) is complete.** For k = 2m+1 legs of length L, the number of band blocks is exactly (#CP(m,0))^{L−1}. Parts (a), (b) and (c) have no gap. Two steps are terse rather than wrong, and I give the full versions below. My own program agrees with the formula in every case it finished: 0 mismatches and 0 failures of the from-scratch re-check.

On the uniqueness question you raised: the graceful path labelling is unique here. It is not unique in general, but the setting adds the condition that makes it so: the labels are exactly 0..L and 0 sits at the end of the path (a_0 = 0, because x_0 = 0 is the centre). Decreasing lengths are not what forces it. Without the end condition it is not unique; on 0..L there are 2, 2, 4, 12, 16, 20, 60 graceful paths for L = 2..8. The argument never needs the decreasing-lengths condition for (a) or (b). Band blocks satisfy it automatically (see (c)).

**(a) Band order L, 1, L−1, 2, …: complete. Full write-up of the two terse steps:**
- **Setup.** Let a_j be the band of position j and a_0 = 0. Labels are used once, so (a_1..a_L) is a permutation of 1..L. Write x_j = a_j·k + u with u in [−m, m].
- **Where lengths can lie.** For j ≥ 2 the length is d_j·k ± (u − v), where d_j = |a_{j−1} − a_j| ≥ 1 and |u − v| ≤ 2m < k. For j = 1 the length is x_1 itself, which lies in band a_1 = d_1. So every length at position j lies in (d_j·k − k, d_j·k + k).
- **Sum at a position.** The k lengths at position j sum to d_j·k², because the offsets at positions j−1 and j are each a permutation of [−m, m] and cancel.
- **Induction on d = 1..L.** Hypothesis: for every d' < d, exactly one position has d_j = d', and its lengths are exactly band d'.
  - The value dk − m is in the length set. It can lie in (d_j·k − k, d_j·k + k) only if d_j is d − 1 or d.
  - The unique position with d_j = d − 1 uses exactly band d − 1, so dk − m sits at a position with d_j = d.
  - That position's k lengths avoid bands < d, which are already used. So they come from band d plus the m values (d+1)k − m … (d+1)k − 1 that still lie under d·k + k.
  - Band d is the k smallest values of that set, and the lengths must sum to d·k², which is the sum of band d. Hence the lengths are exactly band d.
  - A second position with d_j = d would have only m < k values left. So it does not exist.
- **Conclusion.** Each of d = 1..L occurs at exactly one position, and there are L positions, so (d_j) is a permutation of 1..L. Hence 0, a_1, …, a_L is a graceful labelling of the path on labels 0..L with 0 at an end.
- **Uniqueness, written in full** (the repair only says "the induction forces it").
  - Claim: a_t is the zigzag, and after t steps the used labels are an initial segment {0..p} together with a final segment {r..L}.
  - The t edges of lengths L, L−1, …, L−t+1 are exactly a_0a_1, …, a_{t−1}a_t.
  - The L − t unused labels form an interval spanning L − t − 1. So any pair at distance L − t contains a used label.
  - a_0 = 0 is a path end and already has its one edge. a_1, …, a_{t−1} already have two edges. So the edge of length L − t contains a_t and is the edge a_t a_{t+1}.
  - a_t is extreme on its side. Its neighbour at distance L − t on the far side is the opposite end of the unused interval. On the near side the neighbour is out of range or already used. So a_{t+1} is forced, and the zigzag follows.
  - Brute force (my pathcheck.py) confirms exactly one such labelling, the zigzag, for every L ≤ 10.
- **Correction to topL.** Its phrase "zigzag convergence forces …" is not an argument, as the repair already notes. The orders 3,1,4,2 and 4,1,3,2 have the same total, so totals alone cannot decide.

**(b) Lengths at each position fill a whole band: complete.** This is the induction above. The original "peel from the smallest band upwards" only becomes rigorous with the repair's window (d_j·k − k, d_j·k + k).

**(c) Reduction and count: complete. The details the report leaves implicit:**
- **Signs.** For j ≥ 2, the lengths at position j are d_j·k + s_j·(u_{j−1} − u_j) with a fixed sign s_j. [−m, m] is symmetric, so "the lengths fill band d_j" is equivalent to "u ↦ u_{j−1} − u_j is a bijection onto [−m, m]". Position 1 adds no condition.
- **Quotienting leg order.** Index each leg by its offset at position 1. These offsets are distinct, because position 1 fills band L. Then u_j is a permutation of [−m, m], and σ_j = u_j ∘ u_{j−1}^{−1} ranges independently over S = {σ : y − σ(y) is a bijection onto [−m, m]}.
- **Injective.** The unordered block determines every u_j, so it determines every σ_j. Distinct choice sequences therefore give distinct blocks.
- **Every sequence gives a block.** Labels are distinct, because each position fills a different band. Lengths fill bands d = L, L−1, …, 1 in order, so every length is used once and the lengths are automatically strictly decreasing outward. Labels lie in m+1..m+N.
- **The count.** #S = #CP(m,0): substituting y = i − (m+1) and τ = (n+1) − σ turns README's sum form into the difference form. Brute force gives 2, 6, 28, 244, 2544 for m = 1..5.
- **Constructive check.** I built a block from every sequence in S^{L−1} and checked each from the definition. Every sequence gave a valid block, and distinct sequences gave distinct blocks, for:
  - m = 1: L ≤ 7
  - m = 2: L ≤ 4
  - m = 3: L ≤ 3
  - m = 4: L = 2

**Independent enumeration: formula matches in every completed case.** bandenum.cpp is my own exhaustive search. It assigns lengths in decreasing order, opens only one fresh leg at a time so each unordered block is produced once, and re-checks every block from the definition.

| m | L | band blocks |
|---|---|---|
| 1 | 2..14 | 2^{L−1} |
| 2 | 2..7 | 6^{L−1}, ending at 46656 |
| 3 | 2..5 | 28^{L−1}, ending at 614656 |
| 4 | 2, 3 | 244, 59536 |
| 5 | 2 | 2544 |
| 6 | 2 | 35600 |

- **Range covered:** (m, L) for m = 1, L ≤ 14; m = 2, L ≤ 7; m = 3, L ≤ 5; m = 4, L ≤ 3; m = 5, 6 with L = 2.
- **Not covered:** the m = 4, L = 4 run was stopped at its time limit and is not counted.
- **Total blocks** agree with topL §3: 10, 24, 69, 203 (m = 1, L = 4..7); 348, 4036, 55111 (m = 2, L = 4..6); 28, 784, 86614, 15601662 (m = 3, L = 2..5).
- **New totals:** m = 1, L = 8..14: 617, 1915, 6032, 19122, 61400, 198144, 644810. m = 2, L = 7: 847380. m = 4, L = 3: 59536. m = 5, L = 2: 2544. m = 6, L = 2: 35600.

**Status.** With this report the band-block count has two independent referees, AD and AF, and neither found a gap. Under CLAUDE.md it can be marked **Proved**, provided the README cites the repaired argument, not topL's "zigzag convergence" sentence.

Files are in /home/user/graceful/src/attack2/explore/referee_band_AF/:
- bandenum.cpp
- pathcheck.py

I deleted the binary, there is no __pycache__, and I committed nothing.


## Corrections after the second reading (coordinator, 7 Dec 2026; from referee_band_AG)

AG found no gap in (a) or (b). To be read with the text above:
* Induction on d, base case: d_j ≥ 1, so the value k−m lies at a position with d_j = 1.
* Uniqueness: the invariant after t steps is: d_j = L−j+1 for j ≤ t; the used band numbers {a_0..a_t} are {0..p} ∪ {r..L}; a_t ∈ {p, r}; r−p−1 = L−t. At t = 0, a_0 = 0 has spare degree and the edge of length L is {0, L}, so a_1 = L (the sentence "a_0 already has its one edge" applies for t ≥ 1). "a_t is extreme on its side" means a_t ∈ {p, r}.

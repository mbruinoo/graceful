<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee F report on src/attack2/explore/allJ/REPORT.md, covering S(J,2,M) and the hub-set rule

VERDICTS
1. Theorem A (layered hub-set rule) and its necessity remark: no gap found.
2. Theorem B (hooked hub-set rule, M ≥ 2) and its necessity remark: no gap found. I checked (P), (L) and (D) line by line, including M = 2, where hub J+1 has an empty progression. Two hypotheses are used but not stated: J ≥ 3 and M ≥ 2 (details in section 2). Wording fixes are listed below.
3. The four families (J = 4s+1, 4s, 4s+3 with s ≥ 1; J = 4r+2 with r ≥ 2): no gap found. I wrote out (i) to (iv) for general s and r, including the smallest cases, where some blocks are empty. The full arguments are in section 3, ready for the README.
4. Coverage: no gap found. "Every J ≥ 3 with M ≥ 2, and M = 1 for J ≡ 0,1 (mod 4)" follows from Theorems A and B, the families, and README Theorem 20.3 for J = 3, 6 and 7.

MACHINE CHECKS
The code is mine, written from the report's tables only: /home/user/graceful/src/attack2/referee_stems_F/ref_allj.py. I did not read any allJ or centre0 code. It is not committed and no binaries are left.
- `pairs 3000`: for every J = 4..3000 except 6, all four conditions hold: H has J cells in [1,2J]; e is a bijection H → [J+1,2J] with differences exactly 1..J; the first leaves are exactly [1,2J]∖H with lengths exactly 1..J; the hooked conditions hold (J and J+1 in H, e(J) = J+1, e(J+1) = 2J, hub J has 0 first leaves, hub J+1 has 2, every other hub 1). 0 failures.
- `trees 80 40` checks the full tree against the definition: shape, labels 0..m once, lengths 1..m once, the growth definition run directly (edges longest first, each has exactly one foot already used), and decrease from 0 along every stem. Ranges: J = 4..80 (J ≠ 6), every M up to 40, with M ≥ 2 for the hooked families. 3003 trees, 0 failures. A second run did J = 81..400 at M ∈ {1,2,3,7} (M ≥ 2 when hooked): 1120 trees, 0 failures.
- Negative control: random label swaps were rejected 1966 of 1966 times.
- Brute force over the rule's own hypotheses, for every J = 2..9, both rules. I took up to 200 solutions (H, e, f) and built each placement for M up to 5: 0 failures. I found solutions only for the layered rule at J = 4, 5, 8, 9 and for the hooked rule at J = 7 (14 in total). The rule has none at J = 2, 3, 6. This agrees with the necessity remarks and with the report's claim that the hooked rule has no solution at J = 3 or 6. My brute force was too slow at J = 10 and stopped at the time limit, so it adds nothing there.

1. THEOREM A, checked
(P) [1,2J] = H ⊔ f(H). For a fixed t, the cells e+Jt with e ∈ [J+1,2J] form [J(t+1)+1, J(t+2)]. Over t = 1..M−1 they tile [2J+1, JM+J]. The mids JM+e tile [JM+J+1, m], with m = JM+2J.
(L)
- First leaves: 1..J.
- Progression leaves: d+Jt with t = 1..M−1, which tile [J+1, JM].
- Mid–hub: JM+d, which is [JM+1, JM+J].
- Centre–mid: JM+e, which is [JM+J+1, m].
(D)
- JM+e > JM+d because e − d = h ≥ 1.
- JM+d > d+J(M−1).
- JM+d > J ≥ every first-leaf length, for every M ≥ 1.
- README Theorem 7 then applies, rooted at the vertex labelled 0.
Necessity: Σe − Σh = Σd gives ΣH = J²; the sum of the leaves is J²+J, so Σ(f−h) = J; and J(J+1)/2 = J + 2D gives D = J(J−1)/4. This is only necessity for the rule's hypotheses. For layered labellings in general it is README Prop 20.2, which should be cited.

2. THEOREM B, checked
(P)
- Class J+1: J+1+Jt for t = 1..M gives 2J+1, .., JM+J+1.
- Class 2J: 2J+Jt for t = 1..M−2 gives 3J, .., JM. It is empty at M = 2.
- Classes e ∈ [J+2, 2J−1]: rows t = 1..M−1.
- So the progressions are [2J+1, JM+J+1] minus JM+J. That label is the mid of hub J+1.
- The mids JM+e+1 for e ∈ [J+2, 2J−1] are exactly [JM+J+3, m]. With JM+J and JM+J+2 they finish [2J+1, m].
(L)
- Hub J: 1+Jt for t = 1..M, i.e. J+1, .., JM+1.
- Hub J+1: J−1+Jt for t = 1..M−2. So JM−1 is the only missing value, and it is the mid–hub length of hub J+1.
- Other hubs: d+Jt for t = 1..M−1, with d ∈ [2,J]∖{J−1}.
- So the leaves give [J+1, JM+1] minus JM−1, plus the first leaves 1..J.
- Mid–hub lengths: JM−1, JM+2, and JM+d+1 = [JM+3, JM+J+1] minus JM+J.
- Centre–mid lengths: JM+J, JM+J+2, and [JM+J+3, m].
- The union is exactly 1..m.
(D)
- Hub J: JM+J+2 > JM+2 > JM+1.
- Hub J+1: JM+J > JM−1 > max(J, JM−J−1). Here JM−1 > J needs M ≥ 2.
- Other hubs: e − d = h ≥ 1, and JM+d+1 > max(J, d+J(M−1)).
Necessity: the hub sum, weighted by the number of first leaves, is J² − J + (J+1) = J²+1. The leaf sum is J²+J. So Σ(leaf − hub) = J−1 and D = (J²−J+2)/4, which is an integer iff J ≡ 2,3 (mod 4).
Unstated hypotheses:
- J ≥ 3 is needed so that d = 1 and d = J−1 are different hubs. At J = 2 they collide.
- M ≥ 2 is needed twice: for hub J+1 to have M leaves (2 + (M−2)), and for (D).

3. THE FOUR FAMILIES, general arguments (for the README)
Convention: a block indexed by j = 1..n with n < 1 is empty, and its hub, leaf and length lists are then empty, whatever the endpoints of the written range "a, .., b" say.

Family 1: J = 4s+1, k = 2s, s ≥ 1, so J = 2k+1, H = [k+1, 3k+1] and the slot set is [2k+2, 4k+2].
(ii) Slots.
- For i = 1..k+1, hub 2k+i goes to slot 2k+2i, so d = i. These hubs are [2k+1, 3k+1]; the slots are the even numbers in [2k+2, 4k+2].
- For i = k+2..2k+1, hub i−1 goes to slot 2i−1, so d = i. These hubs are [k+1, 2k]; the slots are the odd numbers in [2k+3, 4k+1].
- So the hubs are exactly H, the slots are exactly [2k+2, 4k+2], and d takes each value 1..2k+1 once.
Leaf blocks:

| block | hubs | leaves | lengths |
|---|---|---|---|
| A | [k+1, k+s] | [k+1−s, k] = [s+1, 2s] | 2j−1: odd 1..k−1 |
| B | k+s+1 | 4k+2−s = 3k+2+s (since k = 2s) | 3k+1−2s = 2k+1 = J |
| C | [k+s+2, 2k+1] | [1, s] | k+2j: even k+2..2k |
| D | 2k+2 | 3k+2 | k |
| E | [2k+3, 2k+2+s] | [4k+3−s, 4k+2] = [3k+3+s, 4k+2] | 2k+1−2j: odd k+1..2k−1 |
| F | [2k+s+3, 3k+1] | [3k+3, 3k+1+s] | k−2j: even 2..k−2 |

(i) The hubs of A..F are consecutive intervals with union [k+1, 3k+1] = H. Their counts are s+1+s+1+s+(s−1) = J.
(iii) The leaves are [1,s] ∪ [s+1,2s] = [1,k] together with 3k+2, [3k+3, 3k+1+s], 3k+2+s and [3k+3+s, 4k+2], which make [3k+2, 4k+2]. This is exactly [1, 4k+2] ∖ H.
(iv) The odd numbers 1..2k−1 come from A and E; the even numbers 2..2k come from F, D and C; and 2k+1 comes from B. Each value 1..J appears once.
Smallest case, s = 1 (J = 5): F is empty. Its hub range [8,7], leaf range [9,8] and length range "0..2" are all empty, and nothing else is affected. The explicit data are 3→2, 4→9, 5→1, 6→8, 7→10, with lengths 1, 5, 4, 2, 3.

Family 2: J = 4s, k = 2s, s ≥ 1, so J = 2k, H = [k, 3k]∖{2k} and the slot set is [2k+1, 4k].
(ii) Slots.
- h ∈ [k, 2k−1] goes to 4k−h ∈ [2k+1, 3k], with d = 4k−2h: the even numbers 2k, .., 2.
- h ∈ [2k+1, 3k] goes to 6k+1−h ∈ [3k+1, 4k], with d = 6k+1−2h: the odd numbers 2k−1, .., 1.
- So e is a bijection from H onto [2k+1, 4k] and d takes each value 1..2k once.
Leaf blocks:

| block | hubs | leaves | lengths |
|---|---|---|---|
| A | [k, k+s−1] | [s, 2s−1] | odd 1..k−1 |
| B | k+s | 3k+s | 2k |
| C | [k+s+1, 2k−1] | [1, s−1] | even k+2..2k−2 |
| D | [2k+1, 2k+s] | [4k+1−s, 4k] = [3k+s+1, 4k] | odd k+1..2k−1 |
| E | [2k+s+1, 3k−1] | [3k+1, 3k+s−1] | even 2..k−2 |
| F | 3k | 2k | k |

(i) The hub union is [k, 2k−1] ∪ [2k+1, 3k] = H.
(iii) The leaves are [1, k−1], the single cell 2k, and [3k+1, 4k]. This is exactly [1, 4k] ∖ H.
(iv) The odd numbers come from A and D; the even numbers 2..2k come from E, F, C and B.
Smallest case, s = 1 (J = 4): C and E are empty. Their ranges [4,3] and [6,5] are empty, and the length ranges "4..2" and "0..2" are empty. The explicit data are H = {2,3,5,6}, with slots 2→6, 3→5, 5→8, 6→7, leaves 2→1, 3→7, 5→8, 6→4, and leaf lengths 1, 4, 3, 2.

Family 3 (hooked): J = 4s+3, k = 2s+1, s ≥ 1, so J = 2k+1, H = [k+1, 3k+1] and the slot set is [2k+2, 4k+2].
Hooks: J = 2k+1 and J+1 = 2k+2 are both in H. e(2k+1) = 4k+3−(2k+1) = 2k+2 = J+1, and e(2k+2) = 6k+4−(2k+2) = 4k+2 = 2J.
(ii) Slots.
- h ∈ [k+1, 2k+1] goes to 4k+3−h ∈ [2k+2, 3k+2], with d = 4k+3−2h: the odd numbers 2k+1, .., 1.
- h ∈ [2k+2, 3k+1] goes to 6k+4−h ∈ [3k+3, 4k+2], with d = 6k+4−2h: the even numbers 2k, .., 2.
- So e is a bijection onto [2k+2, 4k+2] and d takes each value 1..J once.
Leaf blocks:

| block | hubs | leaves | lengths |
|---|---|---|---|
| A | [k+1, k+s+1] | [k−s−1, k−1] = [s, 2s] | 2j: even 2..k+1 |
| B | k+s+2 | 3k+s+3 | 2k+1 = J |
| C | [k+s+3, 2k] | [1, s−1] | k+2+2j: odd k+4..2k−1 |
| (none) | J = 2k+1 | no first leaf | — |
| D | 2k+2 = J+1 | k = 2s+1 and 4k+2 | k+2 and 2k |
| E | [2k+3, 2k+s+1] | [4k+3−s, 4k+1] = [3k+s+4, 4k+1] (since k−2s−1 = 0) | even k+3..2k−2 |
| F | 2k+s+2 | 3k+s+2 | k |
| G | [2k+s+3, 3k+1] | [3k+2, 3k+s+1] | k−2j: odd 1..k−2 |

(i) The hubs are consecutive and fill [k+1, 3k+1] = H. Hub J has no first leaf, hub J+1 has two, and every other hub has one.
(iii) The left leaves are [1, s−1] ∪ [s, 2s] ∪ {2s+1} = [1, k]. The right leaves are G, F, B, E and 4k+2, which together make [3k+2, 4k+2]. The union is exactly [1, 4k+2] ∖ H.
(iv) The odd numbers 1..2k+1 come from G, F, D, C and B. The even numbers 2..2k come from A, E and D.
Smallest case, s = 1 (J = 7): C and E are empty. Their hub ranges are [7,6] and [9,8]. The leaf range of C is [1,0], and the leaf range of E is [14,13]. Their written length ranges, "7..5" and "4..6", are empty by the j-range. The explicit data are 4→2, 5→1, 6→13, 8→{3,14}, 9→12, 10→11, with hub 7 bare, leaf lengths 2, 4, 7, 5, 6, 3, 1, and leaves {1,2,3,11,12,13,14}.

Family 4 (hooked): J = 4r+2, k = 2r+1, r ≥ 2, so J = 2k, H = {k−1} ∪ [k+1, 2k−2] ∪ [2k, 3k] and the slot set is [2k+1, 4k].
- |H| = 1 + (k−2) + (k+1) = 2k.
- The cells k and 2k−1 are not hubs.
- The hooks: J = 2k goes to 2k+1 = J+1, and J+1 = 2k+1 goes to 6k+1−(2k+1) = 4k = 2J.
(ii) Slots, with r−1 ≥ 1 so that no slot row is empty:

| hubs | slots | d |
|---|---|---|
| k−1 | 2k+2 | k+3 (even) |
| [k+1, k+r−1] | [3k+3−r, 3k+1] | even, from 2k down to 2k+4−2r = k+5 |
| [k+r, 2k−2] | [2k+3, 3k+1−r] = [2k+3, 2k+r+2] | odd, from 2k+1−2r = k+2 down to 5 (r of them) |
| 2k | 2k+1 | 1 |
| [2k+1, 2k+r−1] | [4k+2−r, 4k] | odd, from 2k−1 down to k+4 |
| 2k+r | 2k+r+3 = 3k+2−r | 3 |
| [2k+r+1, 3k] | [3k+2, 4k+1−r] | even, from k+1 down to 2 (r+1 of them) |

- The hubs are exactly H.
- In order, the slots are 2k+1, 2k+2, [2k+3, 2k+r+2], 2k+r+3, [3k+3−r, 3k+1], [3k+2, 4k+1−r] and [4k+2−r, 4k]. They tile [2k+1, 4k], using 3k+2−r = 2k+r+3.
- The even d are [2, k+1], k+3 and [k+5, 2k]: all even numbers up to 2k.
- The odd d are 1, 3, [5, k+2] and [k+4, 2k−1]: all odd numbers up to 2k−1.
Leaf blocks:

| hubs | leaves | lengths |
|---|---|---|
| k−1 | k−2 | 1 |
| [k+1, k+r−1] | [k−1−r, k−3] = [r, k−3] | even 4..k−1 |
| k+r | 3k+r | 2k |
| [k+r+1, 2k−2] | [1, r−1] | odd k+2..2k−3 |
| 2k+1 = J+1 | 2k−1 and 4k−1 | 2 and 2k−2 |
| [2k+2, 2k+r] | [4k−r, 4k−2] = [3k+r+1, 4k−2] | even k+1..2k−4 |
| [2k+r+1, 3k−2] | [3k+1, 3k+r−1] | odd 3..k−2 |
| 3k−1 | k | 2k−1 |
| 3k | 4k | k |

Hub 2k = J has no first leaf.
(i) The hubs listed are exactly H∖{2k}, each listed once. Hub J+1 has two first leaves and every other hub one.
(iii) The leaves are [1, k−2] ∪ {k} ∪ {2k−1} ∪ [3k+1, 4k]. This is exactly [1, 4k] ∖ H.
(iv) The even lengths are 2, [4, k−1], [k+1, 2k−4], 2k−2 and 2k: all even numbers up to 2k. The odd lengths are 1, [3, k−2], k, [k+2, 2k−3] and 2k−1: all odd numbers up to 2k−1. Count: 4(r−1) + 6 = J.
Smallest case, r = 2 (J = 10, k = 5): every j-block has exactly one element.
- Slots: 4→12, 6→16, 7→14, 8→13, 10→11, 11→20, 12→15, 13→19, 14→18, 15→17, with d = 8, 10, 7, 5, 1, 9, 3, 6, 4, 2.
- Leaves: 4→3, 6→2, 7→17, 8→1, 11→{9,19}, 12→18, 13→16, 14→5, 15→20, with lengths 1, 4, 10, 7, 2, 8, 6, 3, 9, 5.
- The family does not extend to r = 1 (J = 6): there the leaf block "k+2..2k−3" degenerates. J = 6 rightly stays with Theorem 20.3.

4. COVERAGE
- J ≡ 0 (mod 4), J ≥ 4, and J ≡ 1 (mod 4), J ≥ 5: Theorem A, so every M ≥ 1.
- J ≡ 3 (mod 4), J ≥ 7, and J ≡ 2 (mod 4), J ≥ 10: Theorem B, so M ≥ 2.
- J = 3 and 6: Theorem 20.3, every M ≥ 1.
- J = 7, M = 1: Theorem 20.3.
- So every J ≥ 3 has a placement for every M ≥ 2, and also for M = 1 when J ≡ 0,1 (mod 4) or J ∈ {3, 6, 7}. All of these have the centre at 0.
- The only open case with the centre at 0 is M = 1, J ≡ 2,3 (mod 4), J ≥ 10.
- One addition for the README. Through Lemma 20.4, S(K,2,1) also has a growth placement for K ≡ 1,2 (mod 4) and for K ∈ {4, 7, 8}. Together with the direct centre-0 cases (K ≡ 0,1 (mod 4), and K = 3, 6, 7), S(K,2,1) has a growth placement for every K except K ≡ 3 (mod 4), K ≥ 11. The report lists only what the reduction gives (K ≡ 1,2 and K ∈ {4, 7, 8}), so it does not show this combined coverage.

WORDING FIXES BEFORE "Proved"
1. Theorem B: state the hypotheses J ≥ 3 and M ≥ 2 in the statement itself, not only in the proof. Replace "two low leaves" with "two first leaves in [1,2J]".
2. Theorem B (P): the current sentence reads as though the mids and "the rest" fill [JM+J+3, m]. Replace it with: "the mids JM+e+1 (e ∈ [J+2, 2J−1]) are exactly [JM+J+3, m]; together with the mids JM+J and JM+J+2 and the progression label JM+J+1 they fill [2J+1, m]."
3. Both necessity remarks are necessity of the rule's hypotheses (the pairings), not of a placement. Say so. For Theorem A, cite Prop 20.2, which covers every layered labelling. For Theorem B, say that hub J+1 is counted twice and hub J not at all.
4. "Theorem S" is README Theorem 20.1. With e(h) = v_i, it is the case f(h) = h ± d(h): mark L gives f = h+d (= e), and mark U gives f = h−d.
5. Tables: state the convention that j-ranges with n < 1 are empty, together with their length lists (for example family 3 at s = 1, where E is written "2k−2, .., k+3" = "4..6"). In family 4, add "hub 2k = J has no first leaf". The family 1 leaf for block B should read 4k+2−s = 3k+2+s (it does). Family 2 should also note 4k+1−s = 3k+s+1.
6. §2's sentence "three things are checked by hand from the bounds below" should be replaced by the written arguments above.
7. §3 calls the checks "an Observation (J ≤ 2000)". Once refereed, the families are Proved, and the machine checks only support that. Do not leave two status words on the same claim.
8. Novelty: Morgan's 2001 thesis (Skolem-type sequences, then graceful trees) was not opened. Keep the novelty claim at "not found in the literature searched".

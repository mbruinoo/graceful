No gap found. The split bound T >= m + k/2 is proved. The consequence "hole insertion yields at least 6m+3 legs" is proved under the hypotheses stated below. Two wording points in the sources need fixing, and neither changes a conclusion.

Referee PP. I formed my view from the definitions before reading the earlier referee note (referee_topblock3_JJ), then compared.

## 1. What is claimed, and the argument line by line

Setting. A block at offset m with k legs (inner_i, outer_i) has labels L = [m+1, m+2k]. Both {inner} ∪ {outer} and {inner} ∪ {diff} partition L, so the diffs are exactly the outer labels. Hence each label is
- inner: it appears in exactly one leg, as the inner label;
- outer (not inner): it appears twice, once as outer and once as diff, possibly in the same leg.

Legs: if outer > inner, a = inner, b = diff, c = outer. If outer < inner, a = outer, b = diff, c = inner. In both cases a + b = c.

Split at T (topblock2 C1): every leg has [a>T] + [b>T] = [c>T]. Since a, b < c, the possibilities are:
- (i) all of a, b, c <= T, or
- (ii) c > T and exactly one of a, b > T.
Nothing else is allowed: c <= T forces both summands <= T, and c > T with both summands <= T gives 0 != 1.

Hence every leg has at least one summand <= T. In case (ii) it has exactly one, in case (i) two. The README and topblock3 phrase "each leg has exactly one summand <= T" is wrong for case (i). "At least one" is all the bound needs. The earlier referee JJ made the same remark.

Proof of T >= m + k/2.
1. There are k legs, each with >= 1 summand slot occupied by a label <= T. That gives >= k slots.
2. A label supplies at most 2 summand slots. An inner label occurs only in one leg. A non-inner label occurs once as outer and once as diff, so at most two slots. This holds even if the two occurrences are in the same leg (a = b = outer, inner = 2 outer).
3. There are T - m labels in [m+1, T]. So 2(T - m) >= k, i.e. T >= m + k/2. QED.

The argument uses neither T < m+2k nor any minimality. T = m+2k (all labels <= T) is a trivial split and the bound holds there as well. T = m is not a split, because every leg would have c > T and two summands > T.

Consequence (insertion). C1: S a block at offset m with k legs and a split T, H a block at offset T with j legs. Insertion gives a block at offset m with k + j legs. Hypotheses needed:
- (H1) The split bound above, T >= m + k/2.
- (H2) Lemma N applied to H: j >= 2T + 1.
- (H3) Lemma N applied to S: k >= 2m + 1.
Then k + j >= k + 2T + 1 >= k + 2m + k + 1 = 2k + 2m + 1 >= 2(2m+1) + 2m + 1 = 6m + 3. So the claim "at least 6m+3" is proved. It is conditional on Lemma N (a block at offset m needs k >= 2m+1), taken from topblock2 (Proved there; I did not re-derive it, but the enumeration below shows no blocks for k <= 2m at every (m, k) it covers).

Sharpness and small remarks.
- For k = 2m+1 the integrality of T gives T >= 2m+1, hence total >= 6m+4, so 6m+3 is not attained by a k = 2m+1 base, and rotation-type blocks have no split at all (my enumeration: m=1 k=3, m=2 k=5, m=3 k=7 have 0 splits). So the true minimum is at least 6m+4 for k=2m+1 and the claimed 6m+3 is a safe lower bound.
- For k = 2m+2 (ladder, T = 2m+1): total = 2m+2 + 4m+3 = 6m+5, the equality case of the displayed chain. README's "the ladder is the equality case and gives 6m+5" is correct: equality in 2(T-m) >= k.
- "Hole insertion" here means a single insertion at a split T with a top block H at offset T. The statement is about this one operation. The window 4m+3 <= k <= 6m+2 is not reachable by one insertion. Iterated insertion is covered too: the result of an insertion has split T+2j, and the bound still applies to it, but it has more legs anyway.

Recommended wording (README Split bound, topblock3 dead end 7):
"If a block with k legs at offset m has a split at T, then 2(T - m) >= k, i.e. T >= m + k/2: under a split every leg has at least one summand <= T (exactly one if c > T, two if all three are <= T), and each of the T - m labels in [m+1, T] is a summand at most twice. Hole insertion at a split T needs a top block H at offset T with j >= 2T+1 legs (Lemma N), so the result has k + j >= 2k + 2m + 1 >= 6m + 3 legs (using k >= 2m+1). The ladder (k = 2m+2, T = 2m+1) has equality in the split bound and gives 6m+5."
Status word: Proved, resting on Lemma N (topblock2). Brute force: "agrees for m <= 3" is right for k <= 9 (see below). Referee: JJ and PP.

## 2. Program

splitcheck.py (independent of the other code; written from the definition). It enumerates all blocks as follows: choose the inner set I (k of the 2k labels), O is the complement, the diff set must equal O, then backtrack over the bijection O -> I with |i - o| in O, diffs distinct, |i - o| < i. Every enumerated block is re-verified with a separate is_block. It lists every split T in (m, m+2k), tests 2(T-m) >= k, and records the minimum slack 2(T-m) - k.

insertcheck.py: from the definition, builds every hole insertion for S at offset 1 (k = 3..8, splits T <= 4) with every block H at offset T (j <= 8, only j >= 2T+1 are non-empty), and checks that the result is a block and that T + 2j is a split.

## 3. What was checked

All blocks, m = 1..3, k = 1..9 (counts match the earlier reports: m=3 k=9 has 368 blocks):
- Nonempty exactly for k >= 2m+1 (Lemma N is consistent: zero blocks for every k <= 2m, m <= 3).
- Blocks per (m,k): m=1: k=3..9: 2, 2, 4, 22, 75, 260, 1808; m=2: k=5..9: 6, 18, 20, 200, 1051; m=3: k=7..9: 28, 42, 368.
- (block, split) pairs: m=1: 1 (k=4), 5 (k=6), 14 (k=7), 41 (k=8), 257 (k=9); m=2: 2 (k=6), 11 (k=8), 55 (k=9); m=3: 5 (k=8); all other (m,k) in range: 0.
- Violations of T >= m + k/2: 0 in all of them.
- Tightness (slack 2(T-m)-k = 0) is attained at (m,k) = (1,4), (1,6), (1,8), (2,6), (2,8), (3,8). The k = 2m+2 ladder cases are among these ((1,4), (2,6), (3,8)). The k = 4m+2 case is (1,6). Other cases with slack 0 also occur ((1,8), (2,8)), so the ladder and the 4m+2 block are not the only equality cases at these sizes. Odd k: minimum slack 3 at (1,7), (1,9), (2,9) (slack has the parity of k, so it is at least 1; the minimum seen is 3).
- insertcheck.py: 70 insertions (S at m = 1, k = 4..8; H at offset 3 with j = 7, 8), 0 invalid results, every result has split T+2j; total legs seen 11 and 12 (>= 6m+3 = 9).

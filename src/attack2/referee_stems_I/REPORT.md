<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE I — m1hook/REPORT.md (centre-0 deals for the spider with J legs of length 3: J ≡ 3 mod 4, J ≥ 7, and J ≡ 2 mod 4, J ≥ 10)

VERDICTS
1. Lemma (M = 1 hooked rule): no gap found. The necessity remark is arithmetically right (ΣH = J²−2, leaves below their hub total (J²−J−10)/4), but its wording overreaches. It is a condition on the rule, not on the tree. Also, "exactly complementary to Theorem A" is not true at the small end: the rule has no solution at J = 3, and it does have solutions at J = 6. See the fixes below.
2. Section 2 family (J = 4s+3): no gap found. I proved all four points for general s ≥ 1, including s = 1 and s = 2 (written out below).
3. Section 3 family (J = 4r+2): no gap found in either sub-case: r even ≥ 2 (J ≡ 2 mod 8, J ≥ 10) and r odd ≥ 3 (J ≡ 6 mod 8, J ≥ 14). I proved all four points in general (written out below). The lower bounds are right. Just outside them:
   - J = 6 (r = 1, t = 0): the slot pairing still works, but the leaf rows repeat hubs and leaves and the lengths are not 1..6. So the formula fails, as the report says.
   - J = 3 (s = 0): the formula fails.
   - J = 2: meaningless.
   No smaller J in either class is covered by the formulas.
4. Combined claim: no gap found. Coverage:
   - J ≡ 0, 1 (mod 4), J ≥ 4: Theorems 20.6/20.8 (Families 1, 2) at M = 1.
   - J = 3 and J = 6: Theorem 20.3.
   - J ≡ 3 (mod 4), J ≥ 7: Section 2.
   - J ≡ 2 (mod 4), J ≥ 10: Section 3.
   Together that is every J ≥ 3.

MACHINE CHECKS (my own code, typed from the report's tables and the README; nothing from m1hook/ or allJ/ was read or used)
Files are in /home/user/graceful/src/attack2/referee_stems_I/: families.py, check.py, rule_search.py, claim4.py. Nothing is committed, no other files were edited, and no binaries or caches are left (I ran with python3 -B).
- check.py 4000: every J ≤ 4000 in the two classes, 1997 values, 0 failures, about 13 s. For each J it checks:
  - the four pairing conditions directly (hubs = H with none repeated, slots = E as a bijection, d = D as a multiset, leaves = L∖H with none repeated, leaf lengths = 1..J, and ΣH = J²−2);
  - the whole tree S(J,2,1) against the definition, not through Theorem 7: labels 0..3J once each, lengths 1..3J once each, and adding edges longest-first, every edge after the first brings exactly one new vertex;
  - separately, strict decrease along each leg from label 0.
  Mutation test: 2000 of 2000 random label swaps are rejected.
- Just outside the bounds, the pairing errors are:
  - J = 3: everything fails.
  - J = 6: the leaf-pairing items fail; the slot pairing is valid.
  - J = 2: everything fails.
- rule_search.py is an exhaustive search for the Lemma's hypotheses: hooked Skolem sequences, an orientation choice, and a backtracking slot pairing.

  | J | hooked Skolem sequences | hub sets with a leaf pairing and ΣH = J²−2 | also with a slot pairing |
  |---|---|---|---|
  | 2 | 1 | 0 | 0 |
  | 3 | 2 | 0 | 0 |
  | 6 | 38 | 38 | 25 |
  | 7 | 124 | 120 | 68 |
  | 10 | 12808 | 4598 | 1864 |

  J = 4, 5, 8 and 9 have no hooked Skolem sequence. I stopped J = 11 because it was not needed.

  One J = 6 solution, checked as a full tree, as (mid, hub, leaf): (12,1,2), (16,3,5), (14,6,10), (17,7,13), (15,8,11), (18,9,4), with H = {1,3,6,7,8,9}. So the Lemma alone covers every J ≡ 2, 3 (mod 4) except J = 3. At J = 3, (J²−J−10)/4 = −1 < 0, so the rule is impossible there; this matches the search.
- claim4.py 1000:
  - README Families 1 and 2 at M = 1 (mid J+e, hub h, leaf f): 499 values J ≤ 1000, 0 failures, checked against the definition.
  - Theorem 20.3 at M = 1, J = 3: (9,2,7), (8,4,5), (6,3,1). Passes.
  - Theorem 20.3 at M = 1, J = 6: (18,5,1), (17,7,13), (16,8,10), (15,4,11), (14,9,6), (12,3,2). Passes.

CLAIM 1 — LEMMA, checked
Notation: L = [1,2J−1] ∪ {2J+1}, E = {J} ∪ [J+2,2J], D = [1,J−1] ∪ {J+1}.
- Labels. The mids J+E = {2J} ∪ [2J+2,3J] are disjoint from L, and H ⊔ f(H) = L. With 0, this is 0..3J.
- Lengths.
  - Centre–mid lengths are J+e, which is {2J} ∪ [2J+2,3J].
  - Mid–hub lengths are J+e−h = J+d, which is [J+1,2J−1] ∪ {2J+1}.
  - Leaf lengths are 1..J.
  - The union is 1..3J.
- Growth. J+e − (J+d) = h ≥ 1, and J+d ≥ J+1 > |f−h|. Theorem 7, rooted at 0, finishes it.
- Necessity.
  - ΣE = (3J²+J)/2 − 1 and ΣD = (J²+J+2)/2, so ΣH = J²−2.
  - ΣL = 2J²+J+1, so Σ(f−h) = J+5.
  - J(J+1)/2 = Σ(f−h) + 2X, where X is the total of h−f over the leaves below their hub. So X = (J²−J−10)/4.
  - X is an integer only if J(J−1) ≡ 2 (mod 4), that is, J ≡ 2, 3 (mod 4).
  - X ≥ 0 also needs J ≥ 4, so J = 3 is excluded.

CLAIM 2 — WRITTEN ARGUMENT (for the README)
Setting: J = 4s+3, k = 2s+1, s ≥ 1, so J = 2k+1.
- L = [1,4k+1] ∪ {4k+3}.
- E = {2k+1} ∪ [2k+3,4k+2].
- D = [1,2k] ∪ {2k+2}: all even numbers 2..2k+2 and all odd numbers 1..2k−1.
- H = {k, k+1} ∪ [k+3, 3k+1], so |H| = 2 + (2k−1) = J.
Convention: a block indexed by h ∈ [a,b] or by j = 1..n is empty when b < a or n < 1, whatever its written endpoints say.

(i)+(ii) Slots. Each row gives the hubs, then the slot e, then d = e−h, then the slots used, then the number of hubs.
- k → 2k+1, d = k+1 (even, since k is odd).
- k+1 → 2k+3, d = k+2 (odd).
- [k+3, k+s+3]: e = 4k+8−h, d = 4k+8−2h runs over the even numbers k+3..2k+2. Slots [3k+5−s, 3k+5]. Count s+1.
- [k+s+4, 2k+2]: e = 4k+6−h, d runs over the even numbers 2..k−1. Slots [2k+4, 3k+2−s]. Count s.
- [2k+3, 2k+s+1]: e = 6k+5−h, d runs over the odd numbers k+4..2k−1. Slots [4k+4−s, 4k+2]. Count s−1.
- [2k+s+2, 2k+s+3]: e = 5k+6−h, d = 3, 1. Slots [3k+3−s, 3k+4−s]. Count 2.
- [2k+s+4, 3k+1]: e = 6k+7−h, d runs over the odd numbers 5..k. Slots [3k+6, 4k+3−s]. Count s−1.

These d endpoints use k = 2s+1, for example 2k+2−2s = k+3 and 2k−1−2s = k.
- Hubs. The ranges after the two singletons follow on without gaps from k+3 to 3k+1, because k+s+3 ≤ 2k+2 ⟺ s ≤ k−1. So the hub column is H.
- Slots. In increasing order they are 2k+1, 2k+3, [2k+4, 3k+2−s], [3k+3−s, 3k+4−s], [3k+5−s, 3k+5], [3k+6, 4k+3−s], [4k+4−s, 4k+2]. These are contiguous from 2k+3, so the slots are exactly E, each once.
- Differences. The even d are k+1, the evens in [k+3, 2k+2] and the evens in [2, k−1]: every even number 2..2k+2. The odd d are k+2, the odds in [k+4, 2k−1], 1, 3, and the odds in [5, k]: every odd number 1..2k−1. So d runs over D once.

(iii)+(iv) Leaves. Each row gives the hubs, then the leaves, then the lengths.
- k → k+2, length 2.
- k+1 → 1, length k.
- Hub k+2+j → leaf k−j, j = 1..s−1. Hubs [k+3, k+s+1], leaves [k−s+1, k−1], lengths 2j+2: the evens 4..k−1.
- k+s+2 → 3k+s+2 = 4k+1−s, length 2k.
- Hub k+s+2+j → leaf k−s+1−j, j = 1..s. Hubs [k+s+3, 2k+1], leaves [2, k−s], lengths k+2j: the odds k+2..2k−1.
- 2k+2 → 4k+3, length 2k+1.
- Hub 2k+2+j → leaf 4k+2−j, j = 1..s. Hubs [2k+3, 2k+s+2], leaves [4k+2−s, 4k+1], lengths 2k−2j: the evens k+1..2k−2.
- Hub 2k+2+s+j → leaf 4k+1−s−j, j = 1..s. Hubs [2k+s+3, 3k+1], leaves [3k+2, 4k−s], lengths k−2j: the odds 1..k−2.

- Hubs. They are k, k+1, then intervals that follow on without gaps from k+3 to 3k+1. That is H, each hub once.
- Leaves.
  - Low: 1, [2, k−s], [k−s+1, k−1], which is [1, k−1] (k−s = s+1 ≥ 2), and then k+2.
  - High: [3k+2, 4k−s], 4k+1−s, [4k+2−s, 4k+1], which is [3k+2, 4k+1], and then 4k+3.
  - L∖H = [1,k−1] ∪ {k+2} ∪ [3k+2,4k+1] ∪ {4k+3}, so the leaves are exactly L∖H, each once.
- Lengths.
  - Evens: 2, [4, k−1], [k+1, 2k−2], 2k. That is every even number up to 2k.
  - Odds: [1, k−2], k, [k+2, 2k−1], 2k+1. That is every odd number up to 2k+1.
  - Together they are 1..J, each once. Count: 2 + (s−1) + 1 + s + 1 + s + s = 4s+3. ∎

Smallest cases:
- s = 1 (J = 7, k = 3): the slot blocks [2k+3, 2k+s+1] and [2k+s+4, 3k+1] are empty, and so is the leaf block j = 1..s−1. The written ranges "2k−1..k+4", "k..5" (= "3..5") and "4..2s" are empty by count and must not be read as intervals of values.
  - Data: H = {3,4,6,7,8,9,10}.
  - Slots: 3→7, 4→9, 6→14, 7→13, 8→10, 9→12, 10→11, with d = 4, 5, 8, 6, 2, 3, 1.
  - Leaves: 3→5, 4→1, 6→12, 7→2, 8→15, 9→13, 10→11, with lengths 2, 3, 6, 5, 7, 4, 1.
- s = 2 (J = 11, k = 5): every j-block has one element.
  - Data: H = {5,6} ∪ [8,16].
  - Slots: 5→11, 6→13, 8→20, 9→19, 10→18, 11→15, 12→14, 13→22, 14→17, 15→16, 16→21.
  - Leaves: 5→7, 6→1, 8→4, 9→19, 10→3, 11→2, 12→23, 13→21, 14→20, 15→18, 16→17, with lengths 2, 5, 4, 10, 7, 9, 11, 8, 6, 3, 1.

CLAIM 3 — WRITTEN ARGUMENT (for the README)
Setting: J = 4r+2, k = 2r+1, r ≥ 2, so J = 2k.
- L = [1,4k−1] ∪ {4k+1}.
- E = {2k} ∪ [2k+2,4k].
- D = [1,2k−1] ∪ {2k+1}.
- H = {1, k} ∪ [k+3, 3k], so |H| = J.

(i)+(ii) Slots, common to both sub-cases:
- 1 → 2k, d = 2k−1.
- k → 3k+1, d = 2k+1.
- h ∈ [k+3, 2k+1] → 4k+3−h. The slots are [2k+2, 3k] and the d are the odds 1..2k−3.
- h ∈ [2k+2, 3k] → 6k+2−h. The slots are [3k+2, 4k] and the d are the evens 2..2k−2.

The hubs are H. The slots are 2k, 3k+1, [2k+2,3k] and [3k+2,4k], which is E. The d are D. This needs only k ≥ 2.

Leaves, common to both sub-cases:
- 1 → k+1, length k.
- k → k+2, length 2.
- Tail: hub 3k−i → leaf 3k+1+i, i = 0..r−1. Hubs [3k−r+1, 3k], leaves [3k+1, 3k+r], lengths the odds 1..k−2.
Then L∖H = [2, k−1] ∪ {k+1, k+2} ∪ [3k+1, 4k−1] ∪ {4k+1}.

Case r = 2q, q ≥ 1 (J ≡ 2 mod 8, J ≥ 10, k = 4q+1):
- Hub k+2+j → leaf k−j, j = 1..r−1. Hubs [k+3, k+r+1], leaves [k−r+1, k−1], lengths the evens 4..k−1.
- k+r+2 → 3k+r+2 = 4k−r+1, length 2k.
- Hub k+r+2+j → leaf k−r+1−j, j = 1..r. Hubs [k+r+3, 2k+1], leaves [2, k−r], lengths k+2j: the odds k+2..2k−1.
- Hub 2k+2+2m → leaf 4k−2−2m, m = 0..q−1. Lengths 2k−4−4m.
- Hub 2k+3+2m → leaf 4k+1−2m, m = 0..q−1. Lengths 2k−2−4m.

- Hubs. The two stride-2 blocks together are [2k+2, 2k+r+1]. The tail starts at 3k−r+1 = 2k+r+2. So the hubs are 1, k and then [k+3, 3k] without gaps: H, each once.
- Leaves.
  - Low: [2, k−r] ∪ [k−r+1, k−1] = [2, k−1], then k+1 and k+2.
  - High:
    - the tail [3k+1, 3k+r] = [3k+1, 4k−r−1];
    - the even numbers 4k−r, .., 4k−2 (the first stride block, q values);
    - the odd numbers 4k−r+1 (the single 3k+r+2) and 4k−r+3, .., 4k−1 (the second stride block without its first value 4k+1), q values in all;
    - and 4k+1.
    - Together this is [3k+1, 4k−1] ∪ {4k+1}.
  - So the leaves are exactly L∖H.
- Lengths. The stride blocks give the evens ≡ 2k−4 and ≡ 2k−2 (mod 4) between k+1 and 2k−2, ending at k+1 and k+3, since 2k−4−4(q−1) = 2k−4q = k+1. These are the two mod-4 classes of the evens in [k+1, 2k−2].
  - Evens: 2, [4, k−1], [k+1, 2k−2], 2k.
  - Odds: [1, k−2], k, [k+2, 2k−1].
  - So the lengths are 1..2k once each. Count: 2 + r + (r−1) + 1 + r + 2q = 4r+2. ∎

Smallest case r = 2 (J = 10, k = 5):
- H = {1,5} ∪ [8,15].
- Slots: 1→10, 5→16, 8→15, 9→14, 10→13, 11→12, 12→20, 13→19, 14→18, 15→17.
- Leaves: 1→6, 5→7, 15→16, 14→17, 8→4, 9→19, 10→3, 11→2, 12→18, 13→21, with lengths 5, 2, 1, 3, 4, 10, 7, 9, 6, 8.

Case r = 2t+1, t ≥ 1 (J ≡ 6 mod 8, J ≥ 14, k = 4t+3; useful identities 2k = k+4t+3 and 4k = 3k+4t+3):
- Hub k+2+j → leaf k−j, j = 1..3t. Hubs [k+3, k+3t+2], leaves [t+3, k−1], lengths the evens 4..6t+2.
- k+3t+3 → 3k+3t+3, length 2k = 8t+6.
- Hub k+3t+3+j → leaf t+2−j, j = 1..t. Hubs [k+3t+4, 2k], leaves [2, t+1], lengths 6t+4+2j: the evens 6t+6..8t+4.
- 2k+1 → 3k+2t+2, length 6t+4.
- Hub 2k+1+j → leaf 4k−j, j = 1..t−1. Hubs [2k+2, 2k+t], leaves [3k+3t+4, 4k−1], lengths 2k−1−2j: the odds 6t+7..8t+3.
- 2k+t+1 → t+2, length 2k−1 = 8t+5.
- Hub 2k+t+1+j → leaf 4k−t−j, j = 1..t. Hubs [2k+t+2, 2k+2t+1], leaves [3k+2t+3, 3k+3t+2], lengths 2k−2t−1−2j: the odds 4t+5..6t+3.
- 2k+2t+2 → 4k+1, length 6t+5.
- Tail: hubs [3k−2t, 3k], leaves [3k+1, 3k+2t+1], lengths the odds 1..4t+1.

- Hubs. They are 1, k and then [k+3, 3k] without gaps, since 3k−2t = 2k+2t+3. That is H, each once.
- Leaves.
  - Low: [2, t+1] ∪ {t+2} ∪ [t+3, k−1] = [2, k−1], then k+1 and k+2.
  - High: [3k+1, 3k+2t+1], 3k+2t+2, [3k+2t+3, 3k+3t+2], 3k+3t+3, [3k+3t+4, 4k−1], 4k+1. That is [3k+1, 4k−1] ∪ {4k+1}.
  - So the leaves are exactly L∖H.
- Lengths.
  - Evens: 2, [4, 6t+2], 6t+4, [6t+6, 8t+4], 8t+6. That is every even number up to 2k.
  - Odds: [1, 4t+1], 4t+3 = k, [4t+5, 6t+3], 6t+5, [6t+7, 8t+3], 8t+5. That is every odd number up to 2k−1.
  - Count: 2 + (2t+1) + 3t + 1 + t + 1 + (t−1) + 1 + t + 1 = 8t+6. ∎

Smallest case t = 1 (J = 14, k = 7): the block j = 1..t−1 is empty. Its written length range "8t+3..6t+7" (= "11..13") and leaf range [28, 27] are empty by count.
- H = {1,7} ∪ [10,21].
- Slots: 1→14, 7→22, 10→21, 11→20, 12→19, 13→18, 14→17, 15→16, 16→28, 17→27, 18→26, 19→25, 20→24, 21→23.
- Leaves: 1→8, 7→9, 21→22, 20→23, 19→24, 10→6, 11→5, 12→4, 13→27, 14→2, 15→25, 16→3, 17→26, 18→29, with lengths 7, 2, 1, 3, 5, 4, 6, 8, 14, 12, 10, 13, 9, 11.

Bounds. The slot pairing needs k ≥ 2, so r ≥ 1. The leaf formulas need r ≥ 2 (q ≥ 1) or r ≥ 3 (t ≥ 1). At t = 0 (J = 6) the formula breaks: it repeats hubs and leaves, as computed. The machine check confirms both sub-cases from their first value (J = 10, J = 14) up to 4000.

CLAIM 4
Checked as above. J ≡ 2 (mod 4) is covered at J = 6 (Theorem 20.3) and at every J ≥ 10 (Section 3); J = 2 is outside J ≥ 3. J ≡ 3 (mod 4) is covered at J = 3 (Theorem 20.3) and at every J ≥ 7 (Section 2). Theorem 20.6 holds for every M ≥ 1, so it applies at M = 1. The README Families 1 and 2 and Theorem 20.3 at M = 1 also pass my definition check (J ≤ 1000; J = 3, 6).

WORDING FIXES NEEDED BEFORE "Proved"
1. Replace "Theorem A" everywhere with "Theorems 20.6 and 20.8 (Families 1, 2)".
2. Necessity remark. Say "the hypotheses of the Lemma force ΣH = J²−2 and hence J ≡ 2, 3 (mod 4); this is a condition on the rule, not on the tree". Drop "exactly complementary".
3. Add the small-J facts:
   - At J = 3 the hypotheses are impossible: the total below the hubs would be −1.
   - At J = 6 they are satisfiable: 25 hub sets by exhaustive search, for example the explicit J = 6 placement above.
   So the Lemma covers J = 6 as well, and only J = 3 needs Theorem 20.3. Optional, but it would make J ≡ 2 (mod 4) uniform. This contrasts with Theorem 20.7 (the M ≥ 2 hooked rule), which has no solution at J = 6. Say so in the README so the two "hooked" rules are not confused. The Lemma's mids are {2J} ∪ [2J+2, 3J] with a leaf at 2J+1, which is the hook shape of §20.
4. Adopt the README's empty-block convention explicitly in both sections. These written value ranges are empty by count, not by interval:
   - Section 2 at s = 1: "k, .., 5" = "3..5", "2k−1, .., k+4" and "4, .., 2s".
   - Section 3 at t = 1: "8t+3, .., 6t+7" = "11..13".
5. Section 3 header: say "r ≥ 2, split as r = 2q (q ≥ 1, J ≡ 2 mod 8, J ≥ 10) and r = 2t+1 (t ≥ 1, J ≡ 6 mod 8, J ≥ 14)".
6. Section 3, case r even:
   - Write "the even numbers in [4k−r, 4k−2]" and "the odd numbers in [4k−r+3, 4k−1]", not "[4k−r, 4k−2]" and "[4k−r+3, 4k−1]", which read as full intervals.
   - Add the missing "Hubs" sentence: the stride blocks give [2k+2, 2k+r+1], and the tail [3k−r+1, 3k] starts at 2k+r+2.
7. Section 2. State "Hubs: the leaf-table hubs are k, k+1, [k+3, k+s+1], k+s+2, [k+s+3, 2k+1], 2k+2, [2k+3, 2k+s+2], [2k+s+3, 3k+1]". The report only says "the hub column covers H".
8. Status line. Replace "argument written ... not yet refereed" with the status word only after the second referee. The novelty sentence is fine as it stands: the leaf pairing is an oriented hooked Skolem sequence (O'Keefe 1961), and the literature check is still to do.
9. README updates when adopted:
   - Corollary 20.9(c) and the "Open" paragraph after it: the case "K ≡ 3 (mod 4), K ≥ 11" is now closed, and M = 1 is covered for every J ≥ 3 with the centre at 0.
   - The §13 sentence about there being no explicit dealing rule for any new family.
   - Add an INTUITION.md row, per CLAUDE.md.

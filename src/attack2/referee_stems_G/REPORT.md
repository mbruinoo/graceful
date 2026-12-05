<!-- Helper hand-back, saved verbatim by the coordinator. -->

1. Theorem A (layered hub-set rule): no gap found.
2. Theorem B (hooked hub-set rule, M >= 2): no gap found. The treatment of hub J, hub J+1, M = 2 and the covered or skipped labels and lengths is correct. Three places need wording fixes (listed below).
3. The four explicit families: no gap found for 4s+1 (s>=1), 4s (s>=1), 4s+3 (s>=1) and 4s+2 (r>=2). Nothing fails inside the stated parameter ranges. Several blocks are empty at the smallest parameters, and the report does not say so (see "Empty blocks").

Nothing is wrong. The only fixes are wording and a missing smallest-parameter remark.

MACHINE CHECKS
I wrote my own code from the report's tables and did not open allJ/ or centre0/. It is in /home/user/graceful/src/attack2/referee_stems_G/ (ref.py and thm.py only). I ran Python with -B, so there are no pycache files, binaries or other repo edits.

- ref.py transcribes the four block tables literally. It builds each tree and tests the definition directly: shape, labels 0..m once, lengths 1..m once, and strict decrease away from 0 on centre-mid, mid-hub and hub-leaf.
  - It also checks the pairing conditions themselves: slot bijection onto [J+1,2J] with differences 1..J, leaves = [1,2J] minus H, first-leaf lengths 1..J. For hooked it also checks e(J)=J+1, e(J+1)=2J, and that the two low leaves belong to J+1.
  - Result: s = 1..150 for J = 4s+1, 4s, 4s+3 and r = 2..150 for J = 4r+2, with M = 1..10 and M = 37 (M >= 2 for the hooked families). That is 6290 trees, with no failure. This reaches J = 602.
  - Edge cases:
    - Hooked at M = 1 is rejected, because hub J+1 would need two leaves, so the shape is wrong.
    - r = 1 (J = 6), s = 0 (J = 3) and J = 1 violate the pairing conditions, so the lower bounds are sharp.
    - 492 of 500 random label swaps are rejected. The 8 survivors are swaps of two leaves under the same hub, which give an equivalent valid tree.
- thm.py tests Theorems A and B as theorems, independent of the families, by enumerating arbitrary pairings.
  - Layered, J = 2..9: all slot pairings (counts 1, 3, 7, 23, 83, 405, 2113, 12657) and all compatible leaf pairings.
    - Leaf pairings exist at J = 4 (12), 5 (44), 8 (28724) and 9 (507552). None exist at J = 2, 3, 6, 7.
    - Every one passes the definition check for M = 1..4. That is 1,076,416 trees.
    - This agrees with the mod-4 necessity of the rule.
  - Hooked, J = 2..10: slot pairings and leaf pairings exist only at J = 7 (3 and 28) and J = 10 (152 and 26224). J = 3 has one slot pairing but no leaf pairing, J = 6 has no slot pairing, and J = 2, 4, 5, 8, 9 give no leaf pairings.
    - A sample of up to 20 leaf pairings per slot pairing passes for M = 2..5 (12272 trees).
    - This confirms the report's remark that the hooked rule has no solution at J = 3 and 6.

I did not recheck the other claims in REPORT.md: J = 3, 6 and 7 at M = 1, the M = 1 observation up to J = 35, the opening reduction, and the layer2 count.

CLAIM 1: THEOREM A, SENTENCE BY SENTENCE
Setting: stem h has mid JM+e, hub h, and M leaves f(h) and e+Jt for t = 1..M-1. The tree has the right shape, with M leaves per hub.

- (P) follows.
  - H and f(H) = [1,2J] minus H are disjoint and fill [1,2J].
  - The values e+Jt with e in [J+1,2J], t = 1..M-1 run over [2J+1, J+J(M-1)+... ] = [2J+1, JM+J] exactly once (the classes mod J are distinct because e is a bijection onto a complete residue system).
  - The mids JM+e fill [JM+J+1, JM+2J] = [.., m].
  - M = 1 gives an empty middle range, and that case is consistent.
- (L) follows.
  - First leaves give 1..J by hypothesis.
  - Progression leaf lengths are e+Jt-h = d+Jt, with d running over 1..J once. They tile [J+1, JM]. This is the step that uses the d-bijection, and the report does not say so.
  - Mid-hub lengths are JM+d, which is [JM+1, JM+J].
  - Centre-mid lengths are JM+e, which is [JM+J+1, JM+2J = m].
  - The four ranges are disjoint and cover 1..m.
- (D) follows.
  - Centre-mid JM+e > JM+d because e-d = h >= 1.
  - Mid-hub JM+d > d+J(M-1), the longest progression leaf, by J.
  - Mid-hub JM+d >= J+1 > J >= every first-leaf length, including M = 1.
  - Theorem 7 then applies.
- Necessity is correct as arithmetic: ΣH = Σe − Σd = J(3J+1)/2 − J(J+1)/2 = J². Then Σ(f−h) = J²+J − J² = J. So P−N = J and P+N = J(J+1)/2, giving N = J(J−1)/4. That is an integer iff J ≡ 0,1 mod 4.

CLAIM 2: THEOREM B (M >= 2)
Slot set: the other hubs have e in [J+2, 2J−1], with d in [2,J] minus {J−1}.

- (P) follows.
  - Hub J has progression J+1+Jt for t = 1..M, so its class (residue 1 mod J) fills [2J+1, JM+J+1] completely.
  - The class of 2J is only t = 1..M−2, so it stops at JM and the value JM+J is missing. That value is exactly the mid of hub J+1.
  - Every other class e+Jt, t = 1..M−1, covers its residue in [2J+1, JM+J−1].
  - So the progression leaves are [2J+1, JM+J+1] minus {JM+J}.
  - The mids are JM+J, JM+J+2 and JM+e+1 for e in [J+2, 2J−1] (which is [JM+J+3, m]). Together with the progressions they fill [2J+1, m] exactly. Note JM+J+1 is the top leaf of hub J.
  - At M = 2 the J+1 hub has no progression, the 2J class is empty in range, and 3J is the mid. It is consistent.
- (L) follows.
  - Progression lengths:
    - Hub J gives 1+Jt for t = 1..M, which is [J+1, JM+1] in the class d = 1.
    - Hub J+1 gives J−1+Jt for t = 1..M−2, which is the class d = J−1 minus its top value JM−1.
    - Other hubs give d+Jt for t = 1..M−1.
    - Together they are [J+1, JM+1] minus {JM−1}.
  - Mid-hub lengths:
    - JM−1 for hub J+1, which fills the hole.
    - JM+2 for hub J.
    - JM+d+1 for the other hubs, which is [JM+3, JM+J+1] minus {JM+J}.
  - Centre-mid lengths: JM+J, JM+J+2, and [JM+J+3, m]. The missing JM+J comes from hub J+1's mid.
  - Together with the first leaves 1..J, these are exactly 1..m. JM+1 is a progression length and JM+2 is hub J's mid-hub length. J−1 ≠ 1 needs J >= 3.
- (D) follows, including the special hubs.
  - Hub J: JM+J+2 > JM+2 > JM+1, its top leaf length.
  - Hub J+1: JM+J > JM−1. The progression maximum is JM−J−1 < JM−1. The low leaves have length <= J < JM−1, which needs J(M−1) > 1, i.e. M >= 2. The M >= 2 condition is therefore genuinely needed here and nowhere else.
  - Other hubs: JM+e+1 > JM+d+1 > d+J(M−1), and JM+d+1 > J.
- Necessity: ΣH = J² again. Leaf labels sum to J²+J. The hub labels counted with multiplicity (J+1 twice, J absent) sum to J²+1. So Σ(f−h) = J−1, N = (J²−J+2)/4, an integer iff J ≡ 2,3 mod 4. Correct.

CLAIM 3: THE FOUR FAMILIES, GENERAL ARGUMENT
In each family I checked hubs = H, slots a bijection with differences 1..J, leaf labels = [1,2J] minus H, and first-leaf lengths = 1..J once. Everything below holds for all s (resp. r) in the stated range.

(a) J = 4s+1, k = 2s, J = 2k+1, H = [k+1, 3k+1]
- Slots:
  - i = 1..k+1 gives hubs [2k+1, 3k+1] and slots 2k+2i (all even values in [2k+2, 4k+2]), with d = i.
  - i = k+2..2k+1 gives hubs [k+1, 2k] and slots 2i−1 (odd values in [2k+3, 4k+1]), with d = i.
  - Hubs, slots [J+1, 2J], and d = 1..J are all exact.
- Blocks (hubs, leaves, lengths):
  - A: hubs [k+1, k+s], leaves [s+1, 2s], lengths odd 1..k−1.
  - B: hub k+s+1, leaf 4k+2−s = 3k+s+2, length 2k+1 = J.
  - C: hubs [k+s+2, 2k+1], leaves [1, s], lengths even k+2..2k.
  - D: hub 2k+2, leaf 3k+2, length k.
  - E: hubs [2k+3, 2k+s+2], leaves [3k+s+3, 4k+2], lengths odd k+1..2k−1.
  - F: hubs [2k+s+3, 3k+1], leaves [3k+3, 3k+s+1], lengths even 2..k−2.
- The hubs of A..F are contiguous and equal [k+1, 3k+1].
- Right leaves are D, F, B, E = [3k+2, 4k+2]. Left leaves are A and C = [1, k]. This is [1,2J] minus H.
- Lengths are the odd numbers 1..2k−1 (A, E), the even numbers 2..2k (F, D, C), and 2k+1 (B).
- Block sizes s+1+s+1+s+(s−1) = 4s+1.

(b) J = 4s, k = 2s, J = 2k, H = [k, 3k] minus {2k}
- Slots:
  - h in [k, 2k−1] gives slots [2k+1, 3k] with even d = 2k..2.
  - h in [2k+1, 3k] gives slots [3k+1, 4k] with odd d = 2k−1..1.
- Blocks:
  - A: hubs [k, k+s−1], leaves [s, k−1], lengths odd 1..k−1.
  - B: hub k+s, leaf 3k+s, length 2k.
  - C: hubs [k+s+1, 2k−1], leaves [1, s−1], lengths even k+2..2k−2.
  - D: hubs [2k+1, 2k+s], leaves [3k+s+1, 4k], lengths odd k+1..2k−1.
  - E: hubs [2k+s+1, 3k−1], leaves [3k+1, 3k+s−1], lengths even 2..k−2.
  - F: hub 3k, leaf 2k, length k.
- Hubs are [k, 2k−1] and [2k+1, 3k], which is H.
- Leaves are [1, k−1], {2k}, and [3k+1, 4k], which is [1, 4k] minus H.
- Lengths are all odd 1..2k−1 and all even 2..2k.

(c) J = 4s+3, k = 2s+1, J = 2k+1, H = [k+1, 3k+1] (hooked)
- Slots:
  - h in [k+1, 2k+1] gives slots [2k+2, 3k+2] with odd d = 2k+1..1.
  - h in [2k+2, 3k+1] gives slots [3k+3, 4k+2] with even d = 2k..2.
  - In particular e(J) = e(2k+1) = 2k+2 = J+1 and e(J+1) = 4k+2 = 2J, as Theorem B needs.
- Blocks:
  - A: hubs [k+1, k+s+1], leaves [s, k−1], lengths even 2..k+1.
  - B: hub k+s+2, leaf 3k+s+3, length J.
  - C: hubs [k+s+3, 2k], leaves [1, s−1], lengths odd k+4..2k−1.
  - D: hub 2k+2 (hub J+1) has leaves k and 4k+2, lengths k+2 and 2k.
  - E: hubs [2k+3, 2k+s+1], leaves [4k+3−s, 4k+1], lengths even k+3..2k−2.
  - F: hub 2k+s+2, leaf 3k+s+2, length k.
  - G: hubs [2k+s+3, 3k+1], leaves [3k+2, 3k+s+1], lengths odd 1..k−2.
- Hub 2k+1 = J has no leaf.
- Left leaves are [1, k]. Right leaves are G, F, B, then E and D's 4k+2, which is [3k+2, 4k+2].
- The leaf set is [1,2J] minus H.
- Lengths:
  - The evens are 2..k+1 (A), k+3..2k−2 (E) and 2k (D).
  - The odds are 1..k−2 (G), k (F), k+2 (D), k+4..2k−1 (C) and 2k+1 (B).
  - Together these give 1..2k+1 = 1..J.
- Count: (s+1)+1+(s−1)+2+(s−1)+1+s = 4s+3 = J.

(d) J = 4r+2, k = 2r+1, J = 2k (hooked), H = {k−1} ∪ [k+1, 2k−2] ∪ [2k, 3k]
- Slots (differences):
  - k−1 → 2k+2, d = k+3.
  - [k+1, k+r−1] → [3k+3−r, 3k+1], even d = k+5..2k.
  - [k+r, 2k−2] → [2k+3, 3k+1−r], odd d = 5..k+2.
  - 2k = J → 2k+1 = J+1, d = 1.
  - [2k+1, 2k+r−1] → [4k+2−r, 4k], odd d = k+4..2k−1. (hub 2k+1 = J+1 has e = 4k = 2J)
  - 2k+r → 2k+r+3 = 3k+2−r, d = 3.
  - [2k+r+1, 3k] → [3k+2, 4k+1−r], even d = 2..k+1.
- The slots tile [2k+1, 4k]. The lone slot 3k+2−r of the hub 2k+r equals 2k+r+3, which fills the gap between [2k+3, 3k+1−r] and [3k+3−r, 3k+1]. The differences are:
  - Evens: 2..k+1, k+3, k+5..2k.
  - Odds: 1, 3, 5..k+2, k+4..2k−1.
  - Together they are 1..J.
- Leaves:
  - k−1 → k−2, length 1.
  - [k+1, k+r−1] → [r, k−3], even lengths 4..2r.
  - k+r → 3k+r, length 2k.
  - [k+r+1, 2k−2] → [1, r−1], lengths k+2..2k−3.
  - 2k+1 → 2k−1 and 4k−1, lengths 2 and 2k−2.
  - [2k+2, 2k+r] → [4k−r, 4k−2], lengths 2k−4..k+1.
  - [2k+r+1, 3k−2] → [3k+1, 3k+r−1], lengths k−2..3.
  - 3k−1 → k, length 2k−1.
  - 3k → 4k, length k.
- Lengths are the evens 2, 4..k−1, k+1..2k−4, 2k−2, 2k and the odds 1, 3..k−2, k, k+2..2k−3, 2k−1, which is all of 1..2k.
- Leaf set: left [1, k−2] ∪ {k} ∪ {2k−1}, right [3k+1, 3k+r−1] ∪ {3k+r} ∪ [4k−r, 4k] with 4k−r = 3k+r+1. This is [1, 4k] minus H.

Empty blocks (the report omits this)
- The report never says which blocks are empty at the smallest parameter. In every case the arithmetic goes through with the convention that a range lo..hi with hi < lo is empty (README §20 states that convention for the stem trees):
  - 4s+1 at s = 1 (J = 5): F is empty. Lengths are 1, 2, 3, 4, 5 from A, D, E, C, B.
  - 4s at s = 1 (J = 4): C and E are empty. Hubs 2, 3, 5, 6 get leaves 1, 7, 8, 4 with lengths 1, 4, 3, 2.
  - 4s+3 at s = 1 (J = 7): C and E are empty.
  - 4r+2 at r = 2 (J = 10): nothing is empty; every range has one element.
- The lower limits are sharp: r = 1 (J = 6), s = 0 (J = 3) and J = 1 all fail the pairing conditions, and my exhaustive enumeration found no solution at J = 3 or 6.

WORDING FIXES BEFORE "Proved"
1. The report calls the J mod 4 statements "Necessity". They are necessary for the rule only, not for the tree: a layered labelling of the tree needs it only through Proposition 20.2, and the hub-set rule is a sufficient construction. Say "necessary for the rule".
2. Theorem A (L): add one sentence that d+Jt tiles [J+1, JM] because d runs over 1..J once (this is where the slot-difference hypothesis is used).
3. Theorem B (P)/(L): state the slot set of the other hubs, e in [J+2, 2J−1] with d in [2,J] minus {J−1}. State that the progression labels are [2J+1, JM+J+1] minus {JM+J}, and that JM+J is hub J+1's mid. State explicitly that JM−1 is the hole in the progression lengths and is refilled by hub J+1's mid-hub length, and that J−1 ≠ 1 needs J >= 3.
4. Theorem B (D), hub J+1: say that the low-leaf bound J < JM−1 is where M >= 2 is used, and that the progression is empty at M = 2.
5. Section 2: replace "checked by hand from the bounds below" with the full block tables including the leaf ranges. The report lists lengths but not leaf or hub ranges (A..F hubs and leaves above). Add the empty-block remark and say the smallest allowed parameters are s = 1 for the first three families and r = 2 for 4r+2.
6. Theorem 7 in the README is stated for labels 1..n rooted at the vertex labelled 1. The report uses labels 0..m, so say "rooted at the vertex labelled 0 (label 1 after shifting)".
7. Status: the report's own header says "awaiting referees". The exhaustive checks (J <= 602 via my ref.py, and 1,076,416 layered plus 12272 hooked trees from arbitrary pairings) are Observations. The "J ≤ 2000" check in §3 is the report's own and I did not rerun it. The proofs above are complete for J = 4s, 4s+1 (s >= 1), 4s+3 (s >= 1) and 4s+2 (r >= 2), M >= 1 (A) and M >= 2 (B).
8. Novelty: the report itself notes that Morgan's thesis (2001) was not opened, so no novelty claim should be made. Gracefulness of S(J,2,M) is Classical (symmetrical trees, Bermond and Sotteau), and only the growth-placement property is new in this repo.

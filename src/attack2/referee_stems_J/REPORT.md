<!-- Helper hand-back, saved verbatim by the coordinator. -->

1. Lemma (M=1 hooked rule): no gap found. All sentences follow, with wording fixes below.
2. Section 2 (J=4s+3, s>=1): no gap found. Tables verified for general s, and by machine for s=1..1500.
3. Section 3 (J=4r+2, r>=2), both sub-cases: no gap found. Verified for general r, and by machine for r=2..1500, including the smallest r of each parity (r=2 even, J=10; r=3 odd, J=14).
I tried to break each claim and found no counterexample. The report may say "Proved" once the wording fixes below are made. Novelty and the "Theorem A" statements were not assessed.

MACHINE CHECKS
- Code: /home/user/graceful/src/attack2/referee_stems_J/ref.py. It is one file, written from the report tables only. I did not read or reuse anything in m1hook/ or allJ/. No caches or binaries were left (run with python3 -B). I did not commit or edit anything else.
- For each s or r, ref.py builds the hub set H, the slot map e and the leaf map f row by row from the tables. It asserts no hub is assigned twice.
- It then checks the Lemma hypotheses directly:
  - H is a J-subset of L;
  - the slots are exactly E;
  - the differences e(h)-h are exactly D;
  - the leaves are exactly L minus H;
  - the leaf lengths are 1..J once each.
- It builds the spider (centre 0, mid J+e, hub h, leaf f(h)) and checks the definition, not the Lemma's proof:
  - labels are 0..3J, each once;
  - lengths are 1..3J, each once;
  - lengths strictly decrease along every path from 0;
  - edges added longest-first always attach to the existing component (growth order).
- It also checks the report's stated side data:
  - the d-progressions per block (first value, last value, step 2);
  - the seven odd-family slot ranges;
  - the stated even and odd length lists, for the odd family and for the r-odd case.
- Result: odd s=1..1500 and even r=2..1500 (both parities of r) all pass, 0 failures. The even formulas correctly fail at r=0 and r=1 (J=2, 6), and the odd formulas fail at s=0 (J=3), as the report says.
- A malformed input is rejected by the checker.

CLAIM 1: THE LEMMA, SENTENCE BY SENTENCE
- Labels: follows. J+E = {2J} ∪ [2J+2,3J], and H ⊔ f(H) = L holds because f is a bijection onto L∖H. L, J+E and {0} are disjoint and their union is [0,3J], because 2J is not in L and 2J+1 is not in J+E.
- Lengths: follows. Centre-mid is J+e, giving {2J} ∪ [2J+2,3J]. Mid-hub is J+d, giving [J+1,2J-1] ∪ {2J+1}. Leaf lengths are 1..J. These tile 1..3J exactly.
- Decrease: follows. J+e > J+d because d = e-h and h >= 1. J+d >= J+1 > J >= |f-h|. Theorem 7, as stated for labels 0..m, then gives a growth placement.
- Necessity (my arithmetic):
  - ΣH = ΣE-ΣD = J²-2 is correct.
  - ΣL = 2J²+J+1, so Σf(H) = J²+J+3 and Σ(f-h) = J+5.
  - With P = sum of lengths of leaves above their hub and N = sum of lengths of leaves below their hub, P-N = J+5 and P+N = J(J+1)/2, so N = (J²-J-10)/4.
  - N is an integer iff J(J-1) ≡ 2 (mod 4), i.e. J ≡ 2,3 (mod 4). Correct.
  - This shows only that the M=1 rule can exist for J ≡ 2,3 (mod 4) and only those. "Exactly complementary to Theorem A" depends on Theorem A's range, which I did not check (Theorem A is not in README.md under that name).

CLAIM 2: SECTION 2 (J=4s+3, k=2s+1), GENERAL ARGUMENT
- Set-up: L = [1,4k+1] ∪ {4k+3} and E = {2k+1} ∪ [2k+3,4k+2]. Also D = [1,2k] ∪ {2k+2}.
- The hub counts are 1+1+(s+1)+s+(s-1)+2+(s-1) = 4s+3.
- Hubs: the leaf-table hub rows are k; k+1; [k+3,k+s+1]; k+s+2; [k+s+3,2k+1]; 2k+2; [2k+3,2k+s+2]; [2k+s+3,3k+1]. Their union is {k,k+1} ∪ [k+3,3k+1] = H. The slot-table rows partition the same H differently, and both partitions are exact.
- Slots, row by row (the report's "slot ranges" list is sorted by slot, not by table order):
  - k → 2k+1.
  - k+1 → 2k+3.
  - Row 3, slot 4k+8-h: [3k+5-s, 3k+5].
  - Row 4, slot 4k+6-h: [2k+4, 3k+2-s].
  - Row 5, slot 6k+5-h: [4k+4-s, 4k+2].
  - Row 6, slot 5k+6-h: {3k+4-s, 3k+3-s}.
  - Row 7, slot 6k+7-h: [3k+6, 4k+3-s].
  - Consecutive ranges join with no overlap: …3k+2-s | 3k+3-s, 3k+4-s | 3k+5-s…3k+5 | 3k+6…4k+3-s | 4k+4-s…4k+2. The result is exactly E.
- Differences d (rows 3 to 7 have slope -2, so their d values step by 2):
  - Row 3: 2k+2 down to k+3.
  - Row 4: k-1 down to 2.
  - Row 5: 2k-1 down to k+4.
  - Row 6: 3, 1.
  - Row 7: k down to 5.
  - Hub k gives d = k+1 and hub k+1 gives d = k+2.
  - Since k is odd, the evens are [2,k-1], k+1 and [k+3,2k+2], which is every even in [2,2k+2].
  - The odds are 1, 3, [5,k], k+2 and [k+4,2k-1], which is every odd in [1,2k-1].
  - This is D, since 2k is even.
- Leaves, with k-2s = 1 and k-s = s+1:
  - Lows: leaf 1 (hub k+1); k-j for j=1..s-1 gives [s+2,2s]; k-s+1-j for j=1..s gives [2,s+1]. Together [1,k-1]. Then k+2 (hub k).
  - Highs: 4k+2-j gives [4k+2-s,4k+1]; 4k+1-s-j gives [3k+2,4k-s] (4k+1-2s = 3k+2); 3k+s+2 = 4k+1-s fills the gap between them. Together [3k+2,4k+1]. Then 4k+3.
  - L∖H = [1,k-1] ∪ {k+2} ∪ [3k+2,4k+1] ∪ {4k+3}. It matches.
- Leaf lengths:
  - Hub k gives 2 and hub k+1 gives k.
  - Row j: 2+2j, giving 4..2s = k-1.
  - 2k.
  - Row j: 2s+1+2j, giving k+2..2k-1 (odd).
  - 2k+1.
  - Row j: 2k-2j, giving 2k-2..k+1 (even).
  - Row j: k-2j, giving k-2..1 (odd).
  - Evens: {2} ∪ evens of [4,k-1] ∪ evens of [k+1,2k-2] ∪ {2k} = all evens in [2,2k]. Odds: [1,k-2] ∪ {k} ∪ [k+2,2k-1] ∪ {2k+1} = all odds in [1,2k+1]. Together 1..J.
- Smallest s: s=1 (J=7, k=3, H = {3,4} ∪ [6,10]).
  - The slot rows 5 and 7 and the leaf rows with j = 1..s-1 are empty.
  - Row 3 is [6,7], row 4 is [8,8], row 6 is [9,10].
  - The empty rows contribute nothing to any of the checked unions. The formulas as stated hold at s=1, with no special case.
  - For s=1 the leaf lengths are 2, 3, 6, 5, 7, 4, 1.

CLAIM 3: SECTION 3 (J=4r+2, k=2r+1, J=2k), GENERAL ARGUMENT
Common part:
- H = {1,k} ∪ [k+3,3k] has 2k = J elements.
- Slots: 1→2k, k→3k+1, [k+3,2k+1] → 4k+3-h (slots 3k down to 2k+2), [2k+2,3k] → 6k+2-h (slots 4k down to 3k+2). The union is {2k} ∪ {3k+1} ∪ [2k+2,3k] ∪ [3k+2,4k] = E.
- d values: 2k-1, 2k+1, the odds [1,2k-3] and the evens [2,2k-2]. That is D.
- Leaf pairings 1→k+1 (length k), k→k+2 (length 2), and the tail 3k-i → 3k+1+i for i=0..r-1 (lengths 1,3,..,2r-1 = k-2). The tail hubs [2k+r+2,3k] complete H, since the rows below stop at hub 2k+r+1 (r even) or 2k+2t+2 (r odd). The report's "hub column" statement should say this explicitly.
- Target: L∖H = [2,k-1] ∪ {k+1,k+2} ∪ [3k+1,4k-1] ∪ {4k+1}.

Case r=2q (k=4q+1):
- Hubs: [k+3,k+r+1], k+r+2, [k+r+3,2k+1], then 2k+2+2m and 2k+3+2m for m<q, which fill [2k+2,2k+r+1].
- Lows: k-j for j=1..r-1 gives [k-r+1,k-1]; k-r+1-j for j=1..r gives [2,k-r]. Together [2,k-1] (k-2r = 1).
- Highs: the tail gives [3k+1,4k-r-1] (3k+r = 4k-r-1). The even leaves 4k-2-2m give [4k-r,4k-2]. 3k+r+2 = 4k-r+1. The odd leaves 4k+1-2m give [4k-r+3,4k-1] and 4k+1. Together they give [3k+1,4k-1] ∪ {4k+1}.
- Lengths:
  - Odds: tail [1,k-2], k, and row j: 2r+1+2j gives [k+2,2k-1].
  - Evens: 2, 4..k-1, 2k.
  - The two stride-4 blocks 2k-4-4m and 2k-2-4m (m<q) are the elements e_i = 2k-2-2i, i = 0..2q-1, split by parity of i. Their lowest values are k+1 and k+3. So together they are all evens in [k+1,2k-2].
  - This works for every q>=1. The report's remark "they work because k-5 = 4q-4" is true but unexplained and not the real reason. Replace it by the interleaving argument above.
- Smallest case: r=2 (q=1, J=10, k=5). The first leaf row j=1 gives hub 8 → leaf 4 (length 4).

Case r=2t+1, t>=1 (k=4t+3):
- Hubs: [k+3,k+3t+2], k+3t+3, [k+3t+4,2k], 2k+1, [2k+2,2k+t], 2k+t+1, [2k+t+2,2k+2t+1], 2k+2t+2, plus the tail [2k+2t+3,3k] (3k-2t = 2k+2t+3 when r = 2t+1). The report's check "k+4t+3 = 2k" is correct.
- Lows: k-j for j=1..3t gives [t+3,k-1] (k-3t = t+3); t+2-j for j=1..t gives [2,t+1]; hub 2k+t+1 gives t+2. Together [2,k-1].
- Highs, with 4k = 3k+4t+3:
  - tail [3k+1,3k+2t+1];
  - 3k+2t+2;
  - 4k-t-j gives [3k+2t+3,3k+3t+2];
  - 3k+3t+3 = 4k-t;
  - 4k-j for j=1..t-1 gives [3k+3t+4,4k-1];
  - 4k+1.
  - Together [3k+1,4k-1] ∪ {4k+1}.
- Lengths:
  - 2, then 4..6t+2 (even), then 2k = 8t+6.
  - The j-row lengths 6t+4+2j give 6t+6..8t+4 (even).
  - Hub 2k+1 gives 6t+4.
  - Rows of 2k-1-2j give 8t+3..6t+7 (odd).
  - Hub 2k+t+1 gives 2k-1 = 8t+5.
  - Rows of 6t+5-2j give 6t+3..4t+5 (odd).
  - Hub 2k+2t+2 gives 6t+5.
  - Tail gives [1,4t+1] (odd), and k = 4t+3.
  - Evens: 2, [4,6t+2], 6t+4, [6t+6,8t+4], 8t+6. Odds: [1,4t+1], 4t+3, [4t+5,6t+3], 6t+5, [6t+7,8t+3], 8t+5. Together exactly 1..2k = 1..J.
- Smallest case: r=3 (t=1, J=14, k=7). The row with j=1..t-1 is empty.

WORDING FIXES NEEDED BEFORE "Proved"
1. State the status in the Result line as "Proved" only after a README entry or cited file carries the full argument. Today the report says "argument written, not yet refereed". Add this referee verdict when it is recorded.
2. Section 2: the slot-range list is sorted by slot, not by table order. Say so, or list the ranges in table order (row 3, 4, 5, 6, 7), or add the row-to-range map above.
3. Section 3: the "Hubs" bullet in the r-odd case, and the r-even case, should say that the tail rows 3k-i supply the top hubs [2k+r+2,3k], and that hubs 1 and k come from the common rows. As written, the hub tables alone do not cover H.
4. Section 3, r even: replace "they work because k-5 = 4q-4" by the interleaving argument (e_i = 2k-2-2i, split by parity of i). State that q>=1, i.e. r>=2, is all that is needed.
5. State the parameter ranges at the head of each case: s>=1; r=2q with q>=1; r=2t+1 with t>=1; and that s=1 and t=1 have empty rows that the formulas handle without special cases.
6. The Lemma's "Necessity" paragraph should say it shows only that this M=1 rule requires J ≡ 2,3 (mod 4). "Exactly complementary to Theorem A" needs Theorem A's range cited. I did not verify Theorem A, and README.md does not name it as such.
7. The Lemma should say that Theorem 7 is applied to labels 0..m, rooted at the vertex labelled 0 (the README states it rooted at label 1 or n).
8. The two "checker" statements (997 values, J<=2000) are the author's own results. I did not re-run them. My independent bounds are s=1..1500 and r=2..1500, i.e. J ≡ 3 (mod 4) up to 6003 and J ≡ 2 (mod 4) up to 6002.
9. Novelty: not assessed (no literature search done). The report's own flag about hooked Skolem sequences stands.

<!-- Helper hand-back, saved verbatim by the coordinator. -->

It needs the wording fixes below.

I re-implemented the frame, G and T1 from the written description. I did not import famg.py or famt.py for that, only cpsum.solve. The repo's legs are identical to mine as sets, with the same (inner, outer) orientation.

**Wording corrections (none changes a verdict)**
1. Frame lemma proof, last bullet: "b+c+B = R is the top label" needs a = 1. It does not follow from a+b+c = 2t+7-m alone. That sum gives a+b+B = mu(c), b+c+B = mu(a) and c+a+B = mu(b), so Gamma is mu-symmetric. b+c+B = R holds only because a = 1 in both G and T1. The lemma itself does not use it, since the tiling hypothesis does the work.
2. Frame lemma proof, first bullet: "t + 3t + 6 = m+2k - m" is garbled. It should read: the 2k = 4t+6 labels are X = [m+1, B] (t of them) plus B + [1, R] (3t+6 of them), and B+R = m+2k.
3. Frame lemma proof, third bullet: add that D(p) >= 1 follows because D lies in [1, R] by the tiling. That is why B + D(p) > B >= beta(p).
4. G description: the top wing index range, i = 0..v+1, is not stated. The bottom wing's range is stated, but the top wing says nothing.
5. Report line 12 says T1 was checked for "2 <= m <= 300", which is right. Line 11 says G was checked to m = 300. I re-ran G only to m = 200, and it passes there.

**Step 2: identities, checked as sets for every (m, v) and by hand in general**
Notation: mu(r) = R+1-r, teeth G = {m+3, m+5, ..., m+2v+5}, comb = {m+1} ∪ G (v+3 values).

G, with t = 2m+v, B = 3m+v, R = 6m+3v+6, n = 2m-v-4. All hold for all m >= 3 and 0 <= v <= m-3:
- **Frame lemma proof.** Outers are X ∪ B+P ∪ B+{a,b,c}. Inners are B+D ∪ B+mu(D) ∪ B+Gamma_high. The d's are X ∪ B+mu(P) ∪ B+{a,b,c}, which is B+P by P symmetric. Both multisets are exactly X ∪ B+[1,R] = [m+1, m+2k]. That is a union of disjoint pieces by the tiling. The count is 2t+3 = k. The d < inner conditions hold as written (point 3 above).
- **Gadget sum.** a+b+c = 3m+2v+7 = 2t+7-m. Gamma = {1, m+1, 2m+2v+5, 4m+v+2, 5m+3v+6, R}, and Gamma_high = mu(Gamma_low). Holds.
- **Bottom wing.** D = [2, v+3], X-image = [m+1, m+v+2], P = G. Holds.
- **Top wing.** D = 2m+2v+4-i = [2m+v+3, 2m+2v+4], X-image = [3m-1, 3m+v], P = mu(G). Holds.
- **Core P.** [2m+2v+6, 4m+v+1], mu-symmetric because the endpoints are mu of each other. Holds.
- **Core X-image.** [3m-1-n, 3m-2] = [m+v+3, 3m-2]. Holds.
- **Core D.** D = (2v+6-m) + (i+sigma(i)), and CP(m-1, v+3) has c = n+1 = 2m-v-3, h = m-1, s = v+3. The range [c-h, c+h] shifts to [v+4, 2m+v+2]. The comb endpoints c-s+1 and c+s-1 shift to m+1 and m+2v+5, with v+3 comb values. So D = [v+4, 2m+v+2] minus comb. Holds.
- **Comb inside the interval** iff m+1 >= v+4 and m+2v+5 <= 2m+v+2. Both reduce to v <= m-3. This is also the CP range s <= h+1 = m. Holds.
- **Tiling of L = [1, 2m+2v+5].** The pieces are {1}, [2, v+3], [v+4, 2m+v+2] (core D plus comb), [2m+v+3, 2m+2v+4], {2m+2v+5}. They are contiguous and disjoint, and the comb is exactly {m+1} from Gamma plus G. Holds.
- **Rest of [1, R].** The middle [2m+2v+6, 4m+v+1] is the core P. mu(L) = [4m+v+2, R] carries Gamma_high, mu(D) and mu(G). Holds.
- **X union.** [m+1, m+v+2] ∪ [m+v+3, 3m-2] ∪ [3m-1, 3m+v] = [m+1, B]. Holds.
- **|P| = 2(v+2) + n = 2m+v = t.** Holds.

G edge cases:
- v = 0: bottom wing has 2 teeth, comb = {m+1, m+3, m+5}, s = 3. Holds.
- v = m-3: the comb touches both ends of [v+4, 2m+v+2], since m+1 = v+4 and m+2v+5 = 2m+v+2. Holds.
- m = 3 (so v = 0, both edges at once): n = 2, CP(2,3) gives sums {2,4}, core D = {5,7}, comb = {4,6,8}. Holds.
- v = m-2 would break the comb containment and the CP range. The code confirms nothing is wrong inside the claimed range.

T1, with t = 3m-2, B = 4m-2, R = 9m, m even. All hold:
- **Gadget.** a+b+c = 5m+3 = 2t+7-m. Gamma_high = {5m+1, 8m-1, 9m} = mu(Gamma_low). Holds.
- **Bottom wing.** D = [2, m+1], X-image = [m+1, 2m], P = teeth = odd numbers m+3..3m+1. The oddness uses m even. Holds.
- **Core.** D = m+2+2i = {m+4, m+6, ..., 3m-2} (even, uses m even), X-image = [2m+1, 3m-2], P = [4m+2, 5m-1], mu-symmetric. Holds.
- **Top wing.** D is the odds 3m+3..4m+1 plus the evens 3m..4m-2. X-image is {3m-1+2j} ∪ {3m+2j}, which is [3m-1, 4m-2]. P is the evens in [6m, 8m-2], which equals mu(teeth). Holds.
- **X union.** [m+1, 2m] ∪ [2m+1, 3m-2] ∪ [3m-1, 4m-2] = [m+1, B]. Holds.
- **Tiling of L = [1, 4m+1].**
  - {1}, [2, m+1] and {m+2} cover the bottom.
  - On [m+3, 3m+1] the odds are teeth and the evens m+4..3m-2 are core D. The even 3m is top-wing D.
  - On [3m+2, 4m+1] the evens up to 4m-2 and the odds 3m+3..4m+1 are top-wing D, and 4m is Gamma.
  - Then the core P is [4m+2, 5m-1] and mu(L) = [5m, 9m].
  - The sets overlap nowhere, since core D <= 3m-2 and the top evens start at 3m. Holds.
- **m = 2.** The core is empty, which is consistent. L = [1,9], t = 4, B = 6, R = 18. Holds.
- **m = 4.** The 3m+2 <= 4m-2 range is valid for m >= 4. Holds.

**What I ran** (programs in /home/user/graceful/src/attack2/referee_windowodd_TT/ref.py; __pycache__ deleted)
- **G:** 19,701 blocks, m = 3..200 and all 0 <= v <= m-3. 0 failures from my definition checker (label set, inner+d set, d < inner, count). Every identity above was also computed as a set, 0 failures.
- **T1:** 150 blocks, every even m from 2 to 300. 0 failures on both the definition checker and the identities.
- **Comparison with the repo:** famg.G_legs equals my legs as sets, exactly, for all 19,701 G blocks (0 differences). famt.T1_legs equals mine for all 150 T1 blocks (0 differences).
- **Not run:** G for 201 <= m <= 300, which the report claims; I checked G only to m = 200. I did not re-run cpsum.solve independently, as instructed.

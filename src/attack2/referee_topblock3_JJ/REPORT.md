<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE REPORT: topblock3/REPORT.md

**No gap found.** All five items hold as stated, apart from three small misstatements. None of them changes a conclusion:
- (a) In dead end 7, "each leg has exactly one summand <= T" should be "at least one". The bound still follows.
- (b) In BQ's uniqueness side-remark, "2Q < r+1" is false for even q. The correct condition, 2Q−1 <= r, holds, so the conclusion stands.
- (c) "The frame blocks have no splits except k = 4m+2 at 3m+1" is only an Observation, from splits.py at m <= 8 with particular σ. It is not proved, and it is not needed for dead end 7.

My code is /home/user/graceful/src/attack2/referee_topblock3_JJ/ref.py. I wrote it from the report text only and imported none of the helper's files. It covers:
- the definition checker;
- the frame;
- the lower and upper frames;
- all the explicit families;
- my own CP-SAT solver for CP;
- an exhaustive block enumerator, used for the split bound.

Computer checks, all from the definition:
- **Explicit families (`fam 300`).** For m <= 300 every family gives a valid CP solution, and both frame blocks pass the definition check with the right k: rotation, the two identities, boustrophedon, s=1, s=2 and every BQ point. There were 0 failures.
- **Own solver (`solve 25`).** For m <= 25 it solved CP(m,s) for every 0 <= s <= m+1. Both frames gave valid blocks, and the band [2m+2, 4m+2] is filled for every m <= 25.
- **Matches with the report.** BQ s-values at m=40 are {13,14,31,32,37..41}. The explicit lines with BQ fill the band exactly for m ∈ {1,2,3,4,7} (m <= 300). The s=2 tables fail exactly where predicted.
- **Exhaustive enumeration.** At m=3, k=9 it found 368 blocks, the same count as the report's enumall.

PER ITEM

**1. Frame theorem: follows.** I checked each step.
- **Leg differences.** Each leg's difference is as stated:
  - B: (w0+m+i+f) − (m+i) = w0+f.
  - W: (w0+e) − (2m+1+t+e−g) = m+g, which is > 0, so the outer label is the larger one.
  - C: m+t+σ.
- **Count.** t + t + (2m+1−t) = k.
- **Outer labels and d's.** The outer labels are [m+1, 3m+1] ∪ (w0+P), and the d's match them one to one:
  - g is a bijection onto [1,t];
  - σ is a permutation of [1, 2m+1−t];
  - f is a bijection onto P.
- **Inner labels.** The complement is D ∪ (w0+([1,2m+1+t]\P)) with |D| = t, total size k. The three inner sets land exactly on its pieces, by G2, G1 and G3 respectively:
  - B lands in w0+[2m+2, 2m+1+t], which is outside w0+P because P ⊂ [1,2m+1];
  - C uses w0 − (m+1−t) = 2m+2t, which checks.
- **Order d < u.** It follows; for W it is exactly the clause of G2.
- **Edge case t = 2m+1** (σ empty): fine.
- **Unstated but harmless.** G3 with |P| = t forces σ to be a permutation of the right size.

**2. Duality: follows** in both frames, for all m >= 1.
- **Lower frame (1 <= s <= m+1):**
  - P lies in [1, 2m+1] iff s <= m+1;
  - f(i) = m+t+2−2i is a bijection onto P, and i+f(i) runs over [m+2, m+1+t];
  - e−g = m−t+j runs over [m+1−t, m], and the order clause reads 2j < 2m+1+2j;
  - G3: (m+1−s)+[1,2m+1] = [m+2−s, 3m+2−s] = [c−m, c+m], and (m+1−s)+P = {2m+3−2s, …, 2m+1} = {c−s+1, …, c+s−1}. So G3 is exactly CP(m,s).
  - s=1 gives P = {m+1}; s = m+1 gives P = the odds of [1, 2m+1] and n = m. Both are fine.
- **Upper frame (0 <= s <= m):**
  - |P_up| = a + (m−a+1) + a = t, and the parts are disjoint;
  - G3 with the identity core: [1,2m+1]\P_up = {a+2, a+4, …, 2m−a}, which has s elements. Shifted by −a it is {2, …, 2s}, which checks;
  - CP shifted by −(a+1) gives [1, 2m+1] minus {a+2, …, 2m−a} (c−s+1−a−1 = a+2 and c+s−1−a−1 = 2m−a), which is P_up, so g is a bijection;
  - e−g = σ(j)−a−1 runs over [−a, m];
  - the order clause reduces to j < 2m+1+σ(j), which holds;
  - f(t+1−j) = σ(j)+j−a−1, and i+f(i) = m+1+σ(j) runs over [m+2, m+1+t].
  - s=0 gives P_up = [1, 2m+1], an empty core and k = 4m+2. s=m gives a=0, P_up = the odds and t = m+1. Both are fine.
- **Coverage.** [2m+2, 3m+2] ∪ [3m+2, 4m+2]: follows, given a CP solution for every s. For general m that is only an Observation (m <= 60 in the report, m <= 25 in my run).
- **Equivalent form of CP.** Also checked: the excluded set is the odd numbers 2q+1..2h+1, which gives the three-part target. For s=0 the two odd ranges meet at the even number 2h+2, so they do not overlap.

**3. Explicit CP solutions: all follow.** For each one I checked by hand, for general h, that the images tile [1,n] and the sums are exactly the target.
- **s=0 rotation.** The two sum progressions are h+3..3h+1 and h+2..3h+2, each with step 2; the report's "odds/evens by parity" is loose wording. Valid for all h >= 1.
- **s = h and s = h+1, identity.** Valid for all h.
- **Lemma B.** Checked in both cases, top index L−1 even and L−1 odd; the sums are {2x_1, …, 2x_{L−2}, 2x_0+r, 2x_{L−1}−r}. L=3 checked separately.
- **s = h−1** (q=2, n=h+2 >= 3). Valid for h >= 1; at h=1 it coincides with s=0.
- **BQ.** Sums follow as stated:
  - the evens are 2x for x in [Q+1, n−Q];
  - low odds: {2a+r} = q+2..2q−1 for q odd, and q+1..2q−1 for q even;
  - high odds: 2n−2q+3 up to 2n−q (q odd) or 2n−q+1 (q even).
  - Edge cases:
    - q=2 gives Q=1, r=1 and Q < r is false, but there is only one class, so disjointness is not needed;
    - q=1 gives Q=0, the identity;
    - q=0 gives r = −1, which is meaningless, but Q=0 so it is the identity.
  - Small slip in the uniqueness remark: the needed condition is 2Q−1 <= r, not 2Q < r+1. The conclusion b = Q+1−a still holds. The remark is outside the main claims and its "design class" is defined only informally.
- **s=1, h even (n=4p).** All five pieces check, and the images [2p+1,3p], {p}, [3p+1,4p], [1,p−1], [p+1,2p] tile [1,4p]. Valid for all even h >= 2; p=1 gives (3,1,4,2).
- **s=1, h odd (n=4p+2).** All pieces check. Valid for all odd h >= 1; h=1 gives the identity.
- **s=2, h even (n=4p−1).** All pieces and images check. It needs p >= 2, i.e. h >= 4. At h=2 the table is degenerate: it writes σ(0) and σ(4). (My is_cp accidentally passes it because restricted to [1,3] it is the identity; the report correctly counts h=2 as excluded.)
- **s=2, h odd (n=4p+1).** All seven pieces check, including p=3 where two ranges are empty. It needs p >= 3, i.e. h >= 7, because the image p−2 must be >= 1.
- **Excluded h for s=2, and how they are covered.**
  - h=1: s=2 = h+1, covered by the identity.
  - h=2: s = h, covered by the identity.
  - h=3: s = h−1, covered by the boustrophedon.
  - h=5: not covered explicitly. BQ also misses (m=5, s=2); only the solver solves it.

**4. Lines of top blocks.** This is precise, and agrees with my lines(300) run:

| k | holds for | source |
|---|---|---|
| 4m+2 | all m >= 1 | s=0, upper frame |
| 2m+2 | all m >= 1 | s=1, lower frame |
| 4m+1 | all m >= 1 | s=1, upper frame |
| 2m+3 | every m except 5 | s=2, lower frame |
| 4m | m >= 2 except 5 | s=2, upper frame |
| 3m | m >= 2 | s = m−1, lower frame |
| 3m+3 | all m >= 1 | s = m−1, upper frame |
| 3m+1 | all m >= 1 | s=m, lower frame |
| 3m+2 | all m >= 1 | s=m upper and s=m+1 lower |

- The seven-piece tables themselves are valid only for m=4 and m >= 6. The 2m+3 and 4m lines also hold for m=1, 2, 3 through the identity and the boustrophedon, so the report's "m = 4 or m >= 6" understates the lines but is accurate for the tables.
- At m=1, 4m = 4 = 2m+2, which is present through s=1, but s=2 is not in the upper range there.
- At m=1, 3m = 3 lies below the band.

**5. Dead end 7: holds.**
- **Setup.** Hole insertion takes a base (offset m, k legs, split T) and a hole at offset T with j legs. Lemma N gives j >= 2T+1 and k >= 2m+1.
- **Split bound T >= m + k/2.** Under a split, a leg cannot have both summands above T, so each leg has at least one summand <= T. The report's "exactly one" is wrong: legs with all three numbers <= T have two. "At least one" is all the bound needs.
- **Summand count.** A label is a summand at most twice: an outer label as its own v (on a sum leg) and as one leg's d; an inner label only on its own difference leg. There are T−m labels <= T, so k <= 2(T−m).
- **Conclusion.** k_total = k+j >= k + 2T + 1 >= 2k+2m+1 >= 6m+3. So hole insertion cannot reach 4m+3..6m+2. Strictly, 6m+3 and 6m+4 are not reached by a k=2m+1 base either, since rotation-type blocks have no split (topblock2 E4).
- **Consistency with topblock2.** The ladder (k = 2m+2, split 2m+1) meets T >= m + k/2 with equality, and gives 2k+2m+1 = 6m+5, which is exactly the wrapper threshold. The sum/difference block (k = 4m+2) at T = 3m+1 is also tight. Consistent.
- **Brute-force check.** Over all blocks at (m,k) = (1, 3..6), (2, 5..8), (3, 7..9) (m=3, k=9 has 368 blocks, matching the report) and all explicit frame blocks for m <= 40, there were 0 violations of the split bound.
- **Frame-split remark.** Among the explicit frames for m <= 40, only s=0 (k = 4m+2) had a non-top split, at 3m+1. That supports the report's remark, but it remains an Observation.

Housekeeping: no other file was edited, no REPORT.md was written, and no binaries or __pycache__ were left; I used python3 -B. The only background process was my own solver run, which finished. Logs are in /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/solve.log. Rerun with:
```
cd src/attack2/referee_topblock3_JJ
python3 -B ref.py fam 300
python3 -B ref.py lines 300
python3 -B ref.py solve 25
python3 -B ref.py splits 3
```

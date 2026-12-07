<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee AT: Tops Lemma (REPORT.md section (B), steps 1-7, "Why q >= k suffices", "Sum obstruction")

## Verdict: no gap. The statement, proof, q >= k argument and sum obstruction are complete and correct. I found only two presentation nits, neither a gap.

## Direct derivation, without using the Spiral Lemma
Setup: M = 3q+rho, m = M+k, L = M-k. Tops are m-t for t = 0..k-1, which is M+1..m. Holes are c_g = 2q+g.

- **Set X.** X = {0..M} minus the holes. It has M+1-k = L+1 elements, provided the holes are distinct, lie in [1, M], and are all different from the tops.
- **Lo.** Write ell = ceil((L+1)/2) = |Lo|. If every hole is greater than ell, the lowest ell elements of X are 0..ell-1. This gives Lo = {0..ell-1} and min Hi = ell, which is not a hole.
- **Hole c > ell.** Take a hole c with j elements of X above it. All of them are in Hi, and j = (M-c) - r(c), where r counts holes above c. The spiral is 0, X_N, X_1, X_{N-1}, ... , so the step lengths are b_1-a_0 > b_1-a_1 > b_2-a_1 > ... .
  - Any length value skipped between two consecutive spiral lengths is h - a_j for a hole h between b_{j+1} and b_j, or b_j - h for a hole between a_{j-1} and a_j. This is the skip rule in the Spiral Lemma's proof, and I recomputed it.
  - I rederived the hole's partner x_j for holes in the upper half. x_j is the j-th element of X from the bottom, and x_j = j when j <= ell-1. So the shadow is c - j = 2c - M + r(c) = q + 2g - rho + r(g). This agrees with the claimed shadow formula.
- **Tops.** No X element lies above a top, so j = 0 and the shadow is the top label itself. These are exactly the short legs' first lengths.
- **Second length.** The second length of the leg 0 -> m-t -> c is m-t-c = q + rho + k - t - g.
- **Core condition.** Equating the multisets {q+2g-rho+r} and {q+rho+k-t-g}, then applying x -> rho+k-x, gives exactly {g+t} = {2rho+k-2g-r}. I rederived this identity independently.

**Exactly which inequalities are used.**
- All holes are at most M. This is (a): q >= g - rho for every g, i.e. q >= max G - rho.
- All holes are strictly greater than ell. This is (b). I checked that c_min > ceil((L+1)/2) is equivalent to q >= rho-k+3-2*min G, using that the right side is an integer. The inequality must be strict. If c_min = ell, that hole faces max Lo with shadow 1 and the formula changes. The report states it strictly, which is right.
- Together these give c_min >= 2, so every hole is at least 1.
- Then j <= |Hi|-1 <= ell-1, so x_j = j. The report's step 3 shows this, and no separate "no hole <= j" condition is needed.
- Second lengths lie in [1, m] because m-t-c >= m-(k-1)-M = 1.

**Strict decrease.**
- The long leg decreases because the spiral lengths are strictly decreasing.
- The short legs decrease because c >= 1 gives m-t-c < m-t.

## Check of "Why q >= k suffices"
I rederived the four inequalities on a = max G and b = min G.
- 2g + r(g) is strictly increasing in g, so the right side R(g) = 2rho+k-2g-r(g) is strictly decreasing. Hence max R = R(b) = 2rho+1-2b and min R = R(a) = 2rho+k-2a.
- Left values satisfy b <= g+t <= a+k-1.
- Comparing max R and min R with the left extremes gives all four inequalities: a+2b <= 2rho+1, a+2b >= 2rho+2-k, 2a+b >= 2rho+1, 2a+b <= 2rho+k.
- Then 3a <= 2rho+3k-2 and 3b >= 2rho+4-3k. The bound on a follows from 4a+2b - (a+2b) with the first and fourth inequalities. The bound on b follows from 2(a+2b) - (2a+b) with the second and fourth.
- I recomputed the threshold in (b) as rho-k+3-2*ceil((2rho+4-3k)/3), and it equals k-1, k, k-1 for rho = 0, 1, 2. The threshold in (a) is less than k.
- So q >= k implies (range) for every core solution. Correct.

**Sum obstruction.** 3 ΣG = k(2rho+1) holds, from Σt = Σr = k(k-1)/2. It obstructs only this construction, as the report says.

## Boundary and small cases (programs from the definition)
- **k = 1.** The only core solution is rho = 1, G = {1}. Range needs q >= 1, so L = 3q >= 3. All of q = 1..30 are valid, and L = 3 gives m = 5, X = {0,1,2,4}, spiral 0,4,1,2 with lengths 4,3,1, plus the short leg 5,2.
- **k = 2.** There is one solution, rho = 1, G = {0,2}, t = {0:0, 2:1}. Range needs q >= 2. The deal is also valid at q = 1 (L = 2), where range fails, because the hole lies between max Lo and min Hi. So (range) is sufficient but not necessary. L = 1 for k = 2 is not in this family, since 3q+1-2 = 1 has no q >= 1.
- **k = 3, rho = 1, G = {-1,1,3}.** Range needs q >= 3. The deal is invalid at q = 1 (L = 1), and valid at q = 2 even though range fails.
- **Sharpness.** Range failing does not imply invalid. The 7 instances of valid-but-range-fails are all of this kind, so the lemma is sufficient and not tight.
- **L = 1.** The k = 3 solutions G = {0,1,2} with rho = 1 are valid at q = 1 (L = 1), and range holds there.

## Program coverage (`tt.py` and `tt_lib.py`, the checker is written from the definition)
- **Core solutions.** For k = 1..5, rho in {0,1,2}, all G subsets of [-15,15], and all bijections t, there are 1, 1, 5, 2, 10 core solutions respectively. I used the sum identity as a filter and then tested the core multiset equality exactly.
- **Instances.** 557 instances with q = 1..30 and L >= 1.
- **Checker.** It builds the deal, takes the long leg as lowest unused, highest unused over X starting from 0, and checks the labels, the lengths 1..m once each, and strict decrease on every leg.
- **Range holds, deal invalid.** 541 instances had range true. **0 were invalid.**
- **q >= k but range false.** 0 cases.
- **Shadow formula.** For all 541 instances, the actual skipped lengths of the spiral equal the tops plus {q+2g-rho+r(g)}, with 0 mismatches.
- **Window.** The G window [-15,15] is far wider than the solutions need, since the derived bounds give |G| < 2k.
- **Cleanup.** `__pycache__` is deleted. No binaries were built, and nothing was committed or edited outside the new directory.

## Corrections / nits (not gaps)
1. Step 1 does not state c >= 1 (a hole at label 0 or below would be a problem). It follows from (b), since c_min > ceil((L+1)/2) >= 1. A one-line remark would make step 1 self-contained.
2. Step 3's "the holes lie above ceil((L+1)/2)" should say that the inequality is strict and that this is why min Hi = |Lo|. This is implicit in the text. The strict/non-strict distinction is exactly where the formula would fail (shadow 1 instead of the formula's value), so I suggest stating it.
3. The long leg's decrease and the Spiral Lemma are used as given. The Spiral Lemma (README §13, "Proved") is correct by my direct recomputation of the skipped-length bookkeeping in the cases used here.

## Status
This is a complete argument with no gap, so it can be marked **Proved** once the usual second-referee count is met. I am an independent second referee for this section, but not the one who wrote the section.

Files: `/home/user/graceful/src/attack2/explore/referee_tops_AT/tt.py` and `/home/user/graceful/src/attack2/explore/referee_tops_AT/tt_lib.py`.

No gap found. Both (E) and (R3) are complete and correct as written.

## Verdicts
- **(E)**: no gap. For every m>=1 and 0<=u<=m+1 the block has k=4m+2+2u legs. The proof is complete given cpsum.solve(h,s) is a valid CP(h,s) solution.
- **(R3)**: no gap. For every m>=1 the block has k=6m+3 legs.

## What I ran (`ref.py` in this directory)
My own implementation, written from the report text. It imports only cpsum.solve and does not import even.py, fam.py or r3.py (those were imported only for the comparison).
- Definition checker, applied literally: labels inner+outer = m+1..m+2k, labels inner+|inner-outer| = m+1..m+2k, and |inner-outer| < inner.
- E: all m = 1..200 and u = 0..m+1, 20500 blocks. All pass. Leg multisets are identical to repo E_legs in all 20500 cases.
- R3: m = 1..200 pass. Legs identical to repo R3_legs.
- Set identities computed as sets for all 20500 (m,u), with no failures. They are listed below.

## Identities (t=2m+1+u, n=2m+1-u, c=n+1=2m+2-u), checked by hand and by computation
1. **Core differences.** P_mid element t+u+i maps to m+u+n+1-sigma(i). The difference is t-m-n-1 + i+sigma(i), and t-m-n-1 = 2u-m-1. Holds.
2. **Core difference set.** The CP target is [c-m,c+m] minus {c-u+1,...,c+u-1 step 2}.
   - Adding 2u-m-1 sends the interval ends to u+1 and t.
   - It sends the removed points to m+2,...,m+2u, which is G = {m+2i : 1<=i<=u}.
   - So the core differences are [u+1,t] \ G, which has n elements. Holds.
   - G lies in [u+1,t] exactly when m+2>=u+1 and m+2u<=t, i.e. u<=m+1. The removed points also lie inside the interval exactly when u<=m+1 (c-u+1>=c-m).
3. **Wings.**
   - G: (m+2i)-(m+i) = i, giving [1,u].
   - G': (3t+1-m-2i)-(m+t+1-i) = 2t-2m-i = t+u+1-i, giving [t+1,t+u].
   - Holds.
4. **D.** D = [1,u] u ([u+1,t]\G) u [t+1,t+u] = [1,t+u]\G. Holds.
5. **P.** |P_mid| = t-2u = n and mu(P_mid) = [t+u+1,2t-u] = P_mid. mu(G) is the G' domain. So P = G u P_mid u mu(G) is mirror-invariant, with |P| = 2u+n = t. G and mu(G) are disjoint because t+u < 2t-u+1, i.e. 2u<=t, which follows from u<=m+1. Holds.
6. **Mirror step.** alpha(mu p) := beta(p) gives mu(p)+beta(p) = 3t+1-(p-beta(p)) = mu(p-beta(p)). So S = mu(D), and alpha is a bijection P -> X because mu permutes P. Holds.
7. **Tiling of [1,3t].** D u G = [1,t+u], then P_mid = [t+u+1,2t-u], then mu(D u G) = [2t-u+1,3t]. Disjoint and complete, so D, P, mu(D) tile [1,3t]. Holds.
8. **Beta images.** [m+1,m+u] (G), [m+u+1, m+u+n] (core, since sigma is a permutation of [1,n]) and [m+t+1-u, m+t] (G'). Because m+u+n = 3m+1 and m+t+1-u = 3m+2, these are contiguous and tile X = [m+1,m+t]. Holds.
9. **Leg inequality in each leg type.**
   - Difference legs: the inner has relative coordinate p-beta(p) >= 1, because D = [1,t+u]\G >= 1. So the inner is above X, and above d = beta(p).
   - Sum legs: inner = alpha+p_abs > p_abs = d.
   - Holds. This also covers the label tiling: outers X u P, inners D u S, with D u P u S = [1,3t].
10. **Edge cases.**
    - u=0: G empty, n=t=2m+1, and the core is the full interval. Holds.
    - u=m+1: t=3m+2, n=m, G top = 3m+2 = t, in range. Holds.
    - m=1 (u=0,1,2): holds, and these are included in the computation.
11. **R3.** phi is the rotation c -> c+m+1 mod 2m+1.
    - i+phi(i) = 2c-m-1 for c<=m, which gives {-m+1,...,m-1} step 2.
    - i+phi(i) = 2c-3m-2 for c>m, which gives {-m,...,m} step 2.
    - The union is [-m,m], and phi is a permutation of [-m,m]. Holds.
    - Each band of inners (3K, 6K, 5K) is band K + (i+phi), a bijection onto the band. The d's 2K+phi, 4K+phi, K+phi are the outer bands K, 2K, 4K permuted.
    - Inner = d + outer, so the inequality holds.
    - Labels: [m+1,3m+1], [3m+2,5m+2], [5m+3,7m+3], [7m+4,9m+4], [9m+5,11m+5], [11m+6,13m+6] tile [m+1,13m+6], which has 12m+6 = 2k labels. Holds.

## Wording corrections
- In both Proved sections the text "d < u" should read "d < inner" (or "d < inner label"). The letter u is also the family parameter. Occurrences: E "d < u holds on every leg" and R3 "d < u holds because...".
- E: "the labels are exactly [m+1,m+2k] iff P, D, S tile [1,3t]" is correct. State that D, S, P are relative coordinates and that D = P - beta is taken with beta absolute (the report only implies this).
- E: "G subset [u+1,t+u]" is true, but the proof uses the stronger G subset [u+1,t]. State that stronger form, which is where u<=m+1 enters twice.
- The "Proved" label should wait for two independent referees under the repo rules. This is one referee. The E result also depends on the cpsum claim, which I took as given.
- R3 "coincides with topblock2's two-run rotation" and the "Observation ... m <= 300" logs were not checked beyond my own runs (m <= 200).
- Coverage counts agree with my arithmetic: sum of m for m=1..60 is 1830, and sum of (2m+2) is 3780.

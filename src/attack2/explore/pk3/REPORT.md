<!-- Helper hand-back, saved verbatim by the coordinator. -->

**Not solved.** I found no block table for P(k) with k ≡ 10 (mod 12). There is no `pk3.py`, no `table(k)` and no verifier, because there was no table to put in them. What I do have is one exact negative result that rules out the "third variant" of Family II in the shape I could search. The 40-minute time box ran out.

**Setup.** I kept the lower half of Families I/II fixed: A = [k+1, 3k/2] → 2k, B = [3k/2+1, 2k−2] → 2k−1, and C = 5k/2−1 → k/2−1. In mirrored coordinates (m = k/2, which is odd; upper hub 3k+1−i, upper leaf 3k+1+j, length i+j), the upper remainder U(m) is:
- hubs I = [1, 2m−2] − {m+2}, plus 2m twice;
- leaves J = {0} ∪ [2, 2m−1];
- sums {1} ∪ odd [5, 2m+1] ∪ even [2m+2, 4m−2].

The Family II template with band parameter x is:
- i ≤ m+1: d = −1;
- i ∈ [m+3, m+2x]: d = −2;
- above the band: even i d = −2, odd i d = +2.

Its exact deficit, which I derived by hand and confirmed in code, is:
- hubs {2, 2m}, where hub 2 is needed because the template's leaf 1 is forbidden;
- leaves {m+2x, m+2x+2};
- sums {2m+2, 2m+4x+2}.

**Result 1 (argument written, not refereed; checked in code).** With one extra removed D-hub a, the only closure is 2 → m+2x, a → m+2x+2, 2m → a−1, with a = (2m+3)/3 and m = 6x+3. That is exactly Family II for k ≡ 6 (mod 12), and `sym4.py 1` recovers it. So the mod-3 condition is forced in this design.

**Result 2 (Observation).** Within this template, no exchange that is affine in m exists for m ≡ 5 (mod 6) when:
- 2 or 3 extra template pairs are removed (4–5 exceptional hub copies in total);
- each removed pair is of type d = −1, −2 or +2, anywhere;
- the rematching is any permutation;
- x is solved as an affine function of m, and at most one parameter is left free.

Method: exact rational elimination over every type combination and permutation, then each candidate was checked against the full instance. Ranges:
- E = 2: checked at m = 11..35 and 29..53;
- E = 3: checked at m = 11..35 and 29..47 (k = 58..94).

This kills idea (1), "two removed D-hubs plus E/F/G", in its natural generalisation.

**Single-k CP-SAT** (`ex1*.py`: fewest exceptions to the template, scanned over x):
- The minimum is 5 at k = 22, 34, 46, 58, 82 and 94, rising to 6–7 at some x.
- The optima do not line up affinely. One 5-exception fit, with exceptions (2, (2k−17)/3), ((k−4)/3, (k+71)/3), ((k+35)/3, (2k+19)/3), ((2k+13)/3, (k−7)/3) and (k, (k+32)/3) at x = 4, holds only at k = 82 and 94 (`ex2.py`, scanned to k = 394). It is a coincidence.

**Dead ends:**
- **Moving the A/B split point** with C moved to match violates the sum identity, so the upper remainder has the wrong total (`ex3.py`). Any shift of the split needs a further compensating swap.
- **Other upper templates** were worse at k = 46, 70 (and 94 for T1): Family-I-style d = +1 low part with the top alternation as is, reversed, or with a d = +2 band (`ex4.py`, T1 and T2) needed at least 6–7 and 11–12 exceptions. T3 was not completed.
- **Joint affine CP-SAT** (`joint.py`): samples k = 58, 70, 82, 94, with 5 exception slots (i, j) = (I + A·s, J + B·s) and x affine. It returned UNKNOWN after 300 s.

**Suggested next steps:**
1. Allow 4+ extra removals (E = 4) in `sym4.py`; it is cheap to extend.
2. Add a second independent parameter with a different leaf:sum slope than the band and the D-hubs, which are both 1:2. That ratio is why every closure lands on a mod-3 condition. The pk2 "hole every 8, refilled at offset −12" chain is the natural candidate.
3. Change the lower half together with a compensating swap, so that the upper deficits pick up different m-coefficients.

**Files.** Everything is in `/home/user/graceful/src/attack2/explore/pk3/`: `ex1.py`, `ex1b.py`, `ex1c.py`, `ex2.py`, `ex3.py`, `ex4.py`, `sym4.py` (usage `python3 sym4.py E m1,m2,…`) and `joint.py`. All are small. Nothing else was edited, nothing was committed, and the directory does not appear in `git status`. I installed sympy for a search script I later deleted; `sym4.py` does not need it. No literature search was done and no novelty is claimed.

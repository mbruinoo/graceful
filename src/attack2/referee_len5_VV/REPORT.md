<!-- Helper hand-back, saved verbatim by the coordinator. -->

The tables, both tilings and the decrease claims in REPORT.md all check out symbolically and by direct construction. I found nothing that needs repair and no stated interval that disagrees with its formula.

**Wording corrections (none affect correctness):**
1. §4 prints the 3a+3 A decrease as "3(a−u+1)". This equals the 3a−3u+3 I computed, so it is fine.
2. §4 says the patch legs have "positive constants or multiples of a plus positive constants". This is true. The smallest patch differences are 1, and they occur for T1 and T3 in 3a+5. At a = 0 every patch difference is at least 1.
3. §4 omits T1 and T2 for 3a+3, T1, T2, T3 for 3a+4, and T2 for 3a+5. I computed all of them and they are positive, for example 3a+5 T2: 1, a+1, 3a+4, 4a+8.
4. The report's §3 sentence "Level-1 labels equal level-1 numbers" should also say which piece types the label tiling uses (level j means the j-th entry of the leg's label list). The sentence is correct as written.
5. §1 says "The other 17 legs are the same one-line computations". The three tables have 18 leg rows in all, so with the worked A_u example that makes 17 others. This is correct.
6. §2 says "at a = 0 the empty families give empty intervals". Some intervals such as [3,2a+2] A5+B5 are written with end less than start at a = 0, which is a harmless empty interval. It would be clearer to say "length 0".
7. The tiling lists use the pair order "B2+A4" and "B5+A5" with the first-named group starting at the left end. In the pair B5+A5 (3a+5) the first-named group is B5. I checked that this convention holds in every pair.

**What I ran (all in /home/user/graceful/src/attack2/referee_len5_VV/):**
- `sym.py` (sympy). It parses the three tables and the two tiling lists straight from REPORT.md with a parser I wrote. It does not import the repository's code.
  1. **Moves.** Every label step equals the leg's number with the sign pattern +−+−+. The exceptions are T1 in 3a+4 and T3 in 3a+5, which are +−+−−, as the report says. This is an exact identity in a and u for all 18 legs.
  2. **Decreases.** For A, B, C legs I substituted a = u − c + t (c = 0, or c = 1 when u runs to a+1) with t ≥ 0 and u ≥ 1. I then checked that the value at (u=1, t=0) is positive and that the coefficients of u and t are nonnegative. For patch legs I checked the value at a = 0 is positive and the a-coefficient is nonnegative. All differences pass and agree with the report's list. This covers the end values of u and a = 0.
  3. **Tilings.** I did this for the number and label tilings of all three families. Each piece was turned into either (family, level, u-range) or patch values.
     - A single-family piece has slope ±1, and the formula's endpoints at u = 1 and u = umax equal the stated [x,y].
     - An interleaved pair has both slopes ±2, starts differing by exactly 1, the first-named group starting at x, count difference 0 or 1, total count equal to y−x+1, and its top endpoint equal to y.
     - Each patch value equals exactly one entry of the named T leg.
     - Consecutive pieces are adjacent as polynomial identities, starting at 1 and ending at 15a+15, 15a+20 and 15a+25 respectively.
     - Every one of the 15 (family, level) pairs and all 15 patch entries appear exactly once in each tiling.
- `num2.py`. It builds the deals from the tables parsed out of REPORT.md (K = 1, 2 typed from the report) for every K from 1 to 3000. It checks each from the definition: numbers and labels each exactly 1..m, every move equals |label difference|, and numbers strictly decrease outward. No K failed. The legs are identical, as a multiset, to `rule5.py` `deal(K)` for all 3000 K, so the report's tables and `rule5.py` agree. The run took 35 s.
- I deleted `__pycache__` in my folder and in `explore/spiderEq5/`. The `__pycache__` in `src/rules/` was not mine and is gitignored.

**Not covered:**
- I did not independently re-derive how the families were found (the continuum search).
- The claim that K = 1 and K = 2 are small deals is covered only by the K = 1, 2 check in `num2.py`.
- I ran no literature search.

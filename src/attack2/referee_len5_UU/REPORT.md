<!-- Helper hand-back, saved verbatim by the coordinator. -->

I found no off-by-one at a = 0, a = 1 or at the ends of any u-range.

**Hand check, all three families (K = 3a+3, 3a+4, 3a+5):**
- **(a) Labels from numbers.** For all 18 leg types I recomputed each label from the previous one ± the next number, starting at 0, as identities in a and u. Every one matches the table. The move patterns are as stated: +−+−+ everywhere except T1 in 3a+4 and T3 in 3a+5, which go +−+−−. Both small cases check: K = 1 gives labels 5,1,4,2,3, and the two K = 2 legs give 10,6,3,5,4 and 9,1,8,2,7.
- **(b) Number tilings.** I expanded every family level over its stated u-range (C runs to a+1 in 3a+4; A and B run to a+1 in 3a+5) and matched each listed piece.
  - Every interval is exactly the stated level.
  - Every interleaved pair (A5+B5 or B5+A5, B2+A4) has the right parities and counts: equal counts, or the first has one more.
  - Each of the 15 levels of A, B and C appears once.
  - Each patch leg contributes exactly its 5 values: I counted the T1, T2 and T3 entries separately in each list.
  - The pieces are consecutive from 1 to m.
- **(c) Label tilings.** Same check, with the same result. This includes C2+A2 and A2+C2 (odd/even with counts a+1/a or a/a+1), B3+C4 and C4+B3, and the "level-1 labels = level-1 numbers" remark.
- **(d) Strict decrease.** All the differences in §4 are correct. On their u-ranges they stay positive:
  - smallest values: 3a+5−3u = 2 at u = a+1 (3a+5, A); 3a+8−3u = 5 (3a+5, B); 3a+3−3u ≥ 3 (3a+4, B); 3a+1−3u ≥ 1 (3a+3, B).
  - "a" in 3a+3 is positive only for a ≥ 1, but B and C are empty at a = 0, so nothing breaks.
  - The patch legs are fine at a = 0. I also verified the K = 3 patch legs at a = 0 directly: numbers and labels are each exactly 1..15.
- **(e) u-ranges.** The table headers, the tilings, rule5.py, tiling.py and symproof.py all use the same ranges (3a+3: a, a, a; 3a+4: a, a, a+1; 3a+5: a+1, a+1, a).

**Corrections (presentation only, none affect validity):**
1. §4 gives no decreases for T2 in 3a+5 or for the 3a+4 patch legs. They are 1, a+1, 3a+4, 4a+8 (T2, 3a+5); 2a+2, a+1, 2a+3, 4a+6 (T1); 4a+6, 3a+3, 2a+2, 3a+3 (T2); 3a+4, 2a+3, 2a+3, 6a+7 (T3). All positive.
2. tiling.py fits endpoints from a = 1000 and 1001, so on its own it does not cover small a. The written lists do hold for every a ≥ 0; my tilelists.py confirms a = 0..60 directly.

**What I ran** (in /home/user/graceful/src/attack2/referee_len5_UU/; __pycache__ deleted):
- **fromtables.py:** parses the three tables and the u-range headers straight from the REPORT.md text (it does not import rule5.py), builds every deal and checks it from the definition. The check covers K legs of length 5; numbers and labels each exactly 1..m; |label difference| = number, starting from centre 0; strict decrease outward.
  - `python3 fromtables.py 3100 cmp` → "K = 1..3100: all valid".
  - The `cmp` option then compares with rule5.deal as sets of legs → "tables == rule5.deal for K = 1..3100: True" (task 2).
- **tilelists.py:** parses the six written tiling lists in §2–3 and checks, for a = 0..60, that each piece is exactly the stated family level over its u-range or the stated patch value(s). It also checks that all 30 level slots are used exactly once and that the cover is exactly 1..m. All six lists pass.
- **The author's own scripts:** `tiling.py 3/4/5` gives "consecutive and ending at m: True" for all six lists. `symproof.py` output agrees with my hand computations of moves and decreases.

<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE REPORT (topblock3): I found no gap in any of the five items. Every claim I could test holds exactly as stated. I worked from the report text only, with my own code and no imports from the helper's files.

Code and logs are in /home/user/graceful/src/attack2/referee_topblock3_KK/. The files are ref.py (checker, frame, lower and upper frames), fam.py (explicit CP solutions), item1.py to item4.py, and the logs item1_1_12.log, item1_13_40.log, item2.log, item3.log and item4.log. There are no __pycache__ directories and no binaries. I edited no other file and wrote no REPORT.md.

One thing to know: git shows `M src/attack2/referee_topblock3_KK/item1_13_40.log`. That means the directory already had a tracked copy of that file before I started. I wrote its current content (the m=13..40 run). I made no commits.

**Item 1: frame and duality, m ≤ 40**
- For every 1 ≤ m ≤ 40 and every 0 ≤ s ≤ m+1, CP-SAT found σ, and it passed my own is_cp test.
- I built the lower block for 1 ≤ s ≤ m+1 and the upper block for 0 ≤ s ≤ m, and checked each from the definition.
  - Checks: labels = [m+1, m+2k], the d's equal the outer labels with each once, and d < u on every leg.
  - Count: 1720 blocks (180 for m ≤ 12, 1540 for m = 13..40).
  - Every lower block has exactly 2m+1+s legs and every upper block has exactly 4m+2−s legs.
  - There were 0 failures.
- Negative control: I swapped σ(1) and σ(2) in each σ, kept it only when it was no longer a CP solution, and pushed it through both frames. The pair-wise ranges are 0 ≤ s ≤ m+1 for each m ≤ 40. In every such case the block came out invalid, and there were 0 false accepts.
- The same control was run again in item3 on the explicit solutions: 11456 non-solutions, all rejected.

**Item 2: explicit CP solutions, h = 1..2000** (item2.log; I wrote each from the report text only)

| Family | Result |
|---|---|
| s=0 rotation | 0 failures |
| s=h identity | 0 failures |
| s=h+1 identity | 0 failures |
| s=h−1 boustrophedon (Lemma B on [1, h+2]) | 0 failures |
| s=1 tables, both parities | 0 failures |
| s=2 tables | fail exactly at h = 1, 2, 3, 5, matching the report |
| BQ, applied whenever its condition holds (15677 (h,s) pairs) | 0 failures |

- Each solution was checked to be a permutation of [1,n] whose sums equal the CP target exactly.
- For s=2, the tables are well-formed and valid for every h ≥ 4 except h = 5. The failures are h = 1, 2, 3, 5 only.
- For the odd s=2 table, h = 1, 3, 5 fail and h ≥ 7 works. For the even table, h = 2 fails and h ≥ 4 works.

**Item 3: explicit solutions through both frames, m = 1..500** (item3.log)
- There were 0 failures, and every block was checked from the definition. Lines found (the m-set is where the line is valid):

| Line | Source | Valid for |
|---|---|---|
| k = 4m+2 | s=0 rotation, upper frame | m = 1..500 (at m=1 it is s=m−1) |
| k = 2m+2 | s=1, lower | m = 3..500; for m=1 and m=2 the s=1 table lands on s=m and s=m−1 |
| k = 4m+1 | s=1, upper | m = 3..500 |
| k = 2m+3 | s=2, lower | m = 4 and m = 6..500 |
| k = 4m | s=2, upper | m = 4 and m = 6..500 |
| k = 3m | boustrophedon, lower | m = 2..500 |
| k = 3m+3 | boustrophedon, upper | m = 1..500 |
| k = 3m+1 | identity s=m, lower | m = 1..500 |
| k = 3m+2 | identity s=m, upper | m = 1..500 |
| k = 3m+2 | identity s=m+1, lower | m = 1..500 (the report's claim that this gives 3m+2 for all m holds) |
| BQ lines | BQ | 3233 lower and 3233 upper blocks, 6466 distinct (m,k) pairs |

- The m = 4 and m ≥ 6 restriction on k = 2m+3 and 4m is exactly the s=2 table's h-range from item 2.
- At m = 40, BQ gives s ∈ {13, 14, 31, 32, 37, 38, 39, 40}. The report lists 37..41, but s = 41 (m+1) is the identity, not BQ, so this is consistent.

**Item 4: symbolic check of the four tables for general p** (sympy, item4.log)
- For each of the four tables I checked four things:
  - the row domains tile [1, n];
  - the images tile [1, n];
  - the sums, split by parity into arithmetic progressions, merge exactly to the stated target;
  - the row sizes total n.
- All four checks pass for all four tables: s=1 with h=2p, s=1 with h=2p+1, s=2 with h=2p, and s=2 with h=2p+1.
- Caveat: sympy's merge orders the rows using a numeric probe at p=1000. So the symbolic result covers large p, and small p is covered by the numeric h ≤ 2000 check in item 2.
- Small-h thresholds, found numerically: the s=1 tables work for every h ≥ 1, and the s=2 tables work for h ≥ 4 except h = 5.

**Item 5: band coverage by the explicit lines, m = 1..500**
- The explicit lines, with BQ included, fill the whole band 2m+2..4m+2 exactly for m ∈ {1, 2, 3, 4, 7}. This confirms the report's claim.
- Without BQ the band is filled only for m ∈ {1, 2, 3, 4}. So m = 7 depends on BQ (the s values 2..7).
- Uncovered k, with BQ included, for the first m that fail:
  - m=5: 13, 14, 19, 20
  - m=6: 16, 17, 22, 23
  - m=8: 20..23, 28..31
  - m=9: 22..26, 31..35
  - m=10: 26, 27, 36, 37
- The number of uncovered k grows with m. For example, m=20 has 32 uncovered and m=40 has 60.
- All m ≥ 8 are therefore uncovered, as far as checked (m ≤ 500).

**Remarks, not gaps**
- "Explicit lines alone fill the whole band only for m in {1,2,3,4,7}" is true only if BQ counts as explicit.
- My item 1 solves CP independently for every s up to m=40 and does not use the explicit tables. The helper's observation to m ≤ 60 is therefore reproduced independently up to m=40, and I did not rerun 41..60.

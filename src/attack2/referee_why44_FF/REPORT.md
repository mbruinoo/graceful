<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE FF REPORT: computational claims of src/attack2/explore/why44/REPORT.md

RESULT: all four computational claims reproduce with my own code, and I found no discrepancy. One minor wording point: the report says "exhaustive search for L ≤ 400" for (L,3,1), but I reached 726. My code is in /home/user/graceful/src/attack2/referee_why44_FF/, and I edited no other file.

Code:
- dfs.cpp is a deal-order DFS written from scratch. It deals lengths m, m−1, …, 1 in turn to any leg tip with room, moving up or down, with no label reused. The centre tip is at 0, so the first step of each leg goes up and gives label = length. Mode 0 stops at the first deal. Mode 1 counts all deals, and counts non-alternating deals of the long leg.
- rows.py builds the 12 rows and checks each deal from the definition.
- rule.py compares search output to the claimed rule.
- results/ holds the raw search outputs.
- Binaries are in /tmp only. No __pycache__ was created.
- I started and stopped only my own processes.

**Item 1: legs (L,2,1), claimed failing rule**
- Mode-1 search covered every L in 3..1081, contiguous. It found 47 failures, from 44, 59, 89, 125, 149, 185 up to 1025, 1034, 1040. The rule predicts exactly the same 47, with 0 mismatches.
- Mode-0 (existence) search covered every L in 3..1266 by combining the two runs, contiguous. It found 55 failures, and the rule predicts exactly those, with 0 mismatches.
- The helper's "44 failures for 3 ≤ L ≤ 1000" is consistent. I count 44 for L ≤ 1000, and 42 in my first check up to 973.
- Beyond 1266 I did not search, because the machine was heavily loaded (load around 30 on 4 cores).

**Item 2: the twelve existence rows**
For each class I used the spiral 0, max, min, next max, … over the labels outside {a,b,c}. I checked every L in the class from 3 to 5000 against all of these:
- m = L+3, and the three holes are distinct labels in 1..m
- the long leg uses exactly the remaining labels
- lengths are strictly decreasing along each leg
- the first length of each leg equals its first label
- the lengths are exactly 1..m, each once
- the labels are exactly 1..m, each once

| Row | Works from L | Failures for L ≤ 5000 |
|---|---|---|
| ≡1 (3) | 4 | 0 |
| ≡0 (3) | 3 | 0 |
| ≡1 (5) | 6 | 0 |
| ≡3 (5) | 3 | 0 |
| ≡2 (5) | 7 | 0 |
| ≡1 (7) | 8 | 0 |
| ≡2 (9) | 11 | 0 |
| ≡3 (11) | 3 | 0 |
| ≡5 (11) | 5 | 0 |
| ≡8 (11) | 8 | 0 |
| ≡4 (13) | 4 | 0 |
| ≡9 (13) | 9 | 0 |

- "Works from L" is the first member of the class with L ≥ 3, except where the report excludes the L = 1 member of the mod-7 row (so L = 8). Each row has no failing L ≥ 3 at all.
- The thresholds stated in the report (L ≥ 4, 3, 6, 3, 7, 8, 11, 3, 5, 8, 4, 9) are therefore all correct, and none is sharper than needed.
- The mod 7, 9, 11 and 13 row formulas as written in the report table are correct.

**Item 3: new counterexamples**
- (727,3,1) has no deal. My search visited 404,541,331 nodes, the same count the helper reports.
- Mode-0 search of (L,3,1) for every L in 3..726 (all 724 values) found a deal for every L. So 727 is the smallest failure. This extends the helper's "exhaustive for L ≤ 400" to 726.
- (772,3,1) also has no deal (509,313,826 nodes).
- (549,2,2) has no deal. Over 3..560, the (L,2,2) failures are exactly 99, 159, 324, 549.
- (744,2,2) has no deal (144,637,777 nodes).
- (879,2,2) also has no deal.
- I did not run 1707, 1074 or 1269.

**Item 4: non-alternating deals of (L,2,1)**
- "Alternating" means that after the first up-step from 0, the long-leg steps strictly alternate down, up, down, and so on. Mode-1 enumeration of ALL deals for 3 ≤ L ≤ 1081 gives 58 non-alternating deals in total.
- The largest L with one is 32. So there are none for 33 ≤ L ≤ 1081, and the claim holds with my bound at 1081.
- For L > 1081 I did not enumerate all deals, so the claim there is unchecked. Mode-0 search stops at the first deal, so it says nothing about non-alternating deals.

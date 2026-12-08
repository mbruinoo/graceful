<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Referee A verdict on Lemma IC2 and the end-gap corollary

**Verdict.** Both statements are exactly right. I found no mathematical gap. The written arguments are incomplete, though:
- **IC2:** the one-line argument in `src/attack2/explore/legmove/REPORT.md` is a correct sketch. It leaves out three steps: the converse direction, the step that forces the form, and the computation of the free lengths.
- **Corollary:** there is no written argument for it anywhere in the folder. `EXPECTED.txt` contains no proof.

I supply all of the missing steps below; each is short. I also recommend one addition: the gap pair (0, m+1) always fits the form but never admits a D move.

**Files.** The tool refused to let me write `src/attack2/explore/referee_ic2_A/REPORT.md`, so this message is the report. My checker is in `/home/user/graceful/src/attack2/explore/referee_ic2_A/`: `ic2ref.py` with output `ic2ref.out`, and `nod.py` with output `nod.out`. Nothing was committed.

### The statement I checked
- **Setup.**
  - Labels run 0..m and bracket d is [lo_d, lo_d+d].
  - Gap g, with 0 ≤ g ≤ m+1, is the slot before old label g.
  - Insert points at gaps g1 ≤ g2; equal gaps are allowed. Old label z moves to z + [z≥g1] + [z≥g2].
  - The new points are at X = g1 and Y = g2+1. They are adjacent when g1 = g2.
- **Stretch word.**
  - Bracket d straddles gap g when lo_d < g ≤ lo_d+d.
  - c_d ∈ {0,1,2} counts the new points that bracket d straddles, and its new length is d + c_d. The word is w = c_1…c_m.
- **(a)** The new lengths are all different iff w ∈ 0^a (1|20)* 2^b. Here a is the maximal run of leading 0s and b the maximal run of trailing 2s; they are unique, because every middle block starts with 1 or 2 and ends with 1 or 0.
- **(b)** In that case the lengths missing from 1..m+2 are a+1 and m−b+2, and a+1 < m−b+2.
- **(c)** Hang leaves t1–X and t2–Y on old vertices. The result is graceful iff (a) holds and {|X−T1|, |Y−T2|} = {a+1, m−b+2}, where T1 and T2 are the new positions of t1 and t2.
  - Either leaf may take either free length.
  - So X hangs on the old vertex at X ± ℓ and Y on the one at Y ± ℓ′, with {ℓ, ℓ′} = {a+1, m−b+2}.
  - When g1 = g2, c only takes the values 0 and 2, so the word is 0^a (20)* 2^b.

### Independent check (not reusing brute.py)
My enumeration takes the product over all bracket positions and keeps the trees.
- **Exhaustive, m ≤ 8:** 1, 2, 4, 12, 40, 164, 752 and 4020 placements; the counts up to m = 7 match brute.py. At m = 8 that is 221,100 gap pairs. I compared (a), (b) and the complete set of valid hangings in (c) against a direct test of every (t1, t2): 0 mismatches.
- **Random placements:** m = 12, 20 and 30 (40 each) and m = 50 (15) were checked in full, with 0 mismatches. m = 80 (15) was checked on (a) and (b) only, with 0 mismatches.
- **Words alone:** every word over {0,1,2} of length ≤ 12, plus 20,000 random interval families with m ≤ 60, gave 0 mismatches.
- **Corollary:** 0 failures among all D moves using an end gap.

### The IC2 argument, line by line
1. **New length is d + c_d.** Old label z moves up by the number of new gaps g_i ≤ z, so the bracket grows by #{i : lo < g_i ≤ hi}. Fine, though the report leaves it unstated.
2. **The three patterns are the only collisions.** Suppose d + c_d = e + c_e with d < e. Then e − d = c_d − c_e, which is 1 or 2. That leaves exactly three cases: "10" or "21" at distance 1, and "2?0" at distance 2. So the lengths are all different ⇔ w avoids these patterns.
   - The report states only ⇒ ("forbids").
   - **Missing:** the ⇐ direction needs the remark that no collision can happen at distance ≥ 3.
3. **Avoiding the patterns forces the form.** Not written in the report. Read the word left to right:
   - after a 1 comes 1 or 2;
   - after a 2 comes 0 or 2;
   - after "20" comes 1 or 2, because "200" is excluded;
   - after "22" only 2 can come, because "21" and "220" are excluded.

   So the word is: leading 0s, then blocks 1 and 20, then a tail of 2s. Conversely, a word of this form contains none of the patterns.
4. **The free lengths.** Not argued in the report. Lengths 1..a stay where they are. A block 1 at position d goes to d+1. A block 20 at d, d+1 goes to {d+2, d+1}. So the middle positions fill a+2..m−b+1, and the tail fills m−b+3..m+2. The missing lengths are a+1 and m−b+2, which differ because a + b ≤ m.
5. **(c)** follows directly: the old lengths must all differ, and the two new edges must fill the two holes.

### Corollary (end gaps): true, and here is the proof
Insert the interior point first and the end point second.
- **Case g2 = m+1, so Y = m+2.** Length m+2 must join positions 0 and m+2.
  - If g1 = 0, both of those positions are new points, so no D move exists.
  - Otherwise position 0 holds old label 0. X cannot take length m+2, so Y hangs on 0.
  - Removing Y leaves exactly the single insertion of X at gap g1. Its lengths are 1..m+1, so it is graceful. Adding Y back gives the D result.
- **Case g1 = 0, g2 ≤ m.** X takes length m+2 and hangs on old m, which now sits at position m+2. Removing X and shifting everything down by one gives the single insertion of Y at gap g2, with lengths 1..m+1.
- **Case g1 = g2 at an end:** the same argument works.

This uses only the fact that length m+2 must join the two ends; it does not need IC2.

### Correction to add
The form is necessary for a D move but not sufficient. The gap pair (0, m+1) has word 0^m, so it fits the form, but length m+2 would have to join X and Y. That is not two leaves, so **there is never a D move at (0, m+1) (proved by the argument above).** Every other gap pair that fits the form allowed at least one hanging. **Observation, all placements m ≤ 8**, plus the random samples up to m = 50 (`nod.out`). In every placement, exactly one gap pair fit the form without allowing a hanging, and it was always (0, m+1).

Suggested wording for IC2: "the two new brackets must take exactly these, either way round. A hanging exists for every gap pair that fits the form except (0, m+1), which never has one (exception proved; existence otherwise: Observation, m ≤ 8)."

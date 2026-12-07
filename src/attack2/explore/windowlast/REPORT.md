<!-- Helper hand-back, saved verbatim by the coordinator. -->

the two open window lines are closed by explicit families

## What was found

I found two explicit families, Q and P. Together they close both lines that were still open, so every offset m and every k in the window 4m+3 ≤ k ≤ 6m+4 now has an explicit top block.

- **Family Q (k = 6m+1, every m ≥ 1).** Proved: a complete written argument is below; it has not been refereed yet.
  - Checked from the definition for every m ≤ 1000 with my own checker and with the independent `windowodd/check.py`: 1000 blocks, 0 failures.
- **Family P (k = 6m−1, every m ≥ 3, odd and even).** Proved: argument below, not refereed yet.
  - Checked the same way for every 3 ≤ m ≤ 1000: 998 blocks, 0 failures.
  - P also covers even m, so T1 is no longer needed.

Both are the same picture, the reversed 3-cycle of R3 with a few difference legs added:
- The outers form two intervals, X at the bottom and Y higher up.
- X is split as b1 = [m+1, 3m+1] and b2 = the rest of X.
- Three two-piece "rotations" carry the legs: b1 → Y, b2 → b1, Y → b2. In each, two translation pieces whose sums interleave fill one interval of inner labels.
- Q adds 3 single difference legs and P adds 6.
- The version with no difference legs is an R3-type block for k = 6m+3 (`ladder0.py`; Observation, checked for m ≤ 300).
- Each step down the ladder drops 2 labels from the top of X, moves Y down by 1, and adds 3 difference legs.

**Consequences.** Both of these need the referees first.
- Family G covers the odd k from 4m+3 to 6m−3 (m ≥ 3), E covers the even k, and R3 covers 6m+3. With Q and P the whole window 2m+1 ≤ k ≤ 6m+4 is explicit for every m ≥ 3. Offsets 1 and 2 are already complete.
- By the README's reduction ("If these two lines close, a top block … exists at every offset m for every k ≥ 2m+1"), a top block of k legs of length 2 exists at every offset m ≥ 1 for every k ≥ 2m+1. I did not re-check that reduction; I am citing it.
- Spider corollary: the README's labelling (centre 0, the long leg as a zigzag, the short legs as the block) makes the spider with one leg of length m and k = 6m±1 legs of length 2 graceful.
  - Observation: rebuilt and checked graceful from the definition for all m ≤ 200 (`spiders.py`, 398 trees, 0 failures).
- Novelty: no literature search was done (web was not allowed).

The frame came from the solver. Fixing the outer set to two intervals made CP-SAT feasible for every m tested. Maximising translation continuations then gave a regular optimum: 9 pieces for Q, and 11 pieces for P at m = 7…12 except m = 11, where the run timed out. I read the families off the m = 8 and m = 10 solutions and then proved them by hand.

## Family Q(m): k = 6m+1, m ≥ 1

Labels are [m+1, 13m+2]. A leg is written outer ± d → inner.

| group | outers | d | inner |
|---|---|---|---|
| L1 | x ∈ [m+1, 2m] | x+7m+3 | 2x+7m+3 |
| L2 | x ∈ [2m+1, 3m+1] | x+5m+2 | 2x+5m+2 |
| L3 | x ∈ [3m+2, 4m] | x−m | 2x−m |
| L4 | x ∈ [4m+1, 5m] | x−3m+1 | 2x−3m+1 |
| L5 | y ∈ [7m+3, 8m+1] | y−3m−1 | 2y−3m−1 |
| L6 | 8m+2 (difference) | 3m+1 | 5m+1 |
| L7 | 8m+3 (difference) | m+1 | 7m+2 |
| L8 | y ∈ [8m+4, 9m+2] | y−5m−2 | 2y−5m−2 |
| L9 | 9m+3 (difference) | 4m+1 | 5m+2 |

Groups L1–L5 and L8 are sum legs: inner = outer + d.

**Proof.**
1. **Outers.** L1–L4 give [m+1, 5m] = X, with 4m elements. L5–L9 give [7m+3, 9m+3] = Y, with 2m+1 elements. That is 6m+1 legs.
2. **d's.**
   - L1 gives [8m+4, 9m+3] and L2 gives [7m+3, 8m+3]; together they are Y.
   - The rest, in increasing order: L7 gives m+1; L4 gives [m+2, 2m+1]; L3 gives [2m+2, 3m]; L6 gives 3m+1; L8 gives [3m+2, 4m]; L9 gives 4m+1; L5 gives [4m+2, 5m]. Together they are X.
   - So the d's are exactly the outer set.
3. **Inners.**
   - L2 gives 9m+4, 9m+6, …, 11m+4 and L1 gives 9m+5, …, 11m+3. Together they are [9m+4, 11m+4].
   - L5 gives 11m+5, …, 13m+1 and L8 gives 11m+6, …, 13m+2. Together they are [11m+5, 13m+2].
   - L4 gives 5m+3, …, 7m+1 and L3 gives 5m+4, …, 7m. Together they are [5m+3, 7m+1].
   - L6, L9 and L7 add 5m+1, 5m+2 and 7m+2.
   - So the inners are Z1 = [5m+1, 7m+2] together with Z2 = [9m+4, 13m+2].
4. **Labels.** X ∪ Z1 ∪ Y ∪ Z2 = [m+1, 13m+2] = [m+1, m+2k], each label once. Inners ∪ d's is the same set, because the d's are X ∪ Y.
5. **d < inner.** It holds automatically for sum legs. For the difference legs: 3m+1 < 5m+1, m+1 < 7m+2, and 4m+1 < 5m+2.
6. **Range.** For m = 1, groups L3, L5 and L8 are empty and every union above still holds. So Q is valid for every m ≥ 1. ∎

Code: `famq.py` (`Q_legs`).

## Family P(m): k = 6m−1, m ≥ 3

Labels are [m+1, 13m−2], X = [m+1, 5m−2] and Y = [7m+2, 9m+2].

| group | outers | d | inner |
|---|---|---|---|
| L1 | x ∈ [m+1, 2m] | x+7m+2 | 2x+7m+2 |
| L2 | x ∈ [2m+1, 3m+1] | x+5m+1 | 2x+5m+1 |
| L3 | x ∈ [3m+2, 4m] | x−m | 2x−m |
| L4 | x ∈ [4m+1, 5m−2] | x−3m+1 | 2x−3m+1 |
| L5 | 7m+2 (difference) | 2m | 5m+2 |
| L6 | y ∈ [7m+3, 8m−1] | y−3m−1 | 2y−3m−1 |
| L7 | 8m (difference) | m+1 | 7m−1 |
| L8 | 8m+1 (difference) | 3m+1 | 5m |
| L9 | y ∈ [8m+2, 9m−1] | y−5m | 2y−5m |
| L10 | 9m (difference) | 4m+1 | 5m−1 |
| L11 | 9m+1 (difference) | 4m | 5m+1 |
| L12 | 9m+2 (difference) | 2m+1 | 7m+1 |

**Proof.**
1. **Outers.** L1–L4 give X, with 4m−2 elements. L5–L12 give Y = [7m+2, 9m+2], with 2m+1 elements. That is 6m−1 legs.
2. **d's.**
   - L1 gives [8m+3, 9m+2] and L2 gives [7m+2, 8m+2]; together they are Y.
   - The rest, in increasing order: m+1 (L7), [m+2, 2m−1] (L4), 2m (L5), 2m+1 (L12), [2m+2, 3m] (L3), 3m+1 (L8), [3m+2, 4m−1] (L9), 4m (L11), 4m+1 (L10), [4m+2, 5m−2] (L6). Together they are X.
3. **Inners.**
   - L2 gives 9m+3, …, 11m+3 in steps of 2 and L1 gives 9m+4, …, 11m+2. Together they are [9m+3, 11m+3].
   - L9 gives 11m+4, …, 13m−2 and L6 gives 11m+5, …, 13m−3. Together they are [11m+4, 13m−2].
   - L4 gives 5m+3, …, 7m−3 and L3 gives 5m+4, …, 7m. Together they are [5m+3, 7m−2] ∪ {7m}.
   - The singles add 5m−1 (L10), 5m (L8), 5m+1 (L11), 5m+2 (L5), 7m−1 (L7) and 7m+1 (L12).
   - So the inners are Z1 = [5m−1, 7m+1] together with Z2 = [9m+3, 13m−2].
4. **Labels.** X ∪ Z1 ∪ Y ∪ Z2 = [m+1, 13m−2] = [m+1, m+2k]. Inners ∪ d's is the same set.
5. **d < inner** for the difference legs: 2m < 5m+2; m+1 < 7m−1; 3m+1 < 5m; 4m+1 < 5m−1 (this one needs m ≥ 3); 4m < 5m+1; 2m+1 < 7m+1.
6. **Range.** L4 needs m ≥ 3. At m = 3, L6 is empty and L9 = {26}, and the unions still hold. So P is valid exactly for m ≥ 3; offsets 1 and 2 are already complete. ∎

Code: `famp.py` (`P_legs`).

## What remains open

Nothing in this window. With G, E, R3, Q and P, every k with 2m+1 ≤ k ≤ 6m+4 has an explicit block for every m ≥ 3, and m = 1, 2 are complete. Two things are still to do:
- Two referees for Q and P.
- Updating README.md, `web/evidence.json` and the page. I did not touch them, and nothing was committed by me.

## Merge route (idea 3): impossible, dropped

Hole insertion and merging give a block with k_B + j legs, where j ≥ 2T+1 (Lemma N at offset T) and k_B ≤ 2(T−m) (split bound). Hence k ≥ 2k_B + 2m + 1 ≥ 6m+3. So no merge reaches 6m±1; this is the same bound the README already states.

## Dead ends (kept)

1. **R3 bands with b1→b4 fixed** (`r3fix.py`, `r3free.py`, `r3band.py`, `r3p.py`). Outers restricted to R3's bands 1, 2, 4 are feasible for k = 6m+1, but the fewest-piece solutions are irregular: 9, 12 and 12 pieces at m = 4, 5, 6, and 16 or more at m = 7–9.
2. **Shifted bands for 6m+1** (`shift2.py`). Outers [m+1, 5m] ∪ [7m+2, 9m+2] are infeasible for every m by parity.
   - Every block satisfies Σ inners = 2·Σ outers − 2·Σ(d of the difference legs), so the inner sum must be even. Here it is odd.
   - This identity is a cheap filter for candidate frames.
3. **Fat 3-cycle of width 2m−1 plus isolated single legs.** For large m the eight single labels cannot carry legs among themselves. They sit near odd multiples of m, while their sums and differences fall near even multiples. Mixing with the bands is forced (`fat.py` is feasible, but the result is not structured).
4. **For 6m−1, the frame X = [m+1, 5m−2], Y = [7m, 9m]** (`sk2.py`, `sk3.py`, `p3.py`).
   - Sum bookkeeping gives V_d + J_d = 2m − 3 − d₂(2m−1), where d₂ is the number of Y-minus-b2 difference legs, V_d is the sum of the b1 offsets used by the Y-minus-b1 difference legs, and J_d is the sum of the b2 offsets used by the Y-minus-b2 difference legs.
   - This identity rules out every rotation (CP s = 0) choice for the middle map.
   - With CP(m−1, 2) in the middle, the leftover is a displacement-permutation problem whose optimum needs about 7 pieces, a number that keeps growing with m.
   - The solver's optima in this frame have about 14 irregular pieces. The frame that works (P's) has Y one step higher.
5. **Next rung of the ladder** (k = 6m−3, 9 difference legs, `ladder.py`). It is feasible, with a 12-piece optimum at m = 8, but I did not fit it; G already covers that line.
6. **Ideas 1 and 4** (an odd-m analogue of T1; 5-cycle gadgets) were not pursued, because P covers odd m.

## Files

All in /home/user/graceful/src/attack2/explore/windowlast/.

**Main:**
- `check.py`: my definition checker.
- `famq.py`, `famp.py`: the two families with their checks.
- `checkall.py`: both checkers, m ≤ 1000. Output in `log_check1000.txt`.
- `spiders.py`: the end-to-end graceful check. Output in `log_spiders200.txt`.
- `ladder0.py`: the zero-difference-leg member for 6m+3.

**Search:**
- `blk.py`: the generic CP-SAT model with the continuation objective.
- `xy.py`: the frame that found Q. Output in `xy_pieces.txt`.
- `sk4.py`: the frame that found P. Output in `sk4.txt`.
- `twoint.py`, `framescan.py`, `xy2.py`, `xyg.py`.

**Dead-end files:** `r3*.py`, `shift2.py`, `fat.py`, `sk2.py`, `sk3.py`, `p3.py`, `ladder.py`, `look.py`, and the `*.txt` logs.

**Cleanup and repo state:**
- No binaries and no `__pycache__` are left, and none of my processes are running. I did not commit or push.
- Someone else's commit 33eb661 already contains some of these files from part-way through the run. `git status` shows `xyg_a.txt` as modified relative to that commit.

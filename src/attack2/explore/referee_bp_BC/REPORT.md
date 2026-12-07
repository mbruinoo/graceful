<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee BC: Theorem BP, Corollaries BP3/BP4, and the Leaf rule (7 Dec 2026)

**Verdicts**
- **BP: WORDING.** The skeleton sentence needs min S > h, and one proof step gives the wrong reason.
- **BP3: NO GAP FOUND.**
- **BP4: WORDING.** Exactness depends on the window bound, which is still awaiting referees.
- **Leaf rule (B): NO GAP FOUND.** One implicit step should be written out.

**Checkers** (written for this referee; `bp.py` not used), in `/home/user/graceful/src/attack2/explore/referee_bp_BC/`:
- `bpcheck.py`: definition checker, τ, and every corollary row.
- `minleaves.py`: brute-force least number of leaves.
- `leafrule.py`: the leaf rule against direct removal.

## (A) Theorem BP (`unify/REPORT.md` §3)

**τ.** For u ≤ 0, τ(u) = −u−h maps [−h,0] onto itself. For u > 0, τ(u) = h+1−u maps [1,h] onto itself. So u−τ(u) takes the values 2u+h (that is −h, −h+2, …, h) and 2u−h−1 (that is 1−h, …, h−1). Together these cover [−h,h] exactly once. This is the δ of Theorem 13. Checked for h ≤ 29.

**Proof steps**
- **Labels.** Each position fills the band P_j+[−h,h], and the bands are disjoint.
- **Lengths.** Put v = τ^{j−1}(u). The length is Q ± (v−τ(v)), so each band Q+[−h,h] is filled once.
- **First lengths.** Copy u's first length equals its first label, P_1+u. So "first lengths are first labels" is used correctly.
- **Decreasing.** Consecutive lengths come from distinct elements Q > Q′ of S, and Q−Q′ ≥ b > 2h ≥ |δ−δ′|. This includes the first step, where δ = u, so the first length is larger than the second.
- **Leaves.** A leaf's label equals its length.
- **Gap hypothesis.** Steps 1 and 3 use exactly this hypothesis.

**WORDING 1: the skeleton claim is false as stated.** "Σ^b is a skeleton" fails when min S ≤ h.
- Smallest case: Σ is the single leaf {1}, b = 3. The band gives labels 0, 1, 2, and 0 is the centre.
- A case with real legs: Σ = (8,4),(1), so S = {1,4,8} with gaps 3 and 4. At b = 3 the band includes the label 0 (checker output).
- **Fix:** add the hypothesis min S ≥ h+1. The top-block sentence already implies it, since m+1 ≤ min S−h. So the top-block sentence and every corollary are unaffected.

**WORDING 2.** Step 2 says "Q lies in S, so Q ≥ b". That does not follow, because S can contain small first labels. The real reason is that Q = |P_j−P_{j+1}| is a difference of two distinct elements of S. Fix the reason given.

**Rows, checked symbolically.** Here c = m+1+h, and c ≥ b exactly when b ≤ 2m+1.

| skeleton | lengths | sorted gaps | leaves |
|---|---|---|---|
| (2c, c) | 2c, c | c | m−h |
| (3c, c, 2c) | 3c, 2c, c | c, c | 2m+1−b |
| (3c+b, c, 2c+b, c+b) | 3c+b, 2c+b, c+b, c (same set as the labels) | b, c, c | 2m+1−b |

- Lengths 5, 7, 8 and general L also match the table.
- For length 5 the sorted gaps are b, c′−b, c′+b, c′+b. So c′ ≥ 2b is needed, and the row has it.

**Numeric checks**
- For m ≤ 12 and every odd b ≤ 2m+1, the rows for lengths 2, 3 and 4 give 273 top blocks. Each passed the definition, with the leaf counts as tabled.
- The rows for lengths 4, 5, 7 and 8 with c replaced by each c₂ in [c, c+5] give 2,184 blocks with unequal gaps. All are valid.
- The BP3 and BP4 examples are valid and equal my checker's output.

**BP3: NO GAP FOUND.**
- *Only if:* the coin bound (README §15, Proved) with E = 0, O = a+b and N−k = 2b gives 4mb ≤ 2b(a+b−1). That is a+b ≥ 2m+1, using b ≥ 1.
- *If, b ≤ 2m+1:* the (3c, c, 2c) row. Leaves added above the top keep it a block.
- *If, b ≥ 2m+1:* Theorem 15.2 covers odd k ≥ 2m+1 (Proved). The hypothesis that b is odd is needed here.
- Brute force (`minleaves.py`) gives a* = 2m+1−b for b = 1, m ≤ 6, and for b = 3, m ≤ 3.

**BP4: WORDING.**
- Sufficiency of 2m+1−b leaves holds as shown.
- Exactness for b = 1 and 3 is correct as arithmetic: the window bound gives 4a ≥ 8m for b = 1, and 4a ≥ 8m−10 for b = 3, m ≥ 2.
- But the window bound is §1.2 of the same report, still "awaiting referees" and not in the README. Only its a ≥ J part is elementary (the top window), and that gives just a ≥ m.
- **Fix:** say that the lower bound depends on the window bound, which is not yet refereed. Until then, exactness is an Observation: brute force confirms it for b = 1, m ≤ 6 and b = 3, m ≤ 3.

## (B) Leaf rule (`moves/REMOVAL.md`): NO GAP FOUND

- **Closing the cell.** Closing v moves every label above v down by one. A bracket shrinks by one exactly when one end is below v and the other above it. "Passing over" means strictly over.
- **The bracket ending at v.** Since v is a leaf, only its own bracket ends at v, and that bracket is deleted. So excluding it from "passing over" is correct.
- **If.** K = {1..r−1} and S−1 = {r..m−1}.
- **Only if.**
  - A bracket passing over v has length L ≥ 2, so L−1 ≥ 1.
  - Since L−1 is not in K, L−1 is in S or equals r.
  - Implicit step to write out: no L < r can be in S, because descending from it would reach 1 ∈ S, which is impossible.
  - So S is an interval {r+1..r+k}, and the missing-length step then forces r+k = m.
- **Edge cases.** For v = 0 or v = m, S is empty, so the leaf is removable iff r = m. For r = m, v must be an end of the rail and the rule holds vacuously.
- **Test.** I took every graceful labelling of every tree on 2–9 vertices (4,020 labellings at 9 vertices): 21,116 (labelling, leaf) pairs. Of these, 7,166 leaves are removable, and the rule disagrees with direct removal 0 times.

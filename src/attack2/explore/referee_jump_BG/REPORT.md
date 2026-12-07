<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee BG: JUMP.md §1-4 (7 Dec 2026)

The report file could not be written: the Write call was refused ("Subagents should return findings as text, not write report files"). The report is below instead. An empty directory `src/attack2/explore/referee_jump_BG/` exists. My test code is at `/tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/ref.py`. It imports nothing from the repo.

## Method
A placement is the start of the bracket of each length 1..m, kept if the edges form a tree. Leaf removal deletes the point and relabels. "Removable" means the result is graceful, so the check does not use Lemma LR.

## Verdicts

**(1) Diamond lemma: NO GAP FOUND**, with one wording fix.
- Lemma LR itself holds. Lengths below r must map to themselves, since 1 cannot drop to 0 and so on upward. Lengths above r must all drop by one, from m downward.
- Case r_u > r_v:
  - u's bracket is over v, so it becomes r_u − 1.
  - The brackets over u are all longer than r_v, so they all shrink and stay above r_u − 1.
  - The other brackets are below r_u, so ≤ r_u − 1 after the move. They cannot equal r_u − 1 by distinctness, so they stay below it.
  - v's own bracket is shorter than r_u, so it was not over u.
- Case r_u < r_v:
  - v's bracket was over u and is deleted.
  - The other over-u brackets stay above r_u, since L > r_v gives L − 1 ≥ r_v.
  - The brackets not over u are untouched.
- Ties cannot occur. u ≠ v are different leaves, so they have different brackets (m ≥ 2), and lengths are distinct.
- u stays a leaf because u and v are not adjacent. This needs only m ≥ 2, not m ≥ 3.
- Fix the garbled sentence "does not touch u's bracket's other end's being there". It should read: "u's neighbour is not v, so u keeps degree 1".
- Commutation is immediate. Both orders give the induced sub-placement on the surviving points, relabelled in order.

**(2) Core theorem: WORDING.** The induction is complete; nothing essential is missing.
- Induct on n.
  - If the two first leaves are the same, apply the hypothesis to P − v.
  - If u ≠ v, the diamond gives Q = P − u − v. Any maximal sequence from Q, prefixed by v,u (or u,v), is a maximal sequence of P − v (or P − u). By hypothesis every maximal sequence of P − v ends at the same placement, and likewise for P − u. So all maximal sequences end at the same placement.
- Fix needed: a single bracket has a removable leaf by LR (r = 1, nothing over it, nothing longer). So "stuck = core" and "buildable iff core is the single bracket" need the convention "stop at m = 1". With that convention:
  - the diamond is used only for m ≥ 3;
  - at m = 2 both removals give the unique one-bracket placement.
- Without the convention, the core would be a single point.

**(3) Jump rule: WORDING.** The conclusion follows from LR. Each parenthetical claim holds:
- Lengths are kept, so the placement stays graceful.
- The tree is kept. B was the only edge between the two parts, so the new edge joins them without a duplicate or a cycle.
- v stays a leaf. B ≠ v's own bracket, because defect counts other brackets, and neither new endpoint is v.
- No other bracket moves, so its side relative to v is unchanged.
- B is now on the correct side. For d < r, "not over v" is the same as "not a' < v < a'+d", because no endpoint is v.
- Defect 0 is exactly the LR condition, so v is removable.
- Wording fix: replace "or not (a' < v < a'+d)" with "when d < r the pair must NOT straddle v". The rule is sufficient only, and the text should not read as an iff.

## Tests (all tree placements, n = 3..9 vertices)

| n | placements | diamond pairs (fail) | LR vs literal removal (fail) | core: all orders / 5 random | stuck | freed by rule | jumps tried (fail) |
|---|---|---|---|---|---|---|---|
| 3 | 2 | 2 (0) | 4 (0) | same | 0 | 0 | 0 |
| 4 | 4 | 8 (0) | 10 (0) | same | 0 | 0 | 0 |
| 5 | 12 | 26 (0) | 34 (0) | same | 2 | 2 | 4 (0) |
| 6 | 40 | 82 (0) | 124 (0) | same | 4 | 2 | 4 (0) |
| 7 | 164 | 282 (0) | 582 (0) | same | 30 | 20 | 62 (0) |
| 8 | 752 | 1068 (0) | 2944 (0) | same | 166 | 106 | 258 (0) |
| 9 | 4020 | 4444 (0) | 17416 (0) | same | 1110 | 802 | 2062 (0) |

- For every placement, the set of cores over all maximal removal sequences has size 1. That covers more than three orders. Five extra random orders also agree.
- Every jump the rule permits, from every defect-1 leaf of every stuck placement, gave a graceful tree in which that leaf is removable. That is 2390 jumps, 0 failures.
- My counts match JUMP.md on stuck placements (2, 4, 30, 166, 1110) and on freed placements (2, 2, 20, 106, 802). Stuck placements with a defect-1 leaf also match (2, 4, 30, 156, 1022).

## Typo
§2 lists the placement counts as "17, 40, 164, 752, 4020" for n = 5..9. The n = 5 count is 12 (I get 12), so the "17" looks like a slip.

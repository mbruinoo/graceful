<!-- Helper hand-back, saved verbatim by the coordinator. -->

Part A (families Q and P): No gap found

Both families are valid top blocks: Q(m) for k = 6m+1 at every m ≥ 1, and P(m) for k = 6m−1 at every m ≥ 3. I checked each table row by hand, and my own program, which builds the blocks from the written tables, finds 0 failures for m ≤ 1000.

What I checked line by line:
- **Leg types.** Every row matches its stated type: inner = outer + d for the sum groups, inner = outer − d for the difference singles.
- **Q runs.** L1 has d in [8m+4, 9m+3] and inners 9m+5 … 11m+3. L2 has d in [7m+3, 8m+3] and inners 9m+4 … 11m+4. These interleave to [9m+4, 11m+4]. L3 and L4 interleave to [5m+3, 7m+1], and L5 and L8 interleave to [11m+5, 13m+2]. The singles give 5m+1, 5m+2 and 7m+2.
- **Q unions.** The d's in increasing order chain to X = [m+1, 5m], and L1 with L2 give Y. The labels split as X | Z1 = [5m+1, 7m+2] | Y = [7m+3, 9m+3] | Z2 = [9m+4, 13m+2], which is [m+1, 13m+2], and 13m+2 = m+2k.
- **P runs and unions.** L4 gives 5m+3 … 7m−3 and L3 gives 5m+4 … 7m, so 7m−1 is missing; L7 supplies it. L9 and L6 interleave to [11m+4, 13m−2]. The d chain gives [m+1, 5m−2]. Z1 = [5m−1, 7m+1] and Z2 = [9m+3, 13m−2].
- **d < inner.** All six of P's difference legs satisfy it, and 4m+1 < 5m−1 is the only one that needs m ≥ 3.
- **Edge cases.** Q at m = 1: L3, L5 and L8 are empty, as stated, and the unions hold; I checked the block 2..15 by hand. Q at m = 2 has no empty groups. P at m = 3: only L6 is empty, L9 = {26}, L4 = {13}. P at m = 4 has no empty groups.

Corrections (wording only):
1. "L4 needs m ≥ 3" is not the real reason P fails at m = 2. At m = 2, L4 is simply empty. P breaks there because two singles collide (L5's outer 7m+2 equals L7's outer 8m = 16) and because 4m+1 < 5m−1 fails. At m = 1 the leg count is also wrong. The conclusion "valid exactly for m ≥ 3" stands.
2. The claim "the whole window explicit for m ≥ 3, offsets 1 and 2 complete" undersells the result. At m = 1 the explicit families already cover the whole window (k = 7 is Q). At m = 2 the only case not explicit is k = 11 (see Part B).
3. The two consequences in REPORT.md (the full theorem and the spider corollary) cite the README reduction without re-checking it. Part B below re-checks it.

What I ran (`/home/user/graceful/src/attack2/referee_windowlast_AB/partA.py`, checker `defcheck.py`):
- Q and P built from the tables, with an assertion that each leg matches its row's type, then checked from the definition. Q: m = 1..1000, P: m = 3..1000, 0 failures.
- The leg sets are identical to `famq.Q_legs` and `famp.P_legs` for every such m. I imported those only to compare, not to build.
- P is invalid at m = 1 and m = 2, as stated.

## Part B (the assembly): No gap found

I would sign this:

> **THEOREM.** For every m ≥ 1 and every k ≥ 2m+1 there is a top block of k legs of length 2 at offset m.

It depends on these, all Proved and refereed as the README records: the rotation and the ladder (topblock2), hole insertion, the cpsum band (k = 2m+2 to 4m+2), E, R3, G, and the offset-2 theorem, which is used for the single case (m, k) = (2, 11). Under CLAUDE.md, Q and P (and so the theorem) become Proved once a second referee also finds no gap.

**1. The reduction, re-derived.**
- **Split check.** The ladder at offset m has outers X = [m+1, 2m+1] and Y = [2m+3, 3m+3], and has the split T = 2m+1:
  - X_j + Y_j = inner and Y_j + X_{j+1} = inner each have one summand above T and the result above T.
  - The closing leg is the equation 2m+2 + (m+1) = 3m+3: again one summand above T and the result above T.
- **Hole insertion is valid.** Take a block S with split T and any block H at offset T with j legs. Raise every label of S above T by 2j and put H on [T+1, T+2j].
  - Each equation a + b = c changes on neither side, or gains 2j on both sides.
  - d < inner survives: if d > T then inner > T, because originally d < inner.
  - The result is a block at offset m with k_S + j legs.
- **Induction.** Strong induction on k, for all m at once.
  - Statement: for every m, a block (m, k) exists for every k ≥ 2m+1.
  - Base: every (m, k) with 2m+1 ≤ k ≤ 6m+4. Rotation gives k = 2m+1, the ladder gives 2m+2, and the window results give the rest.
  - Step: for k ≥ 6m+5, put T = 2m+1 and j = k − 2m − 2. Insert a block (T, j) into the ladder at offset m.
  - The inserted block exists by induction because j ≥ 4m+3 = 2T+1 (exactly when k ≥ 6m+5) and j < k.
  - It is well founded because k strictly decreases, even though the offset grows (m → 2m+1).
- **Window.** The window is exactly [2m+3, 6m+4], with 2m+1 and 2m+2 handled explicitly. The "if" direction is complete, including at m = 1 and m = 2. The "only if" direction is trivial.

**2. Coverage table** (every m ≥ 1, every k with 2m+1 ≤ k ≤ 6m+4):

| k | family | stated validity |
|---|---|---|
| 2m+1 | rotation B1 | all m |
| 2m+2 … 3m+2 | cpsum lower frame, s = k−2m−1 ∈ [1, m+1] | all m |
| 3m+3 … 4m+2 | cpsum upper frame, s = 4m+2−k ∈ [0, m−1] | all m |
| even 4m+2 … 6m+4 | E, u = (k−4m−2)/2 ∈ [0, m+1] | all m ≥ 1 |
| 6m+3 | R3 | all m ≥ 1 |
| 6m+1 | Q | m ≥ 1 |
| 6m−1 | P | m ≥ 3 |
| odd 4m+3 … 6m−3 | G, v ∈ [0, m−3] | m ≥ 3 |

- m = 1 (k = 3..10): rotation, cpsum (4, 5, 6), Q (7), E (8, 10), R3 (9). Everything is explicit; the offset-1 theorem is not needed.
- m = 2 (k = 5..16): the explicit families cover every k except k = 11 (= 4m+3 = 6m−1). That case is covered by "Offset 2: every k ≥ 5" (topblock4, Proved, referees AA and BB). It rests on stored solver blocks, each checked; the k = 11 block passes my checker.
- m = 3: G covers only 15 (= 4m+3 = 6m−3), P covers 17, Q 19, R3 21. m = 4: G covers 19 and 21, P covers 23.
- For m ≥ 3, the odd k from 4m+3 to 6m+3 are G, then P, Q, R3, with no hole. All the ends you listed are covered: 2m+1 rotation, 2m+2 cpsum, 4m+2 cpsum and E, 4m+3 G (Q at m = 1, offset 2 at m = 2), 6m−1 P, 6m+1 Q, 6m+2 E, 6m+3 R3, 6m+4 E.
- **No uncovered (m, k).**
- In the reduction, every inserted block has offset T ≥ 3, so offsets 1 and 2 enter only at (2, 11).

**3. What I ran** (`/home/user/graceful/src/attack2/referee_windowlast_AB/partB.py`, with `defcheck.py`, `partA.py` and `m2_topblock4.json`):
- **Window.** Every m = 1..60 and every k = 2m+1..6m+4: 7560 blocks, 0 failures from my definition checker. Repo code used:
  - `topblock2/construct.rotation`
  - `topblock3/unified.blocks_from_cp` with the explicit `cpsum/cpsum.solve`
  - `window/even.E_legs`, `window/r3.R3_legs`
  - `windowodd/famg.G_legs`
  - my own table-built Q and P
  - for (2, 11): `topblock4/even.build`, dumped to JSON (its k = 5..29 blocks at m = 2 all pass my checker)
- **Reduction.** Ladder at offset m, my own split check at 2m+1, then insertion of a recursively built block (2m+1, k−2m−2). Every m ≤ 8 and every k = 2m+1..400: 3128 blocks, 0 failures.

**4. Text to correct after the referees** (not touched by me):
- README §15, "What is left of the window": now closed.
- "Offsets m ≥ 3 are open" in the offset-2 paragraph: now obsolete.
- The spider corollary's "except possibly k = 6m+1 …": now obsolete.
- `web/evidence.json` and the page.

No files were written outside `/home/user/graceful/src/attack2/referee_windowlast_AB/`, and no `__pycache__` was created.

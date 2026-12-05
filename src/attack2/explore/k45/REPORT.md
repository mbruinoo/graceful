<!-- Helper hand-back, 5 Dec 2026, saved verbatim by the coordinator. Not refereed. -->

## K=4 and K=5 stems: closed forms (helper report)

**REPORT.md was not written.** The harness blocks subagents from writing report files. The full text is below, ready to save as `/home/user/graceful/src/attack2/explore/k45/REPORT.md`. The code is in `/home/user/graceful/src/attack2/explore/k45/`. Nothing is committed.

**Headline:** one formula covers every M for K=4, and one covers every M for K=5. Both pass the independent checker for M = 1..200. A complete written argument exists for both. Under CLAUDE.md that makes them "argument written, awaiting referees", not yet Proved. Novelty: not found in this repo; not checked against the literature.

### Setup
- Labels are 0..m with m = K(M+2).
- Every build keeps the unit-1 opening: hub0 = 0, its leaves m-M+1..m, mid0 = m-M, centre = 1.
- A stem is written (mid, hub, leaves).

### Formulas

| Family | Stems 1..K-1 | Checked (`check.py`) | Argument |
|---|---|---|---|
| **K=4, all M≥1** (`k4_mod3`) | (3M+7, 3, {8+3i : i<M}); (3M+6, 5, {6+3i : i<M}); (3M+4, 4, {2} ∪ {7+3i : i<M-1}) | M = 1..200 | complete |
| K=4, even M (`k4_even`, the stem2b pattern) | (3M+7, 3, {M+6, M+8, .., 3M+2} ∪ {3M+5}); (3M+6, 5, {6} ∪ {M+7, M+9, .., 3M+3}); (3M+4, 4, {2} ∪ {7..M+5}) | even M = 2..200 | complete |
| K=4, M≥2 (`k4_odd_mod3`, a second family) | (3M+7, 3, {7+3i : i<M-1} ∪ {3M+3}); (3M+6, 4, {2} ∪ {9+3i : i<M-2} ∪ {3M+5}); (3M+4, 5, {6} ∪ {8+3i : i<M-1}) | M = 2..200 | not written; not needed |
| **K=5, all M≥1** (`k5_mod4`) | (4M+9, 8, {9+4i : i<M}); (4M+8, 4, {6+4i : i<M}); (4M+7, 5, {2} ∪ {12+4i : i<M-1}); (4M+6, 3, {7+4i : i<M}) | M = 1..200 | complete |
| K=5, all M (`k5_mod4b`) | same (hub, leaves) pairs, mids reassigned: hub 8 at 4M+9, hub 5 at 4M+8, hub 3 at 4M+7, hub 4 at 4M+6 | M = 1..200 | complete (same argument) |

- **Even M for K=4:** this is not a special case. `k4_mod3` works for all M. Its mids are not a solid block (3M+5 is a leaf), so the block-opening parity obstruction in LOG.md does not apply.
- **Odd M for K=4:** `k4_mod3` covers it, so no residue class of M is left over for K=4 or K=5.

### Arguments

**Tool.** README Theorem 7 (heap form, proved there): a graceful labelling is a growth placement if and only if, rooted at label 0 (here hub0), edge lengths strictly decrease away from the root. So each family needs three checks:
- **(P)** the labels are a permutation of 0..m;
- **(L)** the edge lengths are 1..m, each once;
- **(D)** along every root path: len(mid0–centre) < len(hub0–mid0); each centre–mid_j < mid0–centre; mid_j–hub_j < centre–mid_j; every leaf length < mid_j–hub_j.

The opening supplies lengths m-M+1..m (hub0's leaves), then m-M (hub0–mid0), then m-M-1 (mid0–centre).

**K=4, `k4_mod3` (m = 4M+8).**
- **(P)** 0 and 1, then 2 (stem-3 leaf), then hubs 3, 4, 5. The block 6..3M+5 splits by residue mod 3:
  - residue 0, 6..3M+3: stem 2's leaves;
  - residue 2, 8..3M+5: stem 1's leaves;
  - residue 1, 7..3M+4: stem 3's leaves 7..3M+1 plus its mid 3M+4.
  
  Then mids 3M+6 and 3M+7, mid0 = 3M+8, and stem 0's leaves 3M+9..4M+8.
- **(L)** Centre–mid lengths are 3M+6, 3M+5, 3M+3. Mid–hub lengths are 3M+4, 3M+1, 3M. Leaf lengths:
  - stem 1: 5..3M+2, step 3 (residue 2);
  - stem 2: 1..3M-2 (residue 1);
  - stem 3: 2, and 3..3M-3 (residue 0).
  
  So 1..3M+2 is covered once: residue 0 is the stem-3 run plus 3M; residue 1 is the stem-2 run plus 3M+1; residue 2 is 2 plus the stem-1 run. Then 3M+3..3M+6 come from the stems and 3M+7 upwards from the opening.
- **(D)**
  - Centre–mid lengths 3M+6, 3M+5, 3M+3 are all < 3M+7.
  - Mid–hub: 3M+4 < 3M+6; 3M+1 < 3M+5; 3M < 3M+3.
  - Leaf maxima: 3M+2 < 3M+4; 3M-2 < 3M+1; max(2, 3M-3) < 3M for M ≥ 1. ∎
- **Picture:** hubs at 3, 4, 5 deal the cells 6..3M+5 round-robin. The bracket 2–4 and mid 3M+4 fill the two holes the deal leaves.

**K=4 even M, `k4_even`.** The mids, centre–mid and mid–hub lengths are the same as in `k4_mod3`.
- **(P)** Needs M even: then M+6 is even, so stem 1 takes the evens and stem 2 the odds of M+6..3M+3. For odd M the two runs collide, so the formula is not defined there.
- **(L)** Stem 3 gives 2 and 3..M+1. Stem 2 gives 1 and M+2..3M-2 (step 2). Stem 1 gives M+3..3M-1 (step 2) and 3M+2.
- **(D)** Leaf maxima: 3M+2 < 3M+4; 3M-2 < 3M+1; M+1 < 3M. ∎

**K=5, `k5_mod4` (m = 5M+10).** Here the mids 4M+6..4M+9 are a solid block.
- **(P)** 0, 1, 2 (stem-3 leaf), hubs 3, 4, 5, then 6 (stem 2), 7 (stem 4), 8 (hub). The block 9..4M+5 splits by residue mod 4:
  - residue 1: stem 1;
  - residue 2, 10..4M+2: stem 2;
  - residue 3, 11..4M+3: stem 4;
  - residue 0, 12..4M+4: stem 3.
  
  Then mids, mid0 = 4M+10, and stem 0's leaves.
- **(L)** Leaf lengths:
  - stem 1: 1..4M-3 (residue 1);
  - stem 2: 2..4M-2 (residue 2);
  - stem 3: 3, and 7..4M-1 (residue 3);
  - stem 4: 4..4M (residue 0).
  
  That is exactly 1..4M. Mid–hub lengths are 4M+1, 4M+4, 4M+2, 4M+3; centre–mid lengths are 4M+8..4M+5; the opening gives 4M+9 upwards.
- **(D)**
  - Mid–hub vs centre–mid: 4M+1 < 4M+8; 4M+4 < 4M+7; 4M+2 < 4M+6; 4M+3 < 4M+5.
  - Leaf maxima: 4M-3 < 4M+1; 4M-2 < 4M+4; max(3, 4M-1) < 4M+2; 4M < 4M+3. ∎

**K=5, `k5_mod4b`.** Mid–hub lengths become 4M+1, 4M+3, 4M+4, 4M+2. The inequalities still hold: 4M+3 < 4M+7, 4M+4 < 4M+6, 4M+2 < 4M+5, and the leaf maxima stay below their mid–hub lengths. ∎

### How they were found; cross-checks
- **Enumeration.** `enumstem.py` lists every completion of the stem2b opening. Complete counts:
  - K=4, M=1..9: 4, 6, 28, 40, 159, 406, 1533, 5332, 20048.
  - K=5, M=1..4: 47, 398, 2702, 21155.
  - K=5, M=5 and 6 hit the 10^7-node cap; those lists are incomplete and were deleted.
- **K=4 pattern.** `families.py` fits leaf-gap shapes linear in M. On M=4, 6, 8 it gave 4 families, including the stem2b pattern and `k4_mod3`.
- **K=5 pattern.** `families.py` found nothing for K=5 because the small M are too short for runs. `regular.py 5 M 4` ranks builds by how many leaf gaps equal 4; its top builds at M=3 and M=4 are exactly `k5_mod4` and `k5_mod4b`.
- **Self-test (`selftest.py`).**
  - Each formula's labelling appears in the exhaustive lists for small M (K=4 up to M=9, K=5 up to M=4).
  - The checker rejected all 2598 random label swaps it was given. Swaps of two leaves on the same hub were left out, since they give the same labelled tree.
- **Lead for general K (Observation only).** A capped K=6 search (M=3, 4) shows step-5 round-robin builds with the mids as a solid block, for example at M=4: (31,6,{3,16,21,26}) (30,8,{9,14,19,24}) (29,5,{10,12,17,22}) (28,7,{11,15,20,25}) (27,4,{2,13,18,23}). I did not guess a formula.

### Files (in /home/user/graceful/src/attack2/explore/k45/)
- `check.py`: independent checker. It builds S(K,2,M) and checks the permutation, lengths 1..m, and that each edge taken longest first has exactly one endpoint already placed.
- `formulas.py`: the five families above.
- `run_check.py`: for example `python3 run_check.py k4_mod3 4 "list(range(1,201))"`.
- `enumstem.py`: the enumerator (renamed from `enum.py`, which shadowed Python's standard `enum` module).
- `families.py`, `regular.py`: the pattern finders.
- `selftest.py`: the cross-checks above.
- `out/`: enumeration lists (about 4 MB of raw run output). Regenerate them with `enumstem.py`; they should not be committed.

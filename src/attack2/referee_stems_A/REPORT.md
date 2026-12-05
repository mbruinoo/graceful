<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Referee report: stems, part A

I found no mathematical gap in any of the three claims. My own checker and a symmetry-free brute force agree with all three. The problems are in the wording: the status word "Proved" is used before refereeing, and some "forced" steps are stated without the one-line reason they need.

My code is in `/home/user/graceful/src/attack2/referee_stems_A/`. It shares no code with the repo.
- `ref_check.py` checks a labelling straight from the definition: it is a bijection onto 0..m, the lengths are 1..m once each, and taking edges longest first, the first is {0,m} and every later one has exactly one endpoint already seen. I typed the formulas in from the REPORT text, not from `formulas.py`.
- `ref_search.cpp` is a plain depth-first search with no symmetry reduction. It counts every labelling as a map from the vertex set. Modes:
  - `centre0 K A M`: the centre at 0.
  - `open K A M`: hub0 at 0 and its leaves at m..m−M+1, then a free search with no forced walk built in.
  - `walk K A M`: lists every legal state reached A steps after the opening.
- `equiv.log` holds the open/centre0 comparison runs. Nothing is committed.

The checker is not blind. Every one of the 1,069 possible two-label swaps of four formula instances (k4_mod3 at M=1 and 5, k5_mod4 at M=1 and 4) is rejected unless it leaves the edge set unchanged (swapping sibling leaves).

### (1) k45/REPORT.md: k4_mod3 and k5_mod4. Verdict: NO GAP FOUND.

**Theorem 7 (README §8).** I re-read the proof.
- Forward: the edges of length ≥ k form a subtree containing {0,m}, so each vertex's edge towards the root is longer than any edge below it.
- Converse: if lengths decrease away from the root, the set of edges of length ≥ k is closed towards the root. So each new edge's parent edge is already present, its upper endpoint has been seen, and its lower endpoint has not (everything below it is shorter).
- Both directions are sound. README roots at label 1 in 1..n labels, which is label 0 in 0..m labels, so rooting at hub0 = 0 is the correct use.
- The (D) list is the complete set of root-path inequalities: hub0–mid0 > mid0–centre > centre–mid_j > mid_j–hub_j > leaf. hub0's own leaves are children of the root and need no condition.

**Hand recomputation for general M:**
- **k4_mod3, m = 4M+8.**
  - Labels: 0..5; then residue 0 (6..3M+3), residue 2 (8..3M+5), and residue 1 (7..3M+1 plus 3M+4) fill 6..3M+5; then 3M+6..4M+8. Total 4M+9, as needed.
  - Leaf lengths: 5..3M+2 step 3; 1..3M−2 step 3; and {2} ∪ 3..3M−3 step 3. Mid–hub lengths are 3M+4, 3M+1 and 3M; centre–mid lengths are 3M+6, 3M+5 and 3M+3. Together these cover 1..3M+6 once. The opening gives 3M+7, 3M+8 and 3M+9..4M+8.
  - All (D) inequalities hold for M ≥ 1. At M=1 stem 3 has only leaf 2, mid 7, and lengths 2 < 3 < 6. Fine.
- **k5_mod4, m = 5M+10.**
  - Residue classes: residue 1 has M members (9..4M+5); residues 2, 3 and 0 have M−1 each, with 6, 7 and 2 as the extra leaves. They fill 9..4M+5 exactly.
  - Leaf lengths are the four residue classes of 1..4M; the stem-3 class is 3 together with 7..4M−1.
  - Mid–hub lengths are 4M+1, 4M+4, 4M+2 and 4M+3; centre–mid lengths are 4M+8..4M+5. All (D) inequalities hold for M ≥ 1.

**By program:** k4_mod3, k5_mod4 and k5_mod4b pass for every M = 1..300. So do k4_odd_mod3 (M = 2..300) and k4_even (even M up to 300).

**Wording:**
- The (L) runs "3..3M−3" and "12+4i, i<M−1" are empty at M=1. That is harmless, but worth saying.
- No overclaim: the report correctly says "awaiting referees" and "not checked against the literature".

### (2) longstems/REPORT.md §1: the reduction. Verdict: NO GAP FOUND in the mathematics. The write-up has gaps.

**Hand check for general A.**
- Before the walk, hub0 at 0 is complete and its leaves have no neighbours. So the only placed vertex with an unplaced neighbour is the end of the walk.
- The used labels always form {0..lo} ∪ {hi..m}, with the walk's end at lo or hi. So of x ± L, the outward candidate is either already used or off the line. The first step gives m−M; the second gives 1, since 2m−2M−1 > m because m ≥ 2M+4.
- Walk positions: x_{2j−1} = m−M−j+1 and x_{2j} = j, with step lengths m−M, m−M−1, …, m−M−A+1.
- Centre: A/2 when A is even (1 for A=2, 2 for A=4); m−M−(A−1)/2 when A is odd (m−M−1 for A=3).
- Free interval: ⌊A/2⌋+1 .. m−M−⌈A/2⌉. It has size m−M−A = (K−1)(A+M) = N, and the centre sits next to one end of it.
- The lengths left are exactly 1..N. The remaining edges touch only the centre and the free cells.
- Length N must be centre–(far end), so "one endpoint seen" in the big tree matches "first edge is {0,N}" in the small tree. Every later step is the identical condition.
- The shift (plus reflection when A is odd) preserves lengths. The converse is the same argument run backwards.

**By program:**
- `walk` mode, K = 2..6, A = 2..7, M = 1..4 (120 cases): exactly one state every time, at the predicted positions.
- Brute-force counts of `open` S(K,A,M) and `centre0` S(K−1,A,M) are identical in every case run:
  - all K ≤ 4, A ≤ 4, M ≤ 3;
  - also (5,2,1), (5,3,1), (5,4,1), (4,5,1), (3,5,1..3), (3,6,1..2), (3,7,2).
  - Examples: 352512 = 352512 for K=4, A=4, M=3; 0 = 0 for S(3,3,2).
- The node counts differ by exactly A, the forced walk.

**Gaps and overstatement in the text:**
- **Unjustified "forced" claims.** "Of its two candidates x ± L, one is off the line or already taken" is asserted with no reason. The missing sentence is: the used labels are {0..lo} ∪ {hi..m} and the walk's end is at lo or hi. That relies on all M leaves being on top before the walk; the report should say so, since `open<P>` breaks it.
- **General A not given.** The centre position and the interval are given only for A = 2, 3, 4, though the claim is for all A ≥ 2. The formulas above complete it.
- **"Converse also holds"** has no argument written. It is easy, but should be stated.
- **Status word.** The header "(Proved, in this notebook's sense: argument written, not refereed)" misuses the word: CLAUDE.md defines Proved as requiring two referees. It should read "argument written, awaiting referees" until refereed.

### (3) longstems §4: S(2,3,2) has no growth placement with the centre at 0. Verdict: NO GAP FOUND.

**Hand check.** I rebuilt the whole tree by listing every move x ± L from every placed vertex with an unplaced neighbour at each length:
- Case A (b1 = 9): branches a2 = 2 / b2 = 1; then a2 = 3 / G = 8; then G = 7 → (G-leaf at 2 | H = 8 → 4, 5); and (a2 = 4 | G-leaf at 2 → (a2 = 5 | G-leaf at 3)).
- Case B (a2 = 1): branches b1 = 8 / H = 9; then b1 = 7 / H-leaf at 2.
- Every branch, move list and dead end matches the report exactly, and no move was missed.

**By program:** `centre0 2 3 2` gives 0 (103 nodes, no symmetry reduction), and `open 3 3 2` gives 0.

**Gaps and overstatement in the text:**
- "Length 10 puts a1 at 10" is a WLOG step that uses the symmetry of the two stems. It should say so.
- "Proved by finite case analysis … (awaiting referees)" again uses "Proved" before refereeing.
- The step to "the opening fails for S(3,3,2)" depends on §1, so the two have the same status.

### Side checks of other claims in the same report (Observation-level)

`centre0` agrees with the "K = 3 row" table where I ran it:
- S(2,2,M): none for M = 1, 2, 4, 5; found for M = 3.
- S(2,5,M): none for M = 1..5; found for M = 6.
- S(2,3,M): none for M = 2; found for M = 1, 3, 4.
- S(2,4,M): found for M = 1..3.

The §4 parity identity derivation is correct.

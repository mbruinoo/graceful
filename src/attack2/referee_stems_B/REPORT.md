<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report (B) on k45 and longstems. Verdicts: (1) NO GAP FOUND, (2) NO GAP FOUND, (3) NO GAP FOUND. I found no counterexample and no missing case. One wording problem sits in each of claims (2) and (3).

All code is in /home/user/graceful/src/attack2/referee_stems_B/. Nothing was committed. I did not reuse the repo's checkers or searchers.
- `mychk.py` is my own growth-placement checker, written from your definition: bijection onto 0..m, lengths exactly 1..m, and each edge, longest first, has exactly one endpoint already seen. It also holds the k4_mod3 and k5_mod4 formulas.
- `brute.py` is my own DFS with no opening heuristic beyond the definition. It dedupes only interchangeable leaves and unstarted stems at the centre.
- `more.py` runs the extra checks listed below.

## (1) k4_mod3 and k5_mod4 for all M >= 1: NO GAP FOUND

**Theorem 7 (README line 321, "heap form; proved").** I read the statement and proof.
- It says: a graceful labelling is a growth placement iff, rooted at the vertex labelled 1 (the minimum label), lengths strictly decrease along every path away from the root. The proof says the same holds rooted at the vertex labelled n.
- The proof is correct. In the growth direction, the edges of length >= k form a connected subtree containing the top bracket. In the other direction, closure towards the root gives connectedness.
- One tacit point: the longest edge m joins the labels 0 and m, so it is automatically incident to the root 0. The converse therefore does need "graceful" as a hypothesis, which (L) supplies.
- The report uses labels 0..m, so "label 1" becomes label 0, which is hub0. That is the right root.
- Checking (D) only on consecutive edges of each root path is enough, because strict decrease is transitive. The set of checks (P), (L), (D) is complete. So Theorem 7 is applied correctly.

**By hand, for general M.**
- I recomputed every label set and length set.
- **k4_mod3, m = 4M+8.**
  - The permutation is correct: 0 to 5, then the residue classes 0, 2 and 1 of the block 6..3M+5. Residue 1 is stem 3's leaves 7..3M+1, which are M-1 values, plus the mid 3M+4. Then 3M+6, 3M+7, mid0 = 3M+8, and stem 0's leaves 3M+9..4M+8.
  - Lengths 1..3M+2 are covered once by residue class (stem 3's run 3..3M-3 plus 3M; stem 2's run 1..3M-2 plus 3M+1; 2 plus stem 1's run 5..3M+2).
  - The remaining lengths are 3M+3..3M+6 (centre-to-mid and mid-to-hub), then 3M+7 (mid0 to centre), 3M+8 (hub0 to mid0), and 3M+9..4M+8 (leaves).
  - The (D) inequalities all hold.
- **k5_mod4, m = 5M+10.** The permutation, the four length residue classes (1..4M) and the (D) inequalities are all correct.
- **M = 1 and 2.**
  - For k4 at M = 1, stem 3's leaves are {2}, the residue-1 block is just {7} (the mid), and max(2, 3M-3) = 2 < 3 holds.
  - For k5 at M = 1, stem 3's leaves are {2}, and the hub-5 run 12+4i is empty.
  - In the empty-run cases the report's "3M-3" and "4M-1" leaf-maximum terms degenerate, but the max(...) wrapper covers that.

**By program.**
- My checker accepts k4_mod3 for M = 1..300 and k5_mod4 for M = 1..300, with no failures.
- It also accepts k5_mod4b for M = 1..300 and k4_even for even M = 2..300. I took their formulas from the report table.

**Wording.**
- The header says "complete argument" and "awaiting referees". That is fine and consistent with CLAUDE.md.
- The Observation-level K=6 remark makes no claim.
- One nit: "Both pass the independent checker for M = 1..200" is now extended to 300.

## (2) Reduction "opening works for S(K,A,M) iff S(K-1,A,M) has a growth placement with centre at 0", general A >= 2: NO GAP FOUND

**What the report leaves unwritten.** The report's justification of "the walk is forced" is one sentence. For general A it holds, and I filled the details. The report should add this derivation.

**The walk.**
- After hub0 = 0 and its M leaves on top, the only seen vertex with an unplaced neighbour is the last walk vertex. The reason: leaves are dead, and hub0 itself is the start.
- The walk vertices are u_0 = hub0 at 0, u_{2i} = i, and u_{2i+1} = m-M-i. The length of the step u_j to u_{j+1} is m-M-j.
- The "wrong" candidate is negative or exceeds m. From a low vertex i, the minus option is negative when m-M-2i > i. From a high vertex, the plus option exceeds m when m-2M-3i-1 > 0.
- Both hold for all i <= A/2 because m-M >= 2A+M when K >= 2. So the walk is forced for every A and K >= 2, and the centre ends at u_A.
- The centre is at A/2 for A even, and at m-M-(A-1)/2 for A odd. In both cases it sits next to the single free interval.

**Counts.**
- Used cells: 1 + M + A. Free interval size: m+1-(1+M+A) = (K-1)(A+M).
- Used lengths are m down to m-M-A+1. The remaining lengths are 1..N, with N = (K-1)(A+M).
- The longest remaining edge N must leave the centre, since the centre is the only seen vertex with an unplaced neighbour.
- Dead seen vertices do not affect the "exactly one endpoint seen" test, because in a tree a not-yet-placed edge cannot have both endpoints seen.
- A shift (A even) or reflection (A odd) gives a growth placement of S(K-1,A,M) with the centre at 0. The converse is the inverse map.
- The "exactly one seen" condition carries over unchanged.

**By program.**
- I ran my own DFS on S(K,A,M) with the opening and on S(K-1,A,M) with the centre at 0, counting all solutions. I tested K = 2..4, A = 2..4, M = 1..3 (27 cases).
- The counts are equal in every case. Examples: K=4, A=4, M=3 gives 272 and 272. K=4, A=3, M=3 gives 58 and 58. K=3, A=3, M=2 gives 0 and 0.
- Also checked: (A,K,M) = (5,2,1), (5,2,2), (5,2,3), (5,3,1), (5,3,2), (6,2,2) and (6,3,1). All match.
- The solution-count equality is stronger than the existence equivalence, and it is a bijection check.
- My counts agree with the report's table: K=3, A=2 has a solution only at M=3, and K=3, A=3 has none only at M=2.

**Wording that overstates.**
- The header says "(Proved, in this notebook's sense: argument written, not refereed)". This contradicts the status table, where Proved requires two referees. It should read "argument written; awaiting referees". It should not use the word Proved before the referees report.
- The sentence "Of its two candidates x ± L, one is off the line or already taken" is correct, but the inequalities above should be stated.
- The sentence "The converse also holds" is true but one-line.
- Only the general-K existence of the walk setup, K >= 2, is used. For K = 2 the reduced tree is S(1,A,M), a single stem. The report does not say this, but it is fine.

## (3) S(2,3,2) has no growth placement with centre at 0: NO GAP FOUND

**By hand.** I re-derived every branch of the case analysis from scratch: labels 0..10, c = 0, a1 = 10 by symmetry, then at each length L I listed all moves x ± L from placed vertices with free neighbours. Every move list in the report is complete and correct.
- **Case A (b1 = 9).**
  - a2 = 2 is dead at L = 7.
  - b2 = 1 gives two options at L = 7.
  - Under a2 = 3, G = 7 is the only move at L = 6; then either a G-leaf at 2 (dead at L = 4) or H = 8, an H-leaf at 4, an H-leaf at 5, and dead at L = 2.
  - Under G = 8, the choices at L = 6 are a2 = 4 or a G-leaf at 2, and every continuation dies, exactly as written.
- **Case B (a2 = 1).**
  - b1 = 8 is dead at L = 7.
  - H = 9 gives two options at L = 7.
  - Under b1 = 7, the only move at L = 6 is an H-leaf at 3. At L = 5 the choices are b2 = 2 or an H-leaf at 4. Under b2 = 2, the choices G = 6 and an H-leaf at 5 both die at L = 3, and an H-leaf at 4 dies at L = 4.
  - Under an H-leaf at 2, the choices at L = 6 are b1 = 6 or an H-leaf at 3, and each dies, as in the report.

**By program.** My brute force gives 0 solutions for S(2,3,2) with the centre at 0. By the verified reduction, S(3,3,2) with the opening has 0 solutions.

**Wording that overstates.**
- "Proved by finite case analysis ... (awaiting referees)" uses the status word Proved while the same sentence says it awaits referees. This should read "argument written; awaiting referees". It is now correct as an argument, and I count this as one referee's confirmation.
- The report also does not say that WLOG a1 = 10 (instead of b1 = 10) uses the symmetry between the two stems.

## Other notes
- I found no off-by-one errors at M = 1 or 2, no missing cases, and no unjustified "forced" claims beyond the missing inequalities for general A in claim (2).
- Neither report claims novelty beyond "not found in this repo", which is acceptable.

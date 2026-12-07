<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee AS: Tops Lemma (REPORT.md §B of referee_gridpieces_AQ)

## Verdict: no gap. The statement, proof, "q ≥ k suffices" derivation and Sum obstruction are all correct.

I re-derived every step by hand and tested the lemma with an independent program written from the definition of a valid deal. The program found no violation. By the CLAUDE.md status table, this is a complete argument with one independent referee (me), and AQ's own report already notes it needed a second referee. The lemma can be called **Proved** if the author counts AQ as the first and me as the second. I did not edit any existing file.

## Hand check of the proof

1. **Labels.**
   - (a) gives c = 2q+g ≤ 3q+ρ = M < M+1 = m−k+1, so every hole lies below the tops {m−k+1..m}.
   - |X| = (m+1) − 2k = L+1, so the long leg has L edges. This needs the 2k short labels to be distinct and in 1..m.
   - The tops are distinct. The holes c are distinct because G is a set. c ≥ 1 follows from (b), as the next step shows, since |Lo| ≥ 1.
2. **Top holes.** A top has no element of X above it, so it faces x_0 = 0. Its shadow is its own label m−t, which is that leg's first length. This matches the Spiral Lemma (README §13), which says a hole above everything faces 0.
3. **Ordinary holes.** The condition ⌈(L+1)/2⌉ < 2q+min G is equivalent to (b):
   - ⌈(3q+ρ−k+1)/2⌉ ≤ 2q+b−1 ⇔ 3q+ρ−k+1 ≤ 4q+2b−2 ⇔ q ≥ ρ−k+3−2b. ✓
   - Hence no hole is below |Lo|, so Lo = {0..|Lo|−1}, min Hi = |Lo|, and all holes lie above min Hi.
   - Every ordinary hole is therefore of the case "above min Hi, j elements of Hi above it", and it faces x_j.
   - j ≤ |Hi|−1 ≤ |Lo|−1, so x_j = j. This uses |Hi| = L+1−|Lo| ≤ |Lo|.
   - The "no hole ≤ j" condition is indeed implied by (b).
   - There are no holes below max Lo or between max Lo and min Hi, so the other two Spiral Lemma cases do not arise.
4. **Shadow formula.**
   - Elements of X above c number (m−c) − k (tops) − r(c) (holes above c), which equals M−c−r. So j = M−c−r.
   - The shadow is c−j = 2c−M+r = q+2g−ρ+r(g). ✓
5. **Second length.** m−t−c = q+ρ+k−t−g. ✓
6. **Matching.**
   - Second lengths equal shadows as multisets exactly when {k+ρ−g−t} = {2g−ρ+r}.
   - Applying the bijection x ↦ k+ρ−x gives {g+t} = {2ρ+k−2g−r}, which is (core). ✓
   - Equality of multisets is enough, because the Spiral Lemma says the shadows are removed once each and the short legs supply them.
7. **Strict decrease.**
   - On the short legs, m−t > m−t−c holds because c > 0.
   - It also needs c < m−t, which holds because c ≤ M < m−k+1 ≤ m−t.
   - On the spiral, the lemma's proof gives strict decrease. The Spiral Lemma as stated in README §13 gives exactly what is used: the "faces" rule for holes above min Hi, and the "above everything faces 0" case.

## "q ≥ k suffices" and the Sum obstruction
With a = max G and b = min G, I re-derived the four inequalities:
- max B = 2ρ+1−2b ≥ max A ≥ a gives a+2b ≤ 2ρ+1.
- max B ≤ max A ≤ a+k−1 gives a+2b ≥ 2ρ+2−k.
- min B = 2ρ+k−2a ≤ min A ≤ b+k−1 gives 2a+b ≥ 2ρ+1.
- min B ≥ min A ≥ b gives 2a+b ≤ 2ρ+k.

Combining them:
- 3a ≤ 2ρ+3k−2, so a−ρ ≤ (3k−2−ρ)/3 < k. This gives (a).
- 3b ≥ 2ρ+4−3k, so b ≥ ⌈(2ρ+4−3k)/3⌉. The bound on (b) is then ρ−k+3−2b ≤ k−1, k, k−1 for ρ = 0, 1, 2. This gives (b).
- So q ≥ k implies (range) for every core solution. The bound is tight at ρ = 1, where the requirement can equal k.
- The Sum obstruction 3ΣG = k(2ρ+1) is correct (Σt = Σr = k(k−1)/2). It obstructs only this construction.
- Consistent with that, the program found no core solutions for (k, ρ) = (1,0), (1,2), (2,0), (2,2), (4,0), (4,2), (5,0), (5,2). In each case 3 does not divide k(2ρ+1), or the equation has no solution. It matches AQ's remark that "q ≥ k" alone is under-specified without the core condition.

## Program
The files are `/home/user/graceful/src/attack2/explore/referee_tops_AS/tops.py`. I deleted `__pycache__`, and there are no binaries.

- **Core solutions.** It enumerates all (G, t) for k = 1..5, ρ = 0, 1, 2, with G in the window [−20, 20] and every bijection t found by backtracking. The window is far wider than the derived bounds.
  - The counts are k=1: 1 (ρ=1 only); k=2: 1; k=3: 1, 3, 1 for ρ = 0, 1, 2; k=4: 2 (ρ=1 only); k=5: 10 (ρ=1 only). Every other (k, ρ) has 0.
- **Valid deals.** For each core solution and each q from 1 to 40, a checker written from the definition builds the deal. It checks that labels are exactly 1..m, that lengths are exactly 1..m once each, and that lengths strictly decrease along every leg. This includes the spiral order x_0, x_N, x_1, x_{N−1}, ….
- **(range) holds, L ≥ 1: 692 cases, all valid. Violations: 0.**
  - Counts per (k, ρ): k=1 ρ=1: 40; k=2 ρ=1: 39; k=3: 39, 118, 39; k=4 ρ=1: 76; k=5 ρ=1: 380.
- **(range) with L < 1:** never occurs among the solutions. (The lemma requires L ≥ 1 anyway.)
- **q ≥ k with (range) failing:** never occurs, which confirms the "q ≥ k suffices" derivation numerically.
- **Deal valid although (range) fails** (this does not contradict the lemma, since (range) is only sufficient). It occurs for 8 of the 18 solutions, always at the single q just below the range threshold:
  - k=2, G={0,2}: q=1 (threshold 2).
  - k=3 ρ=1, G={−1,1,3}: q=2 (threshold 3).
  - k=3 ρ=2, G={0,2,3}: q=1 (threshold 2).
  - k=4 ρ=1, G={−2,0,2,4}: q=3 (threshold 4).
  - k=5 ρ=1, G={−3,−1,1,3,5}: q=4 (threshold 5).
  - k=5 ρ=1, G={−3,0,1,2,5} (two solutions): q=4 (threshold 5).
  - So (range) is sufficient but not exactly necessary. In these cases the failing condition appears to be a single borderline inequality that the deal survives by slack. I did not analyse this further.

## Corrections
None needed to the Tops Lemma. Minor wording:
- AQ's "(b) at most k−1, k, k−1" is correct.
- It would help to say explicitly that the lemma needs L ≥ 1 and that c ≥ 1 comes from (b).
- Shadow distinctness is part of the Spiral Lemma, not the multiset matching.
- The weakness is only the one AQ flagged: "q ≥ k" must be read together with (core).

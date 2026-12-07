<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report: Long-Leg Theorem (§2) and window lemma (§3) of `longleg/REPORT.md`

### Verdict

**No gap in the Long-Leg Theorem, Lemmas 1–5, or Lemma W.** I re-derived every inequality and found no error, no off-by-one and no hidden hypothesis that changes a conclusion.

One step is argued only by code, not by text: the maximiser e*. It is repairable with a short argument, which I give below. The computer-assisted table in §0 item 2 also reproduces under my own independent programs.

No block exists with b ≥ B(m,S) anywhere I could reach, as expected. The tests also never produced a block in a case the theorem forbids.

---

### 1. Lemma-by-lemma re-derivation

Notation as in the report: s = S−m, col v = N+1−v, depth of a non-first edge {u<w} is u+col w, depth of a first edge into v is col v − m.

**Lemma 1 — OK.**
- **(a)** The m+1 lengths N..N+m exceed every step (≤ N−1), so they are first edges. A first edge of length L is rank L−m, so these are ranks N−m..N, which are the ranks with col ≤ m+1.
- **(b)** The non-first depths lie in [2, N−m], which has N−m−1 = (b−1)+s elements. They are strictly increasing along A, so i ≤ δ_i ≤ (N−m)−(b−i) = i+s.
- **(c)** col x_1 − m < δ_2 ≤ s+2 gives col x_1 ≤ S+1. If x_2 > x_1, then N+1−δ_2 = x_2−x_1 ≤ col x_1 − 1 ≤ S, so N ≤ S+s+1 = 2S−m+1, a contradiction when N ≥ 2S−m+2.
- Unstated but harmless: (c) needs b ≥ 2.
- Unstated but harmless: s ≥ 0 always. A block needs at least m+1 legs by (a), so S ≥ m. For S < m there are no blocks, so the theorem is vacuous there.

**Lemma 2 — OK.**
- The induction works. The step x_{2k}→x_{2k+1} going down needs length ≤ r_k−1. With δ_{2k+1} ≤ 2k+1+s and r_k ≤ k+s this gives N ≤ 3k+2s−1, false since 3k ≤ N−2s.
- The step x_{2k−1}→x_{2k} going up needs length ≤ c_k−1. This gives N ≤ 3k+2s−2, false.
- Nesting follows from the strictly decreasing lengths (x_{2k+1} < x_{2k−1} and x_{2k+2} > x_{2k}). So peaks fall, valleys rise, and valleys stay below peaks.
- The bounds c_k, r_k ≥ k come from being increasing positive integers.
- The upper bounds k+s come from δ_{2k−1}, δ_{2k} ≤ 2k+s together with the lower bounds on the partner. For k=1 use δ_2 and r_1 ≥ 1.
- The k=1 peak case is covered by Lemma 1(c), whose hypothesis N ≥ 2S−m+2 is weaker than what the generic argument would need.
- The final bound is δ_T ≥ T = 2⌊(N−2s)/3⌋+1 ≥ (2N−4s−1)/3. This is correct.
- Remark: the inductive use of "c_k ≤ k+s" inside the proof is legitimate. Each bound only needs alternation up to the earlier index.

**Lemma 3 — OK.**
- The gaps between consecutive A-depths are exactly as stated.
- Those columns and ranks are nonwall. A column strictly between two peak columns is not a peak and lies above all valleys. A rank strictly between two valleys is not a valley and lies below all peaks.
- The column-side interior ranks lie above x_T. The rank-side interior ranks lie below r_{k_0}. These sets are disjoint, so no rank is double-counted as interior.
- σ ≤ 2x+s holds (columns: k ≤ p−1, r_k ≤ k+s; ranks: c_{k+1} ≤ k+1+s ≤ h+s).
- The lead depths [2, δ_2−1] number c_1+r_1−2, which matches the pre-start positions.

**Lemma 4 — OK.**
- The case "(c_k, r_k)" is vacuous. δ_T = δ_{2k_0+1} is always of the form r_{k_0}+c_{k_0+1}. It is harmless.
- In the (r_k, c_{k+1}) case, r_k ≥ (δ−s−1)/2 ≥ X and c_{k+1} ≥ (δ−s+1)/2 ≥ X+1.
- Hence every nonwall position ≤ X is pre-start or interior with σ ≤ 2X+s.
- The depths are distinct and unused by A, and there are exactly s such depths. So n(X) ≤ s.
- A rank that is a nonwall position on both sides counts once in n(X) but twice among positions. That only helps the inequality.

**Lemma 5 — OK.**
- Parts (i)–(iv) hold.
- In (ii) the bijection edges → holes is correct. For a non-first edge, both ends have pos < D ≤ Y.
- In (iii) the m+1 first-label ranks have depth ≤ 1, so none lies in R=[2,D]. The two cases (x_1 among them or not) give slots ≤ holes(≤Y) − m in both. This is exact.
- Hypotheses needed: X ≥ X_0 ≥ m+1, which makes Y ≥ m+1. Lemma 2's setting must also hold, i.e. T defined and ≤ b.

**Theorem chain — OK by argument.**
- c_1+r_1 = δ_2 ≤ s+2 with both ≥ 1 gives max(c_1,r_1) ≤ s+1. So X_0 = m+1+e with 0 ≤ e ≤ max(0, s−m) = max(0, S−2m). ✓
- **n(X_0) ≥ m+e.** I checked both cases.
  - If c_1 ≤ m+1, the count is ≥ m+r_1−1.
  - If c_1 > m+1, the count is ≥ c_1+r_1−2 ≥ max(c_1,r_1)−1.
  - The three kinds of positions are distinct because N−m > s+1 at N ≥ 2S−m+2.
- **Recurrence.** n(X_{i+1}) ≥ n(X_i)+m with X_{i+1} = 2X_i+S. This gives X_{t−1} = 2^{t−1}(S+m+1+e)−S. ✓
- **Contradiction.** tm+e > S−m is equivalent to t > (S−m−e)/m. So t = ⌊(S−m−e)/m⌋+1. ✓
- **N condition.** T ≥ 2X+s+1 for N ≥ 3X+⌈(7s+4)/2⌉. ✓
- **Side conditions** (N ≥ 2S−m+2, k_0 ≥ 1, T ≤ b). T ≤ b is equivalent to N ≥ 4m+3−S, and k_0 ≥ 1 to N ≥ 2s+3. Both are monotone in N.
- I checked all m ≤ 12, S < 160 and N from N_B to N_B+59 numerically (`fcheck.py`). 0 failures.
- The numerical check also confirmed T ≥ 2X(e)+s+1 for **every** admissible e, not just e*.

**The one step argued only by code: e\*.**
- §2 says e* was "found by checking every e in code". It does follow by a two-line argument, which should replace the remark.
- Let A = S+m+1 and E = max(0, s−m).
- N(e) = 3(2^{t(e)−1}(A+e) − S) + c, with t(e) = ⌊(s−e)/m⌋+1.
- Take any e with t(e) < t(0).
  - If e ≥ m, set e' = e−m. Then t(e') = t(e)+1, and 2(A+e') > A+e because A+e > 2m (A ≥ 2m+1 since S ≥ m).
  - If e < m, set e' = s mod m < e. Then t(e') = t(0), and 2(A+e') ≥ 2A > A+e since e < m < A.
- So any e is beaten by one with larger t, and the maximum has t = t(0).
- Within t(0), t(e) = t(0) iff e ≤ s mod m, and S mod m = s mod m. Capping at E gives e* = min(S mod m, max(0, S−2m)).
- I also confirmed by brute force over every e that the formula's value equals the true maximum, for all m ≤ 12, S < 160.
- Conclusion: the final formula for (t, e*, X*, N*, B) follows from the chain **by argument**. The code was needed only for a check, not for the proof.

**Table values reproduced.** B(m,2j) for j=2m, 2m+1, 2m+2 matches the table for m ≤ 6, and 104m+112+⌈(21m+18)/2⌉ holds for m = 3..8.

**Minor corrections.**
1. State "b ≥ 2" and note "S ≥ m is automatic, since a block needs ≥ m+1 legs by Lemma 1(a)". Note that for S < m the theorem is vacuous.
2. Add the e* argument above in place of "found by checking every e in code". The 'all m ≤ 8, S < 60' sentence then becomes only a sanity check.
3. Delete the vacuous "(c_k, r_k)" case in Lemma 4's proof (or note it never occurs).
4. In §0 item 1, "for j ≥ m+1 … t = ⌊2j/m⌋, e* = 2j mod m" is true already for j ≥ m (S ≥ 2m). It is conservative, not wrong.
5. Lemma 5 needs "Lemma 2's setting in force (T ≤ b)" listed among its hypotheses. It is currently only implied.

---

### 2. Lemma W (§3) — correct

- By induction, at depth d earlier vertices are at top column ≤ d−1+m or bottom rank ≤ d−2.
- A top tip (col c ≤ d−1+m) stepping up needs L = N+1−d ≤ c−1 ≤ d−2+m, i.e. N ≤ 2d+m−3. With d ≤ d_max+1 and N ≥ 2d_max+m+1 this is false.
- A bottom tip stepping down needs L ≤ r−1 ≤ d−3, i.e. N ≤ 2d−4, false.
- The new positions are d−c and d−r respectively. A new first label sits at col d+m.
- Top columns ≤ d_max+1+m and bottom ranks ≤ d_max cannot name the same rank, since the sum would be ≥ N+1 ≥ 2d_max+m+2 > 2d_max+m+1.
- The depths 1−m..d_max+1 are all used, because N−m ≥ 2d_max+1.
- The game is a relaxation: A is unlimited and short legs are bounded. So "no play" implies "no block".

The computer-assisted part (that `window.cpp` correctly implements the game) is a separate matter. I reimplemented the game from the §3 description (`win.cpp`) and reproduced every d_max I tried, so I confirm the table independently (see §3).

---

### 3. What my programs covered

All scripts are in `/home/user/graceful/src/attack2/explore/referee_longleg_AP/`. They are written from the definition and do not reuse the report's code. Binaries and `__pycache__` are deleted. Nothing is committed and no existing file is edited.

- **`tb.cpp` and `tb2.cpp` (own block search).**
  - Process lengths L = m+N down to m+1; at each L, either open a new leg (rank L−m) or extend a tip by ±L.
  - It uses memoised dead states (64-bit state hashes, so a collision is possible in principle; the probability is negligible) and supports N ≤ 128 (`tb`) and N ≤ 255 (`tb2`).
  - Validity check: counts with memo and without memo agree on 6 families (no memo is exact).
  - `lemmas.py` also re-validates every enumerated block from the definition (ranks, lengths, strictly decreasing).
- **`lemmas.py` (literal checks of Lemmas 1, 2, 3, 4, 5, n(X_0) ≥ m+e, X_0 range).**
  - Lemma 5 is checked in several forms: holes(≤Y) ≥ n(X)+m, ≥ m holes in (X,Y], ≥ m nonwall in (X,Y], and slots between n(X) and holes(≤Y)−m. I also checked the Lemma 3 gap decomposition exactly.
  - Hypotheses are applied exactly as stated, and every X meeting them is tested.
  - **Families, all blocks, every leg of length b taken as A:**
    - m=1: (2,2,b) to 12; (2,2,2,b) to 30; (2,2,2,2,b) to 140; (2,2,3,b) to 120; (2,2,3,3,b) to 70; (3,3,3,b) to 80; (2,4,4,b) to 60; (2,3,b) to 60; (3,3,b) to 60; (1,2,2,b) to 25; (1,1,1,2,3,b) to 60.
    - m=2: (2^4,b) to 40; (2^5,b) to 40; (2^6,b) to 60; (2^7,b) to 60.
    - m=3: (2^6,b) to 25; (2^7,b) to 30. m=4: (2^8,b) to 14.
  - **Result: 0 violations in every family.**
  - Largest runs: the m=2, (2^7, b ≤ 60) family alone had 3·10^5 Lemma 1, 1.9·10^5 Lemma 2, 3.4·10^5 Lemma 4 and 2.9·10^5 Lemma 5 instances. The (2,2,3,3,b ≤ 70) family had 5·10^5 Lemma 4 instances.
  - Sharpness: Lemma 5 holds with equality (slack 0) in 230 to 6,470 instances per family. So the test is not vacuous.
  - Coverage is thin for m ≥ 4: Lemmas 2–5 had nothing to test in the m=4 run (b ≤ 14, no block met the hypotheses). Lemma 1 was exercised throughout.
- **`wcheck.py` (Lemma W step claims).** For 11,079 blocks across 9 families, every edge read in order of depth up to the window limit follows the game's moves. First labels sit at col d+m. Top-created tips go down to rank d−c. Bottom-created tips go up to column d−r. 162,565 edge checks, all pass.
- **`win.cpp` (own window game, from §3).** It reproduces the report's d_max exactly:

  | m | legs | d_max |
  |---|---|---|
  | 1 | 2,2 | 12 |
  | 1 | 2,2,2 | 58 |
  | 1 | 2,2,3 | 98 |
  | 2 | 2^4 | 15 |
  | 2 | 2^5 | 33 |
  | 2 | 2^6 | 75 |
  | 3 | 2^6 | 20 |
  | 3 | 2^7 | 34 |
  | 4 | 2^8 | 24 |

  Combined with direct search, these give complete "no block" answers: for (2,2,2) at m=1, direct search covers b ≤ 120 and Lemma W covers b ≥ 112.
- **Table (§0 item 2) rows I confirmed by direct search:**
  - m=1: legs 2,2,b — no block for **every** b = 10..26 (and for b ≥ 10 via Lemma W). Blocks exist for b ≤ 9.
  - m=1: legs 2,2,2,30 — 0 blocks, 2,063 nodes. b = 28, 29, 31 have blocks.
  - m=1: 2^3 — no block at 30, 38–39, 42–43, 48–51, and every b ≥ 54, checked to b = 120.
  - m=1: 2^4 — no block exactly at 129, 144–145, 152–153, 160–161, 166–167, 180–181, 186–187, 190–191, 194–195, 198–201, 204–207, 210–215, 222–227, 230–231, 236–243, 246–247, checked b = 100..247. This matches the table.
  - m=1: (2,2,3), (2,2,4), (2,3,3) — match the table through b ≈ 117–119, including the quoted scattered failures.
  - m=1: (3,3,3) — blocks at b = 117, 118 and none at b = 119 (N = 128).
  - m=2: 2^4 b ≥ 10, 2^5 b ≥ 26 and m=3: 2^6 b ≥ 12 — no block through b ≈ 100 to 118.
- **`bsweep.py` (the theorem itself).** For m = 1..6 and every partition of S into short legs, with S small enough that N_B = B(m,S)+S ≤ 128:
  - there is no block at any b ≥ B(m,S) up to N = 128, and no violation;
  - B(m,S) is therefore never contradicted in range;
  - the longest b actually having a block is far below B (e.g. m=1, S=3: B = 57, but the largest b with a block is 8; m=2, S=6: B = 100, largest 9).
  - The cases with B+S ≤ 128 are m=1 S ≤ 3, m=2 S ≤ 6, m=3 S ≤ 6, m=4 S ≤ 6, etc. The showcase cases of the table (m=1, S=4: B = 141; the (2^j) rows) have N_B > 128 and cannot be reached directly. There the window search's "no block for b ≥ …" is the evidence, and the window thresholds in the table are below B (e.g. (2,2) m=1: window gives b ≥ 22, B = 141).
- **`fcheck.py`** — the formula checks listed under the theorem chain.

### 4. Bottom line

- **Lemmas 1, 2, 3, 4, 5, Lemma W:** no gap.
- **Long-Leg Theorem:** no gap. Add the e* argument to the text in place of "found by code".
- **Window lemma plus table:** my own windows and direct searches reproduce the d_max values and the b-ranges in the table for all rows I tried. Rows I did **not** re-run: m=5 (2^10, 2^11), m=4 (2^9), m=3 (2^8, d_max 56), and m=1 (2,2,4)/(2,3,3)/(3,3,3) beyond N = 128 (3,3,3 only up to window-reach, and its d_max 262 exceeds my 128-bit window masks).
- On those rows the report's own checks stand; I give no independent confirmation.
- I recommend two referees' sign-off on the theorem with the minor corrections above. This report supplies one, with the e* argument filling the single code-only step.

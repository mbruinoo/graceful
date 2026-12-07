<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee AO: Long-Leg Theorem, window lemma, and exact table (longleg/REPORT.md)

**Verdict.** I found no mathematical gap in (A) when S ≥ m. The statement needs that hypothesis added: for S < m it is false as written (correction 1). (B) has no gap, and `window.cpp` correctly implements the game. (C) Every table row I recomputed agrees with the report. I found no lemma violations, and every B value in the table matches.

All my files are in `/home/user/graceful/src/attack2/explore/referee_longleg_AO/`. I wrote my own block search, window game and checkers and did not reuse the report's code. Binaries and `__pycache__` are deleted. Someone committed this folder while I was working, so `git status` shows the deleted `tb`, `win` and empty `r_5_211.out` as D.

## (A) Long-Leg Theorem (§0 item 1, §2)

**Under what hypotheses the proof is complete:** m ≥ 1 and S ≥ m. The other legs may have any lengths ≥ 1 (legs of length 1 included), any parities, and any number. b ≥ 1. With these hypotheses I find the proof complete, provided corrections 2 and 3 below are added. Neither is a gap in the mathematics; both supply an argument where the report gives only code or an assertion.

I checked each step line by line.

- **Translation to depths.** First edge into v: length m+v, so depth col(v) − m. Non-first edge {u<w}: depth u + col(w). Depths run over 1−m … N−m. Decreasing lengths outward is the same as increasing depths outward. All correct.

- **Lemma 1.**
  - (a) Lengths N … N+m exceed every rank difference, so they are first edges. Correct.
  - (b) The interval [2, N−m] has (b−1)+s elements, which gives i ≤ δ_i ≤ i+s. Correct; it needs b ≥ 2.
  - (c) Correct, including the threshold N ≤ 2S−m+1 when x_2 > x_1.

- **Lemma 2.**
  - Nesting: x_i lies strictly between x_{i−2} and x_{i−1}. This gives peaks decreasing, valleys increasing, and every valley below every peak. Correct.
  - Bounds: c_k ≤ k+s comes from δ_{2k−1} ≤ 2k−1+s and r_{k−1} ≥ k−1. r_k ≤ k+s comes from δ_{2k} and c_k ≥ k. Correct.
  - Peak case: N+1−δ_{2k} ≤ c_k−1 gives N ≤ 3k+2s−2. Valley case gives N ≤ 3k+2s−1. Both contradict 3k ≤ N−2s for k ≤ k_0. The case at x_1 comes from Lemma 1(c). The induction covers peaks k = 1..k_0 and valleys k = 1..k_0, which reaches x_T. T ≥ (2N−4s−1)/3 is correct.

- **Lemma 3.**
  - The missing depths are exactly r_k+p for c_k < p < c_{k+1}, and h+c_{k+1} for r_k < h < r_{k+1}. These positions are nonwall: column p sits above x_T, which is above all valleys, and rank h sits below all peaks.
  - Top-interior ranks lie in (x_T, x_1) and bottom-interior ranks in (x_2, x_{2k_0}). These are disjoint, so each nonwall position is counted on at most one side. The pre-start count c_1+r_1−2 is correct.
  - σ ≤ 2p+s−1 for a column and σ ≤ 2h+s for a rank. Correct.

- **Lemma 4.**
  - T is odd, so the last edge is always (r_{k_0}, c_{k_0+1}). The "(c_k, r_k)" case is vacuous but harmless.
  - That edge gives r_{k_0} ≥ X and c_{k_0+1} ≥ X+1. Correct.
  - One step is only implicit: a nonwall v with pos ≤ X lies on the side where its coordinate is ≤ X, and is pre-start or interior on that side. For example, if v ≤ X then v ≤ r_{k_0} and v ≠ r_{k_0}. This is fine but worth one sentence.
  - Wording: "depths not used by A number s" should say "not used by A's non-first edges". A's first edge can lie among the lead depths. The count s, and so the bound n(X) ≤ s, is correct with that reading.

- **Lemma 5.**
  - (i) is correct with "slot" meaning a depth in R = [2, D] not used by A's non-first edges.
  - (ii) The map from an edge to its outer end is a bijection onto the holes. It uses only that the other legs hang from the centre; their decreasing condition is never used, so the claim "only A's decreasing condition is used" holds. The pos ≤ Y bounds are correct.
  - (iii) If c_1 ≤ m+1, then m holes are wasted and A's first edge has depth ≤ 1, outside R. If c_1 ≥ m+2, then m+1 are wasted and A's first edge has depth c_1−m ≤ X ≤ D, so it may add 1. The wasted holes are images only of their own first edges, whose depths are ≤ 1, so they are never images of slot edges. Either way #slots ≤ holes(pos ≤ Y) − m. Correct.
  - (iv) Correct, because holes are nonwall.

- **Start.** max(c_1, r_1) ≤ s+1 gives 0 ≤ e ≤ max(0, s−m). The count n(X_0) ≥ m+e holds in all three cases (c_1 ≤ m+1 with r_1 ≤ m+1; c_1 ≤ m+1 with r_1 > m+1; c_1 ≥ m+2). The columns in (c_1, m+1] are first vertices of other legs, hence holes. They are disjoint from the ranks below r_1 because N−m ≥ 2s+2 > s+1. Correct.

- **Chain and final formula.**
  - Y = 2X+s+m = 2X+S, and X_{t−1} = 2^{t−1}(S+m+1+e) − S. Correct.
  - t = ⌊(s−e)/m⌋+1 is the least t with tm+e > s. Correct.
  - N ≥ 3X + (7s+4)/2, with a ceiling, makes T ≥ 2X+s+1. Correct.

**Correction 1 (statement): add S ≥ m.**
- For S < m the formula gives t ≤ 0. B is then 1 or less, and is not an integer for m = 1, S = 0 and m = 2, S = 1.
- Stars still exist in that range, so the statement fails. Example: m = 2, legs (1,1) with b = 1 is a valid block, but B(2,1) = 1.
- Repair: assume S ≥ m. When S < m, Lemma 1(b) already forces b ≤ 1, so nothing is lost.

**Correction 2 ("maximise over e" was justified only by code).** Here is a two-line argument. Write ρ = S mod m = s mod m.
- t(e) is constant for 0 ≤ e ≤ ρ, and the factor S+m+1+e increases with e.
- Each later drop of t by one at least halves the factor, because 2(S+m+1+e_j) ≥ S+2m+1+e_j.
- So e* = min(ρ, max(0, S−2m)). The closed form is therefore proved, not only computed.

**Correction 3 (side conditions were asserted, not argued).** They must hold for all N ≥ threshold, not only at N*:
- N ≥ 2S−m+2 holds by the max in B.
- k_0 ≥ 1 needs N ≥ 2s+3. This follows from N* ≥ 3(m+1) + (7s+4)/2.
- T ≤ b holds when N ≥ 4m+3−S. This follows from N* ≥ 3.5S − 0.5m + 5, given S ≥ m.
- b ≥ 2 follows from T ≥ 3.
- T ≥ 2X+s+1 is monotone in N.

**Minor corrections.**
- §0 and the §0 picture say N ≈ 3·2^{S/m}(S+m). The formula gives about 1.5·2^{S/m}(S+2m); for example B(1,6) = 764, against 1344 from the report's estimate. The report's figure is still an upper bound, but it is off by a factor of about 2.
- "For j ≥ m+1, t = ⌊2j/m⌋, e* = 2j mod m" holds already for j ≥ m.
- The expression 104m + 112 + ⌈(21m+18)/2⌉ for j = 2m+1, m ≥ 3, is correct.

## (B) Window lemma (§3) and `window.cpp`

**No gap.**
- A step up from a top tip needs N ≤ 2d+m−3. A step down from a bottom tip needs N ≤ 2d−4.
- A top/bottom coordinate clash needs N ≤ 2d_max+m.
- So N ≥ 2·d_max+m+1 suffices, as claimed. It also guarantees that depth d_max+1 ≤ N−m exists.
- Every real block's first d_max+1+m edges therefore form a play, and the game is a valid relaxation.

`window.cpp` implements exactly these moves, with one move forced per depth. Its symmetry pruning of equal short legs is sound: legs listed out of order only cause redundant branches. It prints N ≥ 2·best+m+1, which matches Lemma W. Its header comment says "N ≥ 2(dmax+m)", which is stale but harmless.

The conversion from N to b in the table's window column is correct in all 15 rows.

## (C) Program checks

- **`tb.cpp`: my own exhaustive search.** It deals lengths m+N down to m+1 and either opens a leg or extends a tip. Every enumerated block was re-verified from the definition in `lemmas.py`.

- **(i) Lemma tests (`lemmas.py`, `lemmas2.py`).** For every block, every leg was taken in turn as A. Checked: Lemma 1(a)(b)(c); all claims of Lemma 2; Lemma 3 (the missing-depth set equals the lead depths plus σ, with σ ≤ 2x+s); Lemma 4 (n(X) ≤ s plus the classification); Lemma 5 (holes(pos ≤ Y) ≥ n(X)+m, at least m holes in (X,Y], and n(Y) ≥ n(X)+m); the start (e range, n(X_0) ≥ m+e); and b < B.
  - Families at m=1: (2,2) b≤11; 2^3 b≤55; (2,2,3) b≤94; (2,2,4) b≤89; (2,4,4) b≤59; 2^4 b≤69; (2,2,2,3) b 40–119; (1,1), (1,2) b≤29; (1,1,1) b≤39; (3) b≤29; (3,3) b≤39.
  - Families at m=2: 2^4 b≤11; 2^5 b≤27; 2^6 b 30–65; (2,2,2,2,3) b 20–59; (1^4), (1,1,2,2) b≤29; (3,1) b≤19; (2,2) b≤19.
  - Families at m=3: 2^7 b≤25; 2^8 b 30–43; 1^7 b≤29.
  - Results: 0 violations. About 2.4·10^5 Lemma 1(b) checks, 3.7·10^4 Lemma 2/3/start checks, 2.2·10^5 Lemma 4 checks and 2.1·10^5 Lemma 5 checks. Lemma 5 was exercised non-vacuously for m = 1, 2, 3. Slack 0 occurs (16,6xx cases, all at m=1).

- **(ii) Exact table (`sweep.sh`, `compare.py`, `r_*.out`, `r5_211_pts.out`).**
  - Recomputed over b = 2 … the "search covered" bound and identical to the report: m=1 rows 2^2 (b≤30), 2^3 (60), 2^4 (510), (2,2,3) (200), (2,2,4) (290), (2,3,3) (330), (3,3,3) (530); m=2 rows 2^4 (40), 2^5 (75), 2^6 (150); m=3 rows 2^6 (45), 2^7 (70), 2^8 (110); m=4 rows 2^8 (50), 2^9 (65); m=5 row 2^10 (45). No timeouts.
  - m=5, 2^11: the full sweep was killed at the background time limit. I then checked only b = 22–63: blocks at 22 and 23, none for 24–63 (about 90 s each). b ≤ 21 was not rechecked.
  - Also confirmed: (3,3,3,119) has no block, and (2,2,2,30) has none (2,187 nodes, same count as `own_tb`).
  - The Observations "largest b with a block is 9, 9, 11, 11, 13" and "first b after which every b fails is 54, 26, 24, 22, 24" follow from these rows.

- **Window d_max (`win.cpp`, my own implementation of the game).** Values: 12, 58, 252 (m=1, 2^2–2^4); 15, 33, 75 (m=2); 20, 34, 56 (m=3); 24, 35 (m=4); 28 (m=5, 2^10); 98, 140, 161, 262 (m=1, (2,2,3), (2,2,4), (2,3,3), (3,3,3)). All equal the report's. Not rerun: m=5, 2^11 (d_max 40).

- **(iii) B(m,S) (`bcheck.py`).**
  - The table j = 2m, 2m+1, 2m+2 for m = 1..6 is reproduced exactly.
  - The closed form equals an independent maximisation over e of the least sufficient chain for m ≤ 12 and m ≤ S < 90.
  - All side conditions hold for N from the threshold to threshold+299 and at threshold+10^k, k = 3..39.
  - The 2j closed form is confirmed for j ≥ m, m < 30, and the j = 2m+1 expression for m = 3..11.
  - For m = 1: B(1,·) is 1723 for (2,2,3), 3835 for (2,2,4) and (2,3,3), and 8442 for (3,3,3).

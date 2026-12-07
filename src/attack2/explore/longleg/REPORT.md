<!-- Helper hand-back, saved verbatim by the coordinator. -->

One long leg among short legs: no top block once the long leg is long enough

All work is in `/home/user/graceful/src/attack2/explore/longleg/`. Nothing was committed, there was no web access, and no novelty has been checked against the literature.

### 0. What was found

**1. Long-Leg Theorem.** **Proved** (the complete argument is in §2; it is not yet refereed, so the README needs two referees before it can use the word).
- **Setting.** Fix an offset m ≥ 1. Take a top block at offset m made of one leg A of length b and any further legs of total length S. The further legs can have any lengths ≥ 1, any parities, and there can be any number of them.
- **Statement.** Then b < B(m,S). Here
  - t = ⌊(S−m−e*)/m⌋ + 1, where e* = min(S mod m, max(0, S−2m));
  - X* = 2^{t−1}(S+m+1+e*) − S;
  - N* = 3X* + ⌈(7(S−m)+4)/2⌉;
  - B(m,S) = max(N*, 2S−m+2) − S.
- **What the proof uses.** Only the decreasing lengths on A are used. The other legs' decreasing condition, parity and the number of legs are never used.
- **Legs of length 2 (S = 2j).** For j ≥ m+1 the closed form is t = ⌊2j/m⌋ with e* = 2j mod m. For m ≥ 3 and j = 2m+1 it gives B = 104m + 112 + ⌈(21m+18)/2⌉. Values (`bound.py`):

| m | j=2m | j=2m+1 | j=2m+2 |
|---|---|---|---|
| 1 | 141 | 764 | 3835 |
| 2 | 255 | 614 | 1429 |
| 3 | 370 | 465 | 992 |
| 4 | 484 | 579 | 1178 |
| 5 | 599 | 694 | 789 |
| 6 | 713 | 808 | 903 |

- **Consequence for Conjecture TB.** It fails, by proof rather than by search, for every m ≥ 1 and every number of legs k ≥ 2m+2: (2^{k−1}, b) is a counterexample for every b ≥ B(m, 2k−2).
- This proves the README §15 conjecture "for every m and k, (2^{k−1}, b) has no top block for all large b", and more generally for any fixed set of short legs. Odd b are included; Theorem F covered only even b and the exact ladder.
- It also gives the shape a corrected TB must take: the longest leg must be below B(m, rest), which is about 3·2^{S/m}·(S+m).

**2. Exact failure sets.** **Proved, computer-assisted** (window lemma in §3 plus exhaustive search; not yet refereed). The window lemma turns a finite, N-free search into "no block for every N ≥ 2·d_max + m + 1". `own_tb` covers the b below that.

| m | legs | b with no block (complete answer) | window d_max (no block for b ≥) | search covered b ≤ |
|---|---|---|---|---|
| 1 | 2^2 | b ≥ 10 | 12 (22) | 30 |
| 1 | 2^3 | 30, 38–39, 42–43, 48–51, and every b ≥ 54 | 58 (112) | 125 |
| 1 | 2^4 | 129, 144–145, 152–153, 160–161, 166–167, 180–181, 186–187, 190–191, 194–195, 198–201, 204–207, 210–215, 222–227, 230–231, 236–243, and every b ≥ 246 | 252 (498) | 510 |
| 2 | 2^4 | b ≥ 10 | 15 (25) | 40 |
| 2 | 2^5 | b ≥ 26 | 33 (59) | 75 |
| 2 | 2^6 | b ≥ 66 | 75 (141) | 150 |
| 3 | 2^6 | b ≥ 12 | 20 (32) | 45 |
| 3 | 2^7 | b ≥ 24 | 34 (58) | 70 |
| 3 | 2^8 | b ≥ 44 | 56 (100) | 110 |
| 4 | 2^8 | b ≥ 12 | 24 (37) | 50 |
| 4 | 2^9 | b ≥ 22 | 35 (57) | 65 |
| 5 | 2^10 | b ≥ 14 | 28 (42) | 45 |
| 5 | 2^11 | b ≥ 24 | 40 (64) | 63 |
| 1 | 2,2,3 | 68, 71, 74, 81–83, 86–87, 90, and every b ≥ 93 | 98 (191) | 200 |
| 1 | 2,2,4 | 78–79, 85, 90–91, 94–97, 100–101, 108–109, 112–121, 126–131, and every b ≥ 134 | 140 (274) | 290 |
| 1 | 2,3,3 | 95, 108, 116, 119–122, 131–132, 141–148, 151–152, and every b ≥ 155 | 161 (316) | 330 |
| 1 | 3,3,3 | 119, 121–122, 145–146, 155–158, 163–164, 175–176, 179–180, 183–184, 187–188, 191–192, 195–198, 205–208, 211–212, 215–220, 225–228, 231–252, and every b ≥ 255 | 262 (517) | 530 |

How these verdicts were checked:
- Every "no block" verdict in the 2^j rows was confirmed by a second program, `enum2`, which returned 0 blocks. The exceptions are m=5 with 2^11 and the four rows with legs of length 3 or 4; those use `own_tb` only.
- The last b that has a block was re-checked from the definition (`verify_block.py`) for each family with m ≤ 4, for (2^10, 13) and for (2^11, 22) and (2^11, 23).

Points worth noting:
- (3,3,3,b) at m=1 is a TB counterexample whose legs all have length ≥ 3; the smallest is b = 119. The README reported no failure for b ≤ 100.
- The m=1 picture in Theorem S2 (largest b with a block for j = 2m is 8, 8, 10, 10 for even b) extends to all b: the largest b with a block is 9, 9, 11, 11, 13 for m = 1…5. This is an Observation.
- For j = 2m+1, the first b after which every b fails is 54, 26, 24, 22, 24 for m = 1…5. This is an Observation.

**3. The picture.** The long leg is a spiral on the rail.
- Its brackets fill depths in order, where depth = (distance of the lower end from the bottom) + (distance of the upper end from the top).
- Every rank the spiral skips is a "hole": a vertex of another leg. Each hole makes the spiral skip one depth, at about twice the hole's distance from the end.
- A short bracket fills only the depth given by the distances of its own two ends. So paying for the skipped depths near distance X needs holes out to about 2X.
- The m+1 longest brackets (the forced first labels at the top) land at depth ≤ 1 and pay for nothing. That deficit of m forces **m fresh holes in every doubling annulus (X, 2X+S]**.
- There are only S holes, while the spiral must run out to about N/3. So N is at most about 3·2^{S/m}·(S+m).

### 1. Setting and notation

- Ranks are 1..N, with label = m + rank and N = b + S. Write col(v) = N+1−v and pos(v) = min(v, col v).
- A non-first edge {u < w} has depth u + col(w) = N+1−(w−u). A first edge into v has depth col(v) − m.
- A top block is exactly a set of edges whose N depths are 1−m … N−m, each once. Decreasing lengths along A is the same as increasing depths along A.
- A = x_1 … x_b, and δ_i is the depth of the edge x_{i−1}x_i for 2 ≤ i ≤ b. Put s := S − m.
- A *hole* is a rank not on A. There are S holes; they are exactly the vertices of the other legs.

### 2. Proof of the Long-Leg Theorem

**Lemma 1 (counting).**
- (a) Every rank with col ≤ m+1 is a first label.
- (b) i ≤ δ_i ≤ i + s.
- (c) col(x_1) ≤ S+1, and x_2 < x_1 whenever N ≥ 2S−m+2.

*Proof.*
- (a) Lengths m+N … N exceed every rank difference, which is at most N−1.
- (b) The δ_i are b−1 increasing integers in [2, N−m]. That interval has (b−1)+s elements, so δ_i ≤ (N−m) − (b−i) = i + s.
- (c) col(x_1) − m < δ_2 ≤ s+2. If instead x_2 > x_1, then N+1−δ_2 = x_2 − x_1 ≤ col(x_1) − 1 ≤ S. Combined with δ_2 ≤ s+2 this gives N ≤ 2S−m+1. ∎

**Lemma 2 (the spiral).** Let N ≥ 2S−m+2, k_0 = ⌊(N−2s)/3⌋ ≥ 1, and T = 2k_0+1 ≤ b. Then x_1 > x_2 < x_3 > … alternate up to x_T. Call the peaks x_{2k−1}, with column c_k, and the valleys x_{2k}, with rank r_k. Then:
- c_1 < c_2 < … and r_1 < r_2 < …;
- every valley lies below every peak;
- δ_{2k} = c_k + r_k and δ_{2k+1} = r_k + c_{k+1};
- k ≤ c_k ≤ k+s and k ≤ r_k ≤ k+s;
- δ_T ≥ T ≥ (2N−4s−1)/3.

*Proof.* Induct along A. Once the walk alternates, decreasing steps nest it: peaks decrease, valleys increase, and valleys stay below peaks. The bounds follow from Lemma 1(b) together with c_k ≥ k and r_k ≥ k. In detail, c_k ≤ k+s comes from δ_{2k−1} = r_{k−1} + c_k (for k = 1, from δ_2), and r_k ≤ k+s comes from δ_{2k}.
- *Same direction at a peak x_{2k−1}* (2 ≤ k ≤ k_0) would need N+1−δ_{2k} ≤ c_k − 1. With δ_{2k} ≤ 2k+s this gives N ≤ 3k + 2s − 2. That is false, because 3k ≤ N−2s.
- *Same direction at a valley x_{2k}* would need N+1−δ_{2k+1} ≤ r_k − 1. This gives N ≤ 3k + 2s − 1, also false. ∎

The prefix x_1 … x_T are the *walls*. A *nonwall position* is any rank not among the walls; it is a hole or a later vertex of A.

**Lemma 3 (each skipped rank skips one depth).**
- Between the consecutive A-depths c_k + r_k and r_k + c_{k+1}, the missing depths are exactly r_k + p, one for each column p with c_k < p < c_{k+1}. All such p are nonwall.
- Between r_k + c_{k+1} and c_{k+1} + r_{k+1}, the missing depths are exactly h + c_{k+1}, one for each rank h with r_k < h < r_{k+1}.
- Call this skipped depth σ(x). Then σ(x) ≤ 2x + s. For a column, k ≤ p−1 and r_k ≤ k+s. For a rank, c_{k+1} ≤ k+1+s ≤ h+s.
- The depths in [2, δ_T] not used by A are therefore exactly the c_1+r_1−2 *lead* depths below δ_2, plus one σ(x) for each *interior* nonwall x, all distinct. "Interior" means strictly between two walls on its own side.
- The *pre-start* positions are the columns below c_1 and the ranks below r_1. There are c_1+r_1−2 of them, all nonwall, matching the lead depths one for one.

**Lemma 4 (budget).** Suppose X ≥ max(c_1, r_1) and δ_T ≥ 2X + s + 1. Then every nonwall position ≤ X is pre-start or interior with σ ≤ 2X + s. Hence n(X) := #(nonwall ranks with pos ≤ X) ≤ s.

*Proof.* Consider the edge x_{T−1}x_T, whose depth δ is at least 2X+s+1.
- If it is (c_k, r_k): r_k ≤ k+s ≤ c_k+s gives c_k ≥ (δ−s)/2 > X, and symmetrically r_k > X.
- If it is (r_k, c_{k+1}): then r_k ≥ (δ−s−1)/2 ≥ X and c_{k+1} > X.

So the walls reach X on both sides. The bound n(X) ≤ s holds because the depths in [2, N−m] not used by A number exactly (N−m−1) − (b−1) = s. ∎

**Lemma 5 (Doubling Lemma).** Let X ≥ X_0 := max(c_1, r_1, m+1), D = 2X+s, Y = D+m, and suppose δ_T ≥ D+1. Then #(holes with pos ≤ Y) ≥ n(X) + m. In particular at least m nonwall positions lie in (X, Y].

*Proof.* Count the depths in R = [2, D].
- (i) A uses only prefix depths in R. By Lemma 4 the *slots* (depths of R not used by A) number at least n(X): pre-start positions match lead depths, and interior ones match σ ≤ D.
- (ii) Each slot is the depth of one edge of another leg, or of A's first edge. Map each edge of another leg to its outer end (the centre-to-v_1 edge goes to v_1, and the edge v_{i−1}v_i goes to v_i). This map is a bijection onto the holes. If the edge's depth is in R, the image has pos ≤ Y:
  - a first edge into v with col(v) − m ≤ D gives pos(v) ≤ col(v) ≤ Y;
  - a non-first edge {u < w} with u + col(w) ≤ D has both pos(u) and pos(w) below D.
- (iii) The m+1 ranks with col ≤ m+1 are first labels with first-edge depth ≤ 1, so not in R. They are holes with pos ≤ Y, unless one of them is x_1.
  - If c_1 ≤ m+1, then m of them are wasted holes, and A's first edge is not in R.
  - If c_1 ≥ m+2, then m+1 are wasted, and A's first edge may add 1.
  - Either way, #slots ≤ #holes(pos ≤ Y) − m.
- (iv) Hence n(X) ≤ holes(≤Y) − m. Since holes(≤X) ≤ n(X), there are at least m holes in (X, Y]. ∎

**Proof of the theorem.**
- *The start.* Lemma 1 gives c_1 + r_1 = δ_2 ≤ s+2. Write X_0 = m+1+e, with 0 ≤ e ≤ max(0, s−m).
- *Nonwall positions at or below X_0.* These are the c_1−1 pre-start columns, the r_1−1 pre-start ranks, and the first labels in columns (c_1, m+1]. So n(X_0) ≥ m + e.
- *The chain.* Put X_{i+1} = 2X_i + S, which is Y_i. Lemma 5 at X_0, …, X_{t−2} gives n(X_{t−1}) ≥ m + e + (t−1)m.
- *The contradiction.* Lemma 4 at X_{t−1} gives n(X_{t−1}) ≤ S − m. These conflict as soon as t = ⌊(S−m−e)/m⌋ + 1.
- *What N must satisfy.* Every hypothesis follows from δ_T ≥ 2X_{t−1} + s + 1 (because X_i ≤ X_{t−1}). By Lemma 2 this holds once (2N−4s−1)/3 ≥ 2X_{t−1} + s + 1, that is N ≥ 3X_{t−1} + (7s+4)/2, with X_{t−1} = 2^{t−1}(S+m+1+e) − S.
- *The bound.* Maximise over e; the maximiser e* was found by checking every e in code (`bound.py`, all m ≤ 8, S < 60). The side conditions (N ≥ 2S−m+2, T ≤ b, k_0 ≥ 1) are implied at N*. ∎

**Tests (`check_gen.py`, `check_lemma.py`, `check_annulus.py`).** Lemmas 1, 2, 4 and 5 were checked on every enumerated block of many families. This includes (2^j, b) up to j = 8 and b = 128, and short legs (2,2,3), (2,4,4), (2,2,3,3), (3^5) and (2^5,3). In all: 0 violations, over about 2.5·10^5 checks of Lemma 4 and Lemma 5 combined. The Doubling Lemma is sharp: slack 0 occurs in real blocks.

### 3. The window lemma (the computer-assisted part)

Fix m and the short legs. The *window game* is N-free. Deal depths d = 1−m, 2−m, … in order. At each depth d, make one of these moves:
- open an unopened leg at top column d+m;
- extend a leg whose tip is at top column c to bottom rank d−c ≥ 1;
- extend a leg whose tip is at bottom rank r to top column d−r ≥ 1.

The long leg may extend without limit; each short leg up to its own length. Each position on each side may be used once.

**Lemma W.** If no play covers depth d_max+1, there is no top block for any N ≥ 2·d_max + m + 1.

*Proof.* Take a real block and read its edges by increasing depth d ≤ d_max+1, so the lengths are L = N+1−d.
- By induction, earlier vertices sit at top columns ≤ d−1+m or bottom ranks ≤ d−2.
- A step of length L from a top tip cannot go up, because that would need N ≤ 2d+m−3. It goes down to rank d−c.
- A step from a bottom tip cannot go down. It goes up to column d−r.
- A new first label is at column d+m.
- A top column ≤ d_max+1+m and a bottom rank ≤ d_max name the same rank only if their sum is N+1 > 2d_max+m+1, which is excluded.

So the block's first d_max+1+m edges form a play covering depth d_max+1. ∎

`window.cpp` runs the game. It closes in every case tried; d_max and node counts (up to 1.3·10^9 for m=5 with 2^11) are in the logs. Below the window bound, `own_tb` (the coordinator's program) settles each b.

### 4. Dead ends

- **The coin identity is useless here.** Its slack is linear in b. A per-depth-window degree count without decreasing lengths also has slack of about D/2. The decreasing lengths of A are essential, which matches the earlier finding in `relax.py`.
- **Sharpening the additive constant.** I tried walls indexed by time, and Δ = |#top nonwall − #bottom nonwall| in place of s. Neither gives a gain in the worst case: nonwall positions can sit all on one side, and in real blocks they do (about j first labels at small columns). The best refinement gained about 15%, so I dropped it.
- **The gap between B and the truth (roughly 10–20×) has three sources:**
  - the additive S in X_{i+1} = 2X_i + S, where the data fit about 2X+1;
  - coverage only to depth about 2N/3;
  - one doubling lost at the end.
- **Not proved: alternation beyond about 2N/3.** A could step onto a skipped wall position. In the data, non-alternation occurs only in the last 2–4 steps. Proving it would turn 3X* into about 2X*.

### 5. Files

All in `/home/user/graceful/src/attack2/explore/longleg/`:
- **Proof and bound:** `bound.py` (B, and the check of the e* closed form).
- **Lemma tests:** `check_gen.py` (general short legs, final form), `check_lemma.py`, `check_lemma2.py`, `check_annulus.py`.
- **Enumerators:** `enum.cpp` and `shape.py` (2^j only), `enum2.cpp` (any short legs).
- **Window search:** `window.cpp`.
- **Sweeps:** `sweep.sh` (own_tb plus enum2 cross-check), `sweepg.sh` (own_tb only), `verify_block.py`.
- **Logs:** `sweep_a…e.out`, `sweep_f_owntb.out`, `sw_223.out`, `sw_224.out`, `sw_233.out`, `sw_333.out`, `win_m5j10.out`, `win_m5j11.out`.
- **Viewers:** `slots.py`, `graph.py`, `nonwall.py`, `nprofile.py`, `legtypes.py`.

Binaries and `__pycache__` are deleted. Someone else committed this folder while I was working, so `git status` shows the deleted `enum` binary and the deleted temporary `m5j11/` files as D.

### 6. Attribution and README suggestion

- The hole-chain picture comes from Theorem F in shortleg/REPORT.md, and the README's coin bound was the starting point. The Doubling Lemma, the Long-Leg Theorem and the window lemma are new here.
- **README §15:** replace the "Conjecture" in "Conjecture TB fails" with the Long-Leg Theorem once it is refereed. Add the exact table, with (3,3,3,119) as a counterexample whose legs all have length ≥ 3.


### Corrections after refereeing (AO, AP, 7 Dec)

* Hypothesis: `S ≥ m` (and `m ≥ 1`). For `S < m` the formula is meaningless and the statement false (m = 2, legs (1,1), b = 1 is a block); there Lemma 1(b) already gives `b ≤ 1`.
* The maximiser `e*` follows by argument (both referees give it): `t(e)` is constant for `0 ≤ e ≤ S mod m`, where the factor `S+m+1+e` grows; each later drop of `t` by one at least halves the bound.
* Side conditions for every `N ≥` threshold (not only at `N*`): `k_0 ≥ 1` needs `N ≥ 2s+3`, `T ≤ b` needs `N ≥ 4m+3−S`, both implied; `b ≥ 2` from `T ≥ 3` (AO).
* Lemma 4: the case "(c_k, r_k)" never occurs (T is odd); "depths not used by A" means not used by A's non-first edges.
* Size of the bound: about `1.5·2^{S/m}(S+2m)`, not `3·2^{S/m}(S+m)` (AO).
* `window.cpp` header comment "N ≥ 2(dmax+m)" is stale; the program prints the correct `N ≥ 2·dmax+m+1`.
* Table: all rows reproduced by AO except m=5, (2^11) for b ≤ 21 and its window value.

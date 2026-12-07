<!-- Helper hand-back, saved verbatim by the coordinator. -->

Theorem BP, the band product.**
   - **What it does.** Take any set of legs whose labels and lengths are the same set S (a *skeleton*; any valid deal of a spider is one), with labels at least b = 2h+1 apart. Widen each label into a band of b labels and each leg into b legs. The result is again a skeleton. With leaves on the gaps it is a top block at every offset m ≤ min S − h − 1.
   - **Legs of length 3 (Corollary BP3).** For odd b, a leaves plus b legs of length 3 form a block at offset m **iff a + b ≥ 2m+1**. This is the length-3 version of `leaffill`; here one leaf is worth one leg.
   - **Legs of length 4 (Corollary BP4).** a + b ≥ 2m+1 is enough for odd b ≤ 2m+1. It is also necessary for b = 1 and b = 3, so the threshold is exact there.
   - Every length L gets an explicit leaf-filled block. Lengths 5, 7 and 8 get cheaper ones (§3).
2. **A sharper necessary condition: the window coin bound.**
   - **Statement.** With k′ the number of legs of length ≥ 2, J = max(0, m+1−k′) and P = Σ n_ℓ(⌊ℓ/2⌋−1):
     `2m(N−k) ≤ (k−1)(N−k) + E·O − 2·J·P`, and also a ≥ J.
   - **Why.** The top m+1 labels must be first labels, so interior peaks cannot sit there.
   - It is stronger than the coin bound exactly when some leg has length ≥ 4 and k′ ≤ m.
   - For one leg of length 4 it is exact: a* = 2m. The coin bound gives only ⌈3m/2⌉.
3. **The truth for lengths ≤ 4 (Observation).** Search: exhaustive DFS on 1,222 count vectors, namely
   - m ≤ 4 with n2+n3+n4 ≤ 2m+4;
   - m = 5 with at most 7 such legs;
   - m = 6 with at most 6.

   What it shows:
   - **Many legs: no exceptions.** For 1 ≤ m ≤ 4 and n2+n3+n4 ≥ 2m+1, every vector is a block with no leaves (696 of 696).
   - **How often the bounds are exact.** The coin bound is exact on 1,102 vectors and the window bound on 1,167.
   - **The 55 exceptions to the window bound** each need exactly one more leaf than it allows, except one that needs two. Every exception has at most 7 legs of length ≥ 2, so it lies in the leaf-heavy range.
   - **Parity does not explain them.** A parity identity holds (sum of tips ≡ sum of all labels mod 2), but it is satisfied in all 9 equality cases tested where no block exists.
   - **The gap can grow with m.** One leg of length 2, one of length 3, plus leaves needs exactly 2m−2 leaves (2 ≤ m ≤ 10, exhaustive). The coin bound allows about 1.5m.
4. **Why the bounds fail when leaves dominate: Theorem R.**
   - **Leaf lemma.** Leaves decouple: a block exists iff the other legs form a skeleton inside [m+1, m+n1+N′].
   - **Consequence.** The least number of leaves is (ρ−1)m + O(1), where ρ is the least ratio max/min over skeletons of those legs. The coin and window bounds are lower bounds on ρ.
   - **One leg.** ρ = 2, 3, 3 for L = 2, 3, 4 (the bounds meet). The data fit ρ = 4, 6, 4, 4 for L = 5, 6, 7, 8 (Observation, m ≤ 8).
5. **The band frame works for every leg length that passes one finite test: Theorem FR.**
   - **Half-unit lemma.** In the `hairs45` frame with k = 2m+2, the gadget is exactly a deal of the two-leg spider (L, L) whose first labels are 2L−1 and 2L. Call this condition T(L).
   - **Theorem.** If T(L) holds, then 2m+2 legs of length L form a top block at offset m, for m = 0 and every m ≥ 3.
   - **Which L.** T(L) holds for L = 4, 5, 11, 15, 17, 19–28, 30–40. It fails for every other L ≤ 40 (exhaustive).
   - **New lines.** k = 2m+2 for L = 11, 15, 17, 19–28, 30–40 (24 new lengths).
6. **Legs of length 6: the line k = 2m+3 for every m ≥ 3 (Theorem FR6).** This uses a three-leg gadget, checked as identities in m. The README had no rule for length 6 apart from k = 2m+1 and its multiples.
7. **Dead ends (kept).**
   - The `hairs45` gadgets do not carry over to every L. With s = 1 they need T(L). With s = 2 and a punctured-window core they exist only for L = 4, 5, 6 among L ≤ 12.
   - Theorem BP needs odd b.
   - Neither bound is exact once leaves dominate.

Notation (README §15): n_ℓ legs of length ℓ at the centre 0, with n1 = a leaves; k = Σn_ℓ, N = Σℓ·n_ℓ; k′ = k − n1 and N′ = N − n1; E and O count the legs of even and odd length, leaves counting as odd; labels and lengths are both exactly m+1 … m+N, and lengths decrease outward along every leg.

## 1. Necessary conditions

### 1.1 Coin bound in counts (Proved, README §15; restated for (A))

`2m(N−k) ≤ (k−1)(N−k) + E·O`.

This is the matching-sum / first-length argument:
- First labels are first lengths, and the label set equals the length set. So the non-first lengths sum to the non-first labels.
- A non-first length equals x + y − 2·min(x, y). Summing gives the coin identity Σ w(v)·v = Σ v.
- Then put every leg's coins as low as `min(4j, 2ℓ−1)` allows (the ladder) and solve.

Two consequences:
- **Leaves are neutral.** A leaf carries one coin and adds v to both sides of the identity. Only the ranks it occupies matter.
- **Leaf price.** For fixed non-leaf counts, with D = N−k and O′ the number of odd legs of length ≥ 3:
  `a ≥ ⌈(D(2m+1−k′) − E·O′)/(D+E)⌉`.
  - Legs of length 2: 2a + b ≥ 2m+1.
  - Legs of length 3: a + b ≥ 2m+1.
  - Legs of length 4: a ≥ 3(2m+1−b)/4.

### 1.2 Window coin bound (awaiting referees)

Statement as in item 2 above: a ≥ J and `2m(N−k) ≤ (k−1)(N−k) + E·O − 2JP`.

**Proof.**
1. **The top window.** A non-first edge has length ≤ N−1. So the lengths N … N+m are first lengths, and the labels N … N+m are first labels. At most k′ of them belong to legs of length ≥ 2. Hence at least J_t = max(0, min(N−t, m+1) − k′) leaves have rank above t.
2. **Prefix bound.** Let W_t be the number of coins on the t lowest ranks. Then W_t ≤ U_t, where U_t is the sum of the t largest per-leg increments, taken over all legs of length ≥ 2 and only a − J_t of the leaves.
3. **Abel summation.** `m(N−k) ≤ N(N+1)/2 − Σ_{t<N}(2N−k−U_t)`.
4. **Closed form.** U_t is the prefix sum of the rank sequence `4^H 3^E 1^{O−J} 0^P | 1^J 0^{k′}` (the bar marks the top window). This is the README ladder with J one-coin ranks each lifted by P places. So Σg′·r = Σg·r + J·P, and the README algebra gives the statement. ∎

**Checks.**
- The closed form equals the prefix-sum version on 153,552 count vectors, legs up to length 6 (`window_check.py`).
- No block found by any scan violates the bound.

**Example: one leg of length 4 at m = 3.**
- The bound reads 18 ≤ 4a − 6, so a ≥ 6. The coin bound gives 5.
- a = 6 is attained: leg (13, 4, 9, 5) with leaves 6, 7, 8, 10, 11, 12.

## 2. The truth for lengths ≤ 4 (Observation)

**Method.**
- `scan.py` starts at the coin price and runs the exhaustive DFS `dfs.cpp` with a = price, price+1, … until a block appears. Leaves are monotone: a leaf at a new top label is always free.
- Every block found is re-checked from the definition.
- Second program: CP-SAT (`sat.py`) re-proves "SAT at a*, UNSAT at a*−1" for every case where a* exceeds the coin price.
  - m ≤ 4: all 37 such cases agree (`crosscheck_m4.out`).
  - m = 5, 6: only 14 cases were finished, all agreeing; two came back UNKNOWN at 600 s on a contended machine (m=5 (0,0,6), m=6 (0,0,6)). The rest rely on the exhaustive DFS alone (`cross_scan_m5_k7.out`, `cross_scan_m6_k6.out`).

| m | vectors | n2+n3+n4 ≤ | coin exact | window exact | a* − window |
|---|---|---|---|---|---|
| 0 | 34 | 4 | 32 | 32 | 1 (×2) |
| 1 | 83 | 6 | 82 | 82 | 1 (×1) |
| 2 | 164 | 8 | 162 | 164 | — |
| 3 | 285 | 10 | 277 | 283 | 1 (×2) |
| 4 | 454 | 12 | 430 | 442 | 1 (×12) |
| 5 | 119 | 7 | 80 | 99 | 1 (×20) |
| 6 | 83 | 6 | 39 | 65 | 1 (×17), 2 (×1) |

**All exceptions to the window bound** (m: (n2, n3, n4); each needs one more leaf than the bound allows, unless marked):
- m=0: (0,2,0), (1,0,1). These are the spiders (3,3) and (4,2), already known to have no deal.
- m=1: (0,1,1).
- m=3: (1,1,2), (2,0,2).
- m=4: (0,0,5), (0,1,4), (0,2,3), (0,2,4), (0,3,2), (1,0,2), (1,0,3), (1,0,4), (1,1,0), (1,1,3), (1,1,4), (2,0,3).
- m=5: (0,0,5), (0,0,6), (0,0,7), (0,1,4), (0,1,5), (0,1,6), (0,2,3), (0,2,4), (0,2,5), (0,3,2), (1,0,3), (1,0,4), (1,0,5), (1,0,6), (1,1,0), (1,1,4), (1,1,5), (2,0,4), (2,0,5), (2,1,0).
- m=6: (0,0,5), (0,0,6), (0,1,4), (0,1,5), (0,2,3), (0,2,4), (0,3,2), (1,0,1), (1,0,3), (1,0,4), (1,0,5), (1,1,0) (two more), (1,2,0), (2,0,2), (2,1,0), (2,1,2), (2,2,2), (3,0,3).

The exceptions with no leg of length 4 are (0,2,0) at m=0, (1,1,0) at m=4, (1,1,0) and (2,1,0) at m=5, and (1,1,0), (1,2,0), (2,1,0) at m=6. Details: `window_check.out`, `summary.out`.

**Patterns (Observation, same range).**
- **Pure legs of length 4:** a* = max(0, 2m+1−c) in all 53 vectors.
- **Lengths 3 and 4 only:** a* = 2m+1−n3−n4, except
  - m=1 (1,1): one more leaf;
  - eight vectors with n3 ≥ 3 and n4 ≥ 2 (m=4 (3,3); m=5 (3,3), (3,4), (4,2), (4,3), (5,2); m=6 (3,3), (4,2)): one fewer.
- **The pair (2, 3):** a* = 2m−2 for 2 ≤ m ≤ 10 (`pair23.out`). The coin price is ⌈(6m−4)/4⌉. The optimum is two separate skeletons, (3m+3, m+1, 2m+2) and (2m+4, m+2).

**Conjecture 4L.** a leaves and c legs of length 4 form a block at offset m iff a + c ≥ 2m+1.
- Proved parts:
  - sufficiency for odd c ≤ 2m+1 (BP4);
  - necessity for c ≤ min(4, m+1) (window bound);
  - c = 2m+1, 2m+2, 2m+3 with no leaves (README).
- Evidence: m ≤ 6, all c in the scanned range (c ≤ 2m+4 for m ≤ 4; c ≤ 7, 6 at m = 5, 6).

**Answer to (B).** The coin bound is not the only obstruction, and the exceptions are not of parity type. With many legs (k′ ≥ 2m+1), nothing fails for lengths 2–4. With many leaves both bounds undercount, and Theorem R says why.

## 3. Theorem BP: the band product (awaiting referees)

**Statement.**
- Let Σ be a *skeleton*: legs at 0, lengths strictly decreasing outward, label set = length set = S. Suppose any two elements of S differ by at least b = 2h+1.
- Let τ(u) = h − ((u+2h) mod b) on [−h, h]. Then u − τ(u) runs over [−h, h] once (the rotation solution of CP(h,0)).
- Replace each leg (P_1, …, P_ℓ) by the b legs (P_1+u, P_2+τ(u), …, P_ℓ+τ^{ℓ−1}(u)), for u ∈ [−h, h].
- Then the result Σ^b is a skeleton with label set S + [−h, h].
- For every m with m+1 ≤ min S − h, Σ^b plus leaves on the free labels of [m+1, max S + h] is a top block at offset m.

**Proof.**
1. **Labels.** Each P ∈ S is one position of one leg. There the b copies carry P + τ^j(u), which runs over the band P + [−h, h]. The bands are disjoint because the gaps are ≥ b.
2. **Lengths.**
   - Let Q = |P_j − P_{j+1}|. It lies in S, so Q ≥ b > h. The copy at v carries length Q ± (v − τ(v)), with the sign of P_j − P_{j+1}.
   - So these lengths run over Q + [−h, h].
   - First lengths are first labels. Hence the length set is S + [−h, h], the label set.
3. **Decreasing.** Consecutive lengths are Q+δ and Q′+δ′ with Q − Q′ ≥ b > 2h ≥ |δ − δ′|.
4. **Leaves.** A leaf at x has label x and length x, both unused. ∎

README's fattening (the Theorem 13 map) is the gap-exactly-b case. The new ingredients are gaps and arbitrary skeletons.

**Corollaries.** Put c = m+1+h; then c ≥ b iff b ≤ 2m+1. Every row was checked from the definition for all m ≤ 40 and all odd b ≤ 2m+1: 16,359 blocks (`bp.py`, `bp.out`).

| skeleton | gives (odd b ≤ 2m+1) | leaves |
|---|---|---|
| (2c, c) | b legs of length 2 | m − h (the odd-b case of `leaffill`) |
| (3c, c, 2c) | b legs of length 3 | 2m+1−b |
| (3c+b, c, 2c+b, c+b) | b legs of length 4 | 2m+1−b |
| (4c′+2b, c′+b, 3c′+b, 2c′, c′), c′ = max(c, 2b) | b legs of length 5 | 3m+1−h if m ≥ 3h+1 |
| (4c+3b, c, 3c+3b, c+b, 2c+3b, c+2b, 2c+2b) | b legs of length 7 | 3m−3h |
| (4c+4b, c, 3c+4b, c+b, 2c+4b, c+2b, 2c+3b, c+3b) | b legs of length 8 | 3m−3h |
| c·(L, 1, L−1, 2, …) | b legs of any length L | (L−1)(m−h) |
| c·(any valid deal of a spider) | b copies of each leg | (m−h)(N_S−1) |

**Corollary BP3.** For every m ≥ 0, a ≥ 0 and odd b, the block exists **iff a + b ≥ 2m+1**.
- *Only if:* the coin bound.
- *If, b ≤ 2m+1:* the (3c, c, 2c) row, with any extra leaves at the top.
- *If, b ≥ 2m+1:* Theorem 15.2, plus leaves at the top.

*Example (m = 3, b = 3, c = 5).*
- Legs (14,5,9), (15,4,10), (16,6,11), with lengths 14,9,4 / 15,11,6 / 16,10,5.
- Leaves 7, 8, 12, 13. Labels and lengths are both 4 … 16.

**Corollary BP4.** 2m+1−b leaves suffice for odd b ≤ 2m+1. For b = 1 and b = 3 this is the least possible, by the window bound.

*Example (m = 3, b = 3).*
- Legs (17,5,12,8), (18,4,13,7), (19,6,14,9), with lengths 17,12,7,4 / 18,14,9,6 / 19,13,8,5.
- Leaves 10, 11, 15, 16. Labels and lengths are both 4 … 19.

**Lengths 5, 7, 8.** At b = 1 these skeletons reach the exact single-leg optimum 3m+1, 3m, 3m (`single.out`, exhaustive, m ≤ 8). I read them off the DFS optima and widened their gaps from 1 to b.

## 4. Theorem R: when leaves dominate, the problem is scale-free (awaiting referees)

**Leaf lemma.** (m; a, n2, …) is a block iff the legs of length ≥ 2 have a skeleton with all labels in [m+1, m+a+N′].

**Theorem R.** Let ρ(r) be the infimum of max/min over all skeletons of the legs r = (n2, …, nL). Then
`ρ(m+1) − m − N′ ≤ a*(m; r) ≤ (ρ−1)m + C_r`.

**Proof.**
- **Lower bound.** This is the leaf lemma.
- **Upper bound.**
  1. Fix a pattern: which label equals which length, the step signs, and the order of the labels. Its skeletons form a relatively open rational cone.
  2. The ratio max/min is minimised at a rational point y of the closure, normalised so that min y = 1.
  3. Take any skeleton z in the cone and let q be a denominator of y.
  4. For t = q⌈(m+1)/q⌉, the point ty + z lies in the cone. Its labels are ≥ m+1 and ≤ tρ + max z. ∎

**Consequences.**
- The window bound gives ρ ≥ 1 + 2(D+P)/(D+E). BP gives upper bounds.
- One leg:
  - ρ₂ = 2, ρ₃ = 3, ρ₄ = 3 (lower and upper bounds meet);
  - ρ₅ ≤ 4, ρ₆ ≤ 6, ρ₇ ≤ 4, ρ₈ ≤ 4, and the exhaustive slopes for m ≤ 8 match these;
  - L = 9 is irregular: a* = 0, 6, 10, 12, 18, 22, 25, 30, 34.
- The pair (2, 3): ρ ≤ 3, against the coin value 2.5.

## 5. Theorem FR: the band frame for every L (awaiting referees)

**K-leg lemma (any L).** This is the `hairs45` computation with L kept general.
- Setup: k = 2m+1+s and B_b.r = m + (b−1)k + r. A k-step leg on columns (r, t) visits bands L, 1, L−1, 2, …, in column r at odd positions and column t at even positions.
- Consecutive positions j, j+1 are L−j bands apart, the odd one higher. So the lengths are B_L.r, then (L−j)k + e for j = 1 … L−1, with e = r − t. They decrease, and the last is ≥ k − m > 0.
- With σ the punctured-window permutation (Theorem PW, m ≥ 3) on R = [a0, a0+2m] ∖ {a0+m}:
  - the 2m K-legs fill every band on the columns R;
  - they use the length columns with bases k+e, e ∈ [−m, m] ∖ {0}.
- What is left: the columns P = [1, k] ∖ R, with non-first lengths {c + jk}, c ∈ [m+1, m+s] ∪ {k}, j ≤ L−2.

**Half-unit lemma (s = 1).**
1. P = {p1, p2} with p2 − p1 = m+1, and k − (m+1) = m+1.
2. Map labels B_b.p1 ↦ 2b−1 and B_b.p2 ↦ 2b. Map lengths m+1+jk ↦ 2j+1 and (j+1)k ↦ 2j+2.
3. Every difference of two gadget labels has one of the forms (b−b′)k, (b−b′)k+m+1, or (b−b′−1)k+m+1. The maps send it to the difference of the images.
4. The length map is increasing, and it sends the leftover lengths onto [1, 2L−2].
5. Hence gadgets are exactly the deals of (L, L) with first labels 2L−1 and 2L. ∎

**Theorem FR.**
- **Statement.** If T(L) holds, then 2m+2 legs of length L form a top block at offset m, for m = 0 (the deal itself) and for every m ≥ 3.
- **Within this frame T(L) is also necessary.**
- **Which L** (`twoleg.out`, `twoleg_more.out`, exhaustive):
  - T(L) holds for L = 4, 5, 11, 15, 17, 19–28, 30–40.
  - It fails for L = 2, 3, 6–10, 12–14, 16, 18, 29.
- **Checks** (from the definition): all 26 valid L, for m = 0 and 3 ≤ m ≤ 60; the nine L ≤ 22 also up to m = 100 (`frame_s1.out`).
- **Conjecture:** T(L) holds for every L ≥ 30.
- **Picture.** T(L) asks for a graceful labelling of the path on 2L+1 vertices with 0 in the middle, 2L and 2L−1 beside it, and edge labels decreasing outward. Literature not searched.

*Example (L = 11, m = 3, k = 8).*
- The deal: (22,5,19,6,16,7,14,8,11,9,10) and (21,1,20,2,18,3,15,4,12,17,13).
- Its gadget image: (91,23,79,27,67,31,59,35,47,39,43) and (87,7,83,11,75,15,63,19,51,71,55).
- One of the six K-legs: (84,5,76,13,68,21,60,29,52,37,44).
- Labels and lengths are both 4 … 91 (`frame_example.out`).

**Theorem FR6 (L = 6, k = 2m+3, every m ≥ 3).** Take s = 2, columns 1, m+2, k, and the gadget:

| leg | labels | lengths |
|---|---|---|
| G1 | B6.1, B1.1, B5.1, B1.(m+2), B3.1, B4.1 | 5k, 4k, 3k+m+2, k+m+2, k |
| G2 | B6.(m+2), B1.k, B4.(m+2), B2.1, B3.(m+2), B3.k | 4k+m+2, 2k+m+2, 2k+m+1, k+m+1, m+1 |
| G3 | B6.k, B2.(m+2), B5.k, B2.k, B4.k, B5.(m+2) | 4k+m+1, 3k+m+1, 3k, 2k, m+2 |

- The non-first lengths are exactly {m+1, m+2, k} + {0, k, …, 4k}.
- `gadget_sym.py` checks labels, lengths and decrease as affine identities in m. It then builds and checks every block for 3 ≤ m ≤ 150.
- It also re-checks the L = 4, 5 gadgets of `hairs45` and a second L = 6 gadget (a0 = 3).

*Example (m = 3, k = 9).* G1 = (49,4,40,8,22,31), G2 = (53,12,35,13,26,30), G3 = (57,17,48,21,39,44), plus six K-legs such as (50,6,41,15,32,24). Labels and lengths are both 4 … 57 (`gadget_sym.out`).

## 6. Dead ends

1. **The same gadgets do not work for every L.**
   - s = 1 needs T(L).
   - s = 2 with a punctured-window core (`gadget.cpp`, m = 20, every translate a0) has gadgets only for L = 4, 5, 6 among L ≤ 12.
   - L = 2, 3 have no gadget at all in this frame (Theorems 15.1 and 15.2 cover them anyway).
2. **Parity explains no exception** (§1.2).
3. **Even b in BP.** Bands P + ([−h, h] ∖ {0}) with the punctured-window permutation work for h ≥ 3, but every skeleton label becomes a leaf. For length 3 that costs 2m+3−b leaves, against the true 2m+1−b. Even b for lengths 3 and 4 stays open; the data say a* = 2m+1−b.
4. **No uniform skeleton in L.** The patterns for lengths 7 and 8 do not extend to length 9.

## Files (`src/attack2/explore/unify/`)

- **Search:**
  - `dfs.cpp` (exhaustive);
  - `sat.py` (CP-SAT, independent);
  - `common.py` (definition checker, coin bound, window bound in prefix-sum and closed form).
- **Scans:**
  - `scan.py`, with outputs `scan_m2.out`, `scan_m4.out`, `scan_m5_k7.out`, `scan_m6_k6.out`;
  - `crosscheck.py`, with outputs `crosscheck_m4.out`, `cross_scan_m5_k7.out`, `cross_scan_m6_k6.out`;
  - `summarize.py` → `summary.out`; `window_check.py` → `window_check.out`; `fit.py`;
  - `single.py` → `single.out`; `pair23.py` → `pair23.out`.
- **Constructions:**
  - `bp.py` → `bp.out`;
  - `twoleg.py` and `twoleg_more.sh` → `twoleg.out`, `twoleg_more.out`;
  - `frame_s1.py` → `frame_s1.out`, `frame_example.out`;
  - `gadget.cpp`; `gadget_sym.py` → `gadget_sym.out`.
- **Rebuild:** `g++ -O2 -o dfs dfs.cpp && g++ -O2 -o gadget gadget.cpp`.

**Literature:** not searched (no web access). The leaf lemma is Dumitru–Nacu's "self-matched legs" idea as quoted in README §15. Theorem BP extends README's fattening. No novelty is claimed.


## Corrections after refereeing (7 Dec, referees BC and BD)

* Theorem BP needs the extra hypothesis `min S ≥ h+1` for the sentence "Σ^b is a skeleton" (BC: with S = {1} and
  b = 3 a band reaches the label 0). The top-block sentence already implies it, so no corollary changes.
* Step 2: the reason Q ≥ b is that Q is a difference of two distinct elements of S, not that Q lies in S.
* Step 1 uses that τ is a bijection of [−h, h]: τ(u) = −u−h for u ≤ 0 and h+1−u for u > 0; u − τ(u) = 2u+h and
  2u−h−1 on the two ranges, the two parity classes of [−h, h]. Step 3 covers the first length (δ = u).
* BP4: sufficiency is refereed. "Least possible for b = 1, 3" depends on the window bound (§1.2), which is not
  refereed; until then it is an Observation (brute force b = 1, m ≤ 6; b = 3, m ≤ 3).
* Status: BP, BP3, BP4 (sufficiency) Proved and in README §15. Everything else here still awaits referees.
* Referee BE (7 Dec, `explore/referee_window_BE`): window bound correct once (i) k′ ≥ 1 is assumed (with no leg of
  length ≥ 2 the side condition a ≥ J fails: m = 1, one leaf), (ii) P is summed over ℓ ≥ 2 only, (iii) H = (N−k−E)/2
  is defined, (iv) step 2 is written out (concavity of the coin profiles min(4j, 2ℓ−1); BE supplied it). Leaf lemma
  and Theorem R: no gap; the proof should say that ρ is a minimum over finitely many patterns and that skeletons
  exist. One referee so far.

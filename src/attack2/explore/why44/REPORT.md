<!-- Helper hand-back, saved verbatim by the coordinator. -->

Why (L,2,1) fails at 44: the exact list, and new counterexamples

### 1. Results

**Theorem W (the exact failing set; proved by me, not yet refereed; it uses finite computations, listed in §3).** For L ≥ 3, the spider (L,2,1) has **no** valid deal exactly when all of these hold:

* L ≡ 5, 14, 35 or 44 (mod 45),
* L ≢ 1 (mod 7),
* L ≢ 3, 5, 8 (mod 11),
* L ≢ 4, 9 (mod 13).

Put the other way, a deal exists iff L ≡ 0,1 (mod 3), or 1,2,3 (mod 5), or 1 (mod 7), or 2 (mod 9), or 3,5,8 (mod 11), or 4,9 (mod 13).

* The failing set is periodic with period 45045 and has 2112 elements per period. So it is **infinite**, with density 64/1365 ≈ 4.69%. Example: L = 44 + 45045k fails for every k.
* It agrees exactly with exhaustive enumeration of all deals for 3 ≤ L ≤ 1000: 44 failures, from 44, 59, 89, 125, … to 980, 989.
* It also agrees with an exhaustive search of spiral deals for L ≤ 20000: 901 failures in 830..20000.

**Why 44 fails.**
* 44 ≡ 2 (mod 3), 4 (mod 5), 2 (mod 7), 8 (mod 9), 0 (mod 11), 5 (mod 13).
* So L = 44 lies in none of the 12 residue classes that have explicit deals (§2).
* Every deal for L ≥ 33 is one of those spiral types. That completeness is proved for L ≥ 517 by the argument in §3, and by computer for 33 ≤ L ≤ 1000.
* At L = 44 itself, alternation and completeness are therefore machine-checked. I did not find a hand argument that works at m = 47.

**New counterexamples (Fails).**
* **(727,3,1) has no valid deal.** Two exhaustive programs agree: my `alldeals.cpp` (404,541,331 nodes) and referee VV's `dealsearch.cpp`. So do (772,3,1) and (1707,3,1) (alldeals).
* **727 is the smallest failure for legs (L,3,1).** Every L < 727 has a deal: exhaustive search for L ≤ 400, and checked explicit constructions for 96 ≤ L ≤ 2000. All three failures were predicted by the method below before they were run.
  * This contradicts nothing in the README, but replaces "no failures known for (L,3,1), L ≤ 480".
  * Conjecture S′ (four or more legs) is not touched.
* **(L,2,2): the failures for L ≤ 1500 are exactly 99, 159, 324, 549, 744, 879, 1074, 1269.**
  * Failures: exhaustive search for L ≤ 600, plus single exhaustive runs at 744, 879, 1074 and 1269. 549 was confirmed again with `dealsearch`.
  * All other L ≤ 1500 have deals (verified constructions).
  * The values 549 to 1269 are new; all were predicted before being run.

### 2. The picture: folding the line in half

* **Long leg = spiral.** For L ≥ 33 every deal of (L,2,1) has an alternating long leg (§3). It is then the spiral over the labels the short legs leave free.
* **Shadow of a hole.** By the Spiral Lemma, each of the three holes a, b, c casts a shadow, and the three shadows must equal the short-leg lengths {a, b, e}, where e = |c−b|.
* **Bounded-defect lemma (proved).** shadow(h) = |m − 2h| + δ, where:
  * δ = 1 + #(holes < h) − #(holes > f(h)) ∈ [−1, 3] for a low hole;
  * δ = #(holes > h) − #(holes < f(h)) ∈ [−2, 2] for a high hole;
  * a core hole has |2h − m| ≤ 5 and shadow ≤ 3.
  * Proof: count the spiral labels on each side of h and of its facing label. The proof never uses that there are three holes: with s holes in total, |δ| ≤ s.
* **The tent map.** Up to ±3, the shadow is "fold the line [0,m] at m/2 and stretch by 2": t ↦ T(t) = |1−2t|. A spiral deal is therefore a solution of {T(x), T(y), T(z)} = {x, y, |z−y|}, with (x,y,z) = (a,b,c)/m.
  * These are 96 linear systems (sign patterns × matchings). None is singular.
  * There are exactly 27 solutions (`leading21.py`), with denominators 1, 3, 5, 7, 9, 11, 13, 15, 21. They are cycles and near-cycles of the tent map.
* **One residue class per solution.** Putting back the integer corrections δ gives (a,b,c) = P·m + Q. Integrality forces one residue class per (P,Q).
* **The 22 exact types.** For L ≥ 33 exactly 22 (P,Q) types occur (`types21.py`, `typetable.py`). Each gives a valid deal for every L in its class from a small threshold, with no gaps. Twelve of them are enough for the theorem:

| class of L | m | leaf a | 2-leg 0→b→c | shadows (hole → its shadow) |
|---|---|---|---|---|
| ≡1 (3) [A] | 3q+1 | m−1 | 0→m→2q | README |
| ≡0 (3) [B] | 3q | m | 0→m−1→2q−1 | README |
| ≡1,3,2 (5) [C,D,E] | | | | README Thm 13.1 |
| ≡1 (7), L≥8 | 7p+4 | m (H, faces 0) | 0→3p+2→2p+1 | b: L, faces 4p+3, shadow p+1 = e; c: L, faces 5p+3, shadow 3p+2 = b |
| ≡2 (9) | 9p+5 | 5p+2 (H, faces 4p+1, shadow p+1 = e) | 0→7p+3→8p+4 | b: H, faces 2p+1, shadow 5p+2 = a; c: H, faces p+1, shadow 7p+3 = b |
| ≡3 (11) | 11p+6 | 9p+4 (H, faces 2p+1, shadow 7p+3 = b) | 0→7p+3→10p+5 | b: H, faces 4p+1, shadow 3p+2 = e; c: H, faces p+1, shadow 9p+4 = a |
| ≡5 (11) | 11p+8 | 3p+2 (L, faces 8p+7, shadow 5p+5 = b) | 0→5p+5→4p+4 | b: L, faces 6p+6, shadow p+1 = e; c: L, faces 7p+6, shadow 3p+2 = a |
| ≡8 (11), L≥8 | 11p | 5p+1 (L, faces 6p+2, shadow p+1 = e) | 0→3p→4p+1 | b: L, faces 8p+1, shadow 5p+1 = a; c: L, faces 7p+1, shadow 3p = b |
| ≡4 (13) | 13p+7 | 3p+2 (L, faces 10p+6, shadow 7p+4 = b) | 0→7p+4→8p+5 | b: H, faces 6p+3, shadow p+1 = e; c: H, faces 5p+3, shadow 3p+2 = a |
| ≡9 (13) | 13p+12 | 9p+9 (H, faces 4p+4, shadow 5p+5 = b) | 0→5p+5→2p+2 | b: L, faces 8p+8, shadow 3p+3 = e; c: L, faces 11p+11, shadow 9p+9 = a |

* **What the new rows are.** The mod 11 and mod 13 rows are 3-cycles: shadow(a) = b, shadow(b) = e, shadow(c) = a. The mod 9 row is a period-3 orbit of the tent map (1/9 → 7/9 → 5/9).
* **Worked check (mod 13 row, written out by hand).** X = [0,2p+1] ∪ [2p+3,5p+4] ∪ [5p+6,9p+8] ∪ [9p+10,13p+12], and |Lo| = ⌈(13p+10)/2⌉.
  * 5p+4 X-labels lie below 5p+5, and 5p+4 < |Lo|, so holes 2p+2 and 5p+5 are low.
  * 9p+7 X-labels lie below 9p+9, and 9p+7 > |Lo|, so hole 9p+9 is high. There is no core hole.
  * Hole 2p+2 has j = 2p+2 and faces the (2p+2)-th largest label, 11p+11. Shadow 9p+9.
  * Hole 5p+5 has j = 5p+4. The top block holds 4p+3 labels, so it faces 8p+8. Shadow 3p+3.
  * Hole 9p+9 has 4p+3 labels above it and faces x_{4p+3} = 4p+4. Shadow 5p+5.
  * The shadows {9p+9, 3p+3, 5p+5} are the lengths {a, e, b}.
  * Smallest case p = 0, m = 12: holes 2, 5, 9; spiral 0,12,1,11,3,10,4,8,6,7; lengths 12,11,10,8,7,6,4,2,1, missing exactly 9, 5, 3.
* **Status of the rows.** The other rows are the same count. All of them (sides, facing labels, shadows as affine functions of p) were machine-checked for p < 300, and the deals themselves by `spiral21` for every L ≤ 20000. Status: proved by me, each row written out; needs refereeing.

### 3. Proof that the list is complete

**(a) Alternation theorem (proved by hand for m ≥ 520, i.e. L ≥ 517; checked for 33 ≤ L ≤ 1000).** In every valid deal of (L,2,1) the long leg alternates. For L ≤ 32 it fails: 58 non-alternating deals exist (largest L = 32), all turning at window width D ≤ 7.

*Window lemma.* Let steps 1..k alternate, let W = [lo, hi] be the interval between p_{k−1} and p_k, and D = hi − lo.
* The earlier positions p_0..p_{k−2} lie outside W.
* Exactly s = #{ℓ ∈ S : ℓ > D} labels outside W are off the long leg. Here S = {a, b, e}.
* |lo + hi − m| ≤ 4.
* The off-leg labels outside W have distinct shadows, and these shadows are exactly S ∩ (D, m]. This is the generalised Spiral Lemma applied to {p_0..p_k}: the interior of W is the core, whose shadows are 1..D−1.

*First turn.* Suppose step k+1 is the first step that does not alternate, say from lo. Then:
* It lands on q = lo − d_{k+1}, which is a *free* label outside W. Let F be the set of free labels outside W, f = |F| = s − t, where t is the number of short labels outside W.
* The next step from q lands outside W again, because both q ± d_{k+2} < lo. So it lands in F.
* If the walk ends by step k+3, then D ≤ 5.

*Case D ≥ 12 (for every m).* Then f ≥ 2.
* f = 3 forces t = 0, so b and c are both inside W. Then e < D, so s ≤ 2, which is a contradiction.
* If step k+2 goes down, step k+3 needs a third free label. Contradiction.
* So the walk goes q → r = lo − g₁ → y (inside W) and then must go down to lo − g₁ + g₂. Going up would land above hi on a third free label.
* Since lo and lo−1 are used, this forces g₂ = 2 > g₁ = 1. Hence s = 2, t = 0, and S ∩ (D, m] = {a, b}, with a and b inside W.
* The shadow of r = lo−1 is exactly hi − r = D + 1, which must be a or b, both labels inside W. So lo ≤ D. Then q = lo − (D−1) ≥ 1 gives lo = D and q = 1.
* The shadow of q = 1 is p_1 − 1 < hi, so p_1 = hi and k = 2. But then labels 1..D−1 are all holes, so D − 1 ≤ 2. Contradiction.
* The mirror case (turning at hi) gives 5D < m + 11 and 3D ≥ m − 3, which is impossible for m ≥ 24.

*Case D ≤ 11 (needs m ≥ 520).*
* Every free label the walk visits after the turn lies within 3D of W, so its shadow is ≤ 5D+1 ≤ 56.
* Claim K: if m ≥ 8K + 40, neither a ≤ K nor b ≤ K. A small a or b sits far outside W, its shadow is ≈ m, and this forces four outside holes, or two shadows equal to a.
* So shadow(q) = e. A second free label would need a second small element of S, so the walk ends at q. Then D = 2, with exactly one short label inside W.
* Each of the three choices for that label forces a or b to be ≤ 65, against Claim K.

**(b) Classification of spiral deals (proved, with finite computation).**
* The bounded-defect lemma puts every spiral deal on one of 324 nonsingular linear systems, with a defect vector in a box. So (a,b,c) = P·m + Q for finitely many (P,Q).
* Whether a candidate is a deal depends only on the signs of affine forms in m. These are constant for m ≥ m* = 330 (`mstar.py`), and the largest |det| is 27. So each candidate's status is periodic beyond 330.
* `spiral21.cpp` is the exhaustive candidate search. It matches the all-deals enumeration exactly for L ≤ 829: the only differences are the 58 non-alternating deals at L ≤ 32.
* Run to L = 20000, it finds only the 22 types. The L with no spiral deal are exactly the predicted set (`check_types.py`).

**(c) Existence.** Section 2.

Together: Theorem W for all L ≥ 3.

### 4. Other leg patterns (same method, briefly)

* **(L,2,2).**
  * There are 172 tent-map solutions, with denominators up to 63 (`leadingT.py`).
  * The data for 91 ≤ L ≤ 535 gives 69 types, each verified for every L in its class up to 1500 (`verify_typesT.py`).
  * The L covered by no type are 99, 159, 324, 549, 744, 879, 1074, 1269, …. All of these were confirmed exhaustively.
  * Density of the uncovered set: 368640/49560797 ≈ 0.74%. Infinite if the type list is complete.
  * Status: Conjecture for the exact characterisation. It is unproved because the alternation proof uses a budget of three; here it is four. Non-alternating deals (last-step turns) occur up to L = 90.
* **(L,3,1).**
  * There are 111 tent-map solutions and 84 types from the data.
  * Predicted failures: 727, 772, 1707, 1882, … (density ≈ 0.16%). The first three were confirmed; 1882 was not run.
  * Non-alternating deals occur up to L = 95.
* **(L,3,2).**
  * There are 874 tent-map solutions, with denominators up to 189. 609 types were seen for 215 ≤ L ≤ 300.
  * Those types already give verified deals for every 215 ≤ L ≤ 3000. Exhaustive search finds no failure for L ≤ 420.
  * The classes they cover leave density 2.3·10⁻⁹ uncovered. The first uncovered L is 193,797,545, and more types can only shrink this.
  * Non-alternating deals occur up to L = 214, and a non-spiral deal at L = 284.
  * Conjecture: failures of (L,3,2), if any exist, are astronomically rare.
* **The trend.** Each extra short-leg edge adds a hole, which allows longer tent-map cycles, more residue classes and sparser failures. The first failure moves out: 44 → 99 → 727 → (≥ 10⁸?).

### 5. Dead ends

* **Invariants.** A parity or sum invariant does not exist in the useful sense. The obstruction is a covering-congruence phenomenon: L must avoid finitely many residue classes.
* **Denominators 3 and 5 alone** do not explain the failures. The mod 7, 9, 11 and 13 types are what thin the classes 5 and 14 (mod 15) down to the true list.
* **Hull inequality.** My first attempt at alternation used "holes in the hull ≥ missing lengths". It is too weak; the step-by-step free-label budget is what works.
* **Missing leading solutions.** Two tent-map solutions, (1/3, 1, 2/3) and (1/5, 3/5, 2/5), are never realised: the integer constants make a = e.
* **L = 44 by hand.** A purely hand proof for L = 44 is not achieved. Claim K needs m ≥ 520, so at m = 47 the alternation and the shadow equations are machine-checked.

### 6. Files

All in `/home/user/graceful/src/attack2/explore/why44/`. There are no binaries or logs; the binaries were compiled into the scratchpad.

* `alldeals.cpp`: all deals, deal-order DFS, any T. `alldeals L0 L1 2 1`
* `spiral21.cpp`: exhaustive spiral search for (L,2,1) via the linear systems. `spiral21 L0 L1 [print]`
* `spiral.py`: shadows, spiral walk, deal checks.
* `leading21.py`, `leadingT.py`: the tent-map solutions.
* `types21.py`, `typesT.py`: exact (P,Q) types from deal data.
* `typetable.py`: the 22 types, their thresholds and their facing/shadow formulas.
* `check_types.py`: spiral21 output against the 22 types and the predicted set.
* `mstar.py`: the stabilisation bound.
* `verify_typesT.py`, `cover22.py`, `density.py`, `density2.py`, `firstgap.py`: coverage, density and first uncovered L for (2,2), (3,1), (3,2).
* `results/fail_L_2_1.txt` (to 20000), `results/fail_L_2_2.txt`, `results/fail_L_3_1.txt`.

**For the README** (I did not edit it):
* §13 can replace "Not explained" with Theorem W.
* The (L,3,1) observation must change: 727 fails.
* "Proved" status for Theorem W and the alternation theorem needs two referees.

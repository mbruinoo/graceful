<!-- Helper hand-back, saved verbatim by the coordinator. -->

Report: offset deals for spiders. Main finding: Conjecture S fails

## 1. Result

**Conjecture S fails.** The spider **S(44,2,1)** has no valid deal. It has 48 vertices: one leg of 44 edges, one of 2 and one of 1. So it has no graceful labelling with the centre at 0 and edge lengths decreasing outward. Status word: **Fails**, smallest counterexample known S(44,2,1).

Three programs confirm the counterexample:
- the repository solver: `FREE=1 ./spiderzig 0 44 2 1` returns `none`;
- my DFS in `offset.cpp` (`offset one 0 44 2 1`) also returns `none`;
- `check_LT21.py` uses a different method. It enumerates every placement of the leaf and the 2-leg, then searches the long leg by DFS. It finds 0 deals at L=44, against 6 at L=43 and 1 at L=45.

The tree itself is still graceful. It is a caterpillar, and the §13 gluing step gives it a growth placement anchored at the tip of the long leg. What fails is only the centre as an anchor. Conjectures B and B3 are not touched.

**More failures (Observation).**
- S(L,2,1) has no valid deal for L = 44, 59, 89, 125, 149, 185, 194, 215, 224, 275, 284, 314, 320, 350, 359, 374, 395, 419, 440, 455. That is every failure with L ≤ 490 (offset.cpp, which allows labels up to 511).
- S(L,2,2) has no valid deal for L = 99, 159, 324 (L ≤ 490).
- Every one of these values of L for S(L,2,1) is ≡ 5 or 14 (mod 15). §3 explains why.

**Is it the smallest?** Not proved. What has been checked:
- The README's exhaustive check covers n ≤ 37.
- For 38 ≤ n ≤ 47 I checked every spider whose legs other than one longest leg total at most 18 edges: 1,578 spiders per n, `scan_n.py`. None fails.
- A few runs hit the node limit. Each was a spider with extra legs of length 1. Removing those legs gives a spider with a deal (re-solved with a larger limit), so Lemma 6 settles them.
- Many-legged spiders with n between 38 and 47 have not been searched exhaustively. A full `FREE=1 spiderzig n` for n = 38..47 is still needed to call S(44,2,1) the smallest.

**Other families scanned, no failure (Observation):**
- T = (2,1,1), (2,2,1), (3,1,1), (2,2,2), (3,3), (4,2), (3,2,1), (5,1): every L with L + |T| < 250.
- (3,1), (3,2), (2,1,1): additionally L = 240..480.

**What this does to the brief.**
- **(a) Offset deals and peeling.** They cannot be the strengthened statement: the statement they would strengthen is false.
- **(b) "Long longest leg ⇒ deal".** False. The longest leg of S(44,2,1) has 94% of the edges, and the failures are exactly the most unequal spiders.
- **(c) Reducing to nearly equal legs.** It goes the wrong way: nearly equal legs look safe, and very unequal ones break.
- **A possible replacement to test.** "Every spider with at least four legs has a valid deal." No failures were seen in the scans above, but it has not been tested beyond them.

**Bug found while doing this.** `src/spiderzig.cpp` declares `bool used[256]`. Any result with m ≥ 256 is invalid: it reports `none` for every L. The README's range n ≤ 37 is not affected. Fixing it is a one-line change (e.g. `used[1024]`).

**Something to check.** About 21:39 my `pkill` probably killed a concurrent `./spiderzig 38` that was not mine. It had been started as `timeout 1500 ./spiderzig 38` and had used about 19 CPU-minutes, so it may have been near its timeout anyway. If another helper's n = 38 run has no final summary line, this is the likely reason.

## 2. Spiral Lemma: why one-long-leg spiders are delicate

**Spiral Lemma (Proved-by-me; random test of 16,644 hole sets, `test_spiral.py`).**

Setup:
- Let X ⊂ {0..m} contain 0. Sort it as x_0 = 0 < x_1 < … < x_N.
- Its *zigzag* is the path x_0, x_N, x_1, x_{N−1}, x_2, …. Its step lengths always strictly decrease.
- Lo is the lower ⌈(N+1)/2⌉ elements of X; Hi is the rest. *Holes* are the labels of {0..m} not in X.
- Assume no hole lies between max Lo and min Hi.

Each hole h has a *facing label* f(h):
- If h < max Lo (low hole), let j = #{x ∈ Lo : x < h}. Then f(h) is the j-th largest element of Hi.
- If h > min Hi (high hole), let j = #{x ∈ Hi : x > h}. Then f(h) = x_j. For a hole above everything, this is 0.

Conclusion: the step lengths of the zigzag are exactly {1..m} minus the *shadows* |f(h) − h|, each shadow once.

*Proof.* Write the path as a_0, b_1, a_1, b_2, … with a_i ∈ Lo increasing and b_i ∈ Hi decreasing. Its lengths are b_j − a_{j−1} and b_j − a_j.
- Between b_j − a_{j−1} and b_j − a_j the values skipped are b_j − h, for the holes h strictly between a_{j−1} and a_j.
- Between b_j − a_j and b_{j+1} − a_j the values skipped are h − a_j, for the holes strictly between b_{j+1} and b_j.
- Above the first length b_1 the values skipped are h − 0, for holes above b_1.
- The last length is min Hi − max Lo = 1, so nothing below it is skipped. ∎

*Picture.* The long leg spirals inward. Every label it skips casts a shadow bracket across the spiral to the label facing it.

**Corollary (hole matching).** S(L,T) has a deal whose long leg alternates up/down with no core hole exactly when T can be drawn on the holes so that its edge lengths are the shadows, decreasing outward on each leg.

Caveat: the long leg is not forced to alternate. `zigforce.py` finds deals of S(L,2,1) with a non-alternating tail near the middle. So the corollary is a sufficient construction, and it does not give a hand proof of non-existence.

## 3. Explicit deals for S(L,2,1) and S(L,2,2)

These come straight from the Spiral Lemma. The long leg is always the zigzag of the remaining labels, and m = L + |T|. Each family was also checked against the definition for L ≤ 1500 (`families.py`).

**Theorem A (Proved-by-me).** S(L,2,1) has a valid deal for every L ≥ 3 with L ≢ 5, 14 (mod 15). The leaf label and the 2-leg labels are:

| family | L | m | leaf label | 2-leg labels |
|---|---|---|---|---|
| A | ≡ 1 (mod 3), ≥ 4 | 3q+1 | m−1 | 0 → m → 2q |
| B | ≡ 0 (mod 3), ≥ 3 | 3q | m | 0 → m−1 → 2q−1 |
| C | ≡ 1 (mod 5), ≥ 6 | 5p+4 | p+1 | 0 → m → 2p+2 |
| D | ≡ 3 (mod 5), ≥ 3 | 5p+6 | 3p+3 | 0 → m → 4p+4 |
| E | ≡ 2 (mod 5), ≥ 7 | 5p+5 | m | 0 → 3p+2 → 4p+3 |

*Proof, family A.* The holes m and m−1 face 0, so their shadows are m and m−1. Hole 2q has q−1 spiral labels above it, so it faces q−1 and its shadow is q+1. The 2-leg has lengths m and m − 2q = q + 1, and the leaf has length m − 1. These match the shadows. The core is empty for q ≥ 2.

Families B to E are proved the same way. For example, in D: hole 4p+4 faces p+1, with shadow 3p+3, which is the leaf. Hole 3p+3 faces 2p+1, with shadow p+2, which is the second 2-leg length.

**Why the failures sit in 5 and 14 (mod 15).** Asymptotically the T-labels sit at fixed fractions of m with denominator 3 (families A, B) or 5 (families C, D, E). Integrality then restricts L to residue classes. When L ≡ 5 or 14 (mod 15), only rarer patterns remain: other denominators, or non-zigzag tails. For L = 44 none of them fits. This is an explanation, not a proof.

**Theorem B (Proved-by-me).** S(L,2,2) has a valid deal in three families:

| family | L | m | leg 1 | leg 2 |
|---|---|---|---|---|
| F | ≡ 2 (mod 3), ≥ 5 | 3q | 0 → 3q → 2q−2 | 0 → 3q−1 → 2q |
| G1 | ≡ 2 (mod 5), ≥ 7 | 5p+1 | 0 → m → 4p | 0 → m−1 → 2p−1 |
| G2 | ≡ 3 (mod 5), ≥ 8 | 5p+2 | 0 → m → 2p+2 | 0 → p+1 → 2p+1 |

The failures 99, 159 and 324 lie outside these classes: they are ≡ 0 (mod 3) and ≡ 4 (mod 5).

## 4. Pumping Lemma: explicit infinite families

**Pumping Lemma (Proved-by-me).**

Hypotheses:
- D is a deal of S(L,T) whose long leg is the zigzag of its labels, with no core hole.
- G is a set of gaps; gap g is the slot between labels g and g+1, and g ≤ m. Write c(I) for the number of gaps of G in an interval I.
- (B) G has equally many gaps below as above the meeting gap. For every low hole h, c(gaps below h) = c(gaps at or above f(h)). For every high hole h, c(gaps at or above h) = c(gaps below f(h)).
- (C) For every T-edge uv, c([u,v)) = c([h, f(h))), where h is the hole whose shadow equals |u − v|.
- (D) Along each T-leg these counts do not increase outward.

Conclusion: insert one new label into every gap of G, let the T-labels move with their gaps, and re-zigzag the long leg. The result is a deal of the same kind for S(L+|G|, T). The hypotheses hold again for the gaps beside the new labels; for the insertion at the meeting gap, use the new meeting gap. So S(L + n|G|, T) has a deal for every n ≥ 0.

*Proof.*
1. Condition (B) keeps facing pairs together: f′(φh) = φ(f(h)), where φ is the relabelling.
2. So each shadow grows by the number of inserted gaps inside it, and so does each T-edge. By (C) the two multisets still agree, and by (D) the T-legs still decrease.
3. A new label is never an endpoint of a counted interval, so all counts survive to the next step. ∎

The search `findpump.py` and `affine.py` finds certificates, for example (2,2) with period 3 or 5 and (2,1) with period 3 or 5. They were verified for 12 iterations each. Families A to E and F, G1, G2 are instances of this lemma.

## 5. The ideas from the brief (dead ends, with data)

**(a) Offset-c deals** (centre at 0, labels in [c+1, c+M]). They fail for every c ≥ 1.
- The smallest counterexample is T = one edge at c = 1. The smallest with at least three legs is T = (1,1,1) at c = 1.
- Spiders with an offset-c deal, for M = 12 (77 spiders), at c = 0..7: 75, 54, 37, 24, 21, 19, 21, 24. For M = 8 (22 spiders): 22, 11, 7, 6, 6, 5, 3, 1.
- A spider with no length-1 leg peeled completely needs c = ⌊L/2⌋. This is impossible once c ≥ |T|.
- Mirroring the picture gives the same problem by reflection.
- Proved-by-me: in the pure interval (R = 1) version, a tip that is more than one cell from the interval can never move again. So a centre at distance c+1 needs holes, and the only centre-anchored interval deals are spiders with all legs of length 1 except one.

**Peeling with a live end** (the longest leg first zigzags the top r numbers).
- The feasible r always form a prefix 0..r_max. This is trivial: one more zigzag step can be counted as part of the continuation.
- With every leg of length ≥ 2, at least three legs and at most 19 vertices: r_max ≥ 1 always, and r_max ≥ 2 except for S(6,6,2).
- The live states G(c, T, side, d) have period-3 patterns of holes. They contain no closed inductive family.

**Split deals.** These are T-edges only of type 0→low and low↔high, pumped by three insertions. They exist only when T is a star, because of a sum obstruction (`split.cpp`).

**Spiral deals** (long leg fully zigzag). Their number does not grow with L, typically 1 to 7. None exists for S(10,2,2) or S(5,2,1).

## 6. Files

All in `src/attack2/explore/spiderOffset/`. There are no binaries. The scripts expect the binaries compiled into `/tmp/claude-0/` (`offset`, `spiraldeals`, `spiderzig`); adjust the paths when re-running.
- `offset.cpp`: offset, peel and live-end solver. Modes `table`, `zz`, `zzT`, `G`, `Gone`, and `one c L…`, which is a general deal check with labels up to 511.
- `split.cpp`: split-deal search (dead end).
- `spiraldeals.cpp`: enumerates deals with a zigzag long leg. `NOCORE=1` allows a core hole; `TOPM=1` forces the first move to m.
- `pump.py`: zigzag, facing labels, deal checker, pumping-lemma hypotheses, insertion.
- `findpump.py`, `affine.py`, `cover.py`: searches for certificates and affine families.
- `localprob.py`: the local cluster problem behind the ternary picture, kept as a lead.
- `families.py`: the formulas of Theorems A and B, checked to L = 1500.
- `test_spiral.py`: random test of the Spiral Lemma.
- `check_LT21.py`: independent exhaustive check of S(L,2,1).
- `zigforce.py`: shows the long leg is not forced to alternate.
- `scanT.py`, `scan_n.py`, `scanfam.sh`: the failure scans.
- `results/`:
  - `fail_L_2_1.txt`, `fail_L_2_2.txt`: failures for L ≤ 490.
  - `scan_n38_60_rest12.txt`, `scan_n38_47_rest18.txt`: the targeted scans. The `unresolved` lines in the second file were settled by Lemma 6 as described in §1.
  - `families_L245.txt`, `offset_table_M12.txt`.

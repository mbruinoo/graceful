<!-- Helper hand-back, saved verbatim by the coordinator. -->

Result: legs of length 4, every number of legs (explicit, written proof)

**Theorem (new, proved here; not refereed).** For every K ≥ 1, the spider with K legs of length 4 has a valid deal. There are two closed formulas, one for even K ≥ 4 and one for odd K ≥ 5. K = 1, 2, 3 are small explicit deals. Each formula has two linear families of legs plus three or four fixed "patch" legs. In the formulas below each leg is given by its numbers (largest first) and the labels it visits. The moves are the differences between consecutive labels.

**Even K = 2a+4 (a ≥ 0), m = 8a+16**
- A_u, u = 1..a: numbers 4a+9+u, 4a+7−u, 3a+5−u, 2u+1; labels 4a+9+u, 2u+2, 3a+7+u, 3a+6−u.
- B_v, v = 1..a+1: numbers 7a+14+v, 7a+13−v, 6a+11−v, 2v; labels 7a+14+v, 2v+1, 6a+12+v, 6a+12−v.
- T1: numbers 4a+9, 4a+7, 3a+5, 2a+3; labels 4a+9, 2, 3a+7, 5a+10.
- T2: numbers 7a+14, 7a+13, 6a+11, 3a+6; labels 7a+14, 1, 6a+12, 3a+6.
- T3 (a "halving" leg): numbers m, m/2, m/4, 1; labels m, m/2, m/4, m/4+1.

T1 and T2 are the legs A_0 and B_0 with only their last move changed.

**Odd K = 2a+5 (a ≥ 0), m = 8a+20**
- A_u, u = 1..a: numbers 7a+19+u, 7a+16−u, 6a+13−u, 2u+1; labels 7a+19+u, 2u+3, 6a+16+u, 6a+15−u.
- B_v, v = 1..a+1: numbers 4a+11+v, 4a+9−v, 3a+7−v, 2v; labels 4a+11+v, 2v+2, 3a+9+v, 3a+9−v.
- T1: numbers 7a+17, 7a+16, 6a+14, 6a+13; labels 7a+17, 1, 6a+15, 2.
- T2: numbers 7a+18, 3a+7, 2a+5, 2a+3; labels 7a+18, 4a+11, 2a+6, 3.
- T3: numbers 7a+19, 4a+10, 2a+4, 1; labels 7a+19, 3a+9, 5a+13, 5a+14.
- T4: numbers 8a+20, 6a+15, 4a+11, 4a+9; labels 8a+20, 2a+5, 6a+16, 2a+7.

**Small cases (found by search, each checked)**
- K = 1: the path, numbers 4, 3, 2, 1.
- K = 2: numbers [7,6,5,4] with labels 7,1,6,2; numbers [8,3,2,1] with labels 8,5,3,4.
- K = 3: numbers [10,9,8,6] with labels 10,1,9,3; numbers [11,5,4,2] with labels 11,6,2,4; numbers [12,7,3,1] with labels 12,5,8,7.

### Proof (window bookkeeping, in the style of Theorem 13)
In both formulas the A and B legs move up, down, up, down. Each move is checked by one line of algebra:
- Even case, A: (4a+9+u) − (4a+7−u) = 2u+2, then + (3a+5−u) = 3a+7+u, then − (2u+1) = 3a+6−u.
- Even case, B: the same three lines give 2v+1, then 6a+12+v, then 6a+12−v.
- The patch legs are four explicit moves each (for example T3: m − m/2 − m/4 + 1).

**Numbers, even case.** Collect the numbers by level.
- Level 1: [4a+9, 5a+9] (T1 together with the A legs), [7a+14, 8a+15] (T2 with B), and 8a+16 (T3).
- Level 2: [3a+7, 4a+7], [6a+12, 7a+13] and 4a+8.
- Level 3: [2a+5, 3a+5], [5a+10, 6a+11] and 2a+4.
- Level 4: the A legs take the odd numbers 3..2a+1 and the B legs the even numbers 2..2a+2, so together they fill [2, 2a+2]. The rest of level 4 is 2a+3, 3a+6 and 1.
- These pieces are consecutive and fill [1, 8a+16] exactly once.

**Labels, even case.**
- Level 2: the A legs give the even labels 4..2a+2 and the B legs the odd labels 3..2a+3; with T2 and T1 at 1 and 2 this fills [1, 2a+3]. T3 adds 4a+8.
- Level 3: [3a+7, 4a+7], [6a+12, 7a+13] and 2a+4.
- Level 4: [2a+5, 3a+6] and [5a+10, 6a+11].
- Level 1 is the same as the level-1 numbers. Together these fill [1, 8a+16] exactly once.

**Numbers decrease along each leg**, for example 3a+5−u > 2u+1 because u ≤ a, and 6a+11−v > 2v because v ≤ a+1.

**Odd case.** Same layout.
- Numbers: [1, 2a+3], [2a+4, 3a+6], [3a+7, 4a+8], 4a+9, 4a+10, 4a+11, [4a+12, 5a+12], [5a+13, 6a+12], 6a+13, 6a+14, [6a+15, 7a+16], [7a+17, 8a+20].
- Labels: 1, 2, 3, [4, 2a+5], 2a+6, [2a+7, 3a+8], 3a+9, [3a+10, 4a+10], 4a+11, [4a+12, 5a+12], 5a+13, [5a+14, 6a+14], [6a+15, 7a+16], [7a+17, 8a+20].
- Decrease holds because 6a+13−u > 2u+1 and 3a+7−v > 2v.

Since every label is used once and every leg's numbers decrease, the edge lengths decrease outward and this is a growth placement with the centre at 0. ∎

**Check ranges.**
- `rule4even.py` and `rule4odd.py` recompute everything from the definition: all a ≤ 3000, so every K from 4 to 6005.
- `xcheck4.py` runs both rules through the repository's own `check_deal` (`src/rules/equal/rule_equal.py`): every K from 4 to 3005.

**Status and context.** I did no literature search, as instructed. README §22 lists legs of length 4 (`S(J,3,1)`) as having stored placements for J = 4..11, 16, 17 and a conjectural family for J ≡ 0 (mod 16). This theorem closes that case. Equal-leg spiders are already Classical as graceful trees (Bahls–Lake–Wertheim); what is new here is the deal with the centre at 0, lengths decreasing outward.

### How the rule was found: fat deals (a general lemma, proved)
**Lemma (generalised fattening).** Split the K legs into groups; a group has k legs (k odd or even). At each level a group takes as its numbers a block N_j + d_j·[−(k−1)/2, (k−1)/2] with step d_j ∈ {1, 2}, and lands on labels P_j + e_j·[same set]. Suppose:
- the centres walk like a single leg: P_1 = N_1, d_1 = e_1, and P_j = P_{j−1} ± N_j;
- each step triple (e_{j−1}, d_j, e_j) has c = a+b, or c = |a−b|, or a = b = c (the last needs k odd; it uses the δ map of Theorem 13);
- one group's level-j block lies entirely below its level-(j−1) block;
- all number blocks tile [1, m], and all label blocks tile [1, m].

Then the spider has a valid deal. Leg i of a group follows q_j = q_{j−1} or −q_{j−1} or δ(q_{j−1}), and r_j = ±q_{j−1} or ±(δ(q) − q). Step-2 blocks let two groups interleave (odd and even cells), and this is what gets around the sum obstruction that kills every single-window construction.

The L = 4 theorem is this lemma with two groups of widths a and a+1, interleaved at level 4 (numbers) and level 2 (labels), plus 3 or 4 single legs. The shapes were found by CP-SAT at width about 20–100, then rebuilt for every width by `shape.py`. With the same tools, L = 3 gets one formula for every odd K ≥ 5: two groups of k legs plus one leg, K = 2k+1. L = 3 is already Proved in README §20, so this only shows the method.

### What I did not get
- **L = 5 and larger: no rule.**
  - Two groups of widths (100, 100) or (100, 101) with at most 5 single legs: the solver proved there is none.
  - At width 30 with 5–8 single legs, and three groups of about 20 with 2–3 single legs, every run was undecided within 200–300 s. The Monitor runs at width 100 with 6 single legs were also undecided.
  - A reason, by hand: with two groups the even-level label centres collide from L = 5 on, so more groups are needed.
- **L = 6:** widths (100, 101) with 3 or 5 single legs were undecided within 300 s; the rest of that batch was stopped before it ran.
- **All K for all L: not reached.**

### Dead ends (kept)
1. **Level-window deals** (the j-th numbers of all legs form one block of K numbers, signs free).
   - L = 4: they exist for every K = 4..20, 22, 24, 26, 28, 30 (Observation).
   - L = 2: none for K ≤ 12.
   - L = 3, 5, 6: they appear only for some K (examples: K = 3, L = 5; K = 6, L = 4).
   - The zigzag version (up, down, up, down) has none for L = 4, K = 4..16. This is the sum obstruction.
   - Generalised versions with offset t: for L = 3 they exist only when t ≡ (K−1)/2 (mod 2); for L = 4 almost every t works.
2. **Pure "alpha" zigzag deals** (odd-level labels above even-level ones) are impossible for odd L ≥ 3 and K ≥ 2. Proof: the tips' coordinates must sum to K(K−1)/2 + K(L−1)/2, but the largest tip is at least K(L+1)/2 − 1, which forces the other tips down to 0..K−2, and those are below the least possible tip (L−1)/2. For even L they need K ≤ L−1.
3. **One fat group plus single legs (with or without a stored sub-deal underneath)** gives only BLOCK/stacking; every other width tried had no solution (L = 2, 3, 4). Several equal fat groups over a stored sub-deal are just Theorem 13 with T a smaller spider: nothing new.
4. **Lengthening L → L+2 and adding legs K → K+2 by inserting cells**: each runs into the same sum obstruction (φ + γ = K + ψ forces K = 1).
5. **L = 4 with level-2 labels fixed to the odd numbers 1..2K−1** is solvable for K = 6 and every K = 8..20. The solutions stayed irregular (about 8–10 breaks), so no formula came out of this route.

### Files (all in /home/user/graceful/src/attack2/explore/spiderEq/)
- `rule4even.py`, `rule4odd.py`: the theorem's formulas and checks from the definition (`python3 rule4even.py 3000`, about 17 s).
- `xcheck4.py`: cross-check with the repository's `check_deal`.
- `apdeal.py`: expands a fat deal into an ordinary deal (the lemma) and checks it.
- `fatk.py`: CP-SAT search for fat deals at large width; prints the shape.
- `shape.py`: rebuilds a shape for every width and checks it.
- `shapes/`: the stored shapes `L4_even_k_k+1_3thin.json`, `L4_odd_k_k+1_4thin.json` and `L4_14_15_15_2.json` (a third L = 4 family, even D only, so even K).
- `apfat.py`, `fatsat.py`, `coarse.py`, `coarsesat.py`: earlier search versions (small widths, coarse layouts).
- `lvlsat.py`, `regsat.py`, `l4odd.py`, `l4b.py`: level-window searches.
- `batch.sh`, `scan2.sh`: drivers.

There are no binaries or logs in the folder (140 KB in total). Run logs went to /tmp and the scratchpad.

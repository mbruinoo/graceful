<!-- Helper hand-back, saved verbatim by the coordinator. -->

Mixed legs (lengths 2 and 3) below 2m+1: explicit families

Notation as in README §15 ("the coin bound"). A top block at offset `m` has `E` legs of length 2 and `O` legs of length 3, `k = E+O` legs. Its labels and its lengths are both exactly `m+1 … m+N`, where `N = 2E+3O`.
Write `c(m) = ⌈(2+√2)(2m+1)/4⌉`. By the coin bound, a block whose legs all have length at least 2 needs `k ≥ c(m)` (README, Proved).
All work is in **rank form**: rank = label − m, so the ranks run over `1 … N`. A difference of ranks equals the difference of the labels.

## 0. Results

1. **Theorem M1: family Rot3, `n` legs of each length**. Status: **Proved** in the sense of a complete written argument (§2). It is not yet refereed. The machine check covers 6,493 blocks, every `m ≤ 300` with every admissible `n`.
   - **Statement.** For every `m ≥ 1` and every `n` with `7n ≥ 6m+3` and `n ≤ m`, there is an explicit top block at offset `m` with `n` legs of length 2 and `n` legs of length 3.
   - **Sharpness.** For `E = O = n` the coin bound says exactly `7n ≥ 6m+3`. So for `n ≤ m`, a block with `n` legs of each length exists **if and only if** `7n ≥ 6m+3`.
   - **Corollary: mixed lengths stack below `2m+1` for every `m ≥ 3`.** Take `k = 2⌈(6m+3)/7⌉ ≤ 2m`. Then `k/(2m+1) → 6/7 ≈ 0.857`, against the bound `0.854`.
   - **Against `c(m)`.** The block has exactly `c(m)` legs at 44 offsets `m ≤ 300`: `3–6`, `10–13`, `17–19`, `24–26`, …, and the largest is `136`. For `m ≤ 300` it is never more than 3 above `c(m)`. The gap grows like about `0.007·m`.
   - **Spider corollary.** A top block sits on any deal on `m` edges (README, Conjecture TB paragraph). So if a spider on `m` edges has a valid deal, adding `n` legs of length 2 and `n` legs of length 3 gives a spider with a valid deal, for every `⌈(6m+3)/7⌉ ≤ n ≤ m`.
2. **Theorem M2: the lift**. Status: **Proved**, written argument in §3. Not yet refereed.
   - **Frame Φ.** Call a block *in frame Φ* if three things hold:
     - the first labels are the top `k` ranks;
     - the tips of the length-3 legs are the next `O` ranks;
     - every valley has rank `≤ k − m`.
   - **Statement.** From any block in frame Φ at `(m', E', O')`, put `R' = E'+2O'`. An explicit construction gives a block in frame Φ at `(m, E, O) = (2R'+m'−1, E'+2R'−1, O'+R'+m')`.
   - The construction adds one doubling rotation and two interleaved reversal combs. It keeps `E − m` unchanged.
3. **Theorem M3: blocks with exactly `c(m)` legs on infinite sequences**. Status: **Proved**: M2 plus the induction in §4, starting from stored base blocks that are each checked by program.
   - **The rule.** If a block in frame Φ has `k = c(m)` legs and `E − m ∈ {0,1,2}`, then every block on its lift orbit also has exactly `c(m)` legs.
   - **Four orbits from tiny bases:**
     - `m = 3, 20, 119, 696, 4059, …`: the Pell ladders, `m(m+1) = 2O(O−1)`. The base is one leg `(3,1,2)` at offset 0.
     - `m = 8, 49, 288, 1681, …`
     - `m = 13, 78, 457, 2666, …`
     - `m = 18, 107, 626, 3651, …`
   - **Consequence.** At these offsets, `c(m)` is exactly the least number of legs of any top block with all legs of length at least 2. The lower bound is the coin bound.
   - **Larger catalogue.** Add the frame-Φ blocks stored for every `3 ≤ m ≤ 40` (item 4). The explicit families (Rot3 and the lift orbits) then reach `c(m)` at 77 offsets `m ≤ 300` and 154 offsets `m ≤ 20000`.
4. **Observations.**
   - **Frame Φ at `c(m)`.** For every `3 ≤ m ≤ 40`, CP-SAT finds a block in frame Φ with `c(m)` legs and `E − m ≤ 2`, each in under 2 s. Every one was re-checked from the definition (`framescan_opt.out`). So the conjecture "the integer form of the coin bound is attained for every `m`" holds for `m ≤ 40`, and always by a frame-Φ block.
   - **The choice `E = m` is always optimal.** `E = m` with `O = O_m`, the least `O` with `2O(O−1) ≥ m(m+1)`, gives exactly `c(m)` legs for all `3 ≤ m ≤ 200000`.
   - **The integer form equals `c(m)`.** For legs of lengths 2 and 3, the integer form of the coin bound equals `c(m)` for all `3 ≤ m ≤ 1200` (`emcheck.py`).
5. **Still open (Conjecture, as before).** A block with `c(m)` legs for **every** `m`. The explicit families cover infinitely many `m`, not all of them. §5 says what blocks the obvious routes.

Novelty: not searched (no web access in this run). The tools used are the doubling rotation `x ↦ 2x mod p` (Skolem-type) and the sum permutations `CP(h,0)` and `CP(h,1)` of README §15.

## 1. How it was found

- **Ladder solutions with a smoothness objective.** I ran `ladrank.py`: the ladder structure in rank form, with an objective that rewards consecutive steps of ±1 or ±2. The ladder case `m = 10, E = O = 9` came out as three doubling rotations. Imposing the rotation on the valley→tip matching at `m = 24` gave a clean three-rotation block (`rot.py`). Generalising its sizes gave Rot3.
- **Where the slack goes.** At `7n > 6m+3` the coin bound has slack. It is absorbed by moving the valleys *inside* the rotation domain `[1,p]`, which the rotation does not see. The valleys must sit at a shift of the sum set of a permutation. The coin bound turned out to be exactly the condition that a compact sum set fits.
- **Pell ladder.** The ladder at `m = 20, (E,O) = (20,15)` decomposed into:
  - a rotation;
  - a reversal comb that interleaves the valley→tip comb;
  - a "patch" of 6 points that is the whole `m = 3` block.

  That gave the lift, first as a recursion on permutations (`pell.py`), then for general frame-Φ blocks (`lift.py`).

## 2. Theorem M1 (Rot3): construction and proof

Fix `m ≥ 1` and `n` with `7n ≥ 6m+3` and `n ≤ m`. Put

    p = 4n − 2m − 1,   q = 2n − p = 2m + 1 − 2n,   μ = 4n − 3m − 1.

Then `p` and `q` are odd. `q ≥ 1` because `n ≤ m`. `p ≥ 1` because `7n ≥ 6m+3` gives `n ≥ (2m+1)/3`.

**Lemma R (doubling rotation).** Let `p` be odd. Let `d_p(x)` be `2x mod p`, taken in `[1,p]`. Then `d_p` is a permutation of `[1,p]`, and `d_p(x) − x` takes each value of `[−(p−1)/2, (p−1)/2]` exactly once.
*Proof.*
- For `x ≤ (p−1)/2`: `d_p(x) = 2x`, which is even, and the difference is `x ∈ [1,(p−1)/2]`.
- For `x ≥ (p+1)/2`: `d_p(x) = 2x−p`, which is odd, and the difference is `x−p ∈ [−(p−1)/2, 0]`. ∎

**Lemma S (a compact sum set).** For every `n ≥ 1` there is a permutation `π` of `[1,n]` whose sums `i+π(i)` are distinct and lie in `[s₋, s₊]`, where `s₊ = ⌊3n/2⌋+1` and `s₋ = (n+3)/2` (`n` odd) or `n/2+1` (`n` even).
- `n = 2h+1`: the rotation `π(i) = i+h+1` for `i ≤ h` and `π(i) = i−h` otherwise. Its sums are exactly `[h+2, 3h+2]`. This is `CP(h,0)`.
- `n = 2h`: the explicit five-piece solution of `CP(h,1)`. Its sums are `[h+1, 3h+1] ∖ {2h+1}`. It is in README §15 and `topblock3/REPORT.md` ("s=1, h even / h odd"), Proved there.
- Re-checked here for every `n < 200`. ∎

**The block, in ranks.** The label is `m + rank`.

| part | ranks | role |
|---|---|---|
| `V = {v_i = i + π(i) + μ − n − 1 : i = 1..n}` | inside `[1,p]` | valleys of the length-3 legs |
| `[1,p] ∖ V` | `p − n` ranks | tips of length-2 legs |
| `[p+1, 2n]` | `q` ranks | tips of length-2 legs |
| `[2n+1, 3n]` | `n` ranks | tips of the length-3 legs, `2n+i` for valley `v_i` |
| `[3n+1, 5n]` | `2n` ranks | first labels |

First labels are assigned as follows:
- a source `x ∈ [1,p]` gets `ρ(x) = 5n − p + d_p(x)`;
- a source `x = p + y` with `y ∈ [1,q]` gets `ρ₃(x) = 3n + d_q(y)`.

The legs are `(ρ(v_i), v_i, 2n+i)`, then `(ρ(x), x)` for `x ∈ [1,p] ∖ V`, then `(ρ₃(x), x)` for `x ∈ [p+1, 2n]`.

**Proof.**
1. **`V ⊆ [1,p]`.** The sums of `π` are distinct, so the `v_i` are distinct.
   - *Lower end.* `min v ≥ s₋ + μ − n − 1 ≥ 1` is equivalent to `s₋ ≥ 3m+3−3n`. For `n` odd this reads `7n ≥ 6m+3`. For `n` even it reads `7n ≥ 6m+4`, which is the same condition because `7n` is even.
   - *Upper end.* `max v ≤ s₊ + μ − n − 1 ≤ p` is equivalent to `s₊ ≤ m+n+1`. This holds since `n ≤ 2m`.
2. **Labels.**
   - `ρ` maps `[1,p]` onto `[5n−p+1, 5n]`, and `ρ₃` maps `[p+1,2n]` onto `[3n+1, 3n+q] = [3n+1, 5n−p]`. Both facts follow from Lemma R.
   - So the first labels are exactly `[3n+1, 5n]`. The sources are `[1,2n]` and the tips are `[2n+1,3n]`.
   - Every rank in `[1,5n]` is used exactly once.
3. **Lengths.** The first lengths are the first labels, which are the ranks `[3n+1,5n]`. The other lengths are these differences:
   - **(a)** `ρ(x) − x` over all of `[1,p]`. This covers the second edges of the length-3 legs and the length-2 legs with tip in `[1,p]`. By Lemma R these values are `(5n−p) ± (p−1)/2`, that is `[3m−n+2, 3n+m]` (using `(p+1)/2 = 2n−m`).
   - **(b)** `ρ₃(x) − x` over `[p+1,2n]`. These are `(3n−p) ± (q−1)/2`, that is `[m+1, 3m+1−2n]` (using `4n − p + 1 = 2m+2`).
   - **(c)** `(2n+i) − v_i = 3n+1−μ−π(i)`. As `π` runs over `[1,n]`, these are exactly `[2n+1−μ, 3n−μ] = [3m−2n+2, 3m−n+1]`.
   - (b), (c) and (a) are consecutive intervals. Their union is `[m+1, m+3n]`.
   - Together with the first lengths, the lengths are exactly the ranks `m+1 … m+5n`. In labels this is what was required.
4. **Lengths decrease along each leg.**
   - A length-3 leg has lengths `A, A−v, t−v`, where `A` is its first label, `v` its valley and `t` its tip. `A > A−v` holds. `A−v > t−v` holds because `A ≥ 5n−p+1 = n+2m+2 > 3n ≥ t`, using `n ≤ m`.
   - A length-2 leg has lengths `A, A−x`, and `A > A−x`. ∎

**Sharpness.** With `E = O = n` the coin bound reads `2m·3n ≤ (2n−1)·3n + n²`, which is `7n ≥ 6m+3`. At equality, `7n = 6m+3`, the block is a ladder: `V = [1,n]`, `μ = (n+1)/2`.

*Checked.* `family.py` builds the block and checks it from the definition for every `m ≤ 300` and every admissible `n`: 6,493 blocks, no failure. The independent checker `check_block` from `topL/sat.py` agrees on all of them. `draw.py` draws one block (`rot3_m11_n10.svg`, well-formed XML; I could not render it in this container):
- above the rank line, the two rotations (blue and green);
- below it, the valley→tip matching.

## 3. Theorem M2 (the lift): construction and proof

**Frame Φ (rank form).** Let `R = E + 2O`. The block is in frame Φ when:
- the first labels are `[R+1, R+k]`;
- the tips of the length-3 legs are `[k+1, R]`;
- every valley lies in `[1, k−m]`.

The *sources* are `[1,k]`: the valleys and the tips of the length-2 legs. Write `σ(x)` for the first label of source `x`, and `t(v)` for the tip of valley `v`. Because `|V| = O ≤ k−m`, the frame forces `E ≥ m`.

**Construction.** Start from a block `B'` at `(m', k', O')`, `R' = k'+O'`. Put

    m = 2R'+m'−1,  p = 2R'−1,  c = R'+m',  k = k'+p+c,  O = O'+c,  R = k+O.

- **Inner part.** For `x ≤ k'`: `σ(x) = σ'(x) + (R−R')`. For each inner valley `v`: `t(v) = t'(v) + (R−R')`.
- **Rotation.** For `y ∈ [1,p]`: `σ(k'+y) = R + k − p + d_p(y)`.
- **Reversal.** For `j ∈ [1,c]`: `σ(k'+p+j) = R + k' + c + 1 − j`.
- **New valleys.** `a+1 … a+c` with `a = k' − m'`. Valley `a+i` gets tip `t(a+i) = k + c + 1 − i`.

**Proof.**
1. **First labels.** The three source blocks have images `[R+1, R+k']`, `[R+k−p+1, R+k]` (by Lemma R) and `[R+k'+1, R+k'+c]`. These tile `[R+1, R+k]`.
2. **New valleys are free sources.** The new valleys `[k'−m'+1, k'−m'+c]` avoid the inner valleys, since those lie in `[1, k'−m']` by the frame. The top `m'` inner sources become valleys. They were tips of length-2 legs inside `B'`, which is allowed: roles inside `[1,k]` are free, because the first-label map does not depend on them.
3. **Tips.** The inner tips go to `[R−O'+1, R]` and the new tips to `[k+1, k+c] = [k+1, R−O']`.
4. **Differences.**
   - *Inner:* the inner differences shifted by `R−R' = p+2c`. That is `[m'+1+p+2c, m'+R] = [m+2c+1, m'+R]`.
   - *Rotation:* `(R+c) ± (p−1)/2 = [R+m'+1, R+m]`, using `R+c+(p−1)/2 = R+m`.
   - *Reversal:* `σ(k'+p+j) − (k'+p+j) = (R−p) + c + 1 − 2j`. Since `R−p = R'+2c`, this is the comb `{m+2, m+4, …, m+2c}`.
   - *New valleys:* `(k+c+1−i) − (a+i) = (k−a) + c + 1 − 2i`, with `k − a = m + c`. This is the comb `{m+1, m+3, …, m+2c−1}`.
   - The two combs fill `[m+1, m+2c]`. With the inner block and the rotation, the non-first lengths are exactly `[m+1, m+R]`.
5. **Lengths decrease.** Every first label is above every tip, as in §2.
6. **The frame is kept.**
   - All valleys are `≤ a + c = k − m`.
   - `E − m = (E' + p) − m = E' − m'`. ∎

`lift.py` implements this, and `orbits.py` and `catalog.py` check every lifted block from the definition. `pell.py` is the same recursion written for the permutation of first labels alone (the Pell case): `Q(w,u) → Q(3w+4u+3, 2w+3u+2)`. Here `Q(w,u)` is a permutation of `[1, w+u+1]` with differences `[0,w] ∪ {−2, …, −2u}`. That recursion preserves `w(w+1) − 2u(u+1)`.

## 4. Theorem M3: the lift keeps "exactly `c(m)` legs"

Put `X = 4k − 4m − 2`, `Y = 2m+1`, `v₀ = E − m` and `D = X² − 2Y²`.

- **Lower bound.** The coin bound for legs of length at least 2 is `X ≥ √2·Y`. So `k ≥ c(m)`.
- **When `k = c(m)`.** For `X ≥ 4`, `k = c(m)` holds exactly when `(X−4)² < 2Y²`, that is when `D < 8X − 16`.
- **The lift on `(X, Y)`.** A direct computation (also checked on 1000 random triples) gives `X ↦ 3X+4Y−4v₀`, `Y ↦ 2X+3Y−4v₀` and `D ↦ D + 4v₀(2X+4Y) − 16v₀²`.
- **The step.** Hence

      D' − 8X' + 16 = (D − 8X + 16) + (v₀−2)(8X + 16Y − 16v₀).

  For `v₀ ≤ 2` the last term is `≤ 0`, because `8X + 16Y ≥ 16v₀`. So `D < 8X − 16` passes from a block to its lift. ∎

**Bases.**
- **Four orbits, small stored bases.** All checked from the definition and for the frame in `orbits.py`:

  | base `(m', E', O')` | legs (labels) | first lifted block with exactly `c(m)` legs |
  |---|---|---|
  | `(0,0,1)` | `(3,1,2)` | `(3,3,3)` |
  | `(1,2,1)` | `(6,2) (8,3,5) (7,4)` | `(8,9,6)` |
  | `(2,4,1)` | `(9,3) (12,4) (10,5,8) (13,6) (11,7)` | `(13,15,9)` |
  | `(3,4,2)` | `(12,4,11) (15,5,10) (17,6) (16,7) (14,8) (13,9)` | itself |

  These give the four sequences in §0, checked by program up to `m ≈ 10⁵`.
- **The `3 ≤ m ≤ 40` catalogue.** `catalog.py` adds the frame-Φ blocks with `c(m)` legs and `v₀ ≤ 2` found by CP-SAT for every `3 ≤ m ≤ 40`, stored in `framescan_opt.out`. It lifts each of the 41 bases while `m ≤ 20000`: 144 lifted blocks, every one checked and every one with exactly `c(m)` legs.
- **Which `v₀` the bases use.** `v₀ = 0` occurs only at `m = 3, 20`. Every other `m ≤ 40` uses `v₀ ∈ {1,2}`.

## 5. Dead ends and what blocks the general case

- **Interval designs are rigid.** Suppose the first-label map is a union of doubling rotations on intervals, and the valley→tip differences form one interval (the S-window of §2). Then each design imposes one linear relation on `(m,E,O)`: the tiling equations outnumber the free sizes by one.
  - With two rotations, the hole between their difference intervals always has size `k/2`. That forces `E = O`, which is Rot3.
  - `design_scan.py` searched up to 4 rotation pieces with one hole, and found nothing with `E ≠ O`.
- **More holes.**
  - `design3.py` allows up to 5 pieces and 2 holes, each hole served by its own S-window. It finds a block with `c(m)` legs for every `m ≤ 40` except 14, 20, 21, 27, 28, 34, 35, 36. The designs change from one `m` to the next, and I found no uniform rule.
  - With 2 pieces and 3 holes (`design4.py`) only `E ≈ O` appears.
- **Three-piece family ACB (`acb.py`, `k = 3c`).** It works at the optimum only for `m = 8`.
- **Rotation plus reversal on two pieces (`design2.py`).** The reversal comb starts at `O+1`, so the design needs `O ≥ m`. It reaches `c(m)` only for small `m` (up to 15).
- **Descent to bases.** Inverting the lift from `(m, m, O_m)` always stops at a small base. The bases form an infinite two-parameter set (`w` small, `u ≥ 3w/4`), and the frame-Φ problem there is mostly infeasible. In `basesolve_0_3.out`, CP-SAT proves infeasibility for 170 parameter sets with `m' ≤ 3`; only the six bases `(0,0,1) (1,2,1) (2,4,1) (3,3,3) (3,4,2) (3,6,1)` exist. So finitely many bases plus the lift reach only sparse sequences: the lift multiplies `m` by about `3+2√2`.
- **Absorbing the slack with one defect.** Moving one element of the valley comb does not work in general. The slack `Δ/2` can be as large as about `2O`, which is outside the window that the next lift level can carry.
- **What would finish the problem.** An explicit frame-Φ block with `c(m)` legs and `E − m ≤ 2` for every `m`. CP-SAT finds one in under 2 s for every `m ≤ 40`, so the structure is easy for a solver, but I found no formula. The natural next step is the smoothness objective of §1 run *inside* frame Φ, looking for rotation and comb pieces with a patch, as the `cpsum` "slide" did for `CP(h,s)`.

## 6. Files (all in `/home/user/graceful/src/attack2/explore/mix23/`)

**Families and checks**
- `family.py`: Rot3 (Theorem M1), with the independent checker. `python3 family.py 300` checks all 6,493 blocks.
- `draw.py` → `rot3_m11_n10.svg`: picture of one Rot3 block.
- `lift.py`: the lift (Theorem M2), plus the frame test and conversion helpers.
- `orbits.py`: the four small-base orbits, checked up to `m ≈ 10⁵`.
- `catalog.py`: lifts of all 41 stored bases (`m ≤ 20000`) and the coverage counts.
- `pell.py`: the Pell recursion in permutation form.

**Bounds**
- `emcheck.py`: the exact integer test for `c(m)`, the `E = m` observation (`m ≤ 200000`), and the integer coin bound for legs of lengths 2 and 3 (`m ≤ 1200`).

**Solver models**
- `sat.py`: a copy of `topL/sat.py`.
- `ladrank.py`, `rot.py`, `zig.py`: CP-SAT models with the smoothness objective.
- `framesat.py`: CP-SAT model for frame Φ.
- `framescan_opt.py` → `framescan_opt.out`: frame-Φ blocks with `c(m)` legs, `m ≤ 40`.
- `basesolve.py` → `basesolve_0_3.out`, `basesolve_4_8.out`, `bases_0_3.json`, `bases_4_8.json`: frame-Φ feasibility for small parameters.

**Design scans (the dead ends of §5)**
- `design_scan.py`, `design2.py`, `design3.py`, `design4.py`, `acb.py`, `frame_scan.py`.
- Drivers: `run2.py`, `run2b.py` (→ `run2b.out`), `run3.py`, `run4.py`.
- `basescan.py`.
- `m17lad.out`: one ladder block at `m = 17`.

Nothing was committed. The folder has no `__pycache__` and no binaries.


## Corrections after refereeing (coordinator, 7 Dec 2026)

Referees AH (opus) and AI (sonnet) found no gap in M1 or M2, and the same small gap in M3, repaired the same way.
* M1: the hypotheses force m ≥ 3; state it so. In §2 step 3 the first lengths are the integers m+3n+1 … m+5n (label = m + rank); only differences are the same in ranks and labels. "holds since n ≤ 2m" should read "since ⌊n/2⌋ ≤ m".
* M2 step 2: the new valleys lie in [k'−m'+1, k'+R'] and k'+R' ≤ k'+p because p = 2R'−1 ≥ R'; the inner sources among them were tips of length-2 legs, keep their first label and second length, and gain a third edge. The shift R−R' applies to tips, not to valleys.
* M3: the rule needs m ≥ 1 (then X ≥ 4; the equivalence "k = c(m) iff D < 8X−16" fails only at (m,k) = (0,1)). Orbit A starts its induction at (3,3,3), checked directly (D = 2 < 64); the m = 0 leg (2,1) lifts to (1,2,1). The stated sequences are unaffected.
* §0 item 3: the counts 77 (m ≤ 300) and 154 (m ≤ 20000) are lifted offsets plus Rot3 offsets; they do not include the 38 stored blocks for 3 ≤ m ≤ 40 themselves (with them AI counts 107 for m ≤ 300).

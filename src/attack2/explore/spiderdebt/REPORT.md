<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Spider debt: report (helper `spiderdebt`, 6 Dec 2026). Nothing committed or refereed. Only `src/attack2/explore/spiderdebt/` was touched.

### Main findings
1. **The ⌊k/3⌋ conjecture Fails at k = 18.** The spider with 18 legs of length 2 (n = 37) has a growth placement with max birth debt **5**, but ⌊18/3⌋ = 6. Here is the build, as parent–child brackets in placement order. Lengths run 36, 35, …, 1; c/C/t mark centre→mid, mid→centre and mid→tip.
   `t0-36 C0-35 c35-1 c35-2 c35-3 c35-4 c35-5 c35-6 t2-30 t1-28 c35-9 t9-34 c35-11 t4-27 c35-13 c35-14 c35-15 t13-32 c35-17 c35-18 c35-19 c35-20 c35-21 t20-33 t19-31 t15-26 t6-16 t3-12 t17-25 t14-7 c35-29 t29-24 t18-22 t5-8 t21-23 t11-10`
   - The centre is at 35 (reflect to put it at 1). It was checked from the definitions by my own `check.py`, which tests the tree shape, gracefulness, longest-first order, one new foot per bracket, and the debt.
   - The value 5 is exact. Debt ≤ 4 is impossible, shown independently by my `sd.cpp` and by the dogears helper's `mindebt.cpp` (run on this one tree, `md18.txt`).
2. **Debt grows at least linearly** (argument written below, not refereed). Every growth placement with max debt D satisfies **k ≤ 4D + 3 + √(8k(D+2))**.
   - So D ≥ k/16 for every k ≥ 226, and D ≥ ((2−√3)/4 − o(1))·k ≈ 0.067k.
   - In particular debt → ∞ for this family.
   - The gap to the data (about k/3) is a factor of about 5.

### Observations (exhaustive search, `sd.cpp`)
| k | 3–5 | 6–8 | 9–11 | 12–14 | 15–17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|
| least max debt | 1 | 2 | 3 | 4 | 5 | **5** | ≥ 6 | ≥ 6 |

- k = 3..17 equal ⌊k/3⌋. Of these, k = 13, 15, 16, 17 are new.
- k = 19: debt 4 and 5 are impossible (28 s and 422 s). A search for a debt-6 build was stopped after about 10 minutes without an answer.
- k = 20: debt 5 is impossible (549 s). The debt-6 search was stopped after about 5 minutes.
- So k = 19 and 20 may well still be ⌊k/3⌋ = 6. **Revised Conjecture:** debt is ⌊k/3⌋ with sporadic exceptions such as k = 18, and is Θ(k).
- Cross-checks: `sd.cpp` agrees with `mindebt.cpp` for k = 3..12 and 14, and with `coord_debt.py` for k ≤ 7. Every reported build was re-verified by `check.py`.
- Where the centre sits (`ALL=1`, k = 6..12, debt ⌊k/3⌋): the only possible centre labels are 0, 1, m−1, m. For k ≡ 2 (mod 3) only 1 or m−1 works.

### The lower bound, step by step
Labels are 0..m with m = 2k. "Step L" is when the bracket of length L is placed. After step L exactly L−1 labels are unused. Assume max debt ≤ D.

1. **Few unused labels outside.** Let step L place the bracket {p, y}, with p already used and y new. At most D used labels lie strictly between p and y, and there are L−1 cells between them. So at most D unused labels lie outside the bracket.
2. **Monotone sides.** For a used label z, let left(z) be the number of unused labels below z, and right(z) the number above. Both only fall as the build goes on.
   - If z is the parent and the child is z+L, then left(z) ≤ D from then on.
   - A child born on the right of its parent has right ≤ D from then on (and mirror-wise on the left).
3. **The centre works in one direction.** Suppose the centre c is parent toward the right at step L₁ and toward the left at step L₂. After the later of the two steps, left(c) ≤ D and right(c) ≤ D. These add up to the number of unused labels, L−1, so min(L₁, L₂) ≤ 2D+1. Hence all centre brackets of length ≥ 2D+2 point the same way. Reflect so that this is to the right.
4. **The set A.** Let A be the set of steps L ≥ 2D+2 at which the centre is parent. The centre is parent of at least k−1 brackets, so |A| ≥ k−2D−2. For L ∈ A, the mid x_L = c+L is born on the right, so right(x_L) ≤ D from then on. Its tip is placed later, at some step ℓ_L < L.
5. **Long tips go left.** If the tip went right, then left(x_L) ≤ D as well, which forces ℓ_L ≤ 2D+1. Let A′ be the steps L ∈ A with ℓ_L ≥ 2D+2. Then n := |A′| ≥ k−4D−3, and for these the tip is at c + r_L, where r_L = L − ℓ_L > 0.
   - The values ℓ_L are distinct (distinct steps).
   - The values r_L are distinct (distinct tips).
6. **(P) Few centre steps just below L.** Let s_L = min(r_L, ℓ_L). At step ℓ_L the bracket {c+r_L, c+L} holds at most D used labels. Every mid c+L′ with L′ ∈ A and L′ > ℓ_L is already used. So #(A ∩ (L−s_L, L)) ≤ D.
7. **Covering.** Any integer τ lies in at most D+1 of the intervals (L−s_L, L) with L ∈ A′.
   - Suppose these intervals belong to L₁ < … < L_j.
   - The largest interval, (L_j − s, L_j), contains τ. So it contains L₁, …, L_{j−1}, which all lie in A.
   - By (P), j−1 ≤ D.
8. **Counting.** The intervals lie inside (0, 2k), which has 2k−1 integers. So Σ_{A′}(s_L − 1) ≤ (D+1)(2k−1).
   - Since the r's are distinct and the ℓ's are distinct, at most 2x of the s-values are ≤ x. So Σ s_L ≥ n²/4.
   - Hence n²/4 − n ≤ (D+1)(2k−1), with n ≥ k−4D−3.
   - If n < 4, then D > (k−7)/4, which is already stronger. Otherwise the left side increases with n, which gives k ≤ 4D+3+√(8k(D+2)).

Every step was checked by program: `lemmas.py` runs it on all growth placements for k = 3, 4, 5 (72 / 672 / 7,680 builds, with each build's own D), and `lemmas_build.py` on the optimal builds for k = 13..18. There were no failures. At these sizes the final inequality is still weak (it gives D ≥ 1 at k = 18); the bound only bites for large k.

Where the gap to k/3 comes from:
- the 4D+3 legs thrown away in steps 3 and 5;
- the crude bound Σ s ≥ n²/4;
- step 7 not using the centre-bracket debt (the count of tips with r < L < ℓ), which I did not manage to bring in.

### Upper bound: no formula found
The goal was an explicit build with debt ⌊k/3⌋ for every k. I did not find one, so no build was checked to k = 300.

What I found on the way:
- **A centre-0 reformulation (checked by program, k = 6..15).** Put mids at labels M and tips at T. Then the tip lengths are exactly the set T, and the build order is forced by the lengths. The debt of the centre bracket at mid L equals the number of tips below L that were placed before step L.
- **A pattern for k = 3D.** With centre 0, tips at {1..2D} ∪ {3D+1, 3D+3, …, 5D−1} and mids on the remaining labels, debt D is achievable for D = 2, 3, 4, 5. There are 4, 10, 26 and 128 such builds (`enum0.py`), but none of them follows one pairing rule across D.

Dead ends:
- Three arithmetic-progression classes of legs: `apsearch.py` finds no graceful cover at all at D = 6, 7, even with slack.
- Deleting three legs to go from k to k−3: only 4 of 26 builds at k = 12 reduce to an optimal k = 9 build, irregularly (`chain.py`).
- A plain depth-first search finds no debt-7 build for k = 21 within 60 s.
- Only centre-bracket debts, or only tip debts, counted: each alone allows much smaller debt (`sd2.cpp`), so a proof has to use both.

### Worked example, k = 6 (debt 2, centre 0)
```
label: 0  1  2  3  4  5  6  7  8  9  10 11 12
role : C  t  t  t  t  m  m  t  m  t  m  m  m
legs : 0-12-9  0-11-4  0-10-1  0-8-7  0-6-2  0-5-3
```
Birth debts in placement order:

| bracket | 0–12 | 0–11 | 0–10 | 10–1 | 0–8 | 11–4 | 0–6 | 0–5 | 6–2 | 12–9 | 5–3 | 8–7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| length | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 |
| debt | — | 0 | 0 | 0 | 1 | 2 | 2 | 2 | 2 | 2 | 1 | 0 |

For example, 11–4 jumps over the used labels 8 and 10.

### (c) Legs of length 3 (`mindebt.cpp`, exhaustive)
| k | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| debt | 0 | 2 | 1 | 2 | 2 | 2 |

The sequence is not monotone (k = 4 needs less than k = 3), and there is no visible growth up to k = 7 (n = 22).

### Files
All in `/home/user/graceful/src/attack2/explore/spiderdebt/`. Binaries were removed and no file is over 5 KB.
- `sd.cpp`: exact solver; supports a fixed centre (`CENTRE`) and a scan over centre positions (`ALL`).
- `sd2.cpp`: relaxations.
- `check.py`: independent checker.
- `lemmas.py`, `lemmas_build.py`: checks of the lower-bound proof.
- `enum0.py`, `chain.py`, `apsearch.py`, `apsearch2.py`: construction hunt.
- Results: `big_runs.txt` (k = 13..17), `big_runs2.txt` (k = 18 build), `md18.txt`, `spider18.txt`, `run_k19_D*.txt`, `run_k20_D*.txt`.

The README §23 line "Conjecture: ⌊k/3⌋ for every k" needs correcting to Fails at k = 18. I did not edit the README.

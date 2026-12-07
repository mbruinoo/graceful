<!-- Helper hand-back, saved verbatim by the coordinator. -->

a long leg's debt is settled by the tent map

All files are in `/home/user/graceful/src/attack2/explore/gridpieces/`. Nothing was committed and there was no web access. `__pycache__` and the binaries are deleted; build the solver again with `g++ -O2 -o deal deal.cpp`. Every deal below was re-checked from the definition by `check.py`: labels 1..N once each, lengths 1..N once each, lengths strictly decreasing outward, and the right leg shape.

## 0. What was found

**1. Explicit rule for (L,2,2,2) at every L.** Status: argument complete (§2), **not refereed**, so not yet "Proved". `fam3.py` checks it for every 3 ≤ L ≤ 10000; L = 1, 2 are checked directly.

Put m = L+6. The three legs of length 2 start at the three top labels and finish just below 2m/3:

| m | leg from m−2 to | leg from m−1 to | leg from m to |
|---|---|---|---|
| 3p | 2p−2 | 2p | 2p−3 |
| 3p+1 | 2p−2 | 2p | 2p−1 |
| 3p+2 | 2p+1 | 2p−2 | 2p |

The long leg spirals (zigzags inward) over all the other labels. Stacking (Theorem 15.1) gives (L, 2^k) only when k ≥ 2L+1. Here k = 3 is fixed and L is any length, so this family is outside stacking.

**2. Tops Lemma: the debt picture made exact.** Status: argument in §2, not refereed.
- Setting: k legs of length 2 start at the top labels m−k+1..m. They end at holes c = 2q+g, where M = L+k = 3q+ρ.
- A top first edge is balanced: its label equals its length.
- The long leg alone, as a piece, has debt exactly (holes, shadows). The Spiral Lemma gives shadow(c) = 2c − M + r(c), where r(c) is the number of holes above c.
- Each leg 0 → m−t → c owes its label c and supplies the length m−t−c.
- So the deal is balanced iff a finite **core puzzle** has a solution: a bijection t with {g + t(g)} = {2ρ + k − 2g − r(g)}. Neither L nor q appears in it.
- This is the requested rule: "a long-leg batch with debt X, followed by k legs of length 2 with the opposite debt, is balanced", for all b in a residue class.

**3. Sum obstruction and an explicit rule for odd k.**
- Summing the core puzzle gives 3 | k(2ρ+1). So with all holes near 2M/3, a k not divisible by 3 forces L+k ≡ 1 (mod 3).
- For **odd k** that class has an explicit solution: holes g_r = (k+1)/2 − r, tops t_r = 2r mod k (the jump permutation of Theorem 13). It is checked for every odd k ≤ 41 and L < 700 (`topsrule.py`).
- The lemma's conditions hold for L ≳ 2k; stacking covers L ≤ (k−1)/2. The band in between is covered by the check only for k ≤ 41.
- Core certificates (CP-SAT, `certs.py`, `certs.json`) exist for every k ≤ 18 in every allowed class. Each certificate is valid from L ≈ 1.5k (checked to L = 1500).

**4. The mechanism: holes sit on periodic orbits of the tent map.** Scale labels by m.
- A hole at x casts the shadow |1−2x|. A top leg with hole y supplies the length 1−y.
- So hole y's debt is paid by the leg whose hole is F(y), where F is the tent map (2y, or 2−2y).
- In the limit the holes must form a union of periodic orbits of F, with equal multiplicity along each orbit:
  - 2/3 (fixed point; modulus 3);
  - {2/5, 4/5} (2-cycle; modulus 5);
  - {2/7, 4/7, 6/7} and {2/9, 4/9, 8/9} (3-cycles; moduli 7, 9).
- These are the moduli 3, 5, 7, 9, … of Theorem W. All periodic points are repelling (slope ±2), so the integer offsets have to close up, and that is where the residue conditions come from.
- The bottom corner x = 0 is also a repelling fixed point. The base of a top block sits exactly there. Debt left at the corner can only be passed down a doubling chain of holes, which is the Long-Leg Theorem's doubling lemma read in this language. This is an interpretation, not a new proof.

**5. Every residue class covered for k = 4…8 by mixing orbits.**
- k = 4: five explicit mod-5 families (`fam4.py`, holes near 2m/5 and 4m/5). In two classes two legs start near 3m/5 instead of at the top. Valid for every 6 ≤ L ≤ 6000; smaller L by search.
- k = 5…8: pure-top families with n3 holes near 2m/3 and n5 holes near each of 2m/5 and 4m/5. Every class of m mod 15 is covered (`cover15.py`, `cover15_k*.json`, `verify15.py`). k = 5 takes one class from the mod-3 rule.
- Each family is valid from L ≤ 30 in its class. Holes are affine in p, so beyond a stability threshold the shadow identities are affine identities. Each family is also checked from the definition for every L ≤ 3000–4000.
- **Observation:** (L, 2^k) has a valid deal for **every L ≥ 1 and every 3 ≤ k ≤ 8**. Families cover L up to 3000 (k = 7, 8) or 4000 (k = 5, 6); search covers small L, with bounds in the table below.

## 1. Tools
- `deal.cpp`: DFS for valid deals. `dealall.cpp` adds `ALL`/`PRINT`/`ZIG` modes.
- `check.py`: checker from the definition.
- `spiral.py`: the spiral, and the shadows by the Spiral Lemma's facing rule. The lemma was re-tested on 2000 random hole sets.
- `piece.py`: CP-SAT solver for a **piece with debt**. Given legs, a frame [lo, hi], an optional target L/D, a debt bound s and the allowed debt locations, it finds a piece. It also includes `debt_of` and an ASCII grid drawer (column u, row N−w).
- `core.py`/`certs.py`: the core puzzle. `zonesearch*.py`/`cover15.py`: orbit-zone family search. `match.py`: extracts affine families from enumerated deals.

Grid for the k = 3 rule at L = 21, m = 27:
- The long leg A is a staircase down the diagonal.
- Its missing rows 9, 11, 12 are the holes 18, 16, 15, which are skipped anti-diagonals.
- The short legs' second edges sit at the far right of rows 0–2, on exactly those anti-diagonals.
- The long leg alone has debt ([8, 9, 12], [15, 16, 18]); the short legs have the opposite debt.

```
  0 D..............D...
  1 C.................C
  2 B...............B..
  3 AA.................
  ...
  8 .....AA............
  9 ...................
 10 ......AA...........
 11 ...................
 12 ...................
 13 .......AA..........
```

## 2. Argument for the k = 3 rule
The Spiral Lemma (README §13) applies with X = [0..m] minus the six short labels.
- **Top holes.** m, m−1, m−2 lie above everything, so they face 0. Their shadows are their own first lengths.
- **Holes c.** The holes c lie in Hi, and every label 0..j is in X. So c faces x_j = j, where j = (M−c) − r(c) and M = m−3. Its shadow is 2c − M + r(c).
- **m = 3p.** Holes in order 2p, 2p−2, 2p−3 have shadows p+3, p, p−1. The second lengths are p (from m−2 to 2p−2), p−1 (from m−1 to 2p) and p+3 (from m to 2p−3).
- **m = 3p+1.** Shadows p+2, p+1, p match the second lengths p+1, p, p+2.
- **m = 3p+2.** Shadows p+3, p+2, p−1 match the second lengths p−1, p+3, p+2.
- **Lemma conditions.** Holes above min Hi and no hole ≤ j: these follow from the inequalities for p ≥ 6, and were checked by program for every L ≥ 3.
- **Conclusion.** The spiral lengths are [m] minus the shadows, so the six short lengths fill exactly the gap. ∎
- **General Tops Lemma.** The same computation gives it, with the conditions holding for q ≥ k.
- **k = 4.** `fam4.py` prints the shadow-versus-length table as affine forms in p. It was derived numerically at p = 200, 201, not by hand.

## 3. Your questions

**Q2: the failing case, m = 1.**
- With no extra room (frame [2, N'+1]) the batch is a top block, which the Long-Leg Theorem excludes.
- With one extra cell the least debt is always **0**: the gap is filled by a leaf. Allowed leaf positions g (`q2gap.out`):
  - b = 30: g in {13, 25, 27, 28, 30, 31, 32, 34, 35, 37}, frame top 38;
  - b = 38: g in {15, 19, 23, 31, 34, 36, 38–45}, frame top 46;
  - b = 54: g in {44, 46, 52, 53, 58, 60, 61}, frame top 62;
  - b = 60: g in {34, 35, 56}, frame top 68;
  - b = 80: g in {45, 87}, frame top 88.
- So the allowed positions thin out to "near the top" and "near the middle".
- Reading: the debt that blocks stacking sits at the bottom-left corner of the grid, the base at label 1. That corner is the repelling fixed point x = 0. The cure in a real deal is to move the small piece to the top, not to pay the corner.
- Example: (30,2,2,2,1) = the leaf on top (Lemma 6) plus the k = 3 rule. Its deal has nothing to do with stacking at offset 1.
- I did not run m = 2 with (2^5, b). The same mechanism applies (the base at the corner), but it is not computed.

**Q3: settling rule.** The Tops Lemma and its orbit versions are exactly such rules, for all b in a residue class.
- The debt of the long-leg batch is "holes ↔ shadows". The opposite debt is k legs of length 2 at the top.
- Which batches cancel which debt is governed by F-orbits plus a finite offset puzzle.
- The real deals found by search (k = 3, 4) split the same way: three tops plus three holes near 2m/3 appear for every L.

**Q4: table** (`table.out`, `table_big.out`, `deal 2e8`-node cap). Every found deal was verified; 2,305 deals in all.

| k | b with no valid deal found | searched b ≤ | covered by explicit rule |
|---|---|---|---|
| 1 | 4, 13, 14, 16, 19, 20, 23, 25, 26, 28, 31, 34, 35, 38, 40, 41, 44, 46, 49, 53, 55, 56, 58, 59 (exhaustive NONE) | 60 | b ≡ 0 mod 3 (odd-k rule) |
| 2 | 99, 159, 324 (NONE; known) | 400 | b ≡ 2 mod 3 only |
| 3 | none | 400 | all b (k = 3 rule) |
| 4 | none | 400 | all b ≥ 6 (mod 5) |
| 5, 6 | none | 400 (k = 6: 12 node-cap cases at b ≡ 0 mod 3, 366–399, all covered by families) | all classes mod 15 |
| 7 | none | 182 | all classes mod 15 |
| 8 | none | 60 | all classes mod 15 |

So for b ≤ 60 and 2 ≤ k ≤ 8, every (b, 2^k) has a deal. k = 1 fails often; it is a path with the centre off its end.

**Q5: did the extra coordinate buy anything?**
- **Yes, in one specific form.** The general debt pair (L\D, D\L) for arbitrary pieces is the general problem renamed. The useful version is "long leg = spiral, debt = holes ↔ shadows". There the debt has a closed formula, its size is bounded by the number of short labels (2k), and its dynamics is the tent map.
- That turns every one-long-leg family into a finite, L-free puzzle per residue class. It is how the k = 3 rule and the k = 4…8 families were found, in minutes, by searching hole positions near orbit points instead of whole deals.
- **No, as a route to stacking.** Debt parked at the bottom corner (the base of a top block) cannot be settled by a bounded batch. The grid picture explains the Long-Leg obstruction rather than circumventing it.

## 4. Status, dead ends, open points
- **Statuses:**
  - k = 3: argument complete, unrefereed.
  - Tops Lemma and the odd-k rule: argument, unrefereed; general odd k is checked only for k ≤ 41.
  - k = 4…8: computer-found families with affine-stability arguments. Not hand-written; Observation with the bounds above.
  - "Every k ≥ 3": **Conjecture**. Its evidence is k ≤ 8 for every class and core certificates for k ≤ 18 in the 2/3 classes.
- **Dead ends:**
  - Even k with ρ = 1 has no interval solution. A two-interval split is impossible for k ≥ 6 by a centring argument, so certificates only.
  - Pure 2-cycle holes fail for odd k: orbit multiplicities must be equal.
  - k = 4 with m ≡ 1 (mod 5) needs legs starting near 3m/5, not pure tops.
  - The full enumeration for k = 5 (`dealall`) was too slow (about 70 s per L) and was abandoned for the zone search.
- **Literature:** not searched. Gracefulness of spiders with one long leg and legs of length 2 may well be classical. What is new here, if anything, is the centre-0 deal with decreasing lengths, and the tent-orbit mechanism.
- **Next step:** a uniform construction mixing 2/3 and {2/5, 4/5} holes for all k, which would turn the k ≥ 3 Conjecture into a theorem.


### Corrections after refereeing (AQ, AR, 7 Dec)

* Odd-k rule: r runs over 0..k-1; the leg is 0 -> m-(2r mod k) -> 2q+(k+1)/2-r with M = L+k = 3q+1, m = L+2k. It is valid by argument for every odd k >= 3 and every L >= (k-1)/2 in the class (not 'L >~ 2k'); it fails exactly below that, where Theorem 15.1 applies. Nothing rests on the k <= 41 check.
* (L,2,2,2): the argument in section 2 was a sketch. Complete arguments: AR (from the definition, long-leg lengths as runs), AQ (Spiral Lemma, conditions written out: L >= 3, 1, 5 in the three classes; L = 2 by hand). Strict decrease along the long leg follows from the zigzag.
* Tops Lemma: precise statement and proof in referee_gridpieces_AQ/REPORT.md (core puzzle plus two range conditions; q >= k implies them for every core solution). One referee so far.
* The 'covered by explicit rule' column for k = 4..8 is Observation, not proved.

# Theorem W: which spiders (L, 2, 1) have a valid deal

**Status: complete argument modulo the finite computations listed in §5; awaiting referees.**

**Result.** For `L ≥ 3` the spider with legs `(L, 2, 1)` has no valid deal
exactly when `L ≡ 5, 14, 35, 44 (mod 45)`, `L ≢ 1 (mod 7)`,
`L ≢ 3, 5, 8 (mod 11)` and `L ≢ 4, 9 (mod 13)`. The failing set is infinite
(period 45045, 2112 values per period, density 64/1365); the first values are
44, 59, 89, 125, 149, 185, 194. For `L ≥ 476` the argument is by hand except
for one symbolic computation that has been run by two independent programs (C2).
Below `L = 476` the theorem rests on exhaustive search (C1).

*Credit (one line).* The theorem, the window idea, the bounded-defect lemma and
the existence rows are from the helper report `REPORT.md` (this folder). Referee
EE (`../../referee_why44_EE/REPORT.md`) supplied the decoding of Case D ≥ 12, the
mirror case, the proof of Claim K and `cert.py`. Referee FF
(`../../referee_why44_FF/REPORT.md`) supplied independent enumerations. This
document adds the explicit bound in sub-case D = 2 / interior hole `a`, the
threshold `m ≥ 479`, the tight-box certificate `cert2.py`, `rows_check.py`, and
the reruns in §5.

---

## Corrections to the sources (read first)

None of these is a mathematical gap in the theorem. They are places where the
written sources are wrong, inconsistent or unsupported, and what replaces them.

1. **Threshold of the hand proof of alternation.** `REPORT.md` says "m ≥ 520
   (L ≥ 517)" and "forces a or b ≤ 65". These are inconsistent: ruling out
   `a, b ≤ 65` needs `m ≥ 8·65 + 23 = 543`. The proof below uses `K = 57` (from
   the shadow bound `5D + 2`, not `5D + 1` as in `REPORT.md`) and holds for
   **`m ≥ 479`, i.e. `L ≥ 476`** (§2.4). EE's `m ≥ 480` is the same argument with one unit of slack.
2. **Sub-case D = 2, interior hole `a`.** `REPORT.md` says each of the three
   sub-cases "forces a or b ≤ 65". That is false for this sub-case: here `a` is
   about `m/2`, and Claim K is not what rules it out. The correct argument
   (§2.4, case (γ)) solves the two shadow equations and gets `m ≤ 78`.
3. **Mirror case (turn at hi).** The inequalities "5D < m+11, 3D ≥ m−3" in
   `REPORT.md` are not derived anywhere and are not used. The argument in §2.3 (EE's) works for every `m`.
4. **Window lemma wording.** "Exactly s labels outside W are off the long leg"
   should be "not among `p_0, …, p_k`" (some of them are visited later).
   "|lo + hi − m| ≤ 4" is, more precisely, `lo + hi − m ∈ [−3, 4]`. The claim
   "if the walk ends by step k+3 then D ≤ 5" is replaced by the exact count
   `L − k = D + s − 4` (§1).
5. **Core holes.** `REPORT.md` says `|2h − m| ≤ 5`. The correct range is
   `2h − m ∈ [−2, 3]` (Lemma 3.2). `spiral21.cpp` and `cert.py` use the box
   `[−6, 18]`, which is sound because it contains this range.
6. **`mstar.py` is not a valid stabilisation argument** (EE). It omits some
   comparisons and the parity of `m`, and its per-candidate period should be
   `lcm(det, 2)`, not `det`. It is replaced by `cert.py` (EE, threshold
   `m > 288`) and by `cert2.py` (this folder, tight box, threshold `m > 88`).
   Both give the same 22 types (§3.4).
7. **"Alternation checked by computer for 33 ≤ L ≤ 1000"** in `REPORT.md` was
   backed by no file. It is now covered for `3 ≤ L ≤ 1081` by FF's file and for
   `3 ≤ L ≤ 600` by a rerun of `alldeals.cpp`. The per-L deal counts of the two
   programs agree exactly (C1).
8. **`../../referee_why44_EE/rows.py 500 3000` prints "PROBLEM".** This is an
   artefact of the parameters, not a failing row: with `p ≤ 500` the rows reach
   only about `L ≤ 1500`. EE's own run (to 1450) and FF's run (to 5000) are
   correct.

---

## 0. Statement, notation, picture

**Deals.** Put the centre at label 0 and write `m = L + 3` (the number of edges). A
deal of `(L, 2, 1)` consists of:

* the **leaf**, with label `a` (so its edge has length `a`);
* the **2-leg** `0 → b → c`, with lengths `b` and `e := |c − b|`, where `e < b`;
* the **long leg** `p_0 = 0, p_1, …, p_L`, with lengths `d_i = |p_i − p_{i−1}|`
  and `d_1 > d_2 > … > d_L`.

The deal is **valid** (README §13) if every label `0..m` occurs once and every
length `1..m` occurs once. The short lengths `S := {a, b, e}` are then three
distinct numbers. The labels `a, b, c` are the **holes**: the long leg visits
every label except the holes. The long leg **alternates** if its steps go up,
down, up, ….

**Theorem W.** Let `L ≥ 3` and `m = L + 3`. Then `(L, 2, 1)` has no valid deal
if and only if `L ≡ 5, 14, 35, 44 (mod 45)`, `L ≢ 1 (mod 7)`,
`L ≢ 3, 5, 8 (mod 11)` and `L ≢ 4, 9 (mod 13)`.

Equivalently, a deal exists if and only if `L ≡ 0, 1 (mod 3)`, or
`L ≡ 1, 2, 3 (mod 5)`, or `L ≡ 1 (mod 7)`, or `L ≡ 2 (mod 9)`, or
`L ≡ 3, 5, 8 (mod 11)`, or `L ≡ 4, 9 (mod 13)`.

*Why the two forms agree.* Leaving out `0, 1 (mod 3)` and `1, 2, 3 (mod 5)`
leaves `L ≡ 2 (mod 3)` and `L ≡ 0, 4 (mod 5)`, that is `L ≡ 5, 14 (mod 15)`.
Then `L ≡ 2 (mod 3)` means `L ≡ 2, 5, 8 (mod 9)`; removing `2 (mod 9)` leaves
`5, 8 (mod 9)`. By the Chinese remainder theorem, `(5 mod 9, 0 mod 5) = 5`,
`(5, 4) = 14`, `(8, 0) = 35` and `(8, 4) = 44 (mod 45)`. The period is
`45·7·11·13 = 45045`, and the count per period is `4·6·8·11 = 2112`.

**Plan.**

* **Existence.** Twelve explicit spiral deals cover every `L ≥ 3` outside the
  set (§4). The proofs are by hand, with the Spiral Lemma (README §13, Proved).
* **Non-existence for `L ≥ 476`.**
  * In every deal the long leg alternates (§2, by hand, using §1).
  * An alternating long leg is the spiral, and a spiral deal has
    `(a, b, c) = P·m + Q` for one of finitely many rational pairs `(P, Q)` (§3, by hand).
  * Beyond `m > 288` each candidate's status is constant on each residue class
    of `m`, and the living classes are exactly the complement of the set
    (§3.4, a finite symbolic computation, C2).
* **`3 ≤ L ≤ 475`.** Exhaustive enumeration of all deals (C1).

**Picture.** Draw the labels `0..m` on a line.

* *The spiral.* In an alternating deal the long leg is the **spiral** over the
  labels the short legs leave free: `0`, the largest, the smallest, the next
  largest, and so on, winding inward.
* *Holes and shadows.* The three labels it skips, `a`, `b` and `c`, are holes.
  Each hole **faces** a label across the spiral: roughly its mirror image
  `m − h`. The bracket from the hole to that label is the hole's **shadow**. The
  Spiral Lemma says the spiral uses every length except the three shadows. So a
  deal is three holes whose shadows are exactly the three short lengths
  `{a, b, e}`.
* *The tent map.* The shadow of `h` is `|m − 2h|` up to ±3: fold the segment
  `[0, m]` at its midpoint and stretch by 2. Write `x = a/m`, `y = b/m`,
  `z = c/m` and `T(t) = |1 − 2t|`. A spiral deal is then a near-solution of
  `{T(x), T(y), T(z)} = {x, y, |z − y|}`, a cycle or near-cycle of the tent map
  (for example `1/9 → 7/9 → 5/9`).
* *Residue classes.* The integer corrections turn each such solution into one
  residue class of `L`. The failures are the `L` that no class reaches: a
  covering-congruence phenomenon, not a parity obstruction.
* *Why the leg must spiral.* If the long leg turned, it would have to visit
  labels outside the current window, and each such label needs a short length as
  its shadow. There are only three short lengths, so the budget runs out (§2).

---

## 1. The window lemma

**Setting.** Let the first `k` steps of the long leg alternate (`k ≥ 1`; step 1
goes up). Since `d_{i+1} < d_i`, an alternating pair of steps puts `p_{i+1}`
strictly between `p_{i−1}` and `p_i`. By induction the positions nest:

`p_0 < p_2 < p_4 < … < … < p_3 < p_1`.

* The even-indexed positions are the **low positions**; they increase.
* The odd-indexed positions are the **high positions**; they decrease.
* Every low position is below every high position.

Let `lo = min(p_{k−1}, p_k)`, `hi = max(p_{k−1}, p_k)`, `W = [lo, hi]` and
`D = hi − lo = d_k`. If `k` is even, `p_k = lo`; if `k` is odd, `p_k = hi`.

Call a label **outside** if it lies in `[0, lo)` or `(hi, m]`. Let `U` be the
set of outside labels not among `p_0, …, p_k` (unvisited at time `k`). Write
`U_lo = |U ∩ [0, lo)|` and `U_hi = |U ∩ (hi, m]|`. Let
`s = |S ∩ (D, m]|`, the number of short lengths above `D`. Note `D ∉ S`.

For `u ∈ U` define its **partial shadow** `σ(u)`:

* If `u < lo`, then `u` lies between consecutive low positions
  `p_{2i} < u < p_{2i+2}` with `2i + 2 ≤ k`. Set `σ(u) = p_{2i+1} − u`.
* If `u > hi`, then either `u > p_1` (take `i = 0`) or
  `p_{2i+1} < u < p_{2i−1}` with `2i + 1 ≤ k`. Set `σ(u) = u − p_{2i}`.

So `u` faces the position visited between the two positions that enclose it
on its own side.

**Lemma 1 (window lemma).**

* (a) `p_0, …, p_{k−2}` all lie outside `W`.
* (b) `σ` is a bijection from `U` onto `S ∩ (D, m]`. In particular `|U| = s ≤ 3`.
* (c) `lo + hi − m = U_lo − U_hi + [k even]`. Hence `lo + hi − m ∈ [−3, 4]`.
* (d) For `u ∈ U` with `u < lo`: `σ(u) = m − 2u + δ`, where
  `δ = 1 + |U ∩ [0, u)| − |U ∩ (p_{2i+1}, m]|` and `δ ∈ [−1, 3]`.
* (d′) For `u ∈ U` with `u > hi`: `σ(u) = 2u − m + δ`, where
  `δ = |U ∩ (u, m]| − |U ∩ [0, p_{2i})|` and `δ ∈ [−2, 2]`.

*Proof.*

(a) This is the nesting.

(b) The lengths `d_1 > … > d_k` cut `(D, m]` into the values `d_1, …, d_{k−1}`
and the open gaps `(d_1, m]` and `(d_{j+1}, d_j)` for `1 ≤ j ≤ k − 1`. Take the
gaps one at a time.

* *Values `v > d_1 = p_1`.* Then `v = v − p_0`, and the label `v > p_1` is
  unvisited, since `p_1` is the largest position.
* *Gap between `d_{2i+1} = p_{2i+1} − p_{2i}` and `d_{2i+2} = p_{2i+1} − p_{2i+2}`.*
  The values are `p_{2i+1} − u` with `p_{2i} < u < p_{2i+2}`. No position lies
  strictly between two consecutive low positions: the low positions are
  consecutive, and every high position is above `lo ≥ p_{2i+2}`. So these `u`
  are exactly the unvisited labels there.
* *Gap between `d_{2i} = p_{2i−1} − p_{2i}` and `d_{2i+1} = p_{2i+1} − p_{2i}`.*
  The values are `u − p_{2i}` with `p_{2i+1} < u < p_{2i−1}`, which are
  unvisited labels.

Conversely, every `u ∈ U` lies in exactly one such interval of labels, and
that interval's gap lies inside `(D, m]`. Hence `σ` is a bijection from `U`
onto `(D, m] ∖ {d_1, …, d_{k−1}}`.

A length in `(D, m]` is either a long-leg length, and the long-leg lengths
above `d_k` are exactly `d_1, …, d_{k−1}`, or a short length. So
`(D, m] ∖ {d_1, …, d_{k−1}} = S ∩ (D, m]`.

(c) Count the labels below `lo` and above `hi`.

* If `k` is even, the low positions below `lo = p_k` are `p_0, …, p_{k−2}`
  (`k/2` of them). The high positions above `hi = p_{k−1}` are
  `p_1, …, p_{k−3}` (`k/2 − 1` of them). So `lo = k/2 + U_lo` and
  `m − hi = k/2 − 1 + U_hi`.
* If `k` is odd, there are `(k−1)/2` of each. So `lo = (k−1)/2 + U_lo` and
  `m − hi = (k−1)/2 + U_hi`.

Subtract. Since `U_lo + U_hi ≤ 3`, the result lies in `[−3, 4]`.

(d) Take `u < lo`, between `p_{2i}` and `p_{2i+2}`.

* The labels below `u` are `p_0, p_2, …, p_{2i}` (`i + 1` of them) and the
  members of `U` below `u`.
* The labels above `p_{2i+1}` are `p_1, p_3, …, p_{2i−1}` (`i` of them) and the
  members of `U` above `p_{2i+1}`.

So `u = i + 1 + |U ∩ [0,u)|` and `m − p_{2i+1} = i + |U ∩ (p_{2i+1}, m]|`.
Eliminating `i` gives the formula for `σ(u) = p_{2i+1} − u`. The two sets
counted in `δ` are disjoint and do not contain `u`, so together they have at
most `s − 1 ≤ 2` elements. Hence `δ ∈ [−1, 3]`.

(d′) Take `u > hi`.

* `m − u = i + |U ∩ (u, m]|`.
* `p_{2i} = i + |U ∩ [0, p_{2i})|`.

Hence `σ(u) = 2u − m + δ` as stated, and `δ ∈ [−2, 2]`. ∎

**Counting the remaining steps.** Suppose the long leg has a step after step
`k`. Every label it visits after step `k` is either inside `W` or in `U`.

* Call the members of `U` that it visits **free**. Let `F` be the set of free
  labels and `f = |F|`.
* The other members of `U` are holes. Let `t` be the number of holes outside
  `W`, so `s = t + f`.
* `lo` and `hi` are positions, so every hole is either in `U` or strictly
  inside `W`.

The `D − 1` labels strictly inside `W` are all visited after step `k`, except
the `3 − t` holes among them. Hence

`L − k = (D − 1) − (3 − t) + f = D + s − 4`. (1)

Write the next lengths as `d_{k+1} = D − 1 − u_0` and
`d_{k+j+1} = d_{k+j} − 1 − u_j`. Here `u_j` counts the short lengths skipped
between consecutive long-leg lengths (the long-leg lengths are `{1..m} ∖ S`, in
decreasing order). All these short lengths lie below `D`, so

`Σ_j u_j ≤ |S ∩ [1, D)| = 3 − s`. (2)

---

## 2. The alternation theorem

**Theorem A.** If `m ≥ 479` (that is, `L ≥ 476`), then in every valid deal of
`(L, 2, 1)` the long leg alternates. By computation (C1) the same holds for
`33 ≤ L ≤ 1081`. It fails for `L ≤ 32`: there are 58 non-alternating deals,
the last at `L = 32`, and all of them turn at `D ≤ 7`.

*Proof.* Suppose the long leg does not alternate. Step 1 goes up, because
`p_1 > 0`. Let step `k + 1` be the first step that goes in the same direction
as step `k` (`k ≥ 1`), and apply §1 at time `k`.

* If `k` is even, step `k` went down to `lo` and step `k+1` goes down again:
  the leg **turns at lo**, and `q := p_{k+1} = lo − d_{k+1} < lo`.
* If `k` is odd, it **turns at hi**, and `q = hi + d_{k+1} > hi`.

In both cases `q` is outside and unvisited at time `k`, so `q ∈ F` and
`f ≥ 1`.

### 2.1 Three facts used throughout

* **(F1) From `q` the leg cannot come straight back.**
  * Turn at lo: `q ± d_{k+2} < q + d_{k+1} = lo`, so the next position is
    again below `lo`, hence in `F`.
  * Turn at hi: `q ± d_{k+2} > hi`, so the next position is above `hi`, hence
    in `F`.
* **(F2) `f ≤ 2`.** If `f = 3` then `s = 3` and `t = 0`. So `b` and `c` lie
  strictly inside `W`, and `e = |c − b| < D`, which means `e ∉ S ∩ (D, m]` and
  `s ≤ 2`. Contradiction.
* **(F3) Positions are distinct.** A position after the turn that is outside
  `W` must be a free label not yet visited.

### 2.2 Case D ≥ 12, turn at lo

* By (1), `L − k ≥ D + 1 − 4 ≥ 9`, so steps `k+1, …, k+4` exist.
* By (F1), `p_{k+2}` is free, so `f ≥ 2`. By (F2), `f = 2`. So `s ≥ 2`, and by
  (2) `Σ u_j ≤ 1`.

Let `r = p_{k+2}` (below `lo`).

1. **`r` is above `q`.** If `r = q − d_{k+2}`, then both `r ± d_{k+3}` are
   below `q < lo`. Either is a third free label, which is impossible. So
   `r = q + d_{k+2} = lo − 1 − u_1`.
2. **`p_{k+3}` is inside `W`.** `r − d_{k+3}` is below `lo`, a third free label. So
   `y := p_{k+3} = r + d_{k+3}`. It cannot be above `hi` (a third free label),
   so `lo < y < hi`. With (2),
   `y = lo − 1 − u_1 + D − 3 − (u_0 + u_1 + u_2) = hi − 4 − (u_0 + 2u_1 + u_2)`.
3. **Step `k+4`.**
   * Going up gives
     `y + d_{k+4} = hi + D − 8 − (2u_0 + 3u_1 + 2u_2 + u_3) ≥ hi + D − 11 > hi`,
     a third free label.
   * Going down gives `y − d_{k+4} = lo − u_1 + u_3`. This is not `lo`, and not
     below `lo` (third free label), so `u_3 > u_1`. With `Σ u_j ≤ 1` this forces
     `u_3 = 1` and `u_0 = u_1 = u_2 = 0`.
4. **Consequences.** `Σ u_j = 1`, so `s = 2` by (2). Since `f = 2`, `t = 0`: all
   holes are strictly inside `W`. Then `e < D`, so `S ∩ (D, m] = {a, b}`, where
   `a` and `b` are labels strictly inside `W`.
5. **`r = lo − 1` locates `lo`.** `r` lies between `p_{k−2}` and `p_k = lo`
   (`k ≥ 2`; `p_{k−2} ≠ r` because `r` is unvisited). So `r` faces
   `p_{k−1} = hi`, and `σ(r) = D + 1`. By Lemma 1(b), `D + 1 ∈ {a, b}`, so
   `D + 1 > lo`, that is `lo ≤ D`.
6. **`q = 1`.** Now `q = lo − D + 1`, and `q ≥ 1` because `0 = p_0` is visited.
   So `lo = D` and `q = 1`.
7. **`k = 2`.** `q = 1` lies between `p_0 = 0` and `p_2`, so it faces `p_1`, and
   `σ(1) = p_1 − 1 ∈ {a, b}`. Hence `p_1 − 1 < hi`, so `p_1 ≤ hi`. But `p_1` is
   the largest position, so `p_1 = hi = p_{k−1}` and `k = 2`.
8. **Contradiction.** Then `lo = p_2 = D`, and the labels `1, …, D − 1` are all
   in `U`. So `D − 1 ≤ s = 2`, against `D ≥ 12`.

### 2.3 Case D ≥ 12, turn at hi (mirror case)

As in §2.2: `f = 2` and `Σ u_j ≤ 1`.

1. **`r = q − d_{k+2} = hi + 1 + u_1`.** If instead `r = q + d_{k+2}`, then
   both `r ± d_{k+3}` are above `q`, a third free label.
2. **`y := p_{k+3} = r − d_{k+3} = lo + 4 + u_0 + 2u_1 + u_2`.** The alternative
   `r + d_{k+3}` is above `hi`. And `y` is not below `lo`, since that would be a
   third free label.
3. **Step `k+4`.**
   * Going down gives
     `y − d_{k+4} = lo − D + 8 + (2u_0 + 3u_1 + 2u_2 + u_3) ≤ lo − D + 11 < lo`,
     a third free label.
   * Going up gives `y + d_{k+4} = hi + u_1 − u_3`, which must be `< hi`. So
     `u_3 = 1` and `u_0 = u_1 = u_2 = 0`.
4. **Consequences.** As before, `s = 2` and `t = 0`. So `U = {q, r}`, both above
   `hi`, `U_lo = 0`, `U_hi = 2`, and by Lemma 1(c) (k odd) `m = lo + hi + 2`.
   Also `S ∩ (D, m] = {a, b}`, with `a` and `b` strictly inside `W`.
5. **`lo ≤ D`.** `r = hi + 1` lies just above `p_k = hi`, so it faces `p_{k−1} = lo`
   (if `k = 1` it faces `p_0 = 0 = lo`). So `σ(r) = D + 1 ∈ {a, b}`, which gives
   `lo < D + 1`.
6. **The shadow of `q`.** `q = hi + D − 1`. By Lemma 1(d′), with
   `|U ∩ (q, m]| = 0` and no member of `U` below `lo`,
   `σ(q) = 2(hi + D − 1) − (lo + hi + 2) = 3D − 4`.
7. **Contradiction.** `3D − 4 ∈ {a, b}`, so `3D − 4 < hi = lo + D`, that is
   `lo > 2D − 4`. With `lo ≤ D` this gives `D < 4`.

No bound on `m` is used in §2.2–2.3.

### 2.4 Case D ≤ 11 (uses m ≥ 479)

Fix `K = 57`.

**(i) Where `W` is.** By Lemma 1(c), `2·lo ≥ m − 3 − D` and `2·hi ≤ m + 4 + D`.
So

`lo ≥ (m − 14)/2` and `hi ≤ (m + 15)/2`.

**(ii) Shadow bound for free labels.** By (F2) there are at most two free
labels. The first one visited is reached by a step shorter than `D` from a point
of `W`, and the second from `W` or from the first. So every free label `g` is
within `2D − 2` of `W`.

* If `g < lo`, Lemma 1(d) gives
  `σ(g) = (m − lo − hi) + (hi − lo) + 2(lo − g) + δ ≤ 3 + D + 2(2D − 2) + 3 = 5D + 2`.
* If `g > hi`, Lemma 1(d′) gives
  `σ(g) = 2(g − hi) + (hi − lo) + (lo + hi − m) + δ ≤ 2(2D − 2) + D + 4 + 2 = 5D + 2`.

So `σ(g) ≤ 5D + 2 ≤ 57 = K`.

**(iii) Claim K.** If `m ≥ 8K + 23 = 479`, then `a > K` and `b > K`.

*Proof.* By (i), `lo ≥ 233` and `hi ≤ (m + 15)/2`.

**Suppose `a ≤ K`.** Then `a < lo`, so `a ∈ U`, and Lemma 1(d) gives
`σ(a) ≥ m − 2K − 1`. This exceeds `K ≥ a`, so `σ(a) ∈ {b, e}`.

* *Case `σ(a) = b`.*
  * `b ≥ m − 2K − 1 > (m + 15)/2 ≥ hi`, so `b ∈ U` with
    `σ(b) ≥ 2b − m − 2 ≥ m − 4K − 4 > K`.
  * Shadows are distinct, so `σ(b) ∈ {a, e} ∖ {a}`, that is `σ(b) = e`. So
    `e ≥ m − 4K − 4`.
  * `b + e > m`, so `c = b − e ≤ 4K + 4 < (m − 14)/2 ≤ lo`.
  * Now `a`, `b` and `c` are all in `U`. So `t = 3` and `s = t + f ≥ 4`,
    a contradiction.
* *Case `σ(a) = e`.*
  * `b > e ≥ m − 2K − 1`, so `b > hi`, `b ∈ U`, and
    `σ(b) ≥ m − 4K − 2 > K ≥ a`.
  * So `σ(b) = b`, and Lemma 1(d′) gives `b = m − δ ≥ m − 2`.
  * Then `c = b − e ≤ 2K + 1 < lo`, so again `t = 3`, a contradiction.

**Suppose `b ≤ K`.** Then `b ∈ U`, `σ(b) ≥ m − 2K − 1 > K > e`, so
`σ(b) = a`. Then `a > hi`, `a ∈ U`, and `σ(a) ≥ m − 4K − 4 > K`. But
`σ(a) ∈ {b, e}`, and both are at most `K`. Contradiction.

**The conditions used.**

* `m > 2K + 14`, `m > 3K + 1`, `m > 4K + 17` and `m > 5K + 4` are all implied by
  the next one.
* `4K + 4 < (m − 14)/2`, that is `m ≥ 8K + 23 = 479`. ∎

**(iv) Only one free label, and the walk ends there.** By (ii) and (iii), every
free label has shadow at most `K` and is smaller than `a` and `b`, so its
shadow is `e`. Shadows are distinct, so `f = 1`. By (F1) the long leg has no
step after `q`, so `L − k = 1`. By (1), `D = 5 − s`, so
`D ∈ {4, 3, 2}`. In each case `σ(q) = e > D`.

**(v) D = 4** (`s = 1`, so `t = 0`). All holes are strictly inside `W`, so
`e < D`. Contradiction.

**(vi) D = 3** (`s = 2`). One short length is below 3. It is not `e`, because
`e > D`. So `a ≤ 2` or `b ≤ 2`, against Claim K.

**(vii) D = 2** (`s = 3`, `t = 2`).

* `d_{k+1} = 1`, so `q = lo − 1` (turn at lo) or `q = hi + 1` (turn at hi). In
  either case `q` faces the other end of `W` (or `p_0 = 0 = lo` if `k = 1`), so
  `e = σ(q) = D + 1 = 3`.
* The only interior label `w = lo + 1` of `W` is a hole. The other two holes are
  in `U`, and their shadows are `S ∩ (2, m] ∖ {e} = {a, b}`.
* Write `ε = lo + hi − m ∈ [−3, 4]`. Then `m = 2lo + 2 − ε`.

There are three sub-cases.

* **(α) `w = b`.**
  * `c = b ± 3 ∈ {lo − 2, lo + 4}`.
  * If `c = lo − 2`, then `σ(c) = m − 2c + δ = 6 − ε + δ ≤ 12`. If `c = lo + 4`,
    then `σ(c) = 2c − m + δ = 6 + ε + δ ≤ 12`.
  * `σ(c) ∈ {a, b}`, and `b = lo + 1 > 12`. So `a = σ(c) ≤ 12`, against
    Claim K.
* **(β) `w = c`.**
  * The same computation for `b = c ± 3` gives `σ(b) ≤ 12`.
  * `b ≥ lo − 2 > 12`, so `a = σ(b) ≤ 12`, against Claim K.
* **(γ) `w = a`.** Here `a = lo + 1 = (m + ε)/2`, and `b`, `c` are in `U` with
  `|b − c| = 3`.
  * They lie on the same side of `W`: one below `lo` and one above `lo + 2` would
    be at least 4 apart.
  * Solve the two shadow equations of Lemma 1(d)/(d′) in the four possible
    assignments. Use `|ε| ≤ 4` and `δ ∈ [−1, 3]` (below `lo`) or
    `δ ∈ [−2, 2]` (above `hi`):

| side | `σ(b)`, `σ(c)` | `c − b` | consequence of `|c − b| = 3` |
|---|---|---|---|
| below | `a`, `b` | `m/8 + 3ε/8 − 3δ_b/4 + δ_c/2` | `m/8 ≤ 3 + 1.5 + 2.25 + 1.5`, so `m ≤ 66` |
| below | `b`, `a` | `−m/12 − ε/4 + δ_c/2 − δ_b/3` | `m/12 ≤ 3 + 1 + 1.5 + 1`, so `m ≤ 78` |
| above | `a`, `b` | `m/8 − ε/8 + δ_b/4 − δ_c/2` | `m/8 ≤ 3 + 0.5 + 0.5 + 1`, so `m ≤ 40` |
| above | `b`, `a` | `−m/4 + ε/4 − δ_c/2 + δ_b` | `m/4 ≤ 3 + 1 + 1 + 2`, so `m ≤ 28` |

*How the table is computed* (first row):

* `σ(b) = a` gives `b = (m − a + δ_b)/2`.
* `σ(c) = b` gives `c = (m − b + δ_c)/2`.
* So `c − b = (m − 3b + δ_c)/2`. Substituting `a = (m + ε)/2` gives the entry.

The other rows are the same computation; in row 2, `σ(b) = b` gives
`b = (m + δ_b)/3`. All four rows contradict `m ≥ 479`.

So every case is impossible, and Theorem A holds for `m ≥ 479`. ∎

**Threshold.** The hand proof holds from **`M0 = 479` (in `m`), that is
`L ≥ 476`**. Only Claim K needs it. Cases §2.2–2.3 hold for every `m`, and
sub-case (γ) needs only `m > 78`. For `33 ≤ L ≤ 475`, alternation is a
computation (C1).

---

## 3. Spiral deals: bounded defect, candidates, stabilisation

**Lemma 3.1 (alternating = spiral).** If the long leg alternates, it is the
spiral `0, x_N, x_1, x_{N−1}, …` over `X = {0..m} ∖ {a, b, c}`, where
`x_0 = 0 < x_1 < … < x_N` and `N + 1 = m − 2`.

*Proof.* By nesting (§1, with `k = L`), the low positions increase, the high
positions decrease, and every low position is below every high one. All of
`X` is visited. So the low positions are an initial segment of `X`, in
increasing order, and the high positions are the complementary final segment,
in decreasing order. ∎

So the alternating deals are exactly the triples `(a, b, c)` that pass the
following test.

**Spiral test.**

* `a`, `b`, `c` are distinct and lie in `1..m`.
* `e = |c − b| < b` and `e ≠ a`.
* The three shadows of README §13 (the Spiral Lemma, Proved) are `{a, b, e}` as
  a multiset.

By the Spiral Lemma, the spiral's lengths are `{1..m}` minus the shadows,
each shadow once, and they decrease.

**Lemma 3.2 (bounded defect).** Let `|Lo| = ⌈(m − 2)/2⌉`. For a hole `h`, let
`f(h)` be the label it faces.

* **Low hole** (`h < max Lo`): `shadow = m − 2h + δ`, with
  `δ = 1 + #(holes < h) − #(holes > f(h)) ∈ [−1, 3]`.
* **High hole** (`h > min Hi`): `shadow = 2h − m + δ`, with
  `δ = #(holes > h) − #(holes < f(h)) ∈ [−2, 2]`.
* **Core hole** (in between): `2h − m ∈ [−2, 3]` and `shadow ≤ 3`.

The sides can be read off from counts: `h` is low, core or high according as
`h − #(holes < h)` is `<`, `=` or `> |Lo|`.

*Proof.*

* *Low hole.* `h` has `j = h − #(holes < h) ≥ 1` elements of `X` below it, all
  of them in `Lo`, and `j ≤ |Lo| − 1 ≤ |Hi|`. It faces the `j`-th largest
  element `f` of `X`, which satisfies `m + 1 − f − #(holes > f) = j`.
  Subtracting gives the formula. Both counts are at most 2, because `h` is
  counted in neither.
* *High hole.* It has `j = m − h − #(holes > h)` elements of `X` above it, and
  `j ≤ |Hi| − 1 ≤ |Lo| − 1`. It faces `x_j = j + #(holes < x_j)`. Subtract.
* *Core hole.* `max Lo = |Lo| − 1 + u`, where `u = #(holes < max Lo)`. At most
  `3 − u` holes lie between `max Lo` and `min Hi`. So
  `|Lo| + u ≤ h ≤ |Lo| + 2`, which gives `2h − m ∈ [−2, 2]` for even `m` and
  `[−1, 3]` for odd `m`. The shadow is `h − max Lo ≤ 3`.
* *Sides.* The count criterion holds because
  `h < max Lo ⟺ #(X < h) ≤ |Lo| − 1` and
  `h > min Hi ⟺ #(X < h) ≥ |Lo| + 1`. ∎

**Lemma 3.3 (finitely many affine candidates).** Every spiral deal satisfies
`(a, b, c) = P·m + Q` for one of finitely many pairs `(P, Q) ∈ (ℚ³)²`.

*Proof.* The three shadows are three distinct numbers equal to `a`, `b` and
`e = ε(c − b)` (with `ε = ±1`) in some order. Fix:

* the sides (27 choices);
* the matching `π` from holes to `{a, b, e}` (6 choices);
* the sign `ε` (2 choices).

That is 324 systems. Each hole gives one linear equation in `(a, b, c)`:

* `m − 2h + δ = len_π(h)` for a low hole;
* `2h − m + δ = len_π(h)` for a high hole;
* `2h − m = κ` for a core hole.

All 324 matrices are nonsingular, with `|det| ∈ {1, …, 15, 18, 21, 27}`
(computation C2; `cert.py`, `cert2.py` and `spiral21.cpp` agree). Solving gives
`(a, b, c) = P·m + Q`, where `P` depends only on the system and `Q` depends
linearly on the defect vector, which ranges over the box of Lemma 3.2. ∎

Counts: 19,790 distinct `(P, Q)` in the tight box of Lemma 3.2 (`cert2.py`).
EE's wider box (`δ ∈ [−3, 3]`, `κ ∈ [−6, 18]`) gives a superset of 170,923
(`cert.py`). Either box is sound.

**Lemma 3.4 (stabilisation).** Fix `(P, Q)` and a residue class
`m ≡ ρ (mod D₂)`, where `D₂ = lcm(denominators of P, Q, and 2)`, on which
`P·m + Q` is integral. Then the outcome of the spiral test on `P·m + Q` is the
same for all `m > B` in the class. Here `B` is the largest root of the
non-constant affine forms compared along the path the test takes for large `m`.

*Proof.* On the class, `|Lo| = ⌈(m − 2)/2⌉` is an affine function of `m`
(`m/2 − 1` or `(m − 1)/2`, fixed by `ρ`, because `D₂` is even). So is every
quantity the test computes from `a`, `b`, `c`, `m` and `|Lo|`:

* `e`, the counts `#(holes < y)`, the indices `j`;
* the facing labels, found from the self-consistency equations of Lemma 3.2;
* the shadows.

The test is a finite decision tree, and each branch compares two such affine
forms. A form with nonzero slope has one sign beyond its root, and a constant
form has one sign everywhere. Run the tree once with every comparison decided
"for large `m`", and record the roots met. For every `m > B` in the class, each
comparison on that path comes out the same way, so the concrete test follows
the same path to the same outcome. ∎

**What is argued and what is computed.**

* *Argued by hand:* Lemmas 3.1–3.4, and the soundness of evaluating the decision
  tree symbolically.
* *Computed (C2), exact rational arithmetic:*
  * running the tree for every `(P, Q)` and every integral class;
  * the value of `B`;
  * the list of classes whose outcome is "deal" (**alive**);
  * the comparison of their union with Theorem W over one full period.

**Theorem 3.5 (classification, for `m > 288`).** For `m > 288` (C2a; C2b gives
`m > 88`), `(L, 2, 1)` has a spiral deal if and only if `L` is outside the set
of Theorem W.

The alive classes are 44 residue classes of 22 pairs `(P, Q)`, with moduli 6,
10, 14, 18, 22, 26, 30, 42. The lcm of the moduli is 90090 in `m`.

*Proof.* Let `m > 288` and suppose a spiral deal exists. By Lemma 3.3 its
triple is `P·m + Q` for some candidate, and `m` lies in an integral class of
that candidate. By Lemma 3.4 and C2, that class is alive. So `m` is in the
union of the alive classes.

Conversely, if `m` is in an alive class, Lemma 3.4 gives a deal at `m`.

The union of the alive classes has period dividing 90090. The Theorem W set,
in `m`, has period 45045, which divides 90090. C2 compares the two sets on one
full period `m ∈ [289, 90379)` (C2a) and `[89, 90179)` (C2b) and finds 0
mismatches. ∎

The 22 alive types, as printed by both certificates: `(a, b, c) = P·m + Q`, with
`m` in the listed classes.

| `P` | `Q` | `m` classes | row of §4 |
|---|---|---|---|
| (1, 1, 2/3) | (0, −1, −1) | 0, 3 mod 6 | B |
| (1, 1, 2/3) | (−1, 0, −2/3) | 1, 4 mod 6 | A |
| (1, 3/5, 4/5) | (0, −1, −1) | 0, 5 mod 10 | E |
| (3/5, 1, 4/5) | (−3/5, 0, −4/5) | 1, 6 mod 10 | D |
| (1/5, 1, 2/5) | (1/5, 0, 2/5) | 4, 9 mod 10 | C |
| (1, 3/7, 2/7) | (0, 2/7, −1/7) | 4, 11 mod 14 | F |
| (3/7, 5/7, 6/7) | (−5/7, −6/7, −3/7) | 4, 11 mod 14 | — |
| (1/3, 1/3, 4/9) | (1, 0, 1) | 0, 9 mod 18 | — |
| (5/9, 1/3, 2/9) | (13/9, 2/3, −2/9) | 1, 10 mod 18 | — |
| (5/9, 7/9, 8/9) | (−7/9, −8/9, −4/9) | 5, 14 mod 18 | G |
| (1, 1/3, 4/9) | (0, 0, 1/3) | 6, 15 mod 18 | — |
| (1/3, 1/3, 4/9) | (0, 1, 4/3) | 6, 15 mod 18 | — |
| (5/11, 3/11, 4/11) | (1, 0, 1) | 0, 11 mod 22 | J |
| (9/11, 7/11, 10/11) | (−10/11, −9/11, −5/11) | 6, 17 mod 22 | H |
| (3/11, 7/11, 2/11) | (4/11, 13/11, −1/11) | 6, 17 mod 22 | — |
| (3/11, 5/11, 4/11) | (−2/11, 15/11, 12/11) | 8, 19 mod 22 | I |
| (3/13, 7/13, 8/13) | (5/13, 3/13, 9/13) | 7, 20 mod 26 | K |
| (9/13, 5/13, 2/13) | (9/13, 5/13, 2/13) | 12, 25 mod 26 | M |
| (1/3, 3/5, 4/5) | (0, 0, 0) | 0, 15 mod 30 | — |
| (7/15, 1/3, 4/15) | (17/15, 2/3, −1/15) | 4, 19 mod 30 | — |
| (1/5, 3/5, 8/15) | (1/5, 3/5, 1/5) | 9, 24 mod 30 | — |
| (1/3, 3/7, 2/7) | (2/3, 1, 0) | 7, 28 mod 42 | — |

Every type is integral on two classes of `m` mod `D₂`, of both parities, so
each covers one class of `L` modulo `D₂/2`. The ten types marked "—" cover
only classes that rows A–M already cover; the period comparison shows this.

---

## 4. The twelve existence rows

**General facts.** `X = {0..m} ∖ {a, b, c}` has `m − 2` elements, and
`|Lo| = ⌈(m − 2)/2⌉`. By Lemma 3.2:

* hole `h` is **low** iff `h − #(holes < h) < |Lo|`, and **high** iff it is
  `> |Lo|`;
* a low hole with `j = h − #(holes < h)` faces `f = m + 1 − j − #(holes > f)`;
* a high hole with `j = m − h − #(holes > h)` faces `x_j = j + #(holes < x_j)`;
* a hole above every element of `X` faces 0.

In each row below, the three shadows are a permutation of `{a, b, e}`, and
`a`, `b`, `e` are distinct with `e < b`. By the Spiral Lemma the spiral over
`X` is then a valid long leg. So every row gives a valid deal for every `p` in
its range.

The entries below were computed by hand. `rows_check.py` confirms every entry
(side, facing label, shadow, which length it equals) and every deal from the
definition for `p ≤ 300`. FF's `rows.py` checked the deals for `L ≤ 5000`.

Notation: L/H = low/high; "faces" is `f(h)`; "sh" is the shadow.

| row | `L` class (range) | `m` | holes `a`; `b → c`; `e` | side test | hole: side, `j`, faces, sh = length |
|---|---|---|---|---|---|
| A | `≡ 1 (3)`, `L ≥ 4` | `3q+1`, `q ≥ 2` | `a = 3q`; `3q+1 → 2q`; `e = q+1` | `#X<2q = 2q > |Lo| = ⌈(3q−1)/2⌉` | `a`: H, 0, 0, `3q = a`. `b`: H, 0, 0, `3q+1 = b`. `c`: H, `q−1`, `q−1`, `q+1 = e` |
| B | `≡ 0 (3)`, `L ≥ 3` | `3q`, `q ≥ 2` | `a = 3q`; `3q−1 → 2q−1`; `e = q` | `2q−1 > ⌈(3q−2)/2⌉` | `a`: H, 0, 0, `a`. `b`: H, 0, 0, `b`. `c`: H, `q−1`, `q−1`, `q = e` |
| C | `≡ 1 (5)`, `L ≥ 6` | `5p+4`, `p ≥ 1` | `a = p+1`; `5p+4 → 2p+2`; `e = 3p+2` | `#X<2p+2 = 2p+1 < ⌈(5p+2)/2⌉` | `a`: L, `p+1`, `4p+3`, `3p+2 = e`. `b`: H, 0, 0, `b`. `c`: L, `2p+1`, `3p+3`, `p+1 = a` |
| D | `≡ 3 (5)`, `L ≥ 3` | `5p+6`, `p ≥ 0` | `a = 3p+3`; `5p+6 → 4p+4`; `e = p+2` | `3p+3 > ⌈(5p+4)/2⌉` | `a`: H, `2p+1`, `2p+1`, `p+2 = e`. `b`: H, 0, 0, `b`. `c`: H, `p+1`, `p+1`, `3p+3 = a` |
| E | `≡ 2 (5)`, `L ≥ 7` | `5p+5`, `p ≥ 1` | `a = 5p+5`; `3p+2 → 4p+3`; `e = p+1` | `3p+2 > ⌈(5p+3)/2⌉` | `a`: H, 0, 0, `a`. `b`: H, `2p+1`, `2p+1`, `p+1 = e`. `c`: H, `p+1`, `p+1`, `3p+2 = b` |
| F | `≡ 1 (7)`, `L ≥ 8` | `7p+4`, `p ≥ 1` | `a = 7p+4`; `3p+2 → 2p+1`; `e = p+1` | `#X<3p+2 = 3p+1 < ⌈(7p+2)/2⌉` | `a`: H, 0, 0, `a`. `b`: L, `3p+1`, `4p+3`, `p+1 = e`. `c`: L, `2p+1`, `5p+3`, `3p+2 = b` |
| G | `≡ 2 (9)`, `L ≥ 11` | `9p+5`, `p ≥ 1` | `a = 5p+2`; `7p+3 → 8p+4`; `e = p+1` | `5p+2 > ⌈(9p+3)/2⌉` | `a`: H, `4p+1`, `4p+1`, `p+1 = e`. `b`: H, `2p+1`, `2p+1`, `5p+2 = a`. `c`: H, `p+1`, `p+1`, `7p+3 = b` |
| H | `≡ 3 (11)`, `L ≥ 3` | `11p+6`, `p ≥ 0` | `a = 9p+4`; `7p+3 → 10p+5`; `e = 3p+2` | `7p+3 > ⌈(11p+4)/2⌉` | `b`: H, `4p+1`, `4p+1`, `3p+2 = e`. `a`: H, `2p+1`, `2p+1`, `7p+3 = b`. `c`: H, `p+1`, `p+1`, `9p+4 = a` |
| I | `≡ 5 (11)`, `L ≥ 5` | `11p+8`, `p ≥ 0` | `a = 3p+2`; `5p+5 → 4p+4`; `e = p+1` | (`p ≥ 1`) `#X<5p+5 = 5p+3 < ⌈(11p+6)/2⌉` | `a`: L, `3p+2`, `8p+7`, `5p+5 = b`. `c`: L, `4p+3`, `7p+6`, `3p+2 = a`. `b`: L, `5p+3`, `6p+6`, `p+1 = e` |
| J | `≡ 8 (11)`, `L ≥ 8` | `11p`, `p ≥ 1` | `a = 5p+1`; `3p → 4p+1`; `e = p+1` | `#X<5p+1 = 5p−1 < ⌈(11p−2)/2⌉` | `b`: L, `3p`, `8p+1`, `5p+1 = a`. `c`: L, `4p`, `7p+1`, `3p = b`. `a`: L, `5p−1`, `6p+2`, `p+1 = e` |
| K | `≡ 4 (13)`, `L ≥ 4` | `13p+7`, `p ≥ 0` | `a = 3p+2`; `7p+4 → 8p+5`; `e = p+1` | (`p ≥ 1`) `3p+2 < ⌈(13p+5)/2⌉ < 7p+3` | `a`: L, `3p+2`, `10p+6`, `7p+4 = b`. `b`: H, `6p+2`, `6p+3`, `p+1 = e`. `c`: H, `5p+2`, `5p+3`, `3p+2 = a` |
| M | `≡ 9 (13)`, `L ≥ 9` | `13p+12`, `p ≥ 0` | `a = 9p+9`; `5p+5 → 2p+2`; `e = 3p+3` | `5p+4 < ⌈(13p+10)/2⌉ < 9p+7` | `c`: L, `2p+2`, `11p+11`, `9p+9 = a`. `b`: L, `5p+4`, `8p+8`, `3p+3 = e`. `a`: H, `4p+3`, `4p+4`, `5p+5 = b` |

**The algebra, row by row.** Each line gives the side inequality at the smallest
`p` (or `q`) and in general, and the facing computations. In every case the
general side inequality follows from the stated one by comparing slopes.

* **A.** `q = 2`: `|Lo| = 3 < 4`. In general `⌈(3q−1)/2⌉ < 2q ⟺ q ≥ 2`. Hole
  `2q` has `3q−1−2q = q−1` elements of `X` above it and faces `x_{q−1} = q−1`.
  Holes `3q` and `3q+1` have none and face 0.
* **B.** `q = 2`: `|Lo| = 2 < 3`. `#X > 2q−1` is `q − 1`, and `2q−1` faces
  `q−1`.
* **C.** `p = 1`: `|Lo| = 4 > 3`. In general `(5p+2)/2 ≥ 2p+2` for `p ≥ 2`.
  * `p+1`: `j = p+1`, faces `5p+5−(p+1)−1 = 4p+3` (hole `m` above it).
  * `2p+2`: `j = 2p+1`, faces `3p+3`.
* **D.** `p = 0`: `|Lo| = 2 < 3`; `(5p+5)/2 ≤ 3p+2` for `p ≥ 1`.
  * `3p+3`: `j = (2p+2) − 1 = 2p+1` (hole `4p+4` above).
  * `4p+4`: `j = p+1`.
  * Both face `x_j = j`.
* **E.** `p = 1`: `|Lo| = 4 < 5`.
  * `3p+2`: `j = 2p+1` (hole `4p+3` above).
  * `4p+3`: `j = p+1`.
* **F.** `p = 1`: `|Lo| = 5 > 4`.
  * `2p+1`: `j = 2p+1`, faces `7p+5−(2p+1)−1 = 5p+3`.
  * `3p+2`: `j = 3p+1`, faces `4p+3`.
* **G.** `p = 1`: `|Lo| = 6 < 7`; `(9p+4)/2 ≤ 5p+1` for `p ≥ 2`.
  * `j` = `4p+1`, `2p+1`, `p+1` for `5p+2`, `7p+3`, `8p+4` respectively.
  * Each faces `x_j = j`, because `j < 5p+2`.
* **H.** `p = 0`: `|Lo| = 2 < 3`.
  * `j` = `4p+1`, `2p+1`, `p+1` for `7p+3`, `9p+4`, `10p+5`.
* **I.** `p = 1`: `|Lo| = 9 > 8`.
  * `3p+2`: `j = 3p+2`, faces `11p+9−(3p+2) = 8p+7` (no hole above).
  * `4p+4`: `j = 4p+3`, faces `7p+6`.
  * `5p+5`: `j = 5p+3`, faces `6p+6`.
  * At `p = 0` (`m = 8`, holes 2, 4, 5) the holes 4 and 5 are core holes with
    shadows 1 and 2, and hole 2 faces 7 with shadow 5. Then
    `{5, 1, 2} = {b, e, a}`, so the row is valid there too.
* **J.** `p = 1`: `|Lo| = 5 > 4`.
  * `j` = `3p`, `4p`, `5p−1`.
  * Faces `11p+1−j` = `8p+1`, `7p+1`, `6p+2` (no holes above any of them).
* **K.** `p = 1`: `|Lo| = 9`, and `5 < 9 < 10`.
  * Low hole `3p+2`: `j = 3p+2`, faces `13p+8−(3p+2) = 10p+6`, which is above
    `8p+5`.
  * `7p+4`: `j = 6p+2`, faces `x_{6p+2} = 6p+3` (hole `3p+2` below it).
  * `8p+5`: `j = 5p+2`, faces `5p+3`.
  * At `p = 0` (`m = 7`, holes 2, 4, 5) the holes 4 and 5 are core holes with
    shadows 1 and 2, and hole 2 faces 6 with shadow 4. Then
    `{4, 1, 2} = {b, e, a}`.
* **M.** `|Lo| ≥ 5p+5 ⟺ 3p ≥ 0`, and `|Lo| ≤ 9p+6 ⟺ 13p+11 ≤ 18p+12`.
  * `2p+2`: `j = 2p+2`, faces `11p+11`.
  * `5p+5`: `j = 5p+4`, faces `13p+13−(5p+4)−1 = 8p+8` (hole `9p+9` above it).
  * `9p+9`: `j = 4p+3`, faces `x_{4p+3} = 4p+4` (hole `2p+2` below it).
  * Worked example at `p = 0`: holes 2, 5, 9; spiral `0,12,1,11,3,10,4,8,6,7`.

**Coverage.** The rows cover every `L ≥ 3` in `L ≡ 0, 1 (3)`,
`1, 2, 3 (5)`, `1 (7)`, `2 (9)`, `3, 5, 8 (11)`, `4, 9 (13)`. Each row's first
value is the first member of its class that is at least 3, except row F, whose
class also contains `L = 1`. By §0, this is the complement of the failing set.
Rows A–E are README Theorem 13.1 (Proved).

---

## 5. The finite computations the proof depends on

All programs were compiled with `g++ -O2` into `/tmp`. "Rerun 7 Dec" means
rerun for this document, with output in `results/`.

**C1. Exhaustive enumeration of all deals of `(L, 2, 1)`, `3 ≤ L ≤ 475`.**

* *Statement.* For `3 ≤ L ≤ 475` (in fact `≤ 1081`):
  * no deal exists exactly for the `L` in the Theorem W set (20 values up to 475, the first 44, 59, 89, 125);
  * every deal with `L ≥ 33` alternates;
  * there are 58 non-alternating deals, all with `L ≤ 32` and `D ≤ 7`.
* *Needed for.* Theorem W for `3 ≤ L ≤ 475` (which includes `L = 44`), and
  Theorem A for `33 ≤ L ≤ 475`.

| | program | range | command | result |
|---|---|---|---|---|
| C1a | `../../referee_why44_FF/dfs.cpp` (FF) | `3..1081` | `./dfs 1 3 1081 2 1` | file `../../referee_why44_FF/results/mode1_21_3_1081.txt`: 47 failures up to 1081, matching the formula; 58 non-alternating deals, last at `L = 32`, none for `33 ≤ L ≤ 1081` (re-read 7 Dec) |
| C1b | `alldeals.cpp` (helper) | `3..600` | `./alldeals 3 600 2 1 \| python3 -B alt_check.py` | rerun 7 Dec, `results/alldeals_21_3_600.txt`: 1777 deals, 58 non-alternating (last `L = 32`, `D ≤ 7`); 26 failures up to 600, matching the formula |
| C1c | `../../referee_why44_EE/exh.cpp` (EE) | `3..150` | `./exh 3 150` | rerun 7 Dec, `results/exh_21_3_150.txt`; EE reports `3..200` |

*Cross-checks.*

* The per-`L` total deal counts of C1a and C1b are **identical for every
  `3 ≤ L ≤ 600`**, and C1c agrees with both for `L ≤ 150`.
* `exh.cpp` enumerates the short legs first and then the signs of the forced
  long leg. The other two are deal-order searches written independently.
* Also: `coordinator_check.cpp`, existence only, `L ≤ 490` (README §13; not rerun).

**C2. The stabilisation certificate (Lemma 3.4, Theorem 3.5).**

* *Statement.*
  * All 324 systems are nonsingular, with `|det| ∈ {1..15, 18, 21, 27}`.
  * For every candidate `(P, Q)` and every integral class, the symbolic test has
    largest crossing point `B ≤ 288` (wide box) or `B ≤ 88` (tight box).
  * Exactly 44 classes (22 types) are alive, with lcm of moduli 90090.
  * Their union agrees with the Theorem W set on a full period.
* *Needed for.* Theorem W for `L ≥ 476`, non-existence direction.

| | program | box | command | result |
|---|---|---|---|---|
| C2a | `../../referee_why44_EE/cert.py` (EE) | `δ ∈ [−3,3]`, `κ ∈ [−6,18]` | `python3 -B cert.py` | rerun 7 Dec, `results/certificates.txt`: 170,923 candidates, `B = 288`, 44 alive classes / 22 types, 0 mismatches on `m ∈ [289, 90379)` |
| C2b | `cert2.py` (this folder; no code shared with C2a) | tight box of Lemma 3.2 | `python3 -B cert2.py` | 7 Dec, `results/certificates.txt`: 19,790 candidates, `B = 88`, the same 44 classes / 22 types, 0 mismatches on `m ∈ [89, 90179)` |

`cert2.py` differs from `cert.py` in:

* the candidate box;
* the solver (Cramer with integer adjugates);
* the side and facing computation, which uses the counting criteria of Lemma 3.2
  with the unique self-consistent count, instead of indexing `X`.

It asserts that this count is unique on every path.

**C3. Small-`m` spiral classification (cross-check; not logically needed).**
C1 already decides every `L ≤ 475`, which covers everything below both
certificate thresholds.

| | program | range | command | result |
|---|---|---|---|---|
| C3a | `cert.py --concrete` (EE) | `m = 36..400` | `python3 -B cert.py --concrete 36 400` | rerun 7 Dec: 0 mismatches for `L ≥ 33` |
| C3b | `cert2.py --concrete` | `m = 4..500` | `python3 -B cert2.py --concrete 4 500` | 7 Dec: 0 mismatches for every `L = 1..497`; a spiral deal exists for every `L` outside the set |
| C3c | `spiral21.cpp` (helper) | `L = 3..5000` | `./spiral21 3 5000` | rerun 7 Dec, `results/spiral21_21_3_5000.txt`: L with no spiral deal = the formula exactly (234 values in `33..5000`); 0 walk-check failures. The helper reports `L ≤ 20000` (`results/fail_L_2_1.txt`). |

**C4. Rows (cross-check of hand algebra in §4; not logically needed).**

* `python3 -B rows_check.py 300`: every side, facing label and shadow of §4
  and every deal, `p ≤ 300`. ALL OK, 7 Dec.
* FF `rows.py`: deals for `L ≤ 5000`.
* EE `rows.py 500 1450`: deals for `p ≤ 500` (see Correction 8).

**C5. Residue arithmetic** (§0): checked by hand. It is also implicit in the
0-mismatch comparisons of C2.

---

## 6. What remains computer-checked with no hand argument

* **Theorem W for `3 ≤ L ≤ 475`, including `L = 44`.** This is exhaustive search
  only (C1). Claim K is the only step of §2 that needs `m ≥ 479`; at `m = 47`
  the hand argument does not go through, and no hand argument for `L = 44` is
  known.
* **Alternation for `33 ≤ L ≤ 475`** (C1).
* **Which candidate classes are alive, and `B`** (C2). The method (Lemma 3.4)
  is argued. The run over about 20,000 (or 170,000) candidates is not, though
  two independent programs agree.
* **Non-singularity and the determinant list of the 324 systems** (C2). These
  are routine 3×3 determinants that were not done by hand.
* **The period comparison** of the alive union with the formula (C2), done by
  enumeration over one period rather than by residue arithmetic. For the
  covering direction the twelve rows of §4 give a hand argument. The other
  direction, that no alive class meets the failing set, is checked only by
  this enumeration.

Not used in the proof, kept as context: the 27 tent-map solutions
(`leading21.py`, rerun 7 Dec: 27), the counterexamples for `(L, 3, 1)` and
`(L, 2, 2)` in `REPORT.md` §1, and the density computations.

## Files

* `PROOF.md`: this document.
* `cert2.py`: the independent tight-box certificate (C2b, C3b).
* `alt_check.py`: reads `alldeals` output (C1b).
* `rows_check.py`: the §4 table (C4).
* `results/alldeals_21_3_600.txt`, `results/exh_21_3_150.txt`,
  `results/certificates.txt`, `results/spiral21_21_3_5000.txt`: run summaries
  (7 Dec 2026).

## Referee notes (added by the coordinator, 7 Dec)

Referees LL and MM (`src/attack2/referee_why44_LL`, `_MM`) found no gap. Their
points, none affecting the argument:

1. Claim K uses `b + e > m` in the case `σ(a) = b`; this needs `m > 6K + 5 = 347`,
   implied by `m ≥ 479`. Add it to "The conditions used".
2. §2.2 step 7 uses `p_2 > 1`: if `k = 2` then `p_2 = D ≥ 12`; if `k ≥ 4` then
   label 1 is unvisited.
3. §2.4(iv): read "its shadow is smaller than `a` and `b`".
4. §2.4(ii): the sharp distance for the second free label is `2D − 3`; and the
   sharp bounds in sub-case (γ) are `m ≤ 55, 67, 40, 28` (the text's 66, 78 are
   valid but loose).
5. The remark on row F ("whose class also contains `L = 1`") is unnecessary.
6. The independent exhaustive ranges: all deals for `3 ≤ L ≤ 1081` (referee FF),
   `≤ 600` (`alldeals`), `≤ 362` (MM), `≤ 200` (LL, EE); spiral deals by brute
   force over all hole triples for `m ≤ 478` (MM).

<!-- Helper hand-back, saved verbatim by the coordinator. -->

# Deals with repeated hubs on stems of length 2 (and 3)

The harness would not let me write `REPORT.md`, so this message is the report; please save it as `src/attack2/explore/deal23/REPORT.md`. All work is in `src/attack2/explore/deal23/` (160 KB, scripts and outputs). I edited no other file and committed nothing. Every argument below is "argument written, not refereed".

## What was found

1. **For stems of length 2 the deal lemma is already in the README.** Lemma 21.2 allows repeated hubs. With `k = D` it is Lemma 22.17 for `A = 2`.
   - At the offset-`J` seam of every §20 base, every hub is eligible. So a deal reaches size `b0 + d_i` on hub `i` exactly when the shifts `h_i − J`, each taken `d_i` times, form a jump multiset.
   - The condition "mid above the seam" cannot be dropped (Prop. 1).
   - The `M = 1` bases of Theorem 20.11 have a usable seam when `J ≡ 3 (mod 4)`, and none when `J ≡ 2 (mod 4)` (Prop. 2).
2. **General deals reach almost every size vector, and one linear condition explains nearly all of what they miss.**
   - The necessary condition is the *sum condition* (Prop. 3): for some placement of the sizes on the hubs, `Σ_i (h_i − J)(M_i − b0) = 0`.
   - I computed the exact reach for every size vector in the ranges of Table 1 (`J = 3..15`). A vector is reached **if and only if** the sum condition holds, except for one vector per range, both proved unreachable (Prop. 4):
     - `(2,2,2,1,…,1)` when `J ≡ 0 (mod 4)` or `J = 6`;
     - `(3,3,2,…,2)` when `J ≡ 2 (mod 4)`.

     This is an **Observation** in those ranges.
   - The deal goes far beyond Theorem 21.5:
     - `J = 10`, sizes `2..6`: Theorem 21.5 reaches 0 vectors, the deal 996 of 1001.
     - `J = 7`, sizes `1..5`: Theorem 21.5 reaches 80, the deal 325 of 330.
   - The same picture holds for stems of length 3 with the stored cores (Table 3).
3. **What the sum condition rules out, for every `J` (Proved).** Deals from the §20 bases never reach:
   - `(x+c, x, …, x, x−c)`, from every base whose shifts sum to 0;
   - `(x, …, x, y)` with `y ≠ x`, when 0 is not a shift (`J ≡ 0 mod 4`, `J = 6`);
   - **`J = 3` with three distinct sizes.** For `J = 3` the deal reaches exactly the vectors with a repeated size, which is Theorem 21.5's set (Prop. 5).

   The README sweeps find placements for all of these, so the gap needs new bases, not new deals. With the 174 stored `J = 3` bases and general deals at all their seams, 1060 of the 1140 three-distinct-size vectors with sizes `≤ 20` are reached, but there is no rule (dead end).
4. **New rules with proofs.**
   - **Theorem F: the first unequal-hub result for `J ≡ 2 (mod 4)`.** It uses chains of reversal rows and sandwich rows inside the Family 4 shift set `F = [−(k+1), k] ∖ {−k, −1}`.
   - **Theorem G: hubs of size 1 for `J ≡ 3 (mod 4)`**, dealt on the Theorem 20.11 base. Theorem 21.5(a) excluded these.
   - **Theorem M: one large middle hub absorbs any deal that satisfies the sum condition.** It rests on the minimal-atom lemma (Lemma Z).
   - **Theorem A3: Theorem 21.5 for stems of length 3 at `J = 4, 5, 6, 7`**, given the stored cores.
5. **Which integer multisets are jump multisets.**
   - Proved:
     - `{a^e, (−a)^e}` is a jump multiset if and only if `a` divides `e`. The brief's first failure `{2,2,2,−2,−2,−2}` is this case.
     - A comb/sandwich lemma.
     - The minimal-atom lemma.
   - **Conjecture IS:** a multiset with sum 0 whose support together with 0 is an interval is a jump multiset. No failure was found:
     - exhaustively for `D ≤ 9` (122 multisets);
     - for 648 multiplicity patterns on full or punctured windows;
     - for 3000 random multisets with `D` up to about 45.

     I could not prove it.
   - Two web searches found no integer analogue of M. Hall's 1952 theorem and no characterisation of displacement multisets. Novelty is **not** established.

## 1. Setting, and the deal for `A = 2`

A *jump multiset* is `{ρ(x) − x : x ∈ [1, D]}` for some permutation `ρ` of `[1, D]`.

**Prop. 1 (the right statement for `A = 2`).**
- (i) Lemma 21.2 with `k = D` and repeated hubs is the deal: it inserts `D` leaves at one seam.
- (ii) The eligibility condition "mid `> p`" is necessary as well as sufficient.
- (iii) Every hub is eligible at these seams: `(2J, J)` for Theorems 20.6 and 20.7; `(5, 2)` for Theorem 20.3 at `J = 3`; `(10, 4)` for Theorem 20.3 at `J = 6`.
- (iv) The Theorem 20.6 placement at `M = 1` is a Lemma 22.1 core with `q = 1`, so Lemma 22.17 applies to it as written.

*Proof.*
- (ii) Suppose a leaf is added to a hub whose mid is `≤ p`.
  - The mid–hub edge has both ends `≤ p`, so its length is `≤ τ`.
  - The new leaf has length `τ + σ ≥ τ + 1`.
  - So lengths do not decrease along centre–mid–hub–leaf. Theorem 7 is an "if and only if", so the result is not a growth placement.
- (iii) The mids are always above the seam:
  - Theorem 20.6: mids are `JM + e ≥ JM + J + 1 > 2J`.
  - Theorem 20.7 (`M ≥ 2`): mids are `≥ JM + J ≥ 3J`.
  - `J = 3`: mids are `≥ 3M + 3 > 5`.
  - `J = 6`: mids are `≥ 6M + 6 > 10`.
- (iv) This is noted in the README after Lemma 22.1. ∎

By Lemma 21.1, a seam at which every hub is eligible has `q = 0`, so its offset is `J`. I scanned every seam of the bases for `J = 3..14`, `M ≤ 3`: every seam found has offset `J`.

**Hub shifts `h − J` of the bases** (`t_bases.py`, `m1seam.py`):

| base | base size `b0` | shifts |
|---|---|---|
| Family 1 (`J = 2k+1 ≡ 1`), Family 3 (`J ≡ 3`, `J ≥ 7`), Theorem 20.3 at `J = 3` | 1, 2, 1 | `[−k, k]` |
| Family 2 (`J = 2k ≡ 0`), Theorem 20.3 at `J = 6` | 1 | `[−k, k] ∖ {0}` |
| **Family 4** (`J = 2k ≡ 2`, `J ≥ 10`, `k` odd) | 2 | **`F = [−(k+1), k] ∖ {−k, −1}`** |
| Theorem 20.11, `J ≡ 3`, `M = 1` | 1 | `S′ = [−(k+1), k] ∖ {−(k−1)}`, sum `−2` |
| Theorem 20.11, `J ≡ 2`, `M = 1` | 1 | no seam at all (`J ≤ 402`, **Observation**) |

For Family 4, `H = {k−1} ∪ [k+1, 2k−2] ∪ [2k, 3k]`, so subtracting `2k` gives `F`.

**Prop. 2.** For `J ≡ 3 (mod 4)`, `J ≥ 7`, the Theorem 20.11 placement of `S(J,2,1)` has the seam `(2J−1, J−1)`. Its offset is `J`, every hub is eligible, and the shifts are `S′`.

*Proof.*
- In Lemma 20.10 the hubs and leaves fill `[1, 2J−1] ∪ {2J+1}`, and every mid is `≥ 2J`.
- In the family, `f(2k+2) = 4k+3 = 2J+1`. So cell `2J+1` is a leaf of hub `J+1`, of length `J`.
- Hence every hub is `≤ 2J−1`.
- The edges with upper end `≤ 2J−1` are the other `J−1` leaves, with lengths `[1, J−1]`.
- Every other edge has upper end `> 2J−1` and length `≥ J`.
- `H = {k, k+1} ∪ [k+3, 3k+1]`, and subtracting `J` gives `S′`. ∎

`m1seam.py` confirms, for every `J ≤ 403` with `J ≡ 2, 3 (mod 4)`:
- for `J ≡ 3`: this seam, its uniqueness, and the shift set `S′`;
- for `J ≡ 2`: no seam.

## 2. The sum condition and what it forbids

**Prop. 3 (Proved).** For any sequence of Lemma 21.2 insertions at seams of offset `c`, the total increments satisfy `Σ d_i (h_i − c) = 0`.

*Proof.* Hubs do not move. In each insertion `Σ(π(i) − σ(i)) = 0`, because `σ` and `π` are bijections of the same set. ∎

Consequences for every `J`:
- `(x+c, x^{J−2}, x−c)` is never reached when the shifts sum to 0: the weighted sum is `c(t − t′)` with `t ≠ t′`.
- With punctured shifts, `(x^{J−1}, y)` with `y ≠ x` is never reached: the weighted sum is `(y − x)·t` with `t ≠ 0`.
- With `S′`, `(x+1, x^{J−2}, x−1)` needs `−2(x−1) + t − t′ = 0`, so it is reachable only if `2(x−1) ≤ 2k+1`.

**Prop. 4 (two exceptions; Proved).** These vectors satisfy the sum condition but are never reached.
- `(2,2,2,1^{J−3})` with punctured shifts. The deal has `D = 3` with three distinct nonzero shifts. A jump on `[1, 3]` has absolute value at most 2, and no three distinct elements of `{±1, ±2}` sum to 0.
- `(3,3,2^{J−2})` with shifts `F`. Here `D = 2`, which forces the jumps `{1, −1}`, and `−1 ∉ F`.

**Prop. 5 (`J = 3`; Proved).** From the Theorem 20.3 base (shifts `−1, 0, 1`), deals reach exactly the vectors with two equal sizes.
- *Necessity:* the sum condition says `d_1 = d_{−1}`.
- *Sufficiency:* `{1, −1}^d` (swaps) together with zeros is a jump multiset.

### Table 1: exact reach (`table.py`)

All size multisets in each range are counted, including sizes below `b0`.

| J | sizes | vectors | Thm 21.5 | F/G (new) | deal reach | sum condition |
|---|---|---|---|---|---|---|
| 3 | 1..8 | 120 | 64 | 0 | 64 | 64 |
| 4 | 1..7 | 210 | 28 | 0 | 75 | 75 |
| 5 | 1..6 | 252 | 126 | 0 | 204 | 204 |
| 6 | 1..5 | 210 | 35 | 0 | 175 | 176 |
| 7 | 1..5 | 330 | 80 | 25 | 325 | 325 |
| 8 | 1..4 | 165 | 35 | 0 | 150 | 151 |
| 9 | 1..4 | 220 | 140 | 0 | 218 | 218 |
| 10 | 1..6 | 3003 | 0 | 101 | 996 | 997 |
| 11 | 1..4 | 364 | 63 | 80 | 364 | 364 |
| 12 | 1..3 | 91 | 28 | 0 | 83 | 84 |
| 13 | 1..3 | 105 | 84 | 0 | 104 | 104 |
| 14 | 1..4 | 680 | 0 | 31 | 118 | 119 |
| 15 | 1..3 | 136 | 16 | 63 | 136 | 136 |

- Wherever the last two columns differ, the difference is exactly Prop. 4's vector (`sumcond.txt`).
- For `J = 10` and `14`, every vector containing a 1 is out of reach: there is no `M = 1` base with a seam.
- The README sweeps for `J ≤ 7` say every vector has a placement. What the deal misses in those ranges is exactly Props. 3 and 4.
- Exception lists are in `miss_runs.txt`.

**Observation (reach = sum condition).** In the ranges above, a vector is deal-reachable if and only if the sum condition holds, except for Prop. 4's vectors.

Large-`J` evidence (`verify.txt`): for `J = 16..27`, 10 random vectors each (sizes `≤ 4`). In every case the first sum-zero placement found by local search was already a jump multiset.

## 3. Jump multisets: what is proved

- **Unions.** Put the permutations on consecutive blocks.
- **`{a^e, (−a)^e}` is a jump multiset if and only if `a | e`.**
  - Each element moves one step along its residue chain mod `a`.
  - A permutation of a path that moves every vertex to a neighbour is a product of disjoint adjacent swaps, so every chain has even length.
  - The chains have lengths `⌊2e/a⌋` and `⌈2e/a⌉`. All are even exactly when `a | e`.
  - Conversely, if `a | e`, swap `x ↔ x+a` blockwise.
- **Comb lemma.** Let `Y_1, …, Y_r` be jump multisets with `|Y_i| = w_i − 1`, and let `v = Σ w_i`. Then `{v, −w_1, …, −w_r} ∪ ⋃ Y_i` is a jump multiset, and so is its negative.
  - Proof: visit `x, x+v, x+v−w_1, …, x` as one cycle, and fill each gap of `w_i − 1` points with a block realising `Y_i`.
  - The case `r = 1` is the *sandwich*: if `Y` is a jump multiset of size `v − 1`, then `Y ∪ {±v}` is one.
- **Rotation.** `{p^q, (−q)^p}` is the cyclic shift of `[1, p+q]`.
- **Lemma Z (minimal atoms).** Let `A` be a zero-sum multiset of nonzero integers with no nonempty proper zero-sum sub-multiset. Then `A ∪ {0^{(max A − min A) − |A|}}` is a jump multiset.
  - *Proof.* Order `A` greedily: add a positive when the running sum is `≤ 0`, a negative otherwise.
  - An element of the needed sign always remains, because the remaining sum is minus the running sum.
  - The running sum cannot return to 0 early, since that would be a proper zero-sum part.
  - The partial sums stay in `[min A + 1, max A]`, and they are distinct, since a repeat would give a zero-sum segment.
  - So the elements form one cycle on that interval of `max A − min A` points, and the unvisited points are fixed. ∎
- Every zero-sum multiset splits into minimal atoms.
- **Conjecture IS.**
  - *Statement:* if `ΣX = 0` and `supp X ∪ {0}` is an interval, then `X` is a jump multiset.
  - *Evidence:* `hyp1.txt`, `hyp2.txt`, `hyp3.txt`, counts as in finding 5.
  - *The interval hypothesis matters:* `{±1, ±5, ±5}` at `D = 6` contains `±1` and is not a jump multiset.
  - *Consequence if true:* with the full or punctured base and all sizes `≥ b0 + 1`, reach = the sum condition.

## 4. New rules (centre at 0)

**Theorem F (`J ≡ 2 mod 4`).** Let `J = 2k ≥ 10` with `k` odd and all sizes `≥ 2`. Let the distinct sizes be `v_1 > … > v_r`, with partial sums of multiplicities `N_j`. Then `B(M_1..M_J)` has a growth placement with the centre at 0 if one of the following holds:
- (a) `N_1, …, N_{r−1} ∈ {1, 3, …, k}`;
- (b) `N_1, …, N_{r−1} ∈ {1, 4, 6, …, k−1}`;
- (c) `N_1 = 2`, `v_1 − v_2` is even, and `N_2, …, N_{r−1} ∈ {3, 5, …, k}`.

*Proof.*
- Start from the Theorem 20.7 (Family 4) placement of `S(J,2,v_r)`. Its seam `(2J, J)` (Lemma 21.3) has all hubs eligible, and its shifts are `F`.
- The rows used:
  - `R_N = {0, ±2, …, ±(N−1)}` for odd `N ≤ k`, realised by the reversal of `[1, N]`. Its values are even with absolute value `≤ k−1`, so they lie in `F`.
  - `Y_N = {−3, 0, 1, 2} ∪ {±5, …, ±(N−1)}` for even `4 ≤ N ≤ k−1`. `Y_4` is `1→2, 2→4, 3→3, 4→1`, and `Y_{N+2}` is the sandwich of `Y_N` with `v = N+1`. The values lie in `F` because `k ≥ 5` and `N − 1 ≤ k − 2`.
  - `{2, 2, −2, −2}`, realised by `1→3, 2→4, 3→1, 4→2`.
- The chains are nested: `R_1 ⊂ R_3 ⊂ … ⊂ R_k`; `{0} ⊂ Y_4 ⊂ … ⊂ Y_{k−1}`; `{±2} ⊂ R_3`.
- Let `U_j` be the chain member of size `N_j`. Deal `v_j − v_{j+1}` copies of `U_j`; in case (c), `j = 1`, deal `(v_1 − v_2)/2` copies of `{2, 2, −2, −2}` instead.
- Insert the union with Lemma 21.2. A hub with shift in `U_j ∖ U_{j−1}` ends with `v_j` leaves. ∎

Example: `J = 10`, sizes `(6, 4, 4, 3, 3, 2, 2, 2, 2, 2)`, so `N = 1, 3, 5`.

Related Observation (`rows4.py`): for `J = 10, 14, 18`, the sets of distinct Family 4 shifts that are jump multisets have every size except 2.

**Theorem G (`J ≡ 3 mod 4`, smallest size 1).** Let `J = 2k+1 ≥ 7` and `v_r = 1`. Suppose no even `N_j` follows an odd one (for `j < r`), and `N_{r−1} ≤ J − 4`. Then there is a growth placement with the centre at 0.

*Proof.*
- Use the Theorem 20.11 base and the seam of Prop. 2.
- Take the windows of Theorem 21.5: punctured of radius `N_j/2`, or full of radius `(N_j − 1)/2`.
- Their radius is `≤ k − 2`, so they lie inside `S′`, which lacks only `−(k−1)` within `[−(k−1), k−1]`.
- They nest exactly as in Theorem 21.5. Deal `v_j − v_{j+1}` copies of each.
- Hubs outside `U_{r−1}` keep their one leaf. ∎

This covers part of the case excluded from Theorem 21.5(a): `v_r = 1` with `J ≡ 3 (mod 4)`.

**Theorem M (a big middle hub absorbs).** Take a base with full shifts `[−k, k]`.
- Place the sizes `M_t` on the shifts `t ≠ 0` so that `Σ t (M_t − b0) = 0`.
- Let `E = {t^{M_t − b0}}`, split into minimal atoms `A_1, …, A_s`, and put `z = Σ (max A_i − min A_i − |A_i|)`. Note `z ≤ (k−1)|E|`.

Then every middle size `M_0 ≥ b0 + z` works.

*Proof.* Lemma Z gives each `A_i` with its zeros; add the spare zeros as fixed points; insert with Lemma 21.2. ∎

**Theorem A3 (stems of length 3; Proved given the stored cores).** The stored `q = 2` cores have these shifts:
- `J = 4`: `[−2, 2] ∖ 0`;
- `J = 5`: `[−2, 2]`;
- `J = 6`: `[−3, 3] ∖ 0`;
- `J = 7`: `{0, ±2, ±3, ±4}`.

So Lemma 22.17 with the Theorem 21.5 windows gives `S(J,3,(M_i))` a growth placement with the centre at 0, all sizes `≥ 2`, when:
- `J = 4` or `6` and every multiplicity is even;
- `J = 5` and exactly one multiplicity is odd;
- `J = 7`, using the chain `{0} ⊂ R_3 ⊂ R_5 ⊂ all`, when the largest size has odd multiplicity and every other size even multiplicity.

### Table 3: exact deal reach for `A = 3`, all stored cores

Cores used: `certs_A3`, `certs_A3q1`, and referee M's mixed `q = 1` cores. Each reached vector is Proved given its stored core.

| J | sizes | reached / all |
|---|---|---|
| 4 | 1..6 | 83/126 |
| 5 | 1..5 | 99/126 |
| 6 | 1..4 | 80/84 |
| 7 | 1..4 | 116/120 |
| 8 | 1..3 | 42/45 |
| 9 | 1..3 | 53/55 |
| 10 | 1..3 | 51/66 |
| 11 | 1..3 | 73/78 |

With the `q = 2` cores alone, reach again equals the sum condition, except `(3,3,3,2,2,2)` at `J = 6` (the argument of Prop. 4).

## 5. Checks by my own program

The checkers are `lib23.check` (stems of length 2) and `a3build.check_A` (any `A`), written from the definition. They test:
- labels `0..m` once each, lengths `1..m` once each;
- the exact shape, including the multiset of hub sizes, with the centre at 0;
- growth, simulated directly: edges longest first, each bringing exactly one new vertex.

As a negative control, 300 random leaf swaps were all rejected. The bases come from the repo's typed families (`allJ/coord_allj.py`, `m1hook/coord_m1.py`); the deal code is mine.

| what | placements | failures |
|---|---|---|
| every deal-reachable vector of Table 1 | 3012 | 0 |
| random sum-zero vectors, `J = 16..27` | 120 | 0 |
| Theorem F exhaustive: `J = 10` (sizes `≤ 7`), `14` (`≤ 5`), `18` (`≤ 4`), `22`, `26` (`≤ 3`) | 341 | 0 |
| Theorem G exhaustive: `J = 7` (`≤ 7`), `11` (`≤ 5`), `15` (`≤ 4`), `19`, `23` (`≤ 3`) | 721 | 0 |
| random: Theorem F, `J ≤ 202` | 196 | 0 |
| random: Theorem G, `J ≤ 203` | 200 | 0 |
| random: Theorem M, `J ≤ 151` | 88 | 0 |
| `A = 3`: every reached vector of Table 3 | 597 | 0 |
| `A = 3`: Theorem A3, random sizes `≤ 60` | 180 | 0 |

- The rule builders (`rules.py`, `pieces.py`) use no search.
- The jump-multiset DP agrees with brute force over all permutations for `D ≤ 7`.
- I stopped the random run by hand at `J = 28`, where the DP became too slow (`verify.txt` says so).

## 6. Literature

- Two searches: "displacement multiset of a permutation" and "integer analogue of Hall 1952".
- Hall's theorem (Proc. AMS 3 (1952) 584–587) is the statement over `Z_n`; I found no integer version and no characterisation of integer displacement multisets.
- Lemma Z uses distinct partial sums, the theme of Alspach-type partial-sum problems; I did not check that link.
- Novelty is not established.

## 7. Status

| item | status |
|---|---|
| Props. 1–5, Lemma Z, comb lemma, the `{a^e, (−a)^e}` criterion, Theorems F, G, M | argument written, not refereed |
| Theorem A3 and Table 3 | argument written, not refereed; each case given its stored core |
| reach = sum condition | **Observation**, in the ranges of Tables 1 and 3 |
| IS | **Conjecture**, with the evidence above |
| Family 4 rows of every size except 2 | **Observation**, `J = 10, 14, 18` |
| no seam for `J ≡ 2 (mod 4)`, `M = 1` | **Observation**, `J ≤ 402` |

## 8. Dead ends

- **Proving Conjecture IS.**
  - Peeling off `{0}`, `{1, −1}` or rotations while keeping the support an interval fails. Example: `{1,1,1,2,2,2,−1,−2,−3,−3}` has no such peel.
  - The stronger hypothesis "any jump can be put at any admissible source" is false already at `D = 3` (`hstar.py`).
- **Several seams on one base.** Every seam with eligible hubs has offset `J`, so this adds no second linear condition.
- **`J = 3` with three distinct sizes, using the 174 stored bases** (`j3.py`):
  - general deals reach 211/220 (sizes `≤ 12`) and 1060/1140 (`≤ 20`);
  - the earlier rotation-atom cone left 363 of 4960 uncovered at sizes `≤ 30`;
  - the uncovered vectors are mostly all-even, e.g. `(8,4,2)`;
  - each base gives a cone of bounded dimension, so no finite set of bases gives a rule.
- **Distinct-hub nested chains in `F`** (`chains4.py`) give only Theorem F's patterns. Most of the reach comes from repeated hubs, which I can prove only through Theorems F and M.

## Files

All in `src/attack2/explore/deal23/`:
- `jump.py`, `test_jump.py`: the jump-multiset DP and its brute-force check.
- `reach.py`, `cov.py`, `miss.py`, `sumcond.py`, `table.py`: exact reach and Table 1.
- `lib23.py`: checker, bases, seams, deal.
- `pieces.py`, `rules.py`, `test_rules.py`: the rules and their checks.
- `verify.py`: builds and checks Table 1 placements.
- `a3.py`, `a3cov.py`, `a3build.py`: stems of length 3.
- `j3.py`: `J = 3` with the stored bases.
- `rows4.py`, `chains4.py`: Family 4 rows and chains.
- `hyp1.py`, `hyp2.py`, `hyp3.py`, `hstar.py`: Conjecture IS.
- `m1seam.py`, `t_bases.py`: shifts and seams of the bases.
- Outputs: `*.txt`.

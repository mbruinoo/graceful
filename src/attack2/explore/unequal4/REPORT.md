<!-- Helper hand-back, saved verbatim by the coordinator. -->

# Unequal hubs on stems of length 4: what the seam and deal arguments give

All work is in `/home/user/graceful/src/attack2/explore/unequal4/`. I edited no other file and committed nothing. **The harness blocked me from writing `REPORT.md`** ("subagents should return findings as text"). This message is the report. Please save it there as `REPORT.md`.

Status of everything below: arguments written, not refereed. Every construction was also checked by my own program against the tree definition (`lib.check`):
- labels `0..m` once each;
- lengths `1..m` once each;
- shape exactly `S(J,4,(M_i))`, with the centre at 0;
- growth simulated directly: edges taken longest first, each bringing exactly one new vertex (not via Theorem 7).

## What was found

1. **A deal can give each hub any number of extra leaves, with no restriction on which hubs.** For stems of any length, the leaves added beyond a Lemma 22.1 core may go to the hubs in any numbers `d_i`. The one condition: the multiset of hub shifts, each taken `d_i` times, must be the displacement multiset of a single permutation of `[1, D]` (Deal Lemma U.3).
   - Every hub is eligible. The §21 obstruction "mid `> p`" disappears, because for `A ≥ 3` the edge from a hub towards the centre always crosses the seam.
   - Inserting rows at seams (Lemma U.1, the generalisation of 21.2) is the special case where the permutation splits into blocks.
2. **The §21 rule does not carry over word for word.**
   - **Odd `J`, Theorem 22.8 core:** the hub shifts are `2·[−k, k]`, spaced 2 apart. The sets of *distinct* hubs that can take one row are exactly the `k+1` centred windows of odd size (Prop U.4a). There are no even windows.
   - So one-leaf rows give only this: the largest size has odd multiplicity and every other size has even multiplicity (Theorem U.5). That is narrower than §21's "exactly one multiplicity odd".
   - **Even skeleton (Theorems 22.13–22.15):** the distinct-hub rows are exactly the hub of shift 0 and windows of sizes `4, 6, …, J` (Theorem U.7).
3. **Rows that use a hub more than once recover most of the symmetric patterns.** For odd `J` all shifts are even, so a deal splits into two independent permutations, one on odd positions and one on even positions, with half the shifts (Prop U.4). From this, Theorem U.6 is an explicit construction for most size vectors with exactly one odd multiplicity (the §21 hypothesis).
4. **Cores whose shifts are consecutive exist when core leaves may sit on the top side** (CP-SAT):
   - `J = 4` (`q = 1`): shifts `[−2, 2]` without 0;
   - `J = 5` (`q = 2`): shifts `[−2, 2]`;
   - `J = 6` (`q = 2`): shifts `[−3, 3]` without 0;
   - `J = 7` (`q = 2`): shifts `[−3, 3]`.

   With these cores the Theorem 21.5 argument applies word for word. That gives, given these stored cores (`consec_cores.jsonl`):
   - `J = 5, 7`, all sizes `≥ 2`: every vector with exactly one odd multiplicity;
   - `J = 6`, sizes `≥ 2`, and `J = 4`, sizes `≥ 1`: every vector with all multiplicities even.

   Checked exhaustively: `J = 4` sizes `1..10` (55 vectors), `J = 5` sizes `2..9` (288), `J = 6` sizes `2..7` (56); `verify_consec.py`.

   For `J = 8..11` the search ran out of time (300 s each). The one-sided form (all core leaves on the hub's side) is CP-SAT infeasible for `(J,q) = (5,2), (5,1), (6,1), (7,1)`. **Observation.**
5. **The truth for small `J` (Observation): every size vector tried has a growth placement with the centre at 0.**
   - `J = 3`, sizes 1..10 (220 vectors);
   - `J = 4`, sizes 1..7 (210);
   - `J = 5`, sizes 1..5 (126);
   - `J = 6`, sizes 1..4 (84);
   - `J = 7`, sizes 1..3 (36).

   These came from CP-SAT on the whole tree, and every solution was re-checked by `lib.check`. The theorems here cover only part of this (table in §6).

## 1. Notation

- `S(J,A,(M_i))`: a centre, `J` stems `w_0…w_A`, and hub `i` carrying `M_i` leaves.
- Core data and the quantities `T, B, s` (top cells, bottom cells, same-side core leaves) are as in Lemma 22.1.
- `β = B` when the hub is at the bottom (`A` even), and `β = T − 1` when it is on top.
- The **shift** of hub `i` is `t_i = c_A(i) − (β − s)`.
- A multiset `X` of `D` integers is a **DM** (displacement multiset) if `X = {ρ(x) − x}` for some permutation `ρ` of `[1, D]`. DMs are closed under multiset union `⊎`: put the two permutations on consecutive blocks.
- Hypothesis (P) of Lemma 22.1 says exactly that the shifts of all hubs form a DM, with `σ = δ − s` and `π = c_A + δ − β`.

## 2. Seams for any stem length (task a)

**Definition.** An edge *crosses* `p` if one end is `≤ p` and the other is `> p`. A *seam* `(p, τ)` is a pair such that an edge crosses `p` exactly when its length is `> τ`. Its offset is `c = p − τ`. When every edge has an end `≤ p`, this is the §21 definition.

**Lemma U.1 (row insertion).** Take a growth placement, rooted at label 0, and a seam `(p, τ)` with offset `c`.
- Let `b_1..b_k` be vertices (repeats allowed), each `≤ p`, each with its edge towards the root crossing `p`.
- Let `σ, π` be bijections of `[1, k]` with `π(i) − σ(i) = b_i − c`.
- Shift every label `> p` up by `k`, and add a leaf of `b_i` at label `p + π(i)`.

The result is a growth placement, and both `(p, τ)` and `(p + k, τ + k)` are seams of it.

*Proof.*
- Labels: the old labels above `p` fill `[p+k+1, m+k]`, and the new labels fill `[p+1, p+k]`.
- Lengths: a crossing edge gains exactly `k`, and every old crossing edge had length `> τ`. A non-crossing edge keeps its length, which is `≤ τ`. New leaf `i` has length `p + π(i) − b_i = τ + σ(i)`, so the new leaves fill `(τ, τ+k]`.
- Growth: Theorem 7, rooted at 0, which does not move. The map `ℓ ↦ ℓ` for `ℓ ≤ τ` and `ℓ ↦ ℓ + k` for `ℓ > τ` is increasing, so lengths still decrease away from the root. A new leaf has length `≤ τ+k`, while its hub's edge towards the root crossed `p` and now has length `> τ+k`.
- Seams: a new leaf crosses `p` but not `p+k`. An old crossing edge crosses both (its length is `> τ+k`). An old non-crossing edge crosses neither. ∎

For `A = 2` the hub's edge towards the root is the mid–hub edge, and it crosses `p` exactly when the mid is `> p`. That is Lemma 21.2.

**Lemma U.2.** Let `A` be even, and take a placement from Lemma 22.1, or from U.3 with deal permutation `ρ`. For each `j` with `ρ([1, j]) = [1, j]`, the pair `(B + j, s + j)` is a seam of offset `B − s`, and every hub is eligible for Lemma U.1.

*Proof.*
- Top–bottom edges (path edges and opposite leaves) cross, and their lengths are `> s + D`.
- Same-side core leaves have both ends `≤ B` and length `≤ s`.
- A dealt leaf at label `B + π` has length `s + σ`. It crosses exactly when `π > j`, and is longer than `s + j` exactly when `σ > j`. These agree for every dealt leaf if and only if `ρ` maps `[1, j]` onto itself.
- The hub's edge towards the root joins top to bottom, so it crosses. ∎

For the one-sided cores used in Theorems 22.8 and 22.13–22.16 the offset is `(A/2)·J`: `J` for `A = 2` (Lemma 21.3) and `2J` for `A = 4`.

A scan of every `p` (`seams.py`) on these placements found:
- placements tested: the 22.8 core at `J = 5, 7, 9`, the skeleton core at `J = 16`, and the stored `q = 1` cores at `J = 3..6`, each at `M = q` and `M = q+2`;
- outside the dealt region, no seam with an eligible hub, except two that exist only at `M = q` and vanish once one row is added.

**Lemma U.3 (Deal Lemma).** Take core data for `(J, A, q)`, a vector `d ∈ ℕ^J`, and `D = Σd_i`, and suppose the shifts `t_i`, each taken `d_i` times, form a DM, via bijections `σ, π` onto `[1, D]`. Put the dealt leaf `x` of hub `i` at coordinate `β + π(x)` on the hub's side. The result is a growth placement of `S(J, A, (q + d_i))` with the centre at 0.

*Proof.* This is the proof of Lemma 22.1 with `RJ` replaced by `D`.
- Edges: there are `JA + Jq + D = m` of them.
- Labels: the dealt coordinates are the labels `[B+1, B+D] = [B+1, m−T]`, the cells between the bottom block and the top block.
- Lengths: a dealt leaf has length `β + π − c_A = s + σ`, so the dealt leaves fill `[s+1, s+D]`. Hypothesis (S) gives `[1, s]`. The co-lengths `[0, K−1]` give `[m−K+1, m]`, and `m − K = s + D`.
- Growth: hypothesis (O) gives the decrease along stems. The hub's edge towards the centre has length `≥ s + D + 1`, more than any leaf on the hub's side. Then Theorem 7. ∎

Lemma 22.1 is the case `d ≡ R`. Repeated use of U.1 gives exactly the block-diagonal permutations. U.3 also allows permutations that do not split into blocks, and the window halves below use them.

The obvious necessary test for a DM (sum 0, and the `j` largest values summing to at most `j(D−j)`) is not sufficient. The first failure is at `D = 6`: `{2,2,2,−2,−2,−2}`.

## 3. Odd J: the Theorem 22.8 core (task b)

Offset `2J`, shifts `2h` with `h ∈ [−k, k]`. Call `h` the *half-shift*.
- `h = 0` is the *middle hub*, and `±a` is *pair* `a`.
- The stored `q = 1` core for `J = 3` has shifts `{−2, 0, 2}`, so everything here also holds for `J = 3`, with base size 1.

**Prop U.4 (parity split).** A multiset of even integers `{2h}` of size `D` is a DM if and only if `{h}` splits as `Y_1 ⊎ Y_2`, both DMs, with sizes `⌈D/2⌉` and `⌊D/2⌋`.

*Proof.* A permutation with even displacements keeps parity: odd positions go to odd positions and even to even. Restricting it to each class and halving gives the two smaller permutations. Conversely, interleave two such permutations. ∎

**Prop U.4a.** A set `U` of distinct hubs can take one row if and only if `U = W_a`, the hubs with half-shift in `[−a, a]`, for some `0 ≤ a ≤ k`.

*Proof.* A DM on `[1, n]` has all values in `[−(n−1), n−1]`.
- If `|U| = 2a`: both halves have size `a`, so all values lie in a range of `2a − 1` integers. But `U` has `2a` distinct half-shifts. Impossible.
- If `|U| = 2a+1`: the halves have sizes `a+1` and `a`, so all values lie in `[−a, a]`, which has exactly `2a+1` integers. Hence `U = W_a`.
- Conversely, the reversal of `[1, 2a+1]` realises `W_a`: hub `h` gets `σ = a+1−h` and `π = a+1+h`. ∎

Checked by exhausting all subsets for `J = 5..11` (`subsets.py`).

**Theorem U.5 (windows).** Let `J ≥ 5` be odd, with distinct sizes `v_1 > … > v_r ≥ 2` and multiplicities `n_1, …, n_r`. If `n_1` is odd and `n_2, …, n_r` are even, then `S(J,4,(M_i))` has a growth placement with the centre at 0.

*Proof.* Put `N_j = n_1 + … + n_j`, all odd, and `a_j = (N_j − 1)/2`, so `W_{a_1} ⊂ … ⊂ W_{a_r}`. Deal `v_j − v_{j+1}` reversal rows on `W_{a_j}` (with `v_{r+1} = 2`). Exactly `n_j` hubs then get `v_j` leaves. ∎

By Prop U.4a, this is everything that one-leaf rows can give.

**Theorem U.6.** Let `J = 2k+1 ≥ 5`, all sizes `≥ 2`, and suppose exactly one value `c` has odd multiplicity.
- Remove one copy of `c`. The rest form `k` pairs of equal sizes, with values `p_1 ≥ … ≥ p_k`. Put `p_{k+1} = 2`.
- Let `O = {a : p_a − p_{a+1} is odd}`.
- Suppose `O` can be split into disjoint parts `O_w, O_1, O_2` with `|O_w| ≤ c − 2` and `2·|ΣO_1 − ΣO_2| ≤ c − 1`.

Then the tree has a growth placement with the centre at 0. In particular this holds whenever `c − 2 ≥ |O|`, which includes U.5.

*Proof.* Put `c` on the middle hub and pair `a` on half-shifts `±a`. The increments are `e_0 = c − 2` and `f_a = p_a − 2`, and the gaps are `Δ_a = p_a − p_{a+1}`. By U.3 and U.4 it is enough to build two DMs `Y_1, Y_2` in half-shifts, with `|Y_1| − |Y_2| ∈ {0, 1}`, whose union has `e_0` zeros and `f_a` copies of each of `±a`.

Pieces, each with an explicit permutation:
- `P_a = {±1..±a}`: the punctured interval of Lemma 21.4;
- `R_n = {n−1, n−3, …, −(n−1)}`: the reversal of `[1, n]`; note `R_{a+1} ⊎ R_a = [−a, a]`;
- `Z = {0}`.

Assembly:
- Put `⌊Δ_a/2⌋` copies of `P_a` into each of `Y_1` and `Y_2`.
- For `a ∈ O_1` put one more `P_a` into `Y_1`; for `a ∈ O_2`, into `Y_2`.
- For `a ∈ O_w` put `R_{a+1}` into one side and `R_a` into the other.
- Pair `a` is then used `Σ_{b≥a} Δ_b = f_a` times, and the windows have used `|O_w| ≤ e_0` zeros. Add the remaining `e_0 − |O_w|` copies of `Z`.

Balancing:
- The `P` pieces make `|Y_1| − |Y_2| = 2(ΣO_1 − ΣO_2)`.
- Each window and each spare `Z` contributes `±1`, at our choice; there are `e_0` of them.
- The difference can be brought into `{−1, 0, 1}` if and only if `e_0 ≥ 2|ΣO_1 − ΣO_2| − 1`; parity forces equality when `e_0` is even.
- Swap `Y_1` and `Y_2` if needed so the larger one sits on the odd positions. ∎

Example: `J = 7`, sizes `(2; 5,5; 4,4; 3,3)`. Here `O = {1,2,3}`, `Y_1 = P_1 ⊎ P_2`, `Y_2 = P_3`, and the middle hub needs no extra leaf.

**Prop U.8 (what the 22.8 core cannot do).** The Deal Lemma with this core gives nothing for:
- (α) sizes in `{2,3}` with an even, positive number of 3's;
- (β) sizes `(v, v, 2, …, 2)` with `v ≥ 3` odd.

*Proof.*
- (α) This is one deal on distinct hubs. By U.4a their set is a window, which has odd size.
- (β) The sum must be 0, so the two hubs sit at `±a` with `a ≥ 1`. The two halves of Prop U.4 then have equal odd size `v − 2`, and contain only the values `±a`. A DM with values `±a` has as many `+a` as `−a`, so it has even size. Contradiction. ∎

Truth: these vectors do have placements (for example `J = 5`, `(3,3,2,2,2)`), but they come from other cores or from CP-SAT.

**Observation: exact coverage by the Deal Lemma with the 22.8 core.** Ranges are all sizes in `[2, H]`. "1 odd" means exactly one size value has odd multiplicity.

| J | H | vectors | U.5 | U.6 with `O_w = O` | U.6 (full) | Deal Lemma, exact | 1 odd | of those, covered |
|---|---|---|---|---|---|---|---|---|
| 5 | 8 | 462 | 84 | 172 | 178 | 352 | 196 | 192 |
| 7 | 5 | 120 | 35 | 59 | 65 | 110 | 80 | 76 |
| 9 | 4 | 55 | 21 | 29 | 34 | 47 | 45 | 41 |
| 11 | 3 | 12 | 7 | 7 | 7 | 7 | 12 | 7 |

- In every row, the "1 odd" vectors not covered are exactly U.8 (α) and (β).
- In profile form (`symprof.py`): for `J = 5`, all 288 profiles with increments `≤ 7`; for `J = 7`, all 175 with increments `≤ 4`. A profile fails exactly when `e_0 = 0` and `f` is either a 0/1 vector or has a single non-zero entry, which is odd.
- **Conjecture U.9:** this holds for every odd `J ≥ 5`.
- Example of what U.6 misses: `(4,4,3,3,2)` needs cycle pieces, `Y_1 = {1,1,−2}`, `Y_2 = {−1,−1,2}`.
- Vectors with three or more odd multiplicities are also often covered (`J = 5`: 160 of 266), for example `(4,4,4,3,2)`. I did not look for a rule for them.

## 4. Even J: the skeleton of Theorems 22.13–22.15

This applies for `J = 8` and for even `J ≥ 14`, where a skeleton core exists. `J = 10` and `12` have none: `resP.solve(5)` and `resP.solve(6)` return nothing. The shifts are the odd numbers in `[−(J−1), J−1]`, with `−1, 3` replaced by `0, 2`. They do not depend on the pairing `P(k)`.

**Prop U.7a.** The distinct-hub rows are exactly `{0}` and `Q_a = S ∩ [−(2a−1), 2a−1]` for `2 ≤ a ≤ k`.

*Proof.* Count the available values in `[−(N−1), N−1]`:
- `N = 2a ≥ 4`: exactly `2a` values, so the row is `Q_a`.
- `N = 2`: the values are `{0, 1}`, whose sum is not 0.
- `N = 2a+1 ≥ 5`: only `2a` values available.
- `N = 3`: the values are `{0, 1, 2}`, whose sum is not 0.

`Q_a` is realised by the reversal of `[1, 2a]` modified so that `a−1 ↦ a+1`, `a ↦ a`, `a+1 ↦ a+2`, `a+2 ↦ a−1`. ∎

**Theorem U.7.** Let `J = 8` or even `J ≥ 14`. If every partial sum `N_j` of the multiplicities is either 1 or an even number `≥ 4`, then `S(J,4,(M_i))` has a growth placement with the centre at 0. The proof is the nested chain `{0} ⊂ Q_2 ⊂ … ⊂ Q_k`.

Rows with repeated hubs give more here too: for `J = 8`, sizes 2..4, the windows cover 15 of 45 vectors and the exact Deal coverage is 34. I did not look for a rule.

## 5. Checks by program (task c)

`verify_rules.py` builds every placement row by row (no search) and runs `lib.check`, with seeds 1 and 2. There were no failures.

| Rule | Placements checked | Range |
|---|---|---|
| U.6 with `O_w = O`, exhaustive | 712 (388 of them satisfy U.5) | `J = 3` sizes 1..12 (stored core); `J = 5` 2..9; `J = 7` 2..6; `J = 9` 2..5; `J = 11, 13` 2..4 |
| U.6 full rule, exhaustive | 707 | same, without `J = 13` |
| U.6, random | 399 | odd `J ≤ 301` |
| U.6 full rule, random | 339 | odd `J ≤ 201` |
| U.7, exhaustive | 96 | `J = 8, 14, 16`, sizes 2..4 |
| U.7, random | 300 | 195 skeleton cores, even `J` in `{8} ∪ [14, 400]` |
| Consecutive-shift cores (`verify_consec.py`) | 399 | the 55 + 288 + 56 vectors listed in Finding 4 |

`t0.py`: the Deal Lemma with constant `d` reproduces Lemma 22.1 for 77 cores at `R = 0, 1, 3`, with no failure.

## 6. Truth for small J (task d)

From `truth.py` and `compare_truth.py`; results in `compare_truth.txt`. Every vector in these ranges has a growth placement with the centre at 0.

| J | Sizes | Vectors | Placement exists | Covered by U.5–U.7 rules | Adding consecutive-shift cores | Deal Lemma exact, all known cores |
|---|---|---|---|---|---|---|
| 3 | 1..10 | 220 | 220 | 95 | 95 | 95 |
| 4 | 1..7 | 210 | 210 | 28 | 49 | 149 |
| 5 | 1..5 | 126 | 126 | 33 | 40 | 99 |
| 6 | 1..4 | 84 | 84 | 20 | 24 | 73 |
| 7 | 1..3 | 36 | 36 | 5 | 8 | 33 |

Notes on the table:
- **"Covered by U.5–U.7 rules"** means U.6 for `J = 3, 5, 7`. For `J = 4, 6` it means windows on the stored `q = 1` cores: the hub of shift 0, plus the full set, plus `{−3, 0, 1, 2}` for `J = 6`.
- **"Adding consecutive-shift cores"** applies the 21.5 argument with the `consec_cores.jsonl` cores.
- **"Deal Lemma exact"** uses every known core for that `J`, by computer.
- Many of the vectors not covered contain a hub of size 1, which a `q = 2` core cannot produce.

## 7. Dead ends

- **No closed-form family of cores with consecutive shifts.** The found cores (`J = 4..7`) look irregular. The searches for `J = 8..11` timed out at 300 s.
- **One-sided consecutive cores are infeasible** for the small cases listed in Finding 4. I found no reason why.
- **The majorisation test for DMs is not sufficient**, so coverage here is decided by construction or by search.
- **Splits with `Y_2 = −Y_1` cannot work for (β).** The cycle splits `T_{a,b}` of `P_a ⊎ P_b` into two DMs exist by computer for all `1 ≤ a < b ≤ 6`, but I wrote no formula. That formula is the missing piece for Conjecture U.9.

## Files

- **Code:** `lib.py`, `rules.py`, `coverage.py`; checks and scans `verify_rules.py`, `verify_consec.py`, `t0.py`, `seams.py`, `subsets.py`; coverage scripts `cov_run.py`, `cov_odd.py`, `cov_even.py`, `compare_odd.py`, `compare_star.py`, `compare_truth.py`, `symprof.py`; searches `truth.py`, `consec.py`.
- **Data:**
  - `truth.jsonl` (with certificates);
  - `truth_ext.jsonl.gz` (gzipped to keep it small; `compare_truth.py` globs only `truth*.jsonl`, so unzip it before re-running);
  - `coverage.jsonl`, `consec_cores.jsonl`, `consec_log.txt`, `cov_odd7.txt`, `cov_odd9.txt`, `compare_truth.txt`.

Total size of the directory: 196 KB.

Literature: I did no new search here. Gracefulness of these trees is Classical (Jesintha–Sethuraman 2011, README §21). The novelty of the growth-placement statements has not been checked against the literature.

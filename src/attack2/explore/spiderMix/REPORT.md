<!-- Helper hand-back, saved verbatim by the coordinator. -->

Mixing leg lengths by composition: report (helper `spiderMix`, 6 Dec 2026)

Nothing here has been committed or refereed. I only touched `src/attack2/explore/spiderMix/`. I did not edit README, CLAUDE, INTUITION or LOG.

## What was found

**1. Split fattening (Theorem A, Proved; full argument below).** Theorem 13 has a stronger form. The `2m+1` copies need not be copies of one spider. Split the offset window `W = [−m, m]` into *self-similar* blocks. Each block can then carry copies of a **different** spider, provided all of them have the same number of edges. Theorem 13 is the special case of one block.
- **Smallest case:** one block is `{0}`, the rest is the punctured window. This gives `S + T₀ + 2m·T₁` for any two deals `T₀`, `T₁` of equal size. Certificates for the punctured window exist for every `3 ≤ m ≤ 30`.
- **Main case:** with Skolem triples the copies split in steps of 6. For two leg lengths this gives a one-parameter range of `(a, b)` at each step, instead of the single ratio that Theorem 13 allows.

**2. Prime obstruction (Proved).** Every window gluing (Theorem 13, Theorem A, and anything whose last step is one) produces `M = m + (2m+1)n` edges, so `2M+1 = (2m+1)(2n+1)`.
- For a spider with no leg of length 1, both factors are at least 5.
- So no rule of this kind can reach every two-length spider. Each family `{p^a, q^b}` contains infinitely many spiders with `2M+1` prime (Dirichlet).
- The smallest leaf-free spider with at least 3 legs that is out of reach is `S(2,2,2)` (`2M+1 = 13`).

**3. A reformulation that would suffice: top blocks (Conjecture TB).** A *top block at offset m* is a deal of some legs that uses only the labels and numbers `m+1 … m+N`. It sits on top of **any** deal on `m` edges.
- **Observation:** every multiset of legs, all of length ≥ 2, with at least `2m+2` legs, is a top block at offset `m`. Checked exhaustively for:
  - m = 1: N ≤ 26
  - m = 2: N ≤ 26
  - m = 3: N ≤ 28
  - m = 4: N ≤ 28
  - m = 5: N ≤ 30
  - m = 6: N ≤ 32
  
  No exception was found. At exactly `2m+1` legs, every failure has one long leg (length ≥ 8) and short others.
- **Proved implication:** Conjecture TB implies that every spider with at least `2·(shortest leg) + 3` legs has a valid deal. In particular, `{p^a, q^b}` with `p < q`, `a ≥ 1` and `a + b ≥ 2p + 3` would follow.
- A full composition theory therefore needs a top-block construction that does not use windows (see "What is missing").

**4. Closure census (task 1).** Start from paths and stars and apply fattening, Lemma 6 and stacking. Over the 22,785 spiders with at least 3 legs and at most 29 edges, this reaches **666**.
- Only 9 of them have no leg of length 1: `(2^6)`, `(3^5,2)`, `(3,2^7)`, `(4^5,2)`, `(4,2^9)`, `(3^8)`, `(5^5,2)`, `(5,2^11)`, `(4^5,4)`… in general `{L, L′^{2L+1}}` with `L + (2L+1)L′ ≤ 29`.
- Adding split fattening raises the count to 809. It adds no leaf-free spider below 60 edges unless equal-leg families are added as bases.

## Exact statements and proofs

### Theorem A (split fattening). Proved by me.

**Setting.** `S` has a valid deal on `m` edges; `k = 2m+1`; `W = [−m, m]`.

**Hypothesis.** `W = I_1 ⊔ … ⊔ I_r`, where each block `I_t` is
- symmetric: `I_t = −I_t`, and
- self-similar: some permutation `ψ_t` of `I_t` has jumps `{ψ_t(x) − x : x ∈ I_t}` equal to `I_t` (each element once).

Let `T_1 … T_r` be spiders with valid deals, all on the same number `n` of edges.

**Conclusion.** `S + Σ_t |I_t|·T_t` has a valid deal. This is the legs of `S`, plus `|I_t|` copies of every leg of `T_t`.

**Construction.**
- `S` keeps its deal, on labels `0..m`.
- For each block `t` and each `i ∈ I_t`, copy every leg of `T_t`. If that leg has labels `ℓ_1, ℓ_2, …`, its copy gets labels `kℓ_j + ψ_t^{j−1}(i)`.

**Proof.**
- *Labels.*
  - Take a vertex of `T_t` at depth `j` with label `ℓ`. As `i` runs over `I_t`, `ψ_t^{j−1}(i)` runs over `I_t`.
  - Over all blocks, the copies of label `ℓ` are therefore exactly `kℓ + W = [kℓ−m, kℓ+m]`.
  - For `ℓ = 1..n` these windows tile `[m+1, m+kn]`. With `S` on `[0, m]`, every label is used once.
- *Numbers.*
  - Take an edge of `T_t` with number `c` and direction `s = ±1`, at depth `j ≥ 2`. Its parent's copy has offset `E = ψ_t^{j−2}(i)` and its child's copy has offset `ψ_t(E)`.
  - The copied edge joins `kP + E` to `k(P + sc) + ψ_t(E)`. Its number is `kc + s(ψ_t(E) − E)`, because `|ψ_t(E) − E| ≤ 2m < k ≤ kc`. The same inequality shows the direction `s` is kept.
  - As `i` runs over `I_t`, so does `E`. So the jumps run over `s·I_t = I_t`, using symmetry.
  - A root edge (`j = 1`) gets number `kℓ_1 + i = kc + i`, again ranging over `I_t`.
  - So for every `c`, whether it is a root edge or not in each `T_t`, the copies of the `c`-edge carry exactly `kc + W`. These windows tile `[m+1, m+kn]`; with `S` on `[1, m]`, every number is used once.
  - First moves stay up.
- *Decreasing.* Consecutive numbers on a copy are `kc + u` and `kc′ + u′` with `c ≥ c′+1` and `u, u′ ∈ W`. They differ by at least `k − 2m = 1`. ∎

**Remarks.**
- Theorem 13 is the case of one block `W` with `ψ = δ`. Its jumps are `−τ(W) = W`.
- The proof never uses that `T_t` is a spider. The same argument gives the tree version (anchored growth placements of trees with the same `n`, glued at the root, via Theorem 7). I did not machine-check the tree version.
- **Top-block form:** if every `T_t` is a top block at a common offset `m′`, then the same construction over any deal `S` on `km′ + m` edges works. The proof is identical.

**Machine check.** `test_splitfat.py` covered every symmetric self-similar block partition for `m ≤ 8`, with blocks given random deals drawn from all deals of all spiders on `n ≤ 8` edges. 22,200 glued deals were built and checked from the definition; there were 0 failures.

### Block lemmas (all Proved by me unless marked)

- **B1 (unions).** A disjoint union of self-similar sets is self-similar: take the union of the permutations. So any coarsening of a block partition is again a block partition.
- **B2 (building blocks).**
  - `{0}`, with `ψ = id`.
  - `d·[−h, h]`, with `ψ = d·δ_h`; jumps scale by `d`.
  - Triples `{±a, ±b, ±(a+b)}` for `0 < a < b`, with the 6-cycle `a → a+b → b → −a → −(a+b) → −b → a`. Its jumps are `b, −a, −(a+b), −b, a, a+b`.
- **B3 (shape of a partition).** Exactly one block contains 0, and it has odd size. Every other block has even size at least 6.
  - *Size 2:* from `−a` the jump `±a` lands on `0` or `−2a`, neither in the block.
  - *Size 4:* in `{±a, ±b}` with `a < b`, the jump `b` forces `b = 2a` with `−a ↦ a`. The jump `−2a` forces `a ↦ −a`. Then `−2a` has no image.
  - *Consequence:* a spider type can never receive exactly 2, 4, `2m−1` or `2m−3` copies.
- **B4 (punctured window `P_m = [−m,m] ∖ {0}`).**
  - Not self-similar for `m = 1, 2` (exhaustive).
  - Self-similar for every `3 ≤ m ≤ 30`: SAT certificates, each re-checked, from `ss_sat.py punct 30`. Each such `m` is proved by its certificate.
  - A self-similar permutation that is odd (`ψ(−x) = −ψ(x)`) exists only if `m ≡ 0, 3 (mod 4)`. Proof: it amounts to a permutation `σ` of `[1, m]` whose values `|σ(x) − x|` or `σ(x) + x` are exactly `1..m`. Each value has the parity of `σ(x) + x`, so the total is even, which forces `m(m+1)/2` even. Up to `m = 12` such permutations were found exactly for `m ≡ 0, 3 (mod 4)` (`punct.py`).
  - **Conjecture P:** `P_m` is self-similar for every `m ≥ 3`.
- **B5 (Skolem triples).** For `m = 3t` with `t ≡ 0, 1 (mod 4)`, `[1, m]` splits into `t` triples `{a, b, a+b}`: a Skolem sequence `(a_i, b_i)` gives the triples `{i, a_i + t, b_i + t}`. This is **Classical** (Skolem 1957, already cited in README §20).
  - So `W = {0} ⊔ t` triple blocks.
  - With intervals, `[−h, h]` plus Langford-sequence triples on `[h+1, m]` gives partitions with block sizes `(2h+1, 6, …, 6)`. This uses the classical Langford existence theorem, not re-checked here.
- **Exhaustive block patterns for small `m`:**

  | m | block sizes |
  |---|---|
  | 3 | (1,6) |
  | 4 | (1,8), (3,6) |
  | 5 | (1,10), (3,8) |
  | 6 | (1,12), (3,10) |
  | 7 | (1,14), (3,6,6), (3,12), (6,9) |
  | 8 | (1,6,10), (1,16), (3,14), (5,6,6), (5,12), (6,11), (7,10) |

  Every `m` also has the single block `(2m+1)`.
- **Shells `±[h+1, m]` (m ≤ 11, `shells.py`):** self-similar only for `h = 0` (`m ≥ 3`) and for `h = 1` with `m = 10, 11`. So "interval plus shell" is not a general pattern.

### Corollaries for two leg lengths

**C1 (Theorem 13).** If `{p^a}` and `{q^c}` have valid deals, so does `{p^a, q^{c(2ap+1)}}`.
- With `c = 1` and `p ∈ {1, 2, 3}`: `{p^a, q^{2ap+1}}` for every `a` and `q`.
- For `p = 2` this rests on the README's length-2 rule, which is "verified with a written argument", not Proved.

**C2a (one free copy; Theorem A with `{0} ⊔ P_m`).** For `3 ≤ m ≤ 30`, and for every `m = 3t` with `t ≡ 0, 1 (mod 4)`: if `S` has a deal on `m` edges and `T₀`, `T₁` have deals on the same number of edges, then `S + T₀ + 2m·T₁` has a deal.
- Example: `{3} + {2,2,2} + 6·{6} = {6^6, 3, 2^3}`.

**C2b (steps of 6).** Suppose
- `S = {p^{a₀}, q^{b₀}}` has a deal with `m = a₀p + b₀q = 3t`, where `t ≡ 0, 1 (mod 4)`, and
- `n` is a common multiple of `p` and `q` such that `{p^{n/p}}` and `{q^{n/q}}` have deals.

Then `{p^{a₀ + α·n/p}, q^{b₀ + (2m+1−α)·n/q}}` has a deal for every `α ∈ [0, 2m+1]` with `α ≡ 0 or 1 (mod 6)`.

Examples, all built and checked by `families.py` (22 instances, all valid):
- `S = {2^6}`, `n = 12`, types `{2^6}` and `{3^4}`: `{2^{6+6α}, 3^{4(25−α)}}` for `α = 0, 1, 6, 7, …, 24, 25`. For instance `{3^76, 2^42}`, `{3^28, 2^114}`.
- `S = {3}`: `{3^{1+4(7−α)}, 2^{6α}}` for `α = 0, 1, 6, 7`.

**What these do not reach.**
- The prime obstruction: `2M+1` must factor with both factors at least 5.
- Every `(a, b)` with no suitable `S`. Within the families, the smallest uncovered spiders are tiny: `(3,2,2)`, `(3,3,2)`, `(2,2,2)` are all unreached by any composition rule.

### Prime obstruction (Proved by me)

A gluing with `S` on `[0, m]` and windows of size `2m+1` has `M = m + (2m+1)n`, so `2M+1 = (2m+1)(2n+1)`.
- If the result has no leg of length 1, then `S` and the copies have no leaves either, so `m ≥ 2` and `n ≥ 2`. Both factors are then at least 5.
- Hence any leaf-free spider other than a path, with `2M+1` prime or `2M+1 = 3·prime`, can only come from other rules. Examples: `(2,2,2)` with 13, `(3,3,2)` with 17, `(3,2,2)` with 15.

### Top blocks

**Definitions.** `TB(m)` is the set of leg multisets that have a top block at offset `m`. `TB(0)` is the set of spiders with deals.

**Trivial lemmas (Proved):**
- **TB1 (stacking).** If `X ∈ TB(m)` and `Y ∈ TB(m+|X|)`, then `X+Y ∈ TB(m)`. And `S + X` has a deal whenever `S` has one on `m` edges.
- **TB2 (bottom swap).** `X ∈ TB(m)` exactly when `X + {1^m}` has a deal with the leaves on labels `1..m`. Those leaves can then be replaced by any `m`-edge deal.
- **TB3 (residue swap).** Suppose a deal has a set of legs whose labels and numbers are both exactly `{k, 2k, …, n′k}`. Replacing them by `k` times any deal on `n′` edges gives a valid deal.
  - Theorem A's `{0}` block is such a set.
  - In deals of leaf-free spiders up to 18 edges such sets are common but almost always one leg `[+2k, −k]` (`n′ = 2`, swap partner `{1,1}`). Sets with `n′ ≥ 3` are rarer (`scaledsub.cpp`).

**Observations (`tb.cpp`, `tb_summary.txt`):**
- Monotone: `TB(m+1) ⊆ TB(m)`, checked for all multisets with `N ≤ 18` and `m ≤ 5`.
- Leaf-free with at least `2m+2` legs: always in `TB(m)`, in the ranges listed under "What was found", item 3.
- Leaf-free failures with exactly `2m+1` legs: 107 at `m = 1`, 42 at `m = 2`, 11 at `m = 3`, 1 at `m = 4` (`(12, 2^8)`), 0 at `m = 5, 6`. The smallest is `(10,2,2)` at `m = 1`.
- A few multisets with fewer than `2m+1` legs succeed: `(3,3,2^4)` and `(3,3,3,2,2,2)` at `m = 3`; `(3,3,2^6)` at `m = 4`.
- `k` legs of length 2 form a top block at offset `m` exactly when `k ≥ 2m+1`. Checked for `m ≤ 5`, `k ≤ 2m+12`. Zigzag-only top blocks exist exactly when `3 | k(2m+2k+1)` in the decided cases; most zigzag searches with `k ≥ 13` hit the node limit unresolved.

**Conjecture TB.** For `m ≥ 1`, every multiset of at least `2m+2` legs, each of length ≥ 2, is a top block at offset `m`.
- *Implication (Proved):* let `L` be the shortest leg of a leaf-free spider. Take `S = {L}` (a path, which has a deal), so `m = L`; the remaining legs are on top. Hence every spider with at least `2L+3` legs has a deal, and Lemma 6 adds leaves.

## Task 1 in detail: the closure census

**Generated set `G`.** The smallest set containing the stars and the paths, closed under `X ↦ X + {1}` and `(S, T) ↦ S + (2|S|+1)·T`. Files: `closure.py`, list in `closure_29.txt`.

**Leaf-free members.** They are exactly the paths together with `S + (2|S|+1)T` for leaf-free members `S`, `T`.
- Below 62 edges these are the paths and `{L, L′^{2L+1}}`.
- The first second-level members are `{2^31}` and `{2^6} + 25·{2}`, both on 62 edges.

**Counts (at least 3 legs).**

| n | spiders | generated | not generated |
|---|---|---|---|
| 6 | 4 | 3 | `(2,2,1)` |
| 7 | 7 | 4 | `(3,2,1)`, `(2,2,2)`, `(2,2,1,1)` |
| 8 | 11 | 6 | `(4,2,1)`, `(3,3,1)`, `(3,2,2)`, `(3,2,1,1)`, `(2,2,1,1,1)` |
| 30 (m = 29) | 4,550 | 58 | |
| total, m ≤ 29 | 22,785 | 666 | |

- Generated at `n = 8`: `(5,1,1)`, `(4,1^3)`, `(3,1^4)`, `(2,2,2,1)`, `(2,1^5)`, `(1^7)`.
- Leaves are essential: `(2,2,2,1)` is generated, `(2,2,2)` is not. The generated spiders with leaves follow the pattern of README §15, "`2j+1` legs of length `L` plus `j` legs of length 1", iterated.

**With split fattening (`closure2.py`).**
- All spiders, `m ≤ 29`: 809 reached instead of 666. None of the 143 new ones is leaf-free.
- Leaf-free closure from paths only, `m ≤ 60`: 36 reached; split adds nothing (it needs two different reached spiders with the same edge count, and the first pair, `{12}` and `{2^6}`, is too large).
- Leaf-free with `{2^k}` and `{3^k}` (all `k`) added as bases, `m ≤ 60`: 102 reached with Theorem 13 alone, 151 with split. The first new ones are `(4,3,2^12)` and `(4^6,3,2,2)` on 31 edges, then `(4^8,2^4)`, `(4^7,2^6)`, … on 40 edges.
- File: `closure2_60_noleaf_len2_len3.txt`.

## Dead ends (kept)

1. **Identical copies force `k = 2m+1`.** In a window gluing with identical copies, every non-root edge's copies must have jumps summing to 0, which forces the window to be centred (already noted in `rules/induct`).
   - *Layered top blocks* for `k` equal legs (layer `j` = a block of `k` consecutive numbers, zigzag) also force `k = 2m+1` (Proved). Odd steps land in `[1, k]`, even steps in `[m+1−k, m]`, and the step sums give `k(2m+1−k)/2 = 0`.
2. **Mixing by δ-invariant subsets** (offsets `δ^{j−1}(i)` as in Theorem 13) works only if all types have the same set of first numbers. That forces the same leg multiset when the legs come from `{p, q}`.
   - Reason: a length that starts a leg in some types and not in others needs a union of blocks invariant under both `δ` and `τ`, and the group they generate is transitive on `[−m, m]` for every `m ≤ 200` (checked).
   - Self-similar blocks (Theorem A) remove this restriction.
3. **Window gluings with `k ≠ 2m+1` in real deals** (`winscan.cpp`, all deals up to 16 edges).
   - With legs of length 1 allowed they are common, but they are Lemma 6 or the DOUBLE-TIP rule in disguise.
   - Leaf-free, they occur only for `m = 0, k = 2`: 1 deal at 14 edges, 10 at 16 edges.
   - *Doubling* two deals on `n` edges into one on `2n` (`double.py`): among leaf-free deals, 2 of 100 ordered pairs at `n = 7` and 16 of 441 at `n = 8`. Not a rule.
4. **"T and T shortened by one."** Copies with fewer edges leave holes in the top windows. The free labels and free numbers coincide as sets, and the natural filling is by leaves, which is Lemma 6 again.
5. **Shells ±[h+1, m]** are almost never self-similar (`shells.py`). No size-2 or size-4 blocks exist (B3), so the copy counts cannot be fine-tuned below steps of 6 away from the 0-block.

## What is missing for general spiders

- **Windowed rules are exhausted.** Windowed rules (Theorem 13, Theorem A and their iterations) always produce `2M+1 = (2m+1)(2n+1)` and fixed copy totals. They give sparse families, never a full two-length family.
- **The missing ingredient is non-windowed top blocks.** Even the simplest case is open: `k` legs of length 2 over offset `m ≥ 1`, for every `k ≥ 2m+1`. It holds in every case checked, but I have no construction. The length-2 rule of README §15 (offset 0) might generalise; I did not try.
- **Few-leg spiders.** Spiders with at most `2·(shortest leg) + 2` legs are outside even Conjecture TB's reach. They need direct rules of the twolens or §20 kind.

## Status summary

| Claim | Status |
|---|---|
| Theorem A (split fattening) | Proved (full argument above), new as far as this repo goes; no literature check was made, per the brief |
| B1–B3; B4's parity statement; B4 for `3 ≤ m ≤ 30` (certificates) | Proved |
| B5 | Classical (Skolem; Langford) |
| C1, C2a, C2b (given their input deals) | Proved |
| Prime obstruction | Proved |
| TB1–TB3; the TB ⇒ many-legs implication | Proved |
| Conjecture P | Conjecture; evidence `m ≤ 30` |
| Conjecture TB | Conjecture; evidence in the ranges above |
| TB monotonicity; the `2m+1` / `2m+2` pattern; `k`·{2} iff `k ≥ 2m+1` | Observation, with the bounds stated |

## Files

All in `/home/user/graceful/src/attack2/explore/spiderMix/` (no binaries, no logs; total 120 KB):

- `splitfat.py`: Theorem A construction, block constructors, deal verifier.
- `test_splitfat.py`: exhaustive/random test of Theorem A.
- `selfsim.py`, `ss_sat.py`, `punct.py`, `shells.py`: self-similar sets (search, SAT certificates, punctured windows, shells).
- `families.py`: C1/C2 examples, built and verified.
- `closure.py`, `closure2.py`: closure census, without and with split fattening.
- Closure data: `closure_29.txt`, `closure2_29.txt`, `closure2_60_noleaf_len2_len3.txt`.
- `tb.cpp`, `tb_summary.txt`: top-block search and scan results.
- `winscan.cpp`, `scaledsub.cpp`, `double.py`: window, residue and doubling scans over all small deals.

Build: `g++ -O2 -o tb tb.cpp` (likewise for the other `.cpp`). Run the Python scripts from that folder; `ss_sat.py` needs `pysat`.

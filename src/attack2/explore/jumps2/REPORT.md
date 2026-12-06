<!-- Helper hand-back, saved verbatim by the coordinator. -->

# Jump multisets II: a wider conjecture, skew shapes as interval families, and one more proved class

I did not prove the `m = 3` case or the full conjecture. What I did find:
- a sharper, larger conjecture that holds in every case checked;
- a reformulation of skew shapes that turns `m = 3` into a walk problem, close in spirit to the Euler trail of Theorem 21.12;
- one small new class with a complete argument.

The harness refused to let me write `REPORT.md`, so the report is below. All files are in `/home/user/graceful/src/attack2/explore/jumps2/`. Nothing outside that directory was edited, nothing was committed, and the compiled binaries were removed.

Notation as in README §21: `p_i` is the number of copies of `i`, `q_j` the number of copies of `−j`, `M = max X`, `m = −min X`.

## What was found

1. **Conjecture H: a wider statement that holds in every case checked and is sharp.**
   - *Statement:* let ΣX = 0, let the positive values be exactly `1..M`, and let the negative values `0 < v_1 < v_2 < …` have no gap larger than 2 (`v_1 ≤ 2` and `v_{k+1} − v_k ≤ 2`). Then X is a jump multiset.
   - **Observation:** it holds for all 255,378 zero-free cases with at most 18 elements, and for 400 random cases with up to 32 elements.
   - It contains the interval-support Conjecture (all gaps 1) and Theorem 21.12 (negatives in {1,2}).
   - Allowing a gap of 3 **Fails**: `{2,2,2,2,1,−3,−3,−3}` is not a jump multiset, although its positives are an interval and it passes majorisation. It is the smallest such case.
   - Skew shapes alone do not suffice for H. They **Fail** at 7 elements on `{3,2,1,1,−3,−3,−1}`, against 15 elements for interval support.
2. **Skew shapes are exactly non-nesting families of intervals** (argument written, not refereed).
   - Put a multiset of intervals on a line of cells, with no interval strictly inside another at both ends. The number of intervals covering each cell, together with minus the interval lengths, is a jump multiset.
   - Every Lemma 21.11 shape arises this way: cells are columns, intervals are rows.
   - Two consequences follow quickly:
     - a **glue lemma**: two shapes can share an end column, and the heights add;
     - **Proposition L3**, a level formulation of rows of width ≤ 3.
   - The `level3.py` solver built on L3 constructs and checks a skew realisation for every interval-support X with `min(M, m) = 3` and at most 20 elements. That is all `m = 3` cases at sizes ≤ 15, and 7,361 cases at sizes 16–20.
3. **Corollary U: a new proved class** (argument complete, relies only on Theorem 21.12, not refereed).
   - *Statement:* let X have interval support with `m ≥ 3`, and put `A = Σ_{j≥3} j·q_j`. If `p_1 ≥ 2` and `(p_1 − 1) + 2(p_2 − 1) ≥ A + 3`, then X is a jump multiset. The same holds with the signs exchanged.
   - The class is strictly larger than Theorem 21.12, with M and m both unbounded.
   - It is modest: it covers 131 of the 12,752 cases with `min(M, m) ≥ 3` and at most 18 elements.
   - The construction was checked on all 131 of those and on 300 random cases with up to about 660 elements.
4. **Observation: order-preserving up-arcs suffice for interval support.**
   - Every interval-support X with at most 20 elements (49,939 cases) has a realisation whose up-arcs are order-preserving, so only down-arcs nest.
   - This includes the 15-element cases that have no skew shape.
   - For class H it **Fails** at 5 elements: `{3,2,1,−4,−2}`.
5. **The `m = 3` proof is not finished.** Proposition L3 reduces it to finding a single level walk; §5 lists the partial routes and dead ends.
6. **Literature:** nothing on interval supports. One classical necessary condition for skew shapes was located; it is not sufficient (§6).

## 1. Conjecture H

**Evidence** (`gen_H.py`, decider `jm2.cpp`, a copy of `../jumps/jm.cpp` with extra switches):

| size L | 8 | 10 | 12 | 14 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|
| cases | 49 | 233 | 1,128 | 5,563 | 27,928 | 62,888 | 141,990 |

- Every size from 2 to 18 was run. All 255,378 cases are jump multisets (`H_run.txt`).
- Random cases (`randH.py`): 400 cases with up to 32 elements and a 20 s limit each. All YES, no timeouts (`randH_run.txt`).
- `gen_H.py` was cross-checked against a brute-force generator (`gen_k.py | filtH.py`) at sizes 8 and 12.

**Sharpness.**
- With the positive side an interval, every non-jump multiset of at most 9 elements that passes majorisation has a negative gap of at least 3. The smallest is `{2,2,2,2,1,−3,−3,−3}`.
- Gaps of 2 on both sides **Fail**: `{2,2,2,−2,−2,−2}` (Nordh).
- Negatives `{1, 5}` **Fail**: `{3,2,1,−1,−5}`.

H is a larger target with a flexible negative side. Its hard core is the same as for interval support: `P = {1,…,M}` with each value once, against `N ≈ {1, 2, 3^k}`.

## 2. Lemma I, the glue lemma and Proposition L3 (arguments written, not refereed)

**Lemma I.** Let F be a multiset of nonempty intervals `[l, r) ⊆ [0, α)`. Call F *non-nesting* if no two members have `l₁ < l₂` and `r₂ < r₁`. Let `h_c` be the number of members containing cell c. Then `{h_c} ∪ {−(r − l)}` is a jump multiset of size `α + |F|`. Every Lemma 21.11 shape arises this way.

*Proof.*
1. Sort F by (l, r). Non-nesting makes r nondecreasing too.
2. The members containing cell c are a prefix in l and a suffix in r. So cell c is the column `[b_c, c_c)` with `b_c = #{r ≤ c}` and `c_c = #{l ≤ c}`, both nondecreasing.
3. Row y has width `#{c : l_y ≤ c < r_y} = r_y − l_y`. Lemma 21.11 applies.
4. Conversely, row y of a Lemma 21.11 shape occupies the columns `[#{c_i ≤ y}, #{b_i ≤ y})`. Both ends are monotone, so the family is non-nesting. ∎

On the bench, the only rule is that a short row may not sit strictly inside a long row. With widths ≤ 3, the single forbidden pattern is a width-1 row in the middle cell of a width-3 row.

**Glue lemma.** Identify the last cell of one non-nesting family with the first cell of another. The union is still non-nesting.
- *Proof:* members of the first have `r ≤ α₁`; shifted members of the second have `l ≥ α₁ − 1` and `r ≥ α₁`. Neither can lie strictly inside the other. ∎
- In jump terms: if skew realisations of Y and Z end and start with columns of heights a and b, then `(Y − {a}) ∪ (Z − {b}) ∪ {a + b}` is a jump multiset.
- By X ↦ −X the same holds for a shared end row.

**Proposition L3.** A skew realisation of `P ∪ {(−1)^{q₁}, (−2)^{q₂}, (−3)^{q₃}}` exists if and only if the following data exist:
- an order `h₁, …, h_α` of P;
- levels `x₀ = 0, x₁, …, x_{α−1} ≥ 0, x_α = 0`;
- with `e_i = h_i − x_{i−1} − x_i`, `μ_i = max(0, −e_i)` and `u_i = max(0, e_i)`, these satisfy
  - `μ_i + μ_{i+1} ≤ x_i` (with `μ₀ = μ_{α+1} = 0`),
  - `Σμ_i = q₃` and `Σu_i = q₁`.

Here:
- `x_i` is the number of rows crossing the boundary between cells i and i+1;
- `μ_i` is the number of width-3 rows whose middle cell is i;
- `u_i` is the number of width-1 rows in cell i.

*Proof.*
- The width-2 rows starting at cell i number `A_i = x_i − μ_i − μ_{i+1}`.
- Cell i has height `x_{i−1} + x_i − μ_i + u_i`.
- Non-nesting is exactly `u_i μ_i = 0`.
- Lemma I gives the converse. ∎

So, unlike Theorem 21.12, a label h may sit between any levels a and b with `max(a, b) ≤ h`. A positive excess is paid in width-1 rows, a deficit in width-3 rows. Two moves are always valid:
- inserting a cell of height `h ≥ 2c` at a boundary of level c;
- a loop with label `h ∈ [3c/2, 2c]` at level c, next to rows of width ≤ 2.

`level3.py` follows the proposition through intervals, then the Lemma 21.11 permutation, then a check of the jumps.
- It agrees with `jm ORD=1` on all cases with positives exactly `1..M` and negatives in {1,2,3}, sizes 4–13.
- *Observation:* for `m = 3` there is always a solution with unimodal heights (sizes ≤ 16, `skew.py uni`).
- Unimodality **Fails** for `min(M, m) = 4` at 13 elements: `{4,4,4,3,2,1,−5,−4,−3,−2,−2,−1,−1}`.
- Requiring level steps of at most 1 fails already for `{±1, ±2, ±3}`.

## 3. Corollary U: proof

1. **Choose a and b.** Let `b = min(p₂ − 1, ⌊(A+3)/2⌋)` and `a = A + 3 − 2b`. Then `0 ≤ a ≤ p₁ − 1`:
   - if `b = p₂ − 1`, this is the hypothesis;
   - otherwise `a ∈ {0, 1}`, and `p₁ ≥ 2`.
2. **The piece Z.** Let Z consist of a ones, b twos, one −1, one −2, and every negative element of size at least 3.
   - Its sum is `a + 2b − 3 − A = 0`.
   - Its positives lie in {1, 2}, and its negative values are exactly `1..m`.
   - So Z is a jump multiset by the mirror of Theorem 21.12.
3. **The rest Y = X − Z.**
   - It keeps a 1, a 2 and every positive element of size at least 3, so its positive values are exactly `1..M`.
   - Its negatives lie in {−1, −2}.
   - Its sum is 0, so it has a negative element.
   - So Y is a jump multiset by Theorem 21.12.
4. **Union.** Concatenate the two permutations. ∎

`corU.py` builds the permutation by running `../jumps/theoremA.py` on Y and Z and concatenating, then checks the jumps.

## 4. Order-preserving up-arcs

This uses `jm2.cpp` with `ORDU=1`. In the lattice-path picture, the column matching is sorted and the row matching is arbitrary.
- It works for all interval-support X with at most 20 elements (`ORDU_run.txt` for sizes 19–20).
- The 15-element non-skew case realises as a swap `{1, −1}` followed by a 13-element block whose up-arcs are sorted and whose down-arcs nest.
- It **Fails** for H at `{3,2,1,−4,−2}`.

## 5. Dead ends and partial routes

- **Unions of Theorem 21.12 pieces and their mirrors** cover only 66 of the 270 interval-support cases at 13 elements (`ucover.py`).
- **Merging (width-2, width-1) row pairs in Theorem 21.12 shapes.**
  - Such pairs exist only where the trail meets vertex 0, so there are at most about `p₁/2`.
  - Lowering overlaps to make more pairs runs into a capacity limit of about `σ/6`, against the up to `σ/3` needed.
- **Rematching rows of Theorem 21.12 shapes (nesting).** A run of s width-2 rows starting in the same column can only become `{1^{s−1}, s+1}`, so every large negative costs many −1's. Across blocks no swap is valid.
- **Staircase with rematched rows.** For `P = {1..M}` this gives `N = {M + y − 2π(y)}`. The parity of each value is fixed by its row, and at M = 8 it misses 135 of 152 targets (`stair_rematch.py`).
- **Directed de Bruijn Euler trail for width-3 rows.**
  - With balanced triples only, band k balances only if `p_{3k+1} ≡ p_{3k+2} (mod 3)`.
  - Moving loops of the Theorem 21.12 trail keeps all degrees, but reaches only about `M²/8` width-3 rows for `P = {1..M}`, against about `M²/6` needed.
  - Both give regime results only.
- **Peeling small cycles** reduces everything to `P = {1..M}`, but that core is infinite.

**Where `m = 3` stands.** By L3, the task is to find, for every P with value set `[1, M]` and every `q₁, q₂, q₃ ≥ 1`, one level walk with the right deficit and excess totals. The computed solutions reach levels of about `2M/3`, with heavy deficits on the climbing cells. I found no uniform way to do this. Status: **Conjecture**, Observation for at most 20 elements.

## 6. Literature (6 Dec 2026)

**Opened:**
- **Davis–Schroeder, arXiv:2606.21532.** I read the introduction and §3 via pdftotext. They treat X-rays as count vectors and relate them to tournament score sequences. Nothing on interval supports, and no sufficient condition of our type.
- **B. Li, MIT UROP+ 2025 report** (the doubly stochastic binary case, Theorem 5.1). Already covered by the README's Li–Yao citation.
- **McNamara–van Willigenburg, arXiv:1107.4373, Lemma 3.1(a).** It is credited there to Lam 1978, Zabrocki and McNamara 2008. For any skew shape, rows ⪯ (columns)ᵗ in dominance.
  - **Classical** necessary condition: X can come from a skew shape only if `N ⪯ Pᵗ`.
  - It is not sufficient: the 15-element non-skew case satisfies it.

**Seen only in search results:** the MuPAD routine `skewPartitions::fromRowAndColumnLengths` (no criterion), and Brualdi–Fritscher 2014.

**Not opened:** Billey–Jockusch–Stanley. I found no statement about the jump multisets of 321-avoiding permutations.

Novelty of Conjecture H, Lemma I, L3 and Corollary U is **not established**. Lemma I is elementary and may be folklore.

## Status summary

| item | status |
|---|---|
| Conjecture H | **Conjecture**; **Observation** for ≤ 18 elements (all 255,378 zero-free cases) |
| H with gap 3 allowed | **Fails**, `{2,2,2,2,1,−3,−3,−3}` |
| H by skew shapes alone | **Fails**, `{3,2,1,1,−3,−3,−1}` |
| Lemma I, glue lemma, Proposition L3, Corollary U | arguments written here, not refereed (not yet **Proved** in the README's sense) |
| Interval support with `min(M, m) = 3` by skew shapes | **Observation**, ≤ 20 elements |
| Unimodal heights for `m = 3` | **Observation**, ≤ 16 elements; **Fails** for `min(M, m) = 4` at 13 elements |
| Sorted up-arcs suffice for interval support | **Observation**, ≤ 20 elements; **Fails** for H at 5 elements |
| Interval-support Conjecture | **Conjecture** (unchanged) |

## Files

| file | contents |
|---|---|
| `jm2.cpp` | the exact decider with switches `ORD`, `ORDU`, `ORDD` |
| `gen_H.py` | enumerates class H |
| `gen_k.py`, `filtH.py` | positives exactly `1..M`, negatives any values ≤ k; filter to H (cross-check) |
| `gen_all.py`, `supp.py` | all zero-sum multisets of small size, grouped by support |
| `major.py` | majorisation test |
| `skew.py` | Lemma I solver, option `uni` |
| `level3.py` | L3 solver, builds the permutation and verifies it |
| `corU.py` | Corollary U construction and verification |
| `ucover.py` | union-cover test |
| `stair_rematch.py` | staircase rematching (dead end) |
| `randH.py` | random members of H |
| `H_run.txt`, `ORDU_run.txt`, `level3_run.txt`, `randH_run.txt` | run summaries |

To reproduce:

```sh
g++ -O2 -o jm2 jm2.cpp
for L in $(seq 2 18); do python3 gen_H.py $L $L | ./jm2 | cut -c1-3 | sort | uniq -c; done
for L in $(seq 2 20); do python3 ../jumps/gen_is.py $L $L | ORDU=1 ./jm2 | cut -c1-3 | sort | uniq -c; done
python3 corU.py 18 300
python3 ../jumps/gen_is.py 16 16 | awk '{mn=0;for(i=2;i<=NF;i++)if($i<mn)mn=$i; if(-mn==3)print}' | python3 level3.py | cut -c1-3 | sort | uniq -c
```

Sources:
- [Davis–Schroeder, arXiv:2606.21532](https://arxiv.org/pdf/2606.21532)
- [B. Li, MIT UROP+ 2025](https://math.mit.edu/research/undergraduate/urop-plus/documents/2025/Li_Benjamin.pdf)
- [McNamara–van Willigenburg, arXiv:1107.4373](https://arxiv.org/pdf/1107.4373)
- [Nordh, arXiv:1707.03928](https://arxiv.org/pdf/1707.03928)
- [Bebeacua et al., arXiv:math/0506334](https://arxiv.org/pdf/math/0506334)
- [Nordh, arXiv:math/0506155](https://arxiv.org/pdf/math/0506155)
- [Li–Yao, arXiv:2608.01442](https://arxiv.org/pdf/2608.01442)

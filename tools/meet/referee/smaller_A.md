# Referee A on `src/alltrees/SMALLER.md` (30 Dec 2026)

**Verdict: stands, with small repairs of wording. No mathematical gap found.** Theorems 1 and 2 follow from the text and the cited sections.

## Small repairs
1. **Case B, "The three can be met together".** "Put 0 on every node of the merged tree" does not make every number 0: the second neighbour v′ of u then gets ±e_j, because z(v′) = z_u + e_j. The conclusion still holds. No parent of a leaf is merged, so (C1), (C1′) hold; w₀ enters the affine form 2σ(N) − σ(M) with coefficient −1, a unit, so whatever the constant (the e_j included) some y solves (C2). Say "0 on every free variable".
2. **"E, E′ of sizes < 2k or = 2k".** Say: |E| ∈ {1, …, 2k} congruent mod 2k to the number of top leaves, |E′| ∈ {0, …, 2k − 1} likewise for bottom leaves.
3. **"Steps 2–6 word for word".** Say "with W read as w". Two things differ, neither harmfully: the n_j are now multiples of k (so (C) of `short_B` becomes (C2)), and the supply is n_{z,j} ≥ 13, where `short_B` wrote 13 <; the swap lemma gives "at most 13", so ≥ 13 is enough.
4. **"It cannot say anything when the core has fewer than k nodes"** is too strong: the lemmas of `alltrees_B` §2 cover such cores once n is about (i + 3)k. Say "nothing about the remaining ones, with fewer than k leaves per inner node".

## What was attacked
**Case B (most of the time).**
* Count of bad nodes. X = bearers and nodes of degree ≥ 3 in R has at most 2b elements and degree sum at most 5b (in fact 4b), since every leaf of R is a bearer. So at most 7b nodes are not good.
* Runs: the components of R − X that lie between two nodes of X number fewer than |X| ≤ 2b. Each colour gets at least (13i/20 − 2b)/2 ≥ 11i/40. A good node has at most two nodes at distance 2, so greedy gives at least 11i/120 ≥ i/11.
* Merged pairs: v, v′ carry no leaves and have no second neighbour in I. The merged tree with E, E′ is a tree, so numbers and values are independent as used; the second side of a merged pair only shifts a value by a constant.
* Three conditions: two homogeneous, one affine; one solution, so density at least 1/|A|³. Good for even k and several factors.
* Classes: n_j ≤ q/(4g) + k, so n₀ ≥ q/2 as q ≥ 4gk.
* Block count: top and bottom blocks are each even in number, so sσ_A = 0 and N, M sum to q and 2q.
* **`short_B` §6 steps 2–6 use only:** ΣN = q, ΣM = 2q; N_y within Δ + 1 of q/k and M_l within Δ + 1 of 2q/k; q/k > Δ + 1 + 6g; the pattern counts; (C); 2σ_A = 0, ke_j = 0; and the n_j through parity, t_j ≡ n_j (mod k) and n_j − t_j ≥ 0. All are supplied. Nothing about leaves of T, the size of T, or how I was chosen.
* Constants: variance ≤ (i + q + 4k)/k ≤ 4w/3; means w/(44g) and at least w/22 for the pattern counts; W₀'s second term gives gk·e^(−w/(352g)) ≤ 1/(16k³). Total below 1/k³, also at k = 2.

**Case A.** (C1), (C2) are homomorphisms A^(R∪E) → A with no constant (σ(N*) = σ(M*), the s bottom blocks cancel between N and M), so density at least 1/k². J has one leaf per parent, so n_z is binomial with mean at least w/40. N_y, M_l are within Δ + 2 of q_t/k; Bernstein gives 4k·e^(−L) = 1/(8k³). The swap lemma's 4Δ + 10 ≤ w/80. Differences: a bottom leaf has value z − y, and Hall's blocks give each once. The leftover top patterns add to 0 by (C2).

**Theorem 2 and citations.** If i < W₀k and n ≥ (W₀k + 4)k then i ≤ n/k − 3 and n ≥ 6k, the hypotheses of both lemmas of `alltrees_B` §2. It uses nothing from §3 there. The tools cited from `short_B` §2 say what is used. "Wins above roughly a thousand": against (2k + 2)K the ratio passes 1 near k = 1350.

## Own program
[`work_smaller/run.py`](work_smaller/run.py), written without reading the writer's. It runs both cases as written (W₀ ignored; cores of 1500k to 5000k inner nodes) and recounts from the definition. Commands: `python3 run.py main 3000 0 1 2 3 4 5 6 12`, `main 3000 7 8 9 10`, `main 5000 11`, `controls`.

| what | result |
|---|---|
| Z₂–Z₈, Z₂², Z₂×Z₃, Z₂×Z₄, Z₂³, Z₃², Z₄²; sums, and differences for the cyclic ones; paths, stars, combs, spiders, random cores, long bare cores with giant bunches, b at the edge of i/20 | 216 of 220 |
| the 4 misses: all the case-A tree with b just above i/20, too small for its q (supply or a negative count) | the same shape with 20000k inner nodes passes, Z₄, Z₂², Z₅–Z₈ ([`just.py`](work_smaller/just.py)) |
| claim that w₀ has coefficient −1 in 2σ(N) − σ(M), and that "0 except w₀" solves all three | checked on every case-B tree, every value on w₀ |
| 3000 subdivided trees built to have many bad nodes ([`core.py`](work_smaller/core.py)) | at most 5b not good; greedy at least 1.7 times i/11 |
| controls: no (C1); no (C2); no parity cycles (Z₂×Z₃); no full/half trade | fail 21 of 44, 36 of 55, 3 of 5, 15 of 20 |

A first version of Hall's ordering by search gave up on some Z₄² blocks; it was replaced by Hall's chain argument.

## The Lean section 3
`lean/Cordial/Main.lean`'s shorter section 3 **does not improve the bound**: Theorem 2 has no induction and no ln m to remove, and its ln k comes from the union bounds in Theorem 1. Taking leaves off cannot help, as Theorem 1 already applies to every tree with W₀k inner nodes. It does make formalising easier: Theorem 1 as the hypothesis, plus `cordial_of_few_inner`, gives Theorem 2 for sums directly (Lean has no differences lemma).

## Prior work
`LITERATURE.md` (rows on Erickson and others, Driscoll–Krop–Nguyen, Driscoll, Gallian, Cichacz) and `notes/lit_large_trees_30dec.md`: Hovey's finite check, and Montgomery–Pokrovskiy–Sudakov for k of the order of n or larger (the other regime). `notes/public_work_survey_26dec.md`: no cordial hit. One web search of my own (snippets only): no bound of the order k² ln k and no inner-node theorem seen.

# Referee A on [STEP](../../../src/gracious/STEP.md): for every k, k-gracious trees is a finite check (30 Dec 2026)

**Verdict: stands.** I found no gap in Step 1, 2a to 2e or the finite-check conclusion. The wants below are wording and one paragraph to write out; none changes the result. This is referee A only: a second reader is still to come.

## Definition
Checked against the verified transcription of the paper (in the author's readable folder), not only the reading note. Node numbers mod k as often as in {0..q}; edges labelled up minus down, as often as in {1..q}. It is STEP's definition. The colouring may be chosen either way (the paper says so), so fixing one is harmless.

## Step by step
* **Step 1.** Correct. {0..m} is {0..m−k} plus k consecutive numbers, and {1..m} likewise; the k leaves take each remainder once on nodes and on edges, under the smaller tree's colouring.
* **2a.** Both cases and both greedy bounds are right (degree-sum at nodes of degree ≥ 3 is at most 3L; a degree-2 node whose neighbours have degree 2 rules out at most 5). With one leaf per parent the closed neighbourhoods are disjoint once the tree has more than 2 nodes. Needs k ≥ 2 (k = 1 is trivial): say so.
* **2b.** Correct. My own integer echelon and Smith forms give Z^{2k}/Λ = Z² × Z_k for every k from 2 to 16, δ = 1 and 2, both colours.
* **2c.** Correct, signs included. χ(counts of x) = nα₀ + mβ₀ + μ Σ (w(u) − w*) x(u), which vanishes on I. d | (1 − w*)S: weights add to 0, a leaf forces w* ≡ ±1 (mod d), so d | n, and 2S = mn. The leaf may lie anywhere, in I or not, since every weight is ≡ w* (mod d).
* **2d.** Correct. E[Σ v_u | x_R] is 1/k on each node remainder and δ/k on each length remainder. Edge differences on the forest R are independent. Chebyshev with C² = 8k² over 2k coordinates gives 1/(4k).
* **2e.** Correct and uniform over trees: at most k² kinds, each used at least cn times, all constants depending on k only.

## 2e written out (for the second reader)
V = {node coordinates sum to 0, length coordinates sum to 0}, of dimension d = 2k − 2; Λ ⊂ V has full rank. Let Λ* = {θ in the dual of V : θ·Λ ⊂ 2πZ}. With φ_z(θ) = E e^{iθ·(v(y,z) − v(0,z))},
P(Y = t) = (covol Λ / (2π)^d) ∫_{V*/Λ*} Π_z φ_z(θ)^{n_z} e^{−iθ·(t − Σv_u(0))} dθ.
|φ_z(θ)| = 1 for all z only if θ ∈ Λ*, so θ = 0 is the only such point of the torus (the k values of μ are absorbed into covol Λ). Every pattern has n_z ≥ cn. So outside a small ball the product is at most ρ^{cn}, ρ < 1; inside it is at most e^{−c'n|θ|²}, and for |θ| ≤ n^{−2/5} Taylor gives the Gaussian with relative error o(1). Hence
P(Y = t) = covol Λ · (2π)^{−d/2} (det Σ)^{−1/2} (e^{−Q/2} + o(1)), Q = (t − EY)ᵀΣ^{−1}(t − EY), uniformly in t in the coset.
Q is bounded because |t − EY| = O(√n) and Σ ≥ cn on V. In coordinates that drop one node and one length entry, Λ has index k in Z^{2k−2}, so covol Λ = k. This is STEP's formula.

## Edits wanted in STEP
1. State k ≥ 2.
2. 2e: replace "quoted as standard" by the paragraph above or similar; name the coordinates in which Σ is (2k − 2)-square.
3. 2e: "the same computation over R forces a constant" reads as if R meant the other nodes; it means "over the real numbers".
4. Say that N(k) is **effective** (computable in principle: Chernoff, Chebyshev and this local limit theorem all have explicit errors). "Finite check" needs that, not only existence.

## Programs (my own, in [work_step_A/](work_step_A/); I did not read `src/gracious/check/`)
| file | what | result |
|---|---|---|
| `run_lat.py` | 2b lattice; "τ − V_R − Σv_u(0) ∈ Λ" against the congruence of 2c, random trees, k ≤ 12 | k ≤ 16 as stated; 5776 of 5776 agree (1073 inside, 4703 not) |
| `run_d.py` | d \| (1 − w*)S: all trees to 14 nodes (5446) with k ≤ 40; random trees built with congruent weights; stars of stars, caterpillars, subdivided, regular, spiders, path | no failure; 2291 cases with d > 1 among the small trees, 17684 such built trees |
| `run_a.py` | 2a's set I built as written: small trees (to 13 nodes), random, subdivided, spiders, caterpillars | 11776 runs, all reach n/(40k); smallest ratio 5 |
| `llt.py` | 2e: exact law of Y against the Gaussian formula with factor k, near the mean | ratio tends to 1 (k = 2: within 0.3% at \|I\| = 320 for δ = 1, about 6% for skewed pattern counts; k = 3: within 16% and narrowing; k = 4 only \|I\| = 16, 0.46 to 1.72; the run at 32 did not finish) |
| `lab.cpp`, `feed.py` | the statement itself: local search on trees to about 1000 nodes with fewer than k leaves per node, k = 2..9, 12 (random, caterpillars, stars of stars, spiders, paths, subdivided) | 135 trees, a k-gracious labelling found and re-verified for all |

The programs check finite pieces and small k; the general case rests on the written argument. Prior work: not looked at in this pass.

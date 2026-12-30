# Referee A on [STEP](../../../src/gracious/STEP.md): large trees with fewer than k leaves at every node are k-gracious (30 Dec 2026)

**Verdict: stands**, in the explicit version (commit b6e1039): every tree with m ≥ 10²⁴k⁴ edges and fewer than k leaves at every node is k-gracious, so for each k "all trees are k-gracious" is a finite check. I found no gap. One sentence, the Hovey remark, is not covered (below). This is referee A only.

STEP was rewritten while I was reading it. I first passed the earlier version (commit 00a1a4f); everything below is about the new one.

## Definition
Checked against the verified transcription of the paper (in the author's readable folder), not only the reading note. Node numbers mod k as often as in {0..q}; edges labelled up minus down, as often as in {1..q}. It is STEP's definition. The colouring may be chosen either way (the paper says so), so fixing one is harmless.

## Step by step
* **0 and Corollary.** Correct: k leaves take each remainder once on nodes and on lengths.
* **2a.** Both cases right. For δ = 1 the leaves share parents, and the argument only needs I independent.
* **2b, 2c.** Correct, signs included. My echelon and Smith forms give Z^{2k}/Λ = Z² × Z_k for k = 2..16, δ = 1, 2, both colours. χ(counts of x) = nα₀ + mβ₀ + (μ/k) Σ (w(u) − w*)x(u). d | (1 − w*)S as written.
* **2d.** (i) δ = 1: parents' terms are at most k − 1 and add to q, so Hoeffding gives 2 exp(−q/(2k²(k−1))), within the stated bound. (ii) variance at most 2n, bias at most 2k, Markov 3/(24k). The three events hold together.
* **2e lemma.** Every line checked: D, the change of variables to independent t, t′, h; Σ|ĝ|⁴ ≤ max|ĝ|² (also fine when 1 − 8π²ε² < 0); constants 210 + π² ≤ 220. s = −1 follows by β(e) → β(−e).
* **Tilt.** t − EY lies in W; upper bound 6·2e^{0.2} < 18; lower bound gives q|η|²/(1314k) ≥ q|η|²/(1400k); radius at most 9·10⁴k^{3/2}q^{−1/2}. Φ is strictly positive on the sphere when t ≠ EY (because 1314 < 1400); λ = 0 serves when t = EY.
* **Local limit.** Invariance under H uses 2c. |f| ≤ exp(−q·dist²/164) ≤ exp(−q·dist²/200). The remainder constant is 248·4.5·18 = 20088, written 2·10⁴; with q ≥ 10²²k⁴ the bound is 0.084, so the 0.4% is harmless. Ball mass, Markov, tail and the ratio 3e^{−14k}(400·36π²)^{k−1} check. The measure's constant (k² times Lebesgue on W) cancels between ball and tail.
* **The arithmetic of the constant.** m ≥ 10²⁴k⁴ gives q ≥ n/40 ≥ 2·10²²k⁴. Correct.

## Wants (none changes the result)
1. **The Hovey remark** ("the same argument ... A-cordially") has no written proof: with sums, 2b, 2c's divisibility and the lemma all change. I did **not** referee it. Write it, or say it is a sketch.
2. 2e, "Near H": say that ρ is far smaller than the spacing of the copies, and that each class has a representative in W of least length (this is what makes the tail integral an upper bound).
3. "c = 1 ... out of reach of this method" and "should give c = 3" are expectations, not results; keep them worded so.

## Programs (my own, in [work_step_A/](work_step_A/); I did not read `src/gracious/check/`)
| file | what | result |
|---|---|---|
| `run_lat.py` | 2b lattice; "τ − V_R − Σv_u(0) ∈ Λ" against the congruence of 2c, random trees, k ≤ 12 | k ≤ 16 as stated; 5776 of 5776 agree (1073 inside, 4703 not) |
| `run_d.py` | d \| (1 − w*)S: all trees to 14 nodes (5446) with k ≤ 40; random trees built with congruent weights; stars of stars, caterpillars, subdivided, regular, spiders, path | no failure; 2291 cases with d > 1 among the small trees, 17684 such built trees |
| `run_a.py` | 2a's set I, earlier version (one leaf per parent; the degree-2 case is unchanged and gives I of size at least n/40): small trees (to 13 nodes), random, subdivided, spiders, caterpillars | 11776 runs, all reach the earlier bound n/(40k) |
| `llt.py` | earlier version's 2e: exact law of Y against the Gaussian formula with factor k, near the mean | ratio tends to 1 (k = 2: within 0.3% at \|I\| = 320 for δ = 1, about 6% for skewed pattern counts; k = 3: within 16% and narrowing; k = 4 only \|I\| = 16, 0.46 to 1.72; the run at 32 did not finish) |
| `lab.cpp`, `feed.py` | the statement itself: local search on trees to about 1000 nodes with fewer than k leaves per node, k = 2..9, 12 (random, caterpillars, stars of stars, spiders, paths, subdivided) | 135 trees, a k-gracious labelling found and re-verified for all |
| `lemma.py` | new 2e lemma: random search and hill climbing for the worst dist²/ε², k = 2..7, δ = 1, 2 | worst 1.83; the lemma allows 220 |
| `cov.py` | tilt step: eigenvalues of the covariance on W, skewed pattern counts, |λ| up to 0.1/√5, k = 2..8, 27543 cases | smallest is about 0.49 q/k (needs q/(1400k)); largest about 3.2 q/k (needs at most 18 q/k) |

I did not run the author's `check/large.py`. The programs check finite pieces and small k, far below the theorem's size; the general case rests on the written argument. Prior work: not looked at in this pass.

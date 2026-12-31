# The leafy theorem: the fresh, deciding read (31 Dec 2026)

[Brief](../briefs/2026-12-31_leafy_fresh.md) · page read: [`leafy_B_31dec.md`](leafy_B_31dec.md), with [the finish](switches_B_31dec.md) · own programs: [`check_leafy_fresh/`](check_leafy_fresh/) · status: not set here. The reader is an AI model. Before the verdict I opened neither the first writer's pages, nor the referees' reports, nor reader B's programs, nor §10 of the page.

## 1. Verdict

**Stands with these words changed.** I found no gap in the argument. There are five slips in the wording (§2); none changes a statement, a constant that matters, or the order of the choices.

## 2. Slips, with the new words

1. **7.5, the number of switches.** "After at most 11 switches u ≥ 4.5" is one short. A number with label j can start at u = −1−h/ε, as low as −1.05. Eleven steps of ½ reach only 4.45. *New:* "After at most **12** switches u ≥ 4.5." Only "a constant" is used.
2. **§3, the list of typical sums.** The sums in 8.5 (q of a given parity) and in 8.7 (S2)–(S4) run over parameters of a prescribed parity; the list does not allow that. *New, after "with a weight from a fixed finite list … and the shifts":* "**, the parameters running over all whole numbers or over those of one given parity,**". The McDiarmid bound is the same.
3. **§7, "Why point 2 passes on".** "A stage uses in advance, all in [½s, 4s]" is false for stage 0: the repairs by slots of the start use high numbers z+i with i up to T. *Add:* "**In stage 0 the slots of the start also use at most Cs₀^(1−c₄) numbers z+i ≥ s₀²; for t ≥ s₀²/2 this is below t^(1−a).**"
4. **8.1, the end nodes.** "All nodes next to a placed node" would include the k₁ kept leaves of the stage before, which 8.2 counts apart. *New:* "Take the whole rest of F₀ **except the k₁ kept leaves**, and the neighbours of q, …".
5. **6.2, terms left out.** In the last stage a normaliser with χ_g can really contain a term in which one length occurs twice (|y−g| = |y−x|), while the test leaves it out. *Add:* "**There are O(1) such terms in a normaliser; leaving them out changes it by O(1/s), which goes into ω.**"

A remark on 7.2: "g is old (g = −i)" does not name the old numbers with g ≥ 0 (far ends of slots, edges of 4.3(b)). For them g+y ≥ 1.2s, so nothing changes.

## 3. The helm's four questions

**(i) Is "typical" used for a set chosen after looking? No.** I went through every place.

| chosen after the coins | what is really used |
|---|---|
| shifts g, g′, x, x′, y, ℓ | the sums are typical for all shifts at once |
| elements used earlier, surplus moved, elements lost to the stage | only their number, at most e₀s or O(n^(1−a/2)); every sum changes by at most the number of terms they meet |
| the law c, i, J (it depends on the labels) | (S1) and the core tests are exact identities of the law. (g), (D1)–(D3), (Q1), (Q2), (K) need only lower bounds, and these use only c ≥ μ, J ≥ μ/s and a typical count |
| slots of the reserve | V·p_R = a_R at the start, in which c cancels. **This is the one place where a value, not a bound, is needed**, and it is right |
| θ, p₀ | fixed by the counts and by a_R, before the law. So Lemma 6 is not circular |
| window ends, which nodes are end nodes | order and sides are typical for all beginnings; end nodes are O(s^(0.6)) |
| surplus numbers | chosen among ≥ νs candidates to be good for all z of point 5; mean loss s^(1−2a), allowed s^(1−3a/2) |

**(ii) Edges between very different scales: free.** The new end is at y ∈ [1.2s, 1.9s].
* Older end at the other end of the line: the place g+y is ≥ 1.2s−T ≥ 1.1s, so above s_{j+1}, and at most 3.8s. So it is not due, and only O(C_a s^(1−a)) such places are used.
* Older end at the same end: the length |g−y| is below 2s, far from N₁−z. It only has to avoid the ≤ s^(3/5) short lengths.
* In the last stage lengths to placed nodes are ≤ 3N₁/4+T, which is below N₁−s.

**(iii) Is every aim the value really reached? Yes.** I recomputed each mean over the numbers that can carry a parent (x ∈ X). P(x ∈ X) = χ(x) on N\*, so a_R·χ = τg/n\* and both sums (R) are 1. The slot sum of (S1) in 8.7 runs over Y_R and D_R only and needs no factor. (R0), (K) are bounds. Numerically (§4) the factor is needed: without it the sums are 0.80 and 0.80 at τ = 0.2.

**(iv) A tree with nothing to choose from? None found.**
* *Degree 3 and 1 only:* no q; half the nodes are leaves, and the rest of the leaves are inner nodes.
* *All leaves in one far part:* the order mixes the parts from position T₁ on (Steinitz); before that everything comes from X₀, which has its own share ≥ δ/2.
* *A path with one leaf at every C-th node:* Lemma 4′ gives the start; the leaves whose neighbour is an end node are O(s^(0.6)).
* *A leaf next to q:* it is placed as an end node in 8.1. *A leaf next to a neighbour of q:* it is an inner node.

## 4. What I checked, and how

**By hand, redone line by line:**
* **8.2, 8.3.** (8.1); equality of |X|−m and |Z|−M after the move; (8.2) with the coin of x independent of ψ; S_R; Σv = n_L; v = ((n_L+Σp₀)/m)c−p₀; both sums (R); (R0) down to y = 0 (n\*/2−0.6s > n\*/4 as s ≈ N₁/200); (K); the leaves' coins.
* **§7.** Points 1–5; the count from the first stage on, at each end: the start used exactly the early numbers of both ends, so an uneven start leaves no surplus. The interval [½+4.2ε, ½+5.8ε]s lies in the cores of stages j *and* j+1 (its lower end by 8ε² only, but it does). All ranges of (Q1), (Q2). New point 5.
* **Lemma 6 and Stability.** The counts; the slope: the sum of the two left sides moves by τ₁Σ(ϱ+v/c−1)(t−mean)² and the right side not at all; adding and taking away; from the mean square to single values.
* **Lemma 7.** Reversibility of W, the two-step bound from (D1)–(D3), an even number of steps, c₂ independent of later constants.
* **6.4, 6.5.** The first-order cancellation for ι and for V; pairs of elements used by one draw (C/s only next to an end node); 𝒢; near nodes s^(1/2+1.7γ); the sum of ω; Azuma; Gronwall with 2c₃ ≤ ½min(c₂, γ).
* **Lemmas 1–5, 4′, the order, the start.** In Lemma 5 both telescoping steps; in Lemma 2 the values τ₁ = −d/((r+1)V), τ₂ = 4τ₁V/V_z and the size: τ₁·κ is of order λh/κ, so O(ε); in Lemma 3 the middle, where the two chances add up to 1.
* **8.5–8.7.** (8.3); every coincidence of a slot with a number; every range; |A| = |Y| = |D|.
* **The finish.** Its proof read whole; exponents recomputed; the constant c enters only through upper bounds and through P → ∞, so a smaller fixed c is allowed.

**Exponents compared:**

| needed | because |
|---|---|
| c₄ > a | a = c₄/8 |
| P ≤ s^(c₃/4), ordinary | s^a, a ≤ c₃/16 |
| P = n^(200c) ≤ n^(c₃/4), last | 200c ≤ a/20 |
| P·s^(−2c₃) < s^(−c₃) | exponent −1.75c₃ |
| 30c < a/2, 60c < c₄ | c ≤ a/4000 |
| c(Δ+1)/200 < a | c ≤ a/(1000(Δ+1)) |
| −30c+c/100 < −10c | for (S1) of the finish |
| 0.42c < c and 0.42c < 30c | for (S2)–(S4) |
| surplus s^(1−a) above s^(4/5), s^(0.7), s^(3/5) | a < 1/5 |

**By program** (own; no code of the page used or read):

| program | what | result |
|---|---|---|
| [`ranges_fresh.py`](check_leafy_fresh/ranges_fresh.py) | ranges of §7 in exact fractions, ε = 1/200, 1/1000, 1/100000, h = 0, ω/2, ω | all hold; 12 switches needed when h > 0 (slip 1) |
| [`stage_fresh.cpp`](check_leafy_fresh/stage_fresh.cpp) | one ordinary stage on random labels (ε = 0.05, so only a model): the exact law by iterated scaling, then trees of 12 nodes placed by the draw of 6.1, waiting leaves put unevenly on purpose | a positive law exists once the counts and the *one* slope are right. The sums (S1) at the end, in 8 blocks: greatest error of a block 10% at s = 2000 (150 runs), 3% at s = 4000 (40 runs), 3% at s = 16000 (3 runs, noise about 1–2%). So no first-order drift, for V either |
| [`chi_fresh.py`](check_leafy_fresh/chi_fresh.py) | (R), (S1) of 8.7 and S_R on random sets, n = 6000; (8.3) on 400 graceful caterpillars with random leaves removed | with χ all 0.99–1.02; without it 0.80 (τ = 0.2), 0.90–0.92 (τ = 0.1). (8.3): no failure |
| [`coincide_fresh.py`](check_leafy_fresh/coincide_fresh.py) | (S3), (S4) of 8.7 by brute force, lists of 5, n\* up to 481, all coincidences of a slot and a number forbidden | a fixed share of the pairs and of the values t stays, in every row |

In the first form of the stage program numbers in the outer zones had only the narrow band of partners. Then the scaling often did not converge, or the sums at the lower corner were 1.3. With the wide partners of step (d) of Lemma 2 this goes away: that step is needed.

**Quoted theorem.** Theorem 1.2 of [Ehard, Glock, Joos](https://arxiv.org/abs/1907.09946) compared with the paper: ε = δ/(50r²), codegree ≤ Δ^(1−δ), at most exp(Δ^(ε²)) edges and functions, ω(E) ≥ max ω·Δ^(1+δ). The page and the finish quote it correctly, and its hypotheses hold in 7.4, 8.4 and the finish.

## 5. What I did not check

* The proofs of the quoted theorems (Ehard–Glock–Joos, Montgomery's lemma, Steinitz), and the wording of the last two against the print.
* Whether the claims of others that every tree is graceful are right; the literature was not searched.
* No whole stage at the true constants and no whole construction can be run. The simulated stage has ε = 0.05, has no end nodes with neighbours, and stops before the matching.
* The last stage was simulated only for its coins, not for its law; that part is by hand.
* Reader B's programs were not run.

## 6. After the verdict: §10 of the page

Read last. It changes nothing above. Its item 1 (the factor χ) agrees with my own numbers in size: a shortfall of about 0.8τ to 1.0τ in the sums (R) without χ, none with it. Its item 5 (two slots next to X₀) is right for the reason given in 4.4: X₀ has at most two edges to W.

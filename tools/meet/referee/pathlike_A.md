# Referee A: PATHLIKE Theorem 4 (a leaf share that tends to 0), 31 Dec 2026

Read: [PATHLIKE](../../../src/blurred/PATHLIKE.md) §§1.1–1.6 (at 9292888), line by line against [the leafy proof](../../../notes/proofs/leafy_B_31dec.md) = (B), which I wrote. By hand; no program was run for this report. Not read as referee: §§2–4 (Theorem 5, Lemma 6). The referee is an AI model.

## Verdict

**The plan stands. One step has a real gap as written (1.4), and I see a mend; three places need other words.** With items 1–4 changed I believe both parts (i) and (ii). The mend of item 1 is new argument, so somebody else should read it.

| part | verdict |
|---|---|
| 1.1 powers | stands; one definition to fix (item 4) |
| 1.2 absolute rate | true, **not proved by the words given** (item 2) |
| 1.3 logarithm in the exponent | **stands** |
| 1.4 one step is enough | going down the piece: stands. **The value at the start: gap** (item 1). No circle in the constants |
| 1.5 sizes | stands; C₂ slightly too small (item 3) |
| 1.6 | the "Fails" for bare paths I believe; the conclusion drawn from it is too strong (item 5) |

## 1. Gap: the (g′) tests at the start (1.4, proof, first paragraph)

*Claim there:* a length is missing with chance 1−d, independently, so the mean of Σ_y J_I(x, y)ι(y)ι(|x−y|)χ_g(y)/(ϱc(x)) is what it is without χ_g, and the sum is right up to σ^(−K)(n^(−1/3)+n^(−a)) "by typicality".

*Why this does not follow.* Typicality in (B) §3 is for weights from a **fixed list** of Lipschitz functions. J_I is not one. By Lemma 6 of (B) it is a fixed kernel **plus f(x)+f(y)+f(ℓ), where f is solved from the sets X and Z that are really there**, so f depends on the same coins D_R, D₁ that decide whether |y−g| is in Z. In the last stage (B) counts the reserve as "at most Cτn lost elements", so all that is known is |f| ≤ σ^(−K)τ. With ζ(y) = χ_g(y)−1, whose mean size is about τ, one gets only

> |Σ_y f(y)ζ(y)|/n ≤ σ^(−K)τ², that is about n^(−c/100).

This is far larger than the n^(−2c₃) needed for a good time, and than the P_F^(−10) = n^(−10c) needed for (S1) of the finish. (B) itself is not touched: there the tests with χ only had to lie between two constants.

*The first test,* Σcιχ/m, is fine: in the last stage Lemma 6 changes c by constants only.

*A mend (mine, unrefereed).* Put the **densities** of reserve and loose sets into the ideal law. They are known piecewise Lipschitz functions: a number is in X with chance f(x)χ(x), a length in Z with chance d(ℓ), and p₀ is known too. Against Lemma 3 this changes the wanted sums by O(τ), smoothly. Solve this once *in integrals*, as in 2.2(e): the correction f₀ is ≤ σ^(−K)τ, piecewise Lipschitz, and depends on no coin. Counts can be kept exact, and they are the only modes in the last stage. Only then compare with the real sets. What is still wrong is O(σ^(−K)(n^(−1/3)+n^(−a/2))), so the second correction f₁, the one that depends on the coins, has this size. The kernel with f₀ is a weight in the sense of §3. Hence the (g′) tests start at 1±σ^(−K)(n^(−1/3)+n^(−a/2)).

*Note the exponent a/2, not a:* in 8.2 of (B) up to n^(1−a/2) elements are moved from Z to D₁ or from X to Y₁, and they may all lie in one window. So the last display of 1.4 should read ≤ n^(−a/3), say. The choice min(c₃, a/8) still works: 2·a/8 < a/3.

## 2. 1.2: right, but the bound must be over m and must carry ι(x′)

(a) *"At least an absolute constant over s."* A class has m ≈ 5εs inner nodes. If each free x′ is reached with chance ≥ ν′/s only, all free core numbers together carry at most about 7εν′ of the common part of two starting laws. That is a power of σ, and then c₂ is **not** absolute. True is: ≥ ν′/(εs), as the kernels are of size 1/(εs).

(b) *Late in the draw.* Near the end only a share of about λ of the core numbers is still free. So even ν′/m for each free x′ adds up to only about λν′. The two-step chance to x′ contains the factor ι(x′) itself. The line should be

> chance of x → x′ in two steps ≥ ν′·c(x′)ι(x′)/m, for free core x′ with |x−x′| ≤ ωs,

and Σcι/m over an interval is absolute by (D3). With this the common part is absolute at all times. "The factor ... only helps" and "so the bounds stay absolute" do not say it. The ratio ι(x)/ι(x′) ≤ C is correct on the core, and is then not even needed.

(In (B) the same looseness is harmless, since constants there may depend on ε and λ.)

(c) *Outer zones.* "What was added by hand is most of all there is" is false in most of the outer zone: at 4ω from the end the natural inner density is a constant, against η. The conclusion holds for another reason: the natural partners are core numbers too (u ∈ [−1, −0.8] has partners in about [0.8, 1.2]; u ∈ [5.8, 6] in about [3.8, 4.2]).

## 3. 1.5: sizes

* K = 100Δs₀² with s₀ = ⌈σ^(−K₀)⌉, and half of the branch nodes may be lost to q. So (n/L)^(C₂) must be at least about 200Δ·⌈σ^(−K₀)⌉². With C₂ = 2K₀+1 that needs σ < 1/(200Δ) or so. For larger σ quote (B), or take C₂ larger by log₂(800Δ).
* |B| ≤ 2T+4s₀; |W| ≤ 2(Δ+1)|B| ≤ n^(1/500); T₁ = (Δ|W|)⁴ ≤ n^(1/100); X₀ has ≥ σn/(C|W|) nodes, far more than T₁. ✓. T ≤ T₁^(1/4) ✓. The number of components changes by at most |B| ≤ T₁^(1/4) ✓.
* q on the path or next to it: at most three consecutive nodes go, so at most two parts ✓. At most a few slots lead to q or its neighbours ✓.
* Case (i): the part has ≥ Δ^(K+3) nodes of R, so a path with K+2 of them ✓. Length ≤ (K+1)(C₁+1)+1 ≤ n^(1/1000) for K ≤ ln n/(2000 ln Δ) ✓. c₁ < 1/(2K₀) ✓.
* I looked for other uses of "constant" in 4.3, 4.4, 7.1, 7.2, 7.5: s₀ ≥ σ^(−K₀) covers all.

## 4. 1.1: the table

Checked against every constant of (B). True as claimed. To add or change:
* **Set σ = min(L/n, ½).** L/n can be above ½, and then σ^(−K) does not absorb absolute factors.
* The row for η, ε is right for the condition that binds hardest, Lemma 2(d): C_λε must be small against η·min(1, r), that is λ^9/λ against λ^4 ✓.
* Two constants are missing, both powers: C_a = C/κ, and θ, which is now between τ₁/C and Cτ₁/λ; p_R ≤ Cτ/λ. Both are beaten by n^(−c/200) ✓.
* Sums of failure probabilities, exp(−s^(1/4)) and exp(−s^(1/20)): small from s₀ on ✓.

## 5. What I attacked and could not break

* **1.3.** Each core test is a sum with total weight 1±e, so the bound by max ι is right; places and both ends have their own share μ, three integrals instead of one, same logarithm. One step changes the exponent by k/m·C/η, small since k ≤ s^(1/2−γ). The factor C in e′ = Ce+s^(−c₂) is absolute. The ω-terms carry powers of ι and are beaten by s^(−γ). The side tests do not feed back into the core tests. *The logarithm is right.*
* **1.4, going down.** Checked: top with χ_g; a node with χ_{g′} under an ordinary parent; the same directly under the top; the top with both. The next node has the law π(1±Ce) each time, with one C, since averaging does not enlarge an error. Edges below a node with χ do not have the usual rate, but these are at most 2Δ+2 in a piece, and go into ω.
* **1.4, circle.** In §8 of (B) c₄ > a is used nowhere. Used are 60c < c₄, 30c < a/2, c(Δ+1)/200 < a, 200c ≤ c₃/4; c is chosen last ✓.
* **1.6.** Bare paths only: I agree that about p² places is the limit. *But the conclusion "the missing piece is not easier than few leaves" does not follow.* The round tree with stretches of g nodes does have many short paths with a constant times ln(n/L) branch nodes each. With such paths as pieces, instead of bare ones, the slack is there. I follow this up in `src/blurred/VANISHING.md`.

# Referee M1: MIDDLE.md §§1–2, the law of the last stage (31 Dec 2026)

Pages judged at commit 0c61524: [`MIDDLE.md`](../../../src/blurred/MIDDLE.md) §§1–2, with [`STAGE.md`](../../../src/blurred/STAGE.md) §§1–3 for what it quotes. §§3–6 not judged (under repair; referee M2's part).

## Verdict

**§§1–2 stand. I found no counterexample.** Two places need a line of text. The law was checked by hand and on a finite model of the junction; this does not prove the constants.

| item | result |
|---|---|
| constant band, middle | Right. A number N/2+d is a low end with probability P(ξ>d) and a high end with P(ξ<d). Parents λ, leaves λ, inner ends 2(1−λ) there. |
| constant band, lower end; junction | Right. Present minus wanted numbers is a difference of two soft steps at s₊/2 with equal integrals, plus ηq. The counts agree; the moment is what the two slopes remove. |
| exchange made by the stage before | Right: Σ_{i≥j}Q_i(t) = q(t/s_j). The last stage has only +ηq, and no upper exchange. |
| repairing only the block | Enough, because the error vanishes above about u = 8 (u as in STAGE §1, number s(½+εu)), so it is orthogonal to the modes of a block core. See point 1. |
| order λ, η, ε | Consistent, and ε small against λ is really needed (table). |
| Lemma 7 | Right. Redone by hand: a′ = −a, the middle interval gives a = 0, b₁ = b₃, b₂ = b₄; inner edges give one mode, leaf edges two. A place near length 0 still has its full set of pairs. A number near N/2 loses one role but keeps its full degree. |
| Lemma 8 | Right, given Lemmas 6 and 7; the counts add up with p₀. See point 2. |

## Is the least kernel positive? Yes, once ε is well below λ

[`junction.py`](work_middle_A1/junction.py) ([output](work_middle_A1/junction.out)): the block only, finite ε, the growing law with its shift h on [s, s₊), the constant band after, the exchange +ηq, two slopes, the lower outer zone by hand, the smallest F+G+g correction on the core u ≤ 8.5, v ≤ 16. s = 20/ε. Numbers are the least value of kernel after / before (leaf kernels; the inner ones are 0.81 or more):

| ε | λ | η = 0 | η = λ/30 | η = λ/10 |
|---|---|---|---|---|
| 0.005 | 1/16 | 0.20 | 0.20 | 0.20 |
| 0.005 | 0.15 | 0.67 | 0.67 | 0.58 |
| 0.005 | 0.3 | 0.84 | 0.83 | 0.60 |
| 0.001 | 1/16 | 0.80 | 0.80 | 0.58 |
| 0.001 | 0.15 | 0.92 | 0.86 | 0.61 |
| 0.001 | 0.3 | 0.96 | 0.86 | 0.61 |

The loss at η = 0 shrinks about in proportion to ε, as C_λε should. With a wider core (u ≤ 9.5, v ≤ 18) at ε = 0.005, λ = 1/16 the least value is **negative** (−0.25), and positive (0.64) at ε = 0.001 ([`tips.py`](work_middle_A1/tips.py), [output](work_middle_A1/tips.out)). So the writer's runs at ε = 0.03 and 0.05 say nothing either way: they are far above the range, and have no exchange. Residual of the solve: up to 1e-4 (rounding of the laws to a grid).

## To be added (not mended here)

1. **Lemma 6 does not name the block's core or where the slopes live.** STAGE Lemmas 2 and 3 use that every core number and place has a share of partners. "The block of places [s, (1+κ)²s)" has, at its top (u near 11), numbers with arbitrarily few edges inside the block; the smallest case is the number at the very top, whose only edges are on the last places. The text needs a core cut in both numbers and places (I used u ≤ 8.5, v ≤ 16) and slopes supported in it. In my runs the whole-block version did not blow up, but it is not what Lemma 2 covers.
2. **Lemma 8, p₀ outside N\*.** §3 gives p₀ = τ₁r′c(x) there, with c the function Lemma 8 returns, while the lemma takes p₀ as given. Harmless (choose p₀ as a factor times c inside the solve), but it should be said.

## The two new sentences in STAGE and CORNER

* **STAGE §5** (reserve and q kept back): harmless for the stages' laws. Numbers *due* in stages before j lie within 0.6s_j of an end, so outside N\*; numbers used in advance by those stages can lie in N\*, and there the reserve is simply taken first. Whether typicality survives the missing share τ is M2's question.
* **CORNER §6** (q and neighbours): harmless, with two remarks. "Lemma 5 is applied to the rest": the rest is a forest and Lemma 5 is stated for a tree; apply it to a component with leaf share at least about δ/Δ² (one exists). And CORNER says only q, while MIDDLE §7 says STAGE and CORNER both keep back the reserve and loose numbers too; CORNER's own numbers are within a constant of the ends and its lengths near N, so nothing breaks.

## Not checked

Theorem EGJ, AA, SW; MIDDLE §§3–6; the writer's eigenvalue runs were not repeated.

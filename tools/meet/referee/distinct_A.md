# Referee A on `src/blurred/DISTINCT.md` (31 Dec 2026)

**Verdict: small repairs.** Both theorems stand on this read. I found no gap that changes a statement or an exponent.
The first thing wrong is **(F4) in §3: as written it is false** (one missing clause). Exponents cannot be tested by program at
these sizes; they were checked by hand only.

## Repairs, in order of appearance

1. **(F4) is false for "any interval J".** If y+εd and y′+ε′d both lie outside the blocks for d in J, then X = 0 for both, each term
   is D(d)·q², and the sum is about q³|J|, with |J| as large as Z+M; V is about √(q³BL). Repair: J is an interval of d with
   **y+εd and y′+ε′d in [Z, Z+M)**. The lemma only uses J = I_c ∩ I_c′, which is of this kind, so nothing else changes.
2. **(F3) needs subintervals, and a size condition on Z_H.** (a) The lemma leaves the pairs with |x−y| < Z_H "out of deg and of the
   comparison"; the sum of squares is then over a subinterval of b, not over b. State (F3) for every subinterval of b.
   (b) Over all of b, y and y′ just below the block give a bias of about q³Z_H, so the bound needs q^(3/2)·Z_H ≤ √(BL). This holds
   at both chosen sizes (Z_H ≤ n^0.3 against √B = n^0.4; 12n^0.39 against n^0.46). With (a) the excluded x never enter, and (b) is not needed.
3. **§5, low hubs: the zone is too short when |S| is small.** With Z = Z_H + C|S|/ρ², the mean number of good x is C|S|/8 or so. For
   bounded |S| (a star; a few big hubs) that has no ln n in it, so "whp at least ρ²(Z−Z_H)/8" is false and the union over pairs y, y′ fails.
   Repair: **Z = Z_H + C(|S|+ln n)/ρ²**. The extra n^(2c) ln n numbers are negligible.
4. **§5, H empty:** g = |H|·n^(1.5c) is 0, and M is "a multiple of mg". Take g = 1. Likewise, if no top is served in round H (κ = 0),
   say that the strips are dealt arbitrarily. Say that q_H = (1+θ)n_H/M (0 if thin). κ is used for two things (§2/§3 round H, and the lemma).

## What was pressed and holds

* **Hinge (§8.1).** (F1)–(F4), repaired, are union bounds over all y, y′, so the parents' numbers may depend on the dealing. The
  dependency in each Bernstein sum is bounded: π is one-to-one and d ↦ y±εd, x ↦ |x−y| are one-to-one.
* **(★) and independence of length classes (§8.2).** π is a translation inside each strip, so one-to-one; the class probabilities are
  q_H for D_H and q_j, ρ for the rest, independently. The only link for y ≥ Z_H is 2d = y−ℓ, at most one d.
* **Round lemma.** Recomputed: the two sums of squares, the powers (κ/𝒟)^(1/2), (V/(q³B))^(1/2), codegrees 1, 1, 2κ, the R(d) claim
  (at most K+1 parent blocks for each sign, so (w+1)/w), the two-ends count of overlapping pairs, and the final count.
* **Cited theorem.** Text read today: [Gould–Kelly](https://arxiv.org/abs/2511.11375) Theorem 1.9, attributed to Molloy–Reed Theorem 2: "Suppose
  1/D ≪ 1/k ≤ 1, H (k+1)-uniform with Δ(H) ≤ D, C₂(H) ≤ D₂. Then χ′_ℓ(H) ≤ (1+(D/D₂)^(−1/(k+1)) log⁵D)·D." With k = 2 this is the form
  used. Its "D large" holds (𝒟 ≥ CκL^15). The [Kang and others survey](https://arxiv.org/abs/2106.13733) quotes it with log⁴(D/C), which also suffices.
  The 2000 original was not read.
* **(3) and Γ = 1 (§8.3).** Left-overs are fixed by round i's matching before their new blocks are drawn, and their first choice b(c) is
  only used as an upper bound. |f| = |f′|+|f_T| makes the unrolled main term at most (1+|E|/m)^h·n_j/m. Left-overs enter as h·Σu_i/m,
  which is below θ/3 by the induction. (1+θ/3)(1+1/w) ≤ 1+θ. No error compounds except the factor (1+|E|/m)^h.
* **High-degree nodes, unequal pieces.** Pieces are only used through "size ≤ h" (independent sums with terms ≤ h). High hubs have
  their own round; low hubs give κ ≤ Ck*/m. LCA closure does give one tail per piece and at most one high child per low hub.
* **Exponents.** The Theorem 1 table, its bounded-degree case (−1/9, matching term −4/27) and the §5 table recompute. "n large" in §5 is
  astronomically large (θ ≥ 2Z_H/g needs n^(c/2) ≥ 12), which the constant C absorbs.

## Program

[`work_distinct/check.py`](work_distinct/check.py) (own, written from the text; output `check.out`): the R(d) block count (142,446 cases,
no exception); at most one linked pair on random strip dealings; piece, tail and closure assertions on 600 trees; a full
Theorem-2-style run with greedy matching and a recount of all numbers and lengths. All lengths were different on completed runs
(recursive, five hubs, star); the reserve ran out on broom, path and the smaller recursive tree, as is expected far below the asymptotic
range (my parameters, not the text's). This tests the structure, not the estimates. The text's own programs, §1's and the prior-work
claims, and §7's table were not checked.

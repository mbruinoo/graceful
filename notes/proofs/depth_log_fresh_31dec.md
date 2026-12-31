# Fresh reading of [depth_log_B](depth_log_B_31dec.md) (31 Dec 2026)

**Verdict: stands, with small repairs in wording.** I found no gap in the proof, so there is no first gap to name. The constants, the clock that is set again between families, and the count each hold, with the exponent e_D and a K that does not depend on D. The repairs below change no constant and no claim. No status is set here.

Read from the page alone, with sections 1 to 6 of [uneven_B](uneven_B_31dec.md) for the tools it quotes. Not opened: the writer's pages, the referee reports, the check programs.

## Small repairs

| # | where | what to say |
|---|---|---|
| 1 | section 3, shares and (6) | x_(J−1) has two meanings. The shares of the last group use the value from (4); (5), (6) and the clock use the redefined one (half of θ-part plus extra nodes). Both satisfy (6), so nothing breaks; give them two names |
| 2 | sections 1 and 3, drafts | A cell of the choice lemma may contain a moment of T_ℓ, and then the group of a node drafted there is not determined. Cut the cells at the moments as well (T_ℓ is fixed before the drafts of F_ℓ), and let no draft be a moment |
| 3 | section 2, mass | "Nodes of families below v" must mean below v after Z has joined U: a family node under a node of Z does not count. The formula given there is the right one |
| 4 | section 6, "a piece of time of length Kτ_G expects at most KM_G" | (a) is about the clock C_(ℓ−1), the sentence about C. Add: by (c) such a piece comes from one at most 2ητ_G longer in C_(ℓ−1), in every lane |
| 5 | section 2, constants | Say that all K are fixed first (including the one in ρ, which enters E), then K₀ |
| 6 | section 5, proof of (b) | \|I\| ≥ τ_F/2 is meant in the old clock, and it comes from "Lengths" |

## What I checked, line by line

**Choice lemma.** Fewer than f/2 rows and at most f/2 items are active, so there is always a free direction. A row that is dropped can still move by 2b. With 2λ+3 levels and b ≤ (r²+r+2)(2λ+3), ρ = Kr²λ² is right, also for a place inside a cell.

**Lemma 1.** The length r_h, the entries n^(2^h−1), the start value n^(r·2^D), the factor 1−t and the rank step are right. The steps number at most r + |P|·(ln 2)/4 ≤ |P|/2.

**Constants.** I worked all six lines of (0) out from the table. The powers of r, λ and 2^D match in each. M₁ = Λ^(D+2) gives η = Λ^(−D); M_(D−1) = Λ^(2D) and N₀ give τ ≤ n′/Λ. The last step, 2D·N₀ plus (R+1)²KΛ^(2D) below Λ^(2D+2), holds. The exponent of Dλ in Λ is 1+(2^(D+1)−4) for D and 5+(2^(D+1)−4) for λ, both at most 2^(D+1)+1. No constant is raised to the power D except inside A₀^(D−1), which is paid by Λ^((D−1)/2).

**(4), (5), (6).** Both identities of (4) follow by induction as printed. (5) needs only that the sum over children is linear in V(v), and that is what the products in V are for. The error is that of at most two values of P, however many moments there are.

**The clock.** This was attacked most.
* *No circle.* Step ℓ uses "Lengths" and (a) with (c) for steps before ℓ only; (b) at ℓ uses (a) at ℓ; (c) for ℓ uses (b) from ℓ on.
* *(7)* holds: in each interval the amount of finer levels has the same average density in every part.
* *(b).* The one change is the mass below F. Its old amount in I is part of S (lanes out of levels ≥ i) or even over I (levels < i, and U). Both give Sφ+Qφ±2δ₀. An error of δ₀ is made once per level, not once per moment, so R levels cost R·K√(rL)·E·n′/|F| ≤ Λn′/|F|.
* *S+Q* is at least M_Fμ_F/2, by (a) for F and |I| ≥ (1−2η)τ_F. So no sum is 0.
* *Lengths.* An interval left uncut keeps the bound from the step that made it, (1−2η)τ of an earlier and larger τ. This does not wear down over the list.
* *(a).* The recursion goes from parents to children, so it has at most D−1 rounds even if the list has many families. A lane that skips heights only shortens it.

**The count.** Along the drafts at one end neither the child's time nor the parent's falls, also across the last stretch with its extra nodes. Lanes number at most (R+1)². The edges given up are |U|−1 with Z in U. Redoing the sum gives 2|U| + Δ + 8δ + 2, as printed.

**The two bullets.** U = one middle node gives diameter 2D. For D ≤ (1−ε)·log₂ log₂ n the logarithm of the bound is of order 2^D·D·log log n, which is o(log n).

## Own programs (written for this reading, not kept; under three minutes together)

| test | result |
|---|---|
| (0) and the last step, D = 1 to 24, eight values of λ from 1 to 10¹², with K = 2¹⁰ and K₀ = 2⁴⁰ | all hold, with a factor of at least 2⁷ to spare; the K of the Theorem is then below 2⁹ |
| Lemma 1: one node leaves, exact fractions, 1,657 steps, 337 of them rank drops | whole-number determinant, factor 1−t, and square factor at a rank drop: no failure |
| choice lemma, 40 random instances | worst row error 0.31 of the allowed 2b |
| plan with four inner families on three layers, a lane that skips a height, lanes from U; six trees, n about 100,000 | (4) and (5) to 10⁻¹³, (7) to 10⁻¹⁴; moments move at most 0.27 of the bound 4δ₀/(S+Q−2δ₀); error 531 to 1,131, always below the printed sum with measured Δ and δ |
| the same with the clock never set again, three trees | (7) fails by 6 to 15 percent; the error hardly changes (612, 628, 1,062 against 531, 584, 1,069) |

In the plan test the families were given, only linear quantities were balanced (no products), and M was doubled until the formula for θ stayed in [0, 1]. It tests the identities and the clock, not the size of the constants. As the last row shows, a small error at these sizes is no evidence for the clock; (7) is the test that sees it.

## Not checked

* The whole construction at the sizes the proof asks for: no program can reach them.
* Lemma 1's sorting and the products in V inside a complete plan.
* Section 8 of the page (its program and table), the figures, the comparisons with other pages (6/13, every_depth_B), and the credits and prior work.
